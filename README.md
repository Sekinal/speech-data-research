# NeblinIA — Speech Data Research

Mapping and acquiring the **Mexican and Latin-American speech-data landscape** for a
foundational ASR effort: what corpora exist, what their licenses allow, and how to get them.

This repo is **research + data acquisition only** — it does not train or benchmark
models (see the sibling repos `mexa-benchmark` and `mexicospeech-training`).

## Contents

| Path | What |
|---|---|
| `reports/` | The data inventory: 37 corpus surveys + 3 strategy docs (`foundational_asr_mexico.md`, `maximal_mexico_speech_data_inventory.md`, `latin_america_transfer_speech_inventory.md`) and the generated `LICENSE_AUDIT.{md,tsv}` |
| `scripts/audit_licenses.py` | Parses every report → splits all datasets into **publishable-open** vs **needs-permission** buckets |
| `scripts/mdc.py` | Playwright automation to download Common Voice corpora from Mozilla Data Collective (login + clickwrap) |
| `scripts/materialize.py` | Pull re-hostable sources (Omnilingual CC BY, CIEMPIESS CC BY-SA) to local 16 kHz wav + manifests |
| `docs/` | `licensing.md`, `data-sources.md`, `mdc-scraping.md` — findings, gotchas, license traps |

## Key findings

- **Publishable-open core**: Common Voice (CC0, but MDC clickwrap forbids re-host),
  Omnilingual ASR (CC BY 4.0), CIEMPIESS (CC BY-SA 4.0).
- The flagship OpenSLR Indigenous corpora (SLR89/92/107) are **non-commercial** with
  license conflicts — research/benchmark only.
- See `docs/licensing.md` for the full triage.

## Shared data

Downloads land in a shared store on the compute box, symlinked here as `./data`
(gitignored). Set `NEBLINIA_DATA` or symlink `data/` to it.

## Usage

```bash
uv run scripts/audit_licenses.py                      # regenerate the license audit
uv run scripts/mdc.py login && uv run scripts/mdc.py download <slug>   # acquire CV data
uv run scripts/materialize.py omni --splits test      # pull Omnilingual
```
