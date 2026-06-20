# Foundational ASR For Mexico: Dataset-First Strategy

Date: 2026-06-17

## Executive Recommendation

The strongest national-spotlight angle is not a generic Spanish ASR model. It is a **Mexican Indigenous Speech Foundation Program**: a public, benchmarked, community-governed ASR and speech-representation effort for Mexican indigenous languages, anchored first in Nahuatl, Mixtec, Mazatec, Tarahumara, and Mexican Spanish.

This is significant because it sits at the intersection of national identity, scientific infrastructure, digital rights, and foundation-model research. Mexico officially recognizes a large indigenous linguistic landscape: INALI's atlas organizes the country into 11 language families, 68 linguistic groupings, and 364 indigenous language variants, and the 2020 census context is roughly 7.36 million indigenous-language speakers aged 3+ in Mexico. Sources: [INALI Atlas](https://atlas.inali.gob.mx/inicio), [INALI/Constitucion en Lenguas Originarias](https://constitucionenlenguas.inali.gob.mx/lenguas-originarias), [IWGIA summary of INEGI 2020](https://iwgia.org/en/mexico/4232-iw-2021-mexico.html).

The national headline should be:

> Mexico can lead in speech AI by building the first open, evaluated, community-centered foundation stack for Mexican indigenous speech, rather than importing generic Spanish ASR.

## Why This Angle Can Break Through

1. **Scientific gap:** Whisper, XLS-R, MMS, and Omnilingual ASR show that large multilingual speech models work, but they do not solve Mexico's variant-level indigenous-language problem. For example, Whisper is trained on 680,000 hours of multilingual supervised web audio, but the paper frames it as broad robustness, not deep coverage of Mexican indigenous variants. Source: [Whisper paper](https://arxiv.org/abs/2212.04356), [OpenAI Whisper repo](https://github.com/openai/whisper).

2. **Public-interest gap:** Indigenous languages are national languages in Mexican law and policy contexts, but speech AI infrastructure is still sparse and fragmented. This makes the work legible to government, media, universities, and civil society.

3. **Dataset feasibility:** We can start now. There are ASR-ready and pretraining-ready datasets in OpenSLR, Mozilla Data Collective, Common Voice, Hugging Face, and UNAM-linked sources. The amount is not enough to train a frontier model from scratch, but it is enough for a credible foundation-lab program: self-supervised pretraining, transfer learning, ASR fine-tuning, language identification, forced alignment, evaluation benchmarks, and data tooling.

4. **Differentiation:** Mexican Spanish ASR alone is useful but crowded. Indigenous ASR plus Mexican Spanish robustness is a national-scale research agenda with a clearer public mission.

## Working Assumption

This report interprets "ASR detection" as automatic speech recognition and speech-language detection/identification. If the intended meaning is detecting AI-generated speech or detecting whether audio was transcribed by ASR, that is a different research problem and would need a different dataset inventory.

## Dataset Inventory: Use Right Now

Priority labels:

- **A:** core launch dataset, directly useful now.
- **B:** useful now, but supporting or constrained.
- **C:** available, but limited by license/domain/format or better for later.

### Mexico Indigenous Speech

| Priority | Dataset | Language or variety | Size | Transcripts | License / constraints | Why it matters | Access |
|---|---|---:|---:|---|---|---|---|
| A | OpenSLR SLR92 Puebla-Nahuatl | Sierra Norte / Nororiental Puebla Nahuatl | 10 x 8.4 GB audio parts plus 874 MB manifest | Yes, with metadata; separate Spanish translation manifest | Page header says CC BY-NC-SA 3.0; page text also says CC BY-SA, so treat as noncommercial until license is confirmed | Large, real field audio with time-coded transcription and speech translation material | [OpenSLR 92](https://www.openslr.org/92/) |
| A | OpenSLR SLR89 Yoloxochitl Mixtec | Yoloxochitl Mixtec, ISO `xty`, Guerrero | 86 GB audio/transcription plus 51 KB manifest; novice correction data also available | Yes | CC BY-NC-SA 3.0 in page header; page text also says CC BY-SA, so verify before commercial use | Rare tonal-language ASR corpus with published ASR baseline literature | [OpenSLR 89](https://www.openslr.org/89/) |
| A | Zacatlan Tepetzintla Nahuatl ASR Dataset | Western Sierra Puebla Nahuatl, ISO `nhi` | About 14 hours, 789.98 MB | Yes, converted to Common Voice-style FLAC/TSV | CC BY-ND-4.0, according to MDC search snippet | Cleanest immediate supervised ASR format for this variety | [Mozilla Data Collective](https://mozilladatacollective.com/datasets/cmls27zfd0043ma07mxvsz8zg) |
| A | Common Voice Scripted Speech v26 | Central Puebla Nahuatl `ncx` | 11.77 total hours, 10.70 validated, 9,509 clips, 41 speakers | Yes | Common Voice releases are CC0, with platform restrictions such as no speaker re-identification and no re-hosting; confirm current MDC terms before redistribution | Immediate benchmark and fine-tune data with train/dev/test split | [Common Voice metadata repo](https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-26.0-2026-06-12.json), [MDC v25 page](https://mozilladatacollective.com/datasets/cmn2c9fhc01beo1074z081p8t) |
| A | Common Voice Scripted Speech v26 | Orizaba Nahuatl `nlv` | 11.92 total hours, 11.61 validated, 6,844 clips, 16 speakers | Yes | CC0 release family, subject to Common Voice/MDC terms | Immediate benchmark and fine-tune data; links to Veracruz Nahuatl target | [Common Voice metadata repo](https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-26.0-2026-06-12.json), [MDC v25 page](https://mozilladatacollective.com/datasets/cmn2c8xa101aqo1074qep48bl) |
| A | Common Voice Scripted Speech v26 | Huautla Mazatec `mau` | 10.82 total hours, 10.42 validated, 6,269 clips, 7 speakers | Yes | CC0 release family, subject to Common Voice/MDC terms | Adds Oto-Manguean coverage beyond Nahuatl and Mixtec | [Common Voice metadata repo](https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-26.0-2026-06-12.json) |
| A | Common Voice Scripted Speech v26 | Central Tarahumara `tar` | 10.01 total hours, 9.97 validated, 7,922 clips, 17 speakers | Yes | CC0 release family, subject to Common Voice/MDC terms | Adds northern Mexico and Uto-Aztecan coverage | [Common Voice metadata repo](https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-26.0-2026-06-12.json), [MDC v25 page](https://mozilladatacollective.com/datasets/cmn2aodxp01czmm078t6zlp2s) |
| B | Common Voice Scripted Speech v26 | Western Sierra Puebla Nahuatl `nhi` | 0.60 total hours, 0.05 validated, 427 clips, 6 speakers | Yes, but almost all unvalidated | CC0 release family, subject to Common Voice/MDC terms | Too small alone, useful as in-domain eval and community growth seed | [Common Voice metadata repo](https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-26.0-2026-06-12.json) |
| B | Zacatlan Tepetzintla Nahuatl Audio | Western Sierra Puebla Nahuatl, ISO `nhi` | 578 recordings, about 114 hours, 31 speakers | Separate ongoing transcription release, about 13 hours currently transcribed | License must be checked in MDC before model release | Excellent self-supervised/pretraining and alignment source; supervised subset already exists | [Audio](https://mozilladatacollective.com/datasets/cmlcqxjwl01t8mm07wz7c08bz), [Transcriptions](https://mozilladatacollective.com/datasets/cmlct0jzu01s4nv07023lv3m3) |
| B | OpenSLR SLR148 Tepetzintla Zacatlan Nahuatl | Western Sierra Puebla Nahuatl, ISO `nhi` | 111h 14m 27s, 38 GB zip | OpenSLR page says initial deposit focuses on audio; future transcriptions planned | CC BY-SA 3.0 | Strong unlabeled audio for self-supervised adaptation; not enough by itself for supervised ASR today | [OpenSLR 148](https://www.openslr.org/148/) |
| B | OpenSLR SLR147 Veracruz Orizaba Nahuatl | Orizaba Nahuatl, ISO `nlv` | 119h 26m 59s, 39 GB zip | OpenSLR page says initial deposit focuses on audio; future transcription planned | CC BY-SA 3.0 | Strong unlabeled audio for domain adaptation and diarization/segmentation work | [OpenSLR 147](https://www.openslr.org/147/) |
| B | Tequila Zongolica Nahuatl Audio | Orizaba-Zongolica Nahuatl, Glottocode `oriz1235` | Search snippet reports about 122:02:38 | Page snippet says with transcriptions, translations, annotations | Search snippet indicates derivative works need consent; verify license and allowed uses before training release | Potentially very high value for Veracruz Nahuatl, but governance constraints matter | [Mozilla Data Collective](https://mozilladatacollective.com/datasets/cmpo51atc000mnu07idjb21pw) |
| B | Tetelancingo Nahuatl | Western Sierra Puebla Nahuatl, locale `nhi` | 952.98 MB | Yes: transcribed, normalized, translated, tagged | CC BY-NC-4.0; voice cloning forbidden | Compact, richly annotated ASR/NLP resource | [Mozilla Data Collective](https://mozilladatacollective.com/datasets/cmhkl8z2a007rnr07p9bm5kmz) |
| B | Meta Omnilingual ASR Corpus | Central Nahuatl `nhn_Latn`; Chichicapan Zapotec `zpv_Latn` | `nhn`: 477 rows, about 9.99 hours; `zpv`: 453 rows, about 9.91 hours | Yes | CC BY 4.0 | Useful breadth supplement and evaluation contrast; likely elicited/prompted domain, not Mexico fieldwork corpus | [HF dataset](https://huggingface.co/datasets/facebook/omnilingual-asr-corpus) |

Notes on Common Voice v26 metrics: extracted from `cv-corpus-26.0-2026-06-12.json` in the official Common Voice dataset metadata repository on 2026-06-17. The repo README identifies Scripted Speech as active and latest v26.0 as of 2026-06. Source: [Common Voice dataset README](https://github.com/common-voice/cv-dataset/blob/main/README.md).

### Mexican Spanish Speech

| Priority | Dataset | Size | Speakers / domain | License / constraints | Why it matters | Access |
|---|---:|---:|---|---|---|---|
| A | CIEMPIESS Light | 18h 25m, 16,663 files | 53 male, 34 female; Central Mexican Spanish radio/TV conversation | HF tag CC BY-SA 4.0; LDC version under LDC user agreement | Core Mexican Spanish ASR train set | [HF](https://huggingface.co/datasets/ciempiess/ciempiess_light), [LDC](https://catalog.ldc.upenn.edu/LDC2017S23) |
| A | CIEMPIESS Balance | 18h 20m, 8,555 files | 53 female, 34 male; designed to balance CIEMPIESS Light | CC BY-SA 4.0 on HF | Combine with Light for more gender balance | [HF](https://huggingface.co/datasets/ciempiess/ciempiess_balance) |
| A | CIEMPIESS Test | 8h 8m, 3,558 files | 10 male, 10 female; test-only; mostly Mexico, one speaker from El Salvador | CC BY-SA 4.0 on HF | Keep as held-out Mexican Spanish benchmark | [HF](https://huggingface.co/datasets/ciempiess/ciempiess_test) |
| A | CIEMPIESS Fem | 13h 54m, 6,505 files | 21 female speakers, 16 Mexican | CC BY-SA 4.0 on HF | Fills gender gap in Mexican Spanish broadcast data | [HF](https://huggingface.co/datasets/ciempiess/ciempiess_fem) |
| A | TELEconCIENCIA Spanish | 28h 16m, 12,073 files | 101 speakers; Mexican science/technology radio programs | CC BY-SA 4.0 on HF | Strong topical Mexican-accent public-science speech | [HF](https://huggingface.co/datasets/ciempiess/tele_con_ciencia) |
| A | CHM150 ASR | 1h 38m, 2,663 files | 75 male, 75 female; spontaneous Mexican Spanish in quiet office | CC BY-SA 4.0 | Useful for microphone/spontaneous eval, not large-scale training | [HF](https://huggingface.co/datasets/carlosdanielhernandezmena/chm150_asr) |
| B | CIEMPIESS Complementary | 520 isolated-word files | 10 male, 10 female Central Mexico volunteers | CC BY-SA 4.0 | Pronunciation/phonetic coverage, lexicon and phone modeling | [HF](https://huggingface.co/datasets/ciempiess/ciempiess_complementary) |
| B | DIMEx100 | 100 Mexican Spanish speakers; phonetic corpus | Designed for acoustic models, pronunciation dictionaries, speaker recognition, TTS, phonetics | Free for academic use only; commercial use requires UNAM agreement | Important Mexican Spanish phonetic resource, less plug-and-play for modern ASR | [UNAM/IIMAS page](https://turing.iimas.unam.mx/~luis/DIME/CORPUS-DIMEX.html) |
| B | Common Voice Spanish v26, Mexico-accent subset | Spanish `es`: 2,278.66 total hours, 595.45 validated, 1,680,810 clips. Metadata reports `mexicano` accent count: 879,480 | Crowdsourced, read speech | CC0 release family, subject to Common Voice/MDC terms | Biggest immediate source for Mexican-accent Spanish robustness if filtered carefully | [Metadata](https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-26.0-2026-06-12.json) |
| C | Ald Mexican Spanish speech dataset | 535 files, 1h 33m 15s | Single speaker | Unlicense on HF | Useful for smoke tests and TTS/STT experiments, not a representative ASR dataset | [HF](https://huggingface.co/datasets/rmcpantoja/Ald_Mexican_Spanish_speech_dataset) |
| C | Commercial Mexican Spanish ASR datasets | Examples: Dataocean, FutureBeeAI, Shaip | Hundreds of hours possible | Paid/proprietary | Useful if budget allows, but not ideal for open national-lab positioning | [Dataocean example](https://dataoceanai.com/datasets/asr/mexican-spanish-speech-recognition-corpus-mobile/) |

### Broader Spanish Support Data

These are not Mexico-specific, but useful for pretraining/fine-tuning a Spanish backbone before adapting to Mexican and indigenous speech.

| Priority | Dataset | Size | License / constraints | Role |
|---|---:|---:|---|---|
| B | LibriVox Spanish Corpus, CIEMPIESS release | 73h 1m, 36,338 files | CC BY-SA 4.0 on HF | Read Spanish support data, balanced speaker count |
| B | Wikipedia Spanish Speech and Transcripts | 25h 37m, 11,569 files | CC BY-SA 3.0 | Read Spanish support data |
| C | TEDx Spanish Corpus | 24h 29m, 11,243 files | CC BY-NC-ND 4.0 | Useful for noncommercial research and evaluation; derivative restrictions limit open model release |
| C | VoxForge Spanish | 49h 42m, 21,692 files | GPL-3.0 | Useful but GPL implications need legal review before model/data release |
| C | Multilingual TEDx Spanish (OpenSLR SLR100) | Spanish speech and transcripts, 35 GB archive | CC BY-NC-ND 4.0 | Noncommercial/no-derivatives constraint; useful for research baseline only |
| C | MLS Spanish (OpenSLR SLR94) | Large read-audiobook Spanish component | Check OpenSLR release terms | Good for Spanish pretraining, weak for Mexico-specific claims |
| C | FLEURS Spanish `es_419` | Small standardized train/validation/test benchmark | CC BY 4.0 | Useful for cross-paper comparability, not a Mexico dataset |
| C | VoxPopuli Spanish | European Parliament speech | CC0-1.0 and other terms in HF metadata | Useful for Spanish backbone experiments, poor match to Mexican speech |

Sources: [CIEMPIESS HF org](https://huggingface.co/ciempiess/datasets), [TEDx Spanish OpenSLR](https://us.openslr.org/67/), [mTEDx OpenSLR](https://www.openslr.org/100/), [MLS OpenSLR](https://www.openslr.org/94/), [FLEURS HF](https://huggingface.co/datasets/google/fleurs), [VoxPopuli HF](https://huggingface.co/datasets/facebook/voxpopuli).

## What Is Actually Trainable Now

### Supervised ASR now

We can train and evaluate now on:

- Nahuatl: SLR92, Zacatlan ASR subset, Common Voice `ncx`, `nlv`, `nhi`, Tetelancingo, possibly Tequila-Zongolica after governance check.
- Mixtec: SLR89.
- Mazatec: Common Voice `mau`.
- Tarahumara: Common Voice `tar`.
- Mexican Spanish: CIEMPIESS family, CHM150, DIMEx100 for phonetic work, Common Voice Mexico-accent subset.
- Supplemental Central Nahuatl and Zapotec: Meta Omnilingual `nhn_Latn`, `zpv_Latn`.

### Self-supervised / representation learning now

We can adapt an encoder using unlabeled or partly transcribed audio from:

- SLR147 Orizaba Nahuatl, about 119h.
- SLR148 Tepetzintla Zacatlan Nahuatl, about 111h.
- Zacatlan Tepetzintla MDC audio, about 114h.
- SLR92 and SLR89 raw audio beyond aligned segments if useful.
- Common Voice invalidated/other splits only after careful quality filtering.

### Benchmarking now

Minimum benchmark suite:

- Mexican Spanish: CIEMPIESS Test, CHM150, Common Voice `es` Mexico-accent heldout subset.
- Nahuatl: Common Voice `ncx`/`nlv`/`nhi` official test splits, Zacatlan ASR split if provided, SLR92 split.
- Mixtec: SLR89 provided split.
- Mazatec and Tarahumara: Common Voice `mau` and `tar`.
- Language ID: Mexican Spanish vs Nahuatl varieties vs Mixtec vs Mazatec vs Tarahumara vs Zapotec.

## Recommended Lab Program

### Public Thesis

Build **MexicoSpeech-Foundation**, an open speech foundation stack for Mexico:

1. A curated data registry for Mexican Spanish and indigenous speech.
2. A reproducible ASR benchmark for every dataset above.
3. A multilingual speech encoder adapted to Mexican audio.
4. Fine-tuned ASR models for first-wave languages.
5. Language and variety identification for routing audio to the right ASR model.
6. Community review and consent protocols before public demos.

### First-Wave Languages

Start with four tracks:

1. **Nahuatl track:** best dataset depth and several varieties. This is the flagship.
2. **Mixtec track:** SLR89 is large and technically interesting because of tone.
3. **Mexican Spanish robustness track:** needed for bilingual routing, code-switching, and public demos.
4. **Common Voice expansion track:** Mazatec and Tarahumara have about 10 validated hours each and can become "we improved low-resource ASR from public data" stories.

### Model Stack

Pragmatic baseline sequence:

1. Run zero-shot Whisper large-v3 or current Whisper equivalent on all test sets.
2. Fine-tune Whisper or another encoder-decoder model per language/variety where license permits.
3. Fine-tune wav2vec2/XLS-R or MMS-style CTC models for low-resource comparisons.
4. Train a language-ID router using Common Voice, Omnilingual, SLR92, SLR89, and Mexican Spanish.
5. Add self-supervised continued pretraining on SLR147/SLR148/Zacatlan raw audio, then supervised fine-tuning.

Primary model references:

- Whisper: [paper](https://arxiv.org/abs/2212.04356), [repo/model card](https://github.com/openai/whisper).
- XLS-R: [paper](https://arxiv.org/abs/2111.09296), [fairseq docs](https://github.com/facebookresearch/fairseq/blob/main/examples/wav2vec/xlsr/README.md).
- MMS: [JMLR paper](https://jmlr.org/papers/v25/23-1318.html), [fairseq MMS docs](https://github.com/facebookresearch/fairseq/blob/main/examples/mms/README.md).
- Omnilingual ASR corpus: [HF dataset](https://huggingface.co/datasets/facebook/omnilingual-asr-corpus).

## 90-Day Execution Plan

### Days 1-15: Data Audit And Loader Build

- Create a data manifest with source URL, language, variety, license, train/dev/test splits, hours, speaker counts, transcript format, and redistribution rules.
- Build loaders for Common Voice v26, CIEMPIESS HF datasets, OpenSLR SLR89/92/147/148, Zacatlan MDC resources, CHM150, and Omnilingual `nhn_Latn`/`zpv_Latn`.
- Normalize transcript fields but keep raw transcripts intact.
- Create a no-training list for no-derivatives or unclear-use datasets until legal review.

### Days 16-35: Baselines

- Evaluate Whisper zero-shot on every held-out split.
- Fine-tune one CTC model and one seq2seq model on Mexican Spanish.
- Fine-tune first ASR models for `ncx`, `nlv`, SLR92, SLR89, `mau`, and `tar`.
- Produce WER/CER plus qualitative error notes. For tonal languages, CER and linguist review may be more meaningful than WER alone.

### Days 36-60: Foundation Adaptation

- Continue pretraining a multilingual speech encoder on unlabeled Nahuatl audio from SLR147/148/Zacatlan.
- Compare: zero-shot model, supervised-only fine-tune, and continued-pretraining-plus-fine-tune.
- Build a language/variety ID router.
- Start code-switch detection between Mexican Spanish and target indigenous languages where data supports it.

### Days 61-90: Public Release Package

- Release a public benchmark report with transparent limitations.
- Release training scripts and dataset manifests, not restricted data.
- Release model checkpoints only where licenses permit.
- Create a demo that routes audio to Spanish, Nahuatl, Mixtec, Mazatec, or Tarahumara and clearly labels confidence.
- Invite INALI, UNAM, community language groups, Mozilla/Common Voice contributors, and indigenous-language researchers to review next data collection priorities.

## Risk Register

| Risk | Severity | Mitigation |
|---|---:|---|
| License ambiguity across OpenSLR pages and derivative datasets | High | Treat ambiguous resources as research-only until explicit written confirmation |
| Community consent and extractive-AI concerns | High | Use a community governance board, prohibit voice cloning, publish allowed-use statements |
| Dialect/variant mismatch | High | Report language variety explicitly; do not market "Nahuatl ASR" as if one model covers all Nahuatl |
| Small speaker counts in Common Voice indigenous datasets | Medium | Use for benchmarks and adaptation, not broad claims; collect more speech with communities |
| WER not adequate for polysynthetic or tonal languages | Medium | Report CER, morpheme-aware analysis where possible, and native-speaker qualitative review |
| Generic Spanish data swamping indigenous signal | Medium | Use balanced sampling and language-specific adapters |
| Public demo overclaiming | Medium | Always show confidence, language/variety, and limitations |

## The Most Newsworthy Deliverable

The launch should not be "we fine-tuned Whisper on Spanish." It should be:

> **The first open benchmark and foundation-model roadmap for Mexican indigenous speech AI, with working ASR baselines for Nahuatl, Mixtec, Mazatec, Tarahumara, and Mexican Spanish, built from public datasets and governed for community benefit.**

That is the national spotlight angle. The first proof does not need frontier accuracy. It needs credible baselines, transparent data governance, and a clear public infrastructure story.

## Source Checklist

- OpenSLR exists to host public speech recognition resources: [OpenSLR home](https://openslr.org/).
- Puebla-Nahuatl SLR92: [OpenSLR 92](https://www.openslr.org/92/).
- Yoloxochitl-Mixtec SLR89: [OpenSLR 89](https://www.openslr.org/89/).
- Orizaba Nahuatl SLR147: [OpenSLR 147](https://www.openslr.org/147/).
- Tepetzintla Zacatlan Nahuatl SLR148: [OpenSLR 148](https://www.openslr.org/148/).
- Common Voice current metadata: [cv-dataset README](https://github.com/common-voice/cv-dataset/blob/main/README.md), [v26 JSON](https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-26.0-2026-06-12.json).
- Mozilla Common Voice public-interest framing: [Common Voice home](https://commonvoice.mozilla.org/en), [Common Voice about](https://commonvoice.mozilla.org/en/about).
- Mozilla Data Collective Nahuatl resources: [Zacatlan Audio](https://mozilladatacollective.com/datasets/cmlcqxjwl01t8mm07wz7c08bz), [Zacatlan Transcriptions](https://mozilladatacollective.com/datasets/cmlct0jzu01s4nv07023lv3m3), [Zacatlan ASR](https://mozilladatacollective.com/datasets/cmls27zfd0043ma07mxvsz8zg), [Tetelancingo](https://mozilladatacollective.com/datasets/cmhkl8z2a007rnr07p9bm5kmz), [Tequila-Zongolica](https://mozilladatacollective.com/datasets/cmpo51atc000mnu07idjb21pw).
- CIEMPIESS: [ACL paper page](https://aclanthology.org/L14-1189/), [CIEMPIESS downloads](https://www.ciempiess.org/downloads), [HF organization](https://huggingface.co/ciempiess/datasets), [LDC CIEMPIESS Light](https://catalog.ldc.upenn.edu/LDC2017S23).
- DIMEx100: [UNAM/IIMAS corpus page](https://turing.iimas.unam.mx/~luis/DIME/CORPUS-DIMEX.html).
- CHM150: [HF dataset](https://huggingface.co/datasets/carlosdanielhernandezmena/chm150_asr).
- INALI language landscape: [INALI Atlas](https://atlas.inali.gob.mx/inicio), [Catalog](https://www.inali.gob.mx/sitios/clin-inali/), [Constitucion en Lenguas Originarias](https://constitucionenlenguas.inali.gob.mx/lenguas-originarias).
- UNESCO Indigenous Languages Decade: [UNESCO 2022-2032](https://www.unesco.org/en/decades/indigenous-languages).
