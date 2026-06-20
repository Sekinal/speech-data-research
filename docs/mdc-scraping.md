# Mozilla Data Collective (MDC) scraping — gotchas & recipe

MDC (`mozilladatacollective.com`) is the **current** home of Common Voice dataset
downloads. It is a Next.js/React SPA that gates `.tar.gz` downloads behind login +
a clickwrap agreement. None of it is doable with `curl`; we drive it with Playwright
(`scripts/mdc.py`). Every non-obvious thing we hit is below.

## TL;DR recipe

```bash
# on the remote box, inside /root/foundational_asr
export MDC_EMAIL=...  MDC_PASSWORD=...        # via env, never a file
uv run python scripts/mdc.py login            # saves scripts/.mdc_state.json
uv run python scripts/mdc.py download <slug> [<slug> ...]
```

`scripts/mdc_targets.json` maps the 11 CC0 Mexican-indigenous locale slugs.

## Gotchas (in the order they bit us)

1. **`datasets` can't load Common Voice from HF anymore.**
   - `mozilla-foundation/common_voice_17_0` on HF now throws `EmptyDatasetError`
     (Mozilla pulled the data files). The newest indigenous locales were never there.
   - Hence: download from MDC directly. This is the whole reason for the scraper.

2. **OneTrust cookie banner intercepts every click.**
   - A full-screen consent overlay swallows clicks until dismissed.
   - Fix: click `#onetrust-accept-btn-handler` first (we also match "Allow All").

3. **The "Log in" link doesn't navigate when clicked** (overlay again) — go straight
   to `https://mozilladatacollective.com/auth/signin`.

4. **Login is a native email/password form** (`#email`, `#password`), not OAuth.
   - The submit button: target the **visible** button labelled exactly "Sign in"
     via `get_by_role("button", name="Sign in", exact=True)`.
   - Footgun: `button[type=submit]` *first match is the page's hidden **search** box*
     (aria-label="Search"), which is invisible → click times out. Don't use it.

5. **Pass credentials base64-encoded over SSH.** The password had `%` and `^`; naive
   shell quoting mangles them. We `printf '%s' | base64` locally and `base64 -d` on
   the remote into env vars. Nothing touches disk.

6. **Search param is `?q=`** — `?search=` and `?query=` are silently ignored
   (return the default listing), and `/search?q=` 404s. Use
   `…/datasets?q=<term>`. The on-page search box is hidden behind a toggle and is
   painful to drive; the URL param is reliable.

7. **v25 slugs are dead.** Slugs from older notes (e.g. the `cmn2c9fhc…` ncx slug)
   now 404. Re-harvest current slugs from `?q=<language>` results and match cards whose
   title contains `Scripted Speech 26.0`. (The 404 page itself renders live cards, so
   even a wrong slug leaks the catalog.)

8. **The Download button opens a modal and is disabled until you agree.**
   - The real agreement controls are **custom `[role=checkbox]`** elements
     (NOT `<input type=checkbox>` — those 5 are all OneTrust cookie boxes, hidden).
   - There are 4 toggles: license / additional conditions / restrictions / forbidden
     usage. Click each (`aria-checked` flips to `"true"`), then the modal's
     `Download` button enables.
   - Capture with `page.expect_download()`; the file is a presigned download.

9. **Per-locale archive ≈ 200–250 MB** (`…-<iso>.tar.gz`), standard Common Voice
   layout: `clips/*.mp3` + `train/dev/test/validated.tsv` + `clip_durations.tsv`.
   The TSVs include `client_id` (speaker) — essential for speaker-disjoint splits.

## The license trap (also in `licensing.md`)

The forbidden-usage clause you must accept to download says verbatim:

> *It is forbidden to attempt to determine the identity of speakers… It is forbidden
> to re-host or re-share this dataset.*

The data is **CC0-1.0** (public domain — which *permits* re-hosting), but the MDC
clickwrap is a separate **contract** that forbids it. Implication: we **do not
re-host the audio** on HF. We publish a manifest + fingerprints + a loader that
pulls from MDC, and keep the private benchmark private. This is a feature, not a
bug — it aligns with the contamination-resistant design.

## Idempotency / ops

- `download()` skips any locale whose `data/mdc/<iso>/` already has files.
- Auth state lives in `scripts/.mdc_state.json` (gitignored). Re-run `login` if a
  download starts redirecting to `/auth/signin`.
