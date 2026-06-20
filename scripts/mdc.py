"""Mozilla Data Collective downloader (Playwright).

Modes:
  recon   - dump the login page structure (buttons, links, inputs) + screenshot
  login   - log in and persist auth state to scripts/.mdc_state.json
  download- using saved state, accept terms + download dataset archives

Credentials come from env (never hard-coded / committed):
  MDC_EMAIL, MDC_PASSWORD

Usage:
  uv run python scripts/mdc.py recon
  uv run python scripts/mdc.py login
  uv run python scripts/mdc.py download <slug> [<slug> ...]
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
STATE = HERE / ".mdc_state.json"
SHOTS = HERE / "shots"
SHOTS.mkdir(exist_ok=True)
DATA = HERE.parent / "data" / "mdc"
DATA.mkdir(parents=True, exist_ok=True)

BASE = "https://mozilladatacollective.com"


def _dismiss_cookies(page):
    # OneTrust banner first (it overlays and intercepts clicks)
    for sel in ("#onetrust-accept-btn-handler", "#onetrust-reject-all-handler",
                ".onetrust-close-btn-handler",
                "button:has-text('Allow All')", "button:has-text('Accept All')",
                "button:has-text('Accept')", "button:has-text('Allow')",
                "button:has-text('Got it')",
                "button:has-text('OK')"):
        try:
            el = page.locator(sel).first
            if el.is_visible(timeout=1500):
                el.click(timeout=1500)
                page.wait_for_timeout(500)
                break
        except Exception:
            pass


SIGNIN_URL = "https://mozilladatacollective.com/auth/signin"


def recon():
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        page = b.new_context().new_page()
        page.goto(BASE, wait_until="networkidle", timeout=60000)
        _dismiss_cookies(page)
        print("HOME title:", page.title(), "| url:", page.url)
        # go straight to the sign-in page
        page.goto(SIGNIN_URL, wait_until="networkidle", timeout=60000)
        _dismiss_cookies(page)
        print("LOGIN url:", page.url, "| title:", page.title())
        print("  inputs:")
        for i in range(page.locator("input").count()):
            inp = page.locator("input").nth(i)
            print("   -", {k: inp.get_attribute(k) for k in ("name", "type", "id", "placeholder")})
        print("  buttons:")
        for i in range(min(page.locator("button").count(), 12)):
            print("   -", repr(page.locator("button").nth(i).inner_text()[:40]))
        page.screenshot(path=str(SHOTS / "login.png"), full_page=True)
        print("screenshot:", SHOTS / "login.png")
        b.close()


def login():
    email = os.environ["MDC_EMAIL"]
    pw = os.environ["MDC_PASSWORD"]
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(accept_downloads=True)
        page = ctx.new_page()
        page.goto(BASE, wait_until="networkidle", timeout=60000)
        _dismiss_cookies(page)
        page.goto(SIGNIN_URL, wait_until="networkidle", timeout=60000)
        _dismiss_cookies(page)
        # fill email then password (handles single-page or 2-step forms)
        page.locator("input[type='email'], input[name='email'], input[name='username']").first.fill(email, timeout=15000)
        # some flows need a 'continue' before password appears
        try:
            page.locator("button:has-text('Continue'), button:has-text('Next')").first.click(timeout=4000)
            page.wait_for_load_state("networkidle", timeout=15000)
        except Exception:
            pass
        page.locator("input[type='password'], input[name='password']").first.fill(pw, timeout=15000)
        # the login submit is a visible button labelled exactly "Sign in"
        try:
            page.get_by_role("button", name="Sign in", exact=True).click(timeout=10000)
        except Exception:
            page.locator("input[name='password']").first.press("Enter")
        page.wait_for_load_state("networkidle", timeout=40000)
        page.wait_for_timeout(3000)
        page.screenshot(path=str(SHOTS / "after_login.png"), full_page=True)
        ctx.storage_state(path=str(STATE))
        print("post-login url:", page.url)
        print("saved state ->", STATE)
        b.close()


def _slug_to_iso():
    import json
    tf = HERE / "mdc_targets.json"
    if tf.exists():
        return {l["slug"]: l["iso"] for l in json.loads(tf.read_text())["locales"]}
    return {}


def _download_one(b, slug, out):
    """One locale in a FRESH context (no state bleed between locales)."""
    ctx = b.new_context(accept_downloads=True, storage_state=str(STATE))
    page = ctx.new_page()
    try:
        page.goto(f"{BASE}/datasets/{slug}", wait_until="networkidle", timeout=60000)
        _dismiss_cookies(page)
        page.wait_for_timeout(1500)
        # 1) open the download modal
        page.get_by_role("button", name="Download", exact=True).first.click(timeout=15000)
        page.wait_for_timeout(2500)
        dialog = page.locator("[role=dialog]").last
        # 2) accept the custom agreement toggles ([role=checkbox])
        agree = dialog.locator("[role=checkbox]")
        nboxes = agree.count()
        for i in range(nboxes):
            try:
                el = agree.nth(i)
                if el.get_attribute("aria-checked") != "true":
                    el.click(timeout=3000)
            except Exception:
                pass
        page.wait_for_timeout(800)
        dl_btn = dialog.get_by_role("button", name="Download", exact=True)
        # sanity: the button must be enabled, else agreement didn't take
        if not dl_btn.is_enabled(timeout=5000):
            print(f"  [warn] download button still disabled (agreed {nboxes} boxes)", flush=True)
        # MDC's presigned download occasionally never fires the download event.
        # A working download starts within seconds, so use a short timeout + retry.
        with page.expect_download(timeout=90000) as dl:
            dl_btn.click(timeout=10000)
        d = dl.value
        dest = out / d.suggested_filename
        d.save_as(str(dest))
        print(f"  saved: {dest.name}  {dest.stat().st_size/1e6:.1f} MB", flush=True)
        return True
    finally:
        ctx.close()


def download(slugs, attempts=4):
    iso_map = _slug_to_iso()
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        for slug in slugs:
            label = iso_map.get(slug, slug)
            out = DATA / label
            out.mkdir(parents=True, exist_ok=True)
            if any(out.iterdir()):
                print(f"\n=== {label} ({slug}) — already present, skip ===", flush=True)
                continue
            print(f"\n=== {label} ({slug}) ===", flush=True)
            for attempt in range(1, attempts + 1):
                try:
                    if _download_one(b, slug, out):
                        break
                except Exception as e:  # noqa: BLE001
                    print(f"  attempt {attempt}/{attempts} failed: "
                          f"{type(e).__name__} {str(e)[:60]}", flush=True)
            else:
                print(f"  GIVING UP on {label} after {attempts} attempts", flush=True)
        b.close()


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "recon"
    if mode == "recon":
        recon()
    elif mode == "login":
        login()
    elif mode == "download":
        download(sys.argv[2:])
    else:
        print(__doc__)
