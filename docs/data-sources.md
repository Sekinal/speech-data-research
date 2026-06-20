# Data sources — what loads, what doesn't (v0 publishable-open)

Only **publishable-open** sources here. The restricted/flagship corpora and the
full inventory live in `reports/` and `reports/LICENSE_AUDIT.md`.

## In use (the clean core)

### CC0 — Common Voice v26 Mexican-indigenous locales (via MDC)

Downloaded with `scripts/mdc.py` (see `mdc-scraping.md`). **Audio not re-hosted**
(MDC clickwrap — `licensing.md`). 11 locales, ~10–12 h validated each:

| ISO | Variety | Family | Slug (MDC, v26) |
|---|---|---|---|
| ncx | Central Puebla Nahuatl | Uto-Aztecan | cmqigozaz00hnnr07hco50r36 |
| nlv | Orizaba Nahuatl | Uto-Aztecan | cmqigourq00jdnq07m5oqpktn |
| nhi | Western Sierra Puebla Nahuatl | Uto-Aztecan | cmqie92dy00ejnq07lilc42vn |
| mau | Huautla Mazatec | Oto-Manguean | cmqi6gj5v00dwmf07mu79ql0u |
| tar | Central Tarahumara | Uto-Aztecan | cmqi6fh1k00euo507h2fu7lf5 |
| cut | Teutila Cuicatec | Oto-Manguean | cmqi90yhv001dnq07wrimezbl |
| cux | Tepeuxila Cuicatec | Oto-Manguean | cmqi6qnzx00gio507tpz1lapx |
| pua | Western Highland Purépecha | isolate | cmqi8u2sf000bnq07cko7fxmv |
| sei | Seri | isolate | cmqi91rc9001lnq07mosxa8re |
| yaq | Yaqui | Uto-Aztecan | cmqigomx300ixnq070wlu5nov |
| zoc | Copainalá Zoque | Mixe-Zoque | cmqi967xo001nnr07jhrfm19u |

Archive layout (standard Common Voice): `clips/*.mp3` + `validated/train/dev/test.tsv`
(+ `client_id` speaker, `sentence_id`) + `clip_durations.tsv`. We build on the
**validated** pool and re-split for uniform contamination control.

> Coverage note: 6 language families across northern (Seri, Yaqui, Tarahumara),
> central (Nahuatl, Purépecha) and southern (Mazatec, Cuicatec, Zoque) Mexico — a
> genuinely national spread, which is the spotlight story.

### CC BY 4.0 — Omnilingual ASR corpus (HF, `facebook/omnilingual-asr-corpus`)

- `nhn_Latn` Central Nahuatl, `zpv_Latn` Chichicapan Zapotec (~10 h each).
- Loads via `datasets` streaming. Rich schema: `speaker_id`, `prompt_id`, `raw_text`,
  `audio`, `duration`, `glottocode` — ideal for speaker+prompt-disjoint splits.

### CC BY-SA 4.0 — CIEMPIESS family (HF, `ciempiess/*`)

- Mexican Spanish broadcast/read speech. `ciempiess_test` is a ready held-out split.
- ⚠️ Uses a **dataset script** → needs `datasets<3` + `trust_remote_code=True`.
- Share-alike is viral — keep separable (`licensing.md`).

### Apache-2.0 — OpenSLR SLR39 Heroico

- ~11.8 h Mexican Spanish (Military Academy). Clean for the Spanish pool.

## Tried and rejected for v0

| Source | Why excluded |
|---|---|
| `mozilla-foundation/common_voice_17_0` (HF) | `EmptyDatasetError` — Mozilla removed the files; indigenous locales never there. Use MDC. |
| OpenSLR SLR89 / SLR92 / SLR107 | CC BY-NC-SA + header/body license conflict → **benchmark/research only**, not open release. |
| `ChiangLz/zapotecojuchitan` (HF) | metadata CSV has invalid UTF-8 (`UnicodeDecodeError`). Revisit with manual cleanup. |
| `ljcamargo/totonac_alpha_1` (HF) | loads (audio/transcription/translation) but **no speaker ids** → can't do speaker-disjoint splits; license unverified. Candidate later. |
| Zacatlán ASR, Tetelancingo, Tequila-Zongolica (MDC) | CC BY-ND / CC BY-NC / consent — not open. |

## Quick reload commands

```bash
# Common Voice indigenous (already downloaded to data/mdc/<iso>/)
uv run python -m mexa.build_benchmark              # build manifests + fingerprints

# Omnilingual (HF streaming)
python -c "from datasets import load_dataset; load_dataset('facebook/omnilingual-asr-corpus','nhn_Latn',split='train',streaming=True)"

# CIEMPIESS test (needs datasets<3)
python -c "from datasets import load_dataset; load_dataset('ciempiess/ciempiess_test',trust_remote_code=True)"
```
