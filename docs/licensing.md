# Licensing — what we can publish, and the traps

Full machine-generated triage: `reports/LICENSE_AUDIT.md` / `.tsv`
(regenerate with `uv run audit_licenses.py`). This doc is the human summary +
the nuances that bite.

> ⚖️ Engineering triage, **not legal advice.** A national-flagship public release
> trained on restricted Indigenous data needs a real IP lawyer **and** community consent.

## The two buckets (from the audit)

- **Publishable / Open** (~150 entries): CC0, CC BY, CC BY-SA, Apache/MIT/BSD.
- **Needs permission** (~420 entries): NC, ND, academic-only, commercial, archive/consent, unknown.

## What we are actually using for v0 (the clean core)

| Role | Dataset | License | Publishable? |
|---|---|---|---|
| MX indigenous ASR | Common Voice v26 — 11 MX locales (MDC) | **CC0-1.0** | data: yes* / **re-host: no** (see below) |
| MX indigenous ASR | Omnilingual ASR `nhn_Latn`, `zpv_Latn` (HF) | **CC BY 4.0** | yes, with attribution |
| MX Spanish ASR | CIEMPIESS family (HF) | **CC BY-SA 4.0** | yes, share-alike (keep separable) |
| MX Spanish ASR | OpenSLR SLR39 Heroico | **Apache-2.0** | yes |

## TRAP 1 — CC0 data, but a contractual "no re-host"

To download the Common Voice locales from MDC you must accept a clickwrap whose
**Forbidden Usage** says:

> *It is forbidden to attempt to determine the identity of speakers… It is
> forbidden to re-host or re-share this dataset.*

The audio is CC0-1.0 (public domain, re-hosting allowed by the *license*), but the
clickwrap is a separate *contract*. Conservative consequence:

- **Do NOT re-host the Common Voice audio** on our HF datasets.
- Publish instead: a **manifest** (clip ids, splits, normalized text, durations,
  speaker hashes), **fingerprints** (audio + text hashes), and a **loader** that
  pulls from MDC. Users reproduce the data themselves under the same terms.
- The **private benchmark** stays private regardless — we never share that audio.

This actually *strengthens* the contamination-resistant design: we were going to
ship hashes-not-audio for the test set anyway.

## TRAP 2 — the flagship Indigenous corpora are non-commercial

OpenSLR **SLR89 (Yoloxochitl Mixtec)**, **SLR92 (Puebla Nahuatl)**, **SLR107
(Totonac)** — the largest, most newsworthy field corpora — are **CC BY-NC-SA**,
several with a header-vs-body license conflict (page says `NC-SA`, body says `SA`;
SLR92's paper even says `NC-ND`). Until depositors confirm:

- Treat all three as **non-commercial, research-only**.
- They can power the **benchmark** (evaluation is not redistribution) and research
  baselines, but **not** a freely/commercially licensed model release.

## TRAP 3 — copyleft is viral

CIEMPIESS is CC BY-SA. A model/dataset derived from it may inherit the share-alike
obligation. Keep CC BY-SA sources **separable** from CC0/permissive ones so a future
permissive release isn't forced copyleft by contamination.

## TRAP 4 — "no-derivatives" blocks published models

CC BY-ND / CC BY-NC-ND (e.g. OpenSLR SLR100 mTEDx, the Zacatlán ASR CC-BY-ND set):
a trained model is plausibly a "derivative". Use ND data **only** for internal
research/eval; never ship a model trained on it.

## Can we train & publish a model on "needs-permission" data? (summary)

- **Non-commercial** → train OK; publish only under a **non-commercial model license**.
- **No-derivatives** → effectively **no** published model.
- **Academic-only** → needs the rights-holder's agreement for a public launch.
- **Commercial/proprietary** → per the purchased EULA (often allows model release).
- **Archive/Indigenous** → permission **and** community consent required regardless.

Cross-cutting: small corpora can **memorize** → a published model that regurgitates
test audio effectively "publishes" it. Probe for this before release. Attribution
(CC BY/BY-SA) survives even when we ship only a model, not data → credit in model cards.
