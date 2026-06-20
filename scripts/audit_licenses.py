"""License & attribution auditor for the foundational_asr data inventory.

Parses every TSV in reports/ plus the markdown inventory tables, locates the
license/attribution/source columns (schemas vary per file), normalizes the
license strings into tiers, and emits a consolidated audit splitting datasets
into a PUBLISHABLE-OPEN bucket and a NEEDS-PERMISSION bucket.

Pure stdlib. Run with:  uv run audit_licenses.py
"""

from __future__ import annotations

import csv
import glob
import os
import re
from dataclasses import dataclass, field

REPORTS = os.path.join(os.path.dirname(__file__), "reports")

# Files that are detail/metric dumps for a single resource rather than lead
# tables. Handled specially: the whole file collapses to one entry and we scan
# its rows for a license-bearing line.
METRIC_VALUE_FILES = {
    "chm150_hf_manifest_summary.tsv",
    "mupe_hf_manifest_summary.tsv",
    "tagarela_hf_manifest_summary.tsv",
    "zilora_haitian_creole_sample_summary.tsv",
    "mlcommons_spoken_words_es_pt_gn_summary.tsv",
    "mms_ulab_v2_latin_america_iso_counts.tsv",
    "mayan_voice_speaker_split_sketch.tsv",
    "qomsslab_false_positive_summary.tsv",
    "radio_haiti_inter_sample_summary.tsv",
}

# ---------------------------------------------------------------------------
# Tiers
# ---------------------------------------------------------------------------
OPEN_PERMISSIVE = "OPEN-permissive"        # CC0, public domain, MIT/BSD/Apache, Unlicense
OPEN_ATTRIBUTION = "OPEN-attribution"      # CC BY
OPEN_COPYLEFT = "OPEN-copyleft"            # CC BY-SA, GPL family (share-alike obligations)
RESTRICTED_NC = "RESTRICTED-noncommercial"  # CC BY-NC*, noncommercial
RESTRICTED_ND = "RESTRICTED-noderiv"       # CC BY-ND (no derivatives -> blocks model training/redistribution)
RESTRICTED_ACADEMIC = "RESTRICTED-academic"  # research/academic use only
PERMISSION_COMMERCIAL = "PERMISSION-commercial"  # paid/proprietary/vendor/LDC/ELRA
PERMISSION_ACCESS = "PERMISSION-access"    # archive access, consent, institutional, partner terms
UNKNOWN = "UNKNOWN-review"                  # blank / unclear / verify / tbd

OPEN_TIERS = {OPEN_PERMISSIVE, OPEN_ATTRIBUTION, OPEN_COPYLEFT}

TIER_ORDER = [
    OPEN_PERMISSIVE, OPEN_ATTRIBUTION, OPEN_COPYLEFT,
    RESTRICTED_NC, RESTRICTED_ND, RESTRICTED_ACADEMIC,
    PERMISSION_COMMERCIAL, PERMISSION_ACCESS, UNKNOWN,
]


def classify(license_text: str) -> tuple[str, bool]:
    """Return (tier, ambiguous). ambiguous=True flags entries needing human review."""
    t = (license_text or "").strip().lower()
    if not t or t in {"-", "n/a", "na", "none", "unknown", "?", "tbd"}:
        return UNKNOWN, True

    ambiguous = any(
        w in t for w in (
            "verify", "confirm", "unclear", "ambig", "treat as", "also says",
            "must be checked", "check ", "tbd", "varies", "vary", "snippet", "mixed",
        )
    )

    # Gated access (e.g. HF gated repo) overrides the nominal license: you must
    # request access before you can even download, so it cannot be "publishable".
    if "gated" in t:
        return PERMISSION_ACCESS, ambiguous

    # Order matters: NC/ND before generic CC-BY; share-alike before bare BY.
    nc = re.search(r"by-?nc|non-?commercial|\bnc\b|noncommercial", t)
    nd = re.search(r"by-?nd|no-?deriv|noderiv|\bnd\b", t)

    # Commercial / proprietary / paid catalogs.
    if re.search(r"commercial license|proprietary|paid|\bldc\b|elra|user agreement|"
                 r"starts at|usd|\$|vendor|catalog|appen|shaip|nexdata|dataocean|"
                 r"magicdata|futurebee", t):
        # MagicData page is CC BY-NC; keep it commercial-bucket only if no CC token.
        if "cc by" not in t and "cc-by" not in t:
            return PERMISSION_COMMERCIAL, ambiguous

    if nd:
        return RESTRICTED_ND, ambiguous
    if nc:
        return RESTRICTED_NC, ambiguous

    if re.search(r"cc0|cc-0|public domain|unlicense|\bmit\b|\bbsd\b|apache|mpl-", t):
        return OPEN_PERMISSIVE, ambiguous
    # gpl/gplv3/gpl-3.0/agpl/lgpl + share-alike => copyleft (open but obligations).
    if re.search(r"by-?sa|share-?alike|sharealike|a?gpl|lgpl|gplv|copyleft", t):
        return OPEN_COPYLEFT, ambiguous
    if re.search(r"cc by|cc-by|attribution 4|attribution 3|attribution-?\b", t):
        return OPEN_ATTRIBUTION, ambiguous

    if re.search(r"academic|research only|research use|research-only|non-?profit", t):
        return RESTRICTED_ACADEMIC, ambiguous
    # Provider/archive terms-of-use (CLA, ELAR, AILLA, "terms apply", "<x> terms").
    if re.search(r"permission|consent|request|agreement|institution|partner|api terms|"
                 r"depositor|restricted|archive|access|terms apply|terms /|\bterms\b|"
                 r"downloads", t):
        return PERMISSION_ACCESS, ambiguous

    return UNKNOWN, True


# ---------------------------------------------------------------------------
# Column detection
# ---------------------------------------------------------------------------
def pick(headers: list[str], *keywords: str) -> int | None:
    low = [h.lower() for h in headers]
    for kw in keywords:
        for i, h in enumerate(low):
            if kw in h:
                return i
    return None


URL_RE = re.compile(r"https?://[^\s|)]+")


@dataclass
class Entry:
    name: str
    language: str
    hours: str
    license_text: str
    url: str
    source_file: str
    tier: str = ""
    ambiguous: bool = False
    extra: dict = field(default_factory=dict)


def parse_tsv(path: str) -> list[Entry]:
    fname = os.path.basename(path)
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.reader(fh, delimiter="\t"))
    if not rows:
        return []
    headers = rows[0]
    data = rows[1:]

    # metric/value dumps -> one synthetic entry per file
    if fname in METRIC_VALUE_FILES or [h.lower() for h in headers[:2]] == ["metric", "value"]:
        lic, url = "", ""
        for r in data:
            joined = " ".join(r).lower()
            if any(k in joined for k in ("licen", "terms", "cc by", "cc0", "access")):
                lic = " ".join(c for c in r if c).strip()
            m = URL_RE.search(" ".join(r))
            if m and not url:
                url = m.group(0)
        return [Entry(
            name=fname.replace("_summary.tsv", "").replace(".tsv", ""),
            language="", hours="", license_text=lic, url=url, source_file=fname,
        )]

    li = pick(headers, "licen", "access_or_license", "terms", "access", "rights")
    ni = pick(headers, "dataset", "repository", "repo", "source_or_search",
              "source", "title", "record_id", "config", "language", "task_or_pair", "code")
    if ni is None:
        ni = 0
    lai = pick(headers, "language", "languages", "scope", "country")
    hi = pick(headers, "hour", "duration_hours", "size")
    ui = pick(headers, "source_url", "url", "handle", "doi", "content_url", "archive_url", "sources")

    out = []
    for r in data:
        if not any(c.strip() for c in r):
            continue
        def get(i):
            return r[i].strip() if i is not None and i < len(r) else ""
        url = get(ui)
        if not URL_RE.search(url):
            m = URL_RE.search(" ".join(r))
            url = m.group(0) if m else url
        out.append(Entry(
            name=get(ni) or fname,
            language=get(lai),
            hours=get(hi),
            license_text=get(li),
            url=url,
            source_file=fname,
        ))
    return out


# ---------------------------------------------------------------------------
# Markdown table parsing
# ---------------------------------------------------------------------------
MD_FILES = [
    "foundational_asr_mexico.md",
    "maximal_mexico_speech_data_inventory.md",
    "latin_america_transfer_speech_inventory.md",
]


def parse_md(path: str) -> list[Entry]:
    fname = os.path.basename(path)
    with open(path, encoding="utf-8") as fh:
        lines = fh.readlines()

    out = []
    headers = None
    for line in lines:
        s = line.strip()
        if not s.startswith("|"):
            headers = None
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if set("".join(cells)) <= set("-: "):  # separator row
            continue
        if headers is None:
            headers = cells
            continue
        if len(cells) < 2:
            continue
        li = pick(headers, "licen", "constraint", "terms", "access", "rights")
        ni = pick(headers, "dataset", "source", "language")
        if ni is None:
            ni = 0
        lai = pick(headers, "language", "variety", "scope")
        hi = pick(headers, "size", "hour")

        def get(i):
            return cells[i] if i is not None and i < len(cells) else ""

        lic = get(li)
        name = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", get(ni))  # strip md links
        m = URL_RE.search(line)
        url = m.group(0) if m else ""
        if not name or name.lower() in {"priority", "readiness"}:
            continue
        out.append(Entry(
            name=name, language=get(lai), hours=get(hi),
            license_text=lic, url=url, source_file=fname,
        ))
    return out


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
JUNK_NAMES = {
    "audio_path", "audio", "text", "split", "source", "value", "metric",
    "dataset", "repository", "language", "config", "url", "name", "priority",
    "readiness", "rows", "scope",
}


def is_junk(e: Entry) -> bool:
    """Drop column-fragment / archive-code rows that are useless as attributions."""
    n = e.name.strip()
    if len(n) < 3:
        return True
    if n.lower() in JUNK_NAMES:
        return True
    if n.startswith("http"):
        return True
    if re.fullmatch(r"[A-Z0-9]{3,8}", n):  # archive item codes like CA1WBT, AZZTBL
        return True
    if n.strip() == e.license_text.strip() and e.license_text:  # name grabbed license cell
        return True
    return False


TIER_LABEL = {
    OPEN_PERMISSIVE: "Permissive (CC0 / public domain / MIT / BSD / Apache)",
    OPEN_ATTRIBUTION: "Attribution required (CC BY)",
    OPEN_COPYLEFT: "Copyleft / share-alike (CC BY-SA, GPL) — derivatives must keep the licence",
    RESTRICTED_NC: "Non-commercial only (CC BY-NC*) — usable for research, NOT in a commercial/open release",
    RESTRICTED_ND: "No-derivatives (CC BY-ND) — blocks training/redistribution of modified data",
    RESTRICTED_ACADEMIC: "Academic / research-use only",
    PERMISSION_COMMERCIAL: "Commercial / proprietary — must be purchased or licensed",
    PERMISSION_ACCESS: "Archive / provider terms — must request access or sign an agreement",
    UNKNOWN: "Unknown / unstated — must be verified before any use",
}


def _row(e: Entry) -> str:
    amb = " ⚠️" if e.ambiguous else ""
    lic = (e.license_text or "—").replace("|", "/")
    name = e.name.replace("|", "/")[:70]
    url = e.url or ""
    hrs = e.hours or ""
    return f"| {name}{amb} | {hrs} | {lic[:80]} | {url} |"


def write_markdown(entries: list[Entry]) -> None:
    open_e = [e for e in entries if e.tier in OPEN_TIERS]
    perm_e = [e for e in entries if e.tier not in OPEN_TIERS]
    amb_e = [e for e in entries if e.ambiguous]

    lines: list[str] = []
    lines.append("# License & Attribution Audit")
    lines.append("")
    lines.append("Date: 2026-06-17  ·  Auto-generated by `audit_licenses.py` from `reports/`.")
    lines.append("")
    lines.append("This splits every dataset/lead in the inventory into two buckets for the lab: "
                 "what can go into a **publishable, open dataset/model release**, and what "
                 "**needs permission** (request, agreement, or purchase) before use or release.")
    lines.append("")
    lines.append("> ⚠️ = the source text is ambiguous or unverified and must be confirmed before relying on it. "
                 "Many OpenSLR pages, in particular, show a CC BY-NC-SA header but CC BY-SA body text — "
                 "treat these as non-commercial until the depositor confirms.")
    lines.append("")
    lines.append(f"**Totals:** {len(entries)} entries · {len(open_e)} publishable-open · "
                 f"{len(perm_e)} needs-permission · {len(amb_e)} flagged for verification.")
    lines.append("")
    lines.append("> ⚖️ This is engineering triage, not legal advice. Confirm every licence at the "
                 "source before a public release, and apply community-consent review for Indigenous-language data.")
    lines.append("")

    lines.append("## Bucket A — Publishable / Open")
    lines.append("")
    lines.append("Free to aggregate and redistribute, subject to the per-licence obligation noted in each "
                 "sub-section (attribution, share-alike). **Copyleft (CC BY-SA / GPL) is open but viral**: a "
                 "released dataset/model derived from it may need to carry the same licence — keep these "
                 "separable from permissive data.")
    lines.append("")
    for tier in (OPEN_PERMISSIVE, OPEN_ATTRIBUTION, OPEN_COPYLEFT):
        group = [e for e in open_e if e.tier == tier]
        if not group:
            continue
        lines.append(f"### {TIER_LABEL[tier]}  ({len(group)})")
        lines.append("")
        lines.append("| Dataset | Hours | License (as recorded) | Source |")
        lines.append("|---|---|---|---|")
        for e in sorted(group, key=lambda x: x.name.lower()):
            lines.append(_row(e))
        lines.append("")

    lines.append("## Bucket B — Needs Permission")
    lines.append("")
    lines.append("Cannot go into an open release as-is. Each sub-section says *why* and *what action* it needs.")
    lines.append("")
    for tier in (RESTRICTED_NC, RESTRICTED_ND, RESTRICTED_ACADEMIC,
                 PERMISSION_COMMERCIAL, PERMISSION_ACCESS, UNKNOWN):
        group = [e for e in perm_e if e.tier == tier]
        if not group:
            continue
        lines.append(f"### {TIER_LABEL[tier]}  ({len(group)})")
        lines.append("")
        lines.append("| Dataset | Hours | License / terms (as recorded) | Source |")
        lines.append("|---|---|---|---|")
        for e in sorted(group, key=lambda x: x.name.lower()):
            lines.append(_row(e))
        lines.append("")

    out = os.path.join(REPORTS, "LICENSE_AUDIT.md")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print(f"Wrote {out}")


def main() -> None:
    entries: list[Entry] = []
    for path in sorted(glob.glob(os.path.join(REPORTS, "*.tsv"))):
        if os.path.basename(path).startswith("LICENSE_AUDIT"):
            continue  # never re-ingest our own output
        entries.extend(parse_tsv(path))
    for name in MD_FILES:
        p = os.path.join(REPORTS, name)
        if os.path.exists(p):
            entries.extend(parse_md(p))

    for e in entries:
        e.tier, e.ambiguous = classify(e.license_text)
    entries = [e for e in entries if not is_junk(e)]

    # Dedup by (normalized name, url) keeping the most informative license text.
    seen: dict[tuple[str, str], Entry] = {}
    for e in entries:
        key = (re.sub(r"\s+", " ", e.name.lower()).strip()[:60], e.url)
        cur = seen.get(key)
        if cur is None or len(e.license_text) > len(cur.license_text):
            seen[key] = e
    deduped = list(seen.values())

    # Write consolidated TSV
    tsv_out = os.path.join(REPORTS, "LICENSE_AUDIT.tsv")
    with open(tsv_out, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["bucket", "tier", "ambiguous", "name", "language", "hours",
                    "license_text", "url", "source_file"])
        for e in sorted(deduped, key=lambda x: (TIER_ORDER.index(x.tier), x.name.lower())):
            bucket = "PUBLISHABLE-OPEN" if e.tier in OPEN_TIERS else "NEEDS-PERMISSION"
            w.writerow([bucket, e.tier, "yes" if e.ambiguous else "", e.name,
                        e.language, e.hours, e.license_text, e.url, e.source_file])

    # Write human-readable markdown grouped into the two buckets the lab needs.
    write_markdown(deduped)

    # Counts
    from collections import Counter
    tier_counts = Counter(e.tier for e in deduped)
    open_n = sum(1 for e in deduped if e.tier in OPEN_TIERS)
    perm_n = len(deduped) - open_n
    amb_n = sum(1 for e in deduped if e.ambiguous)

    print(f"Total unique dataset/lead entries: {len(deduped)} "
          f"(raw rows parsed: {len(entries)})")
    print(f"  PUBLISHABLE-OPEN : {open_n}")
    print(f"  NEEDS-PERMISSION : {perm_n}")
    print(f"  ambiguous/needs-verify: {amb_n}")
    print("\nBy tier:")
    for tier in TIER_ORDER:
        if tier_counts[tier]:
            print(f"  {tier:28s} {tier_counts[tier]}")
    print(f"\nWrote {tsv_out}")


if __name__ == "__main__":
    main()
