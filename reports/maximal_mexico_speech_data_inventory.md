# Maximal Mexico Speech Data Inventory

Date: 2026-06-17

Scope: this inventory intentionally does **not** filter sources out because of license, domain, religious content, archive permissions, or commercial availability. It records those constraints, but the goal is to map the largest possible data surface for a Mexico-focused ASR / speech foundation effort.

Readiness labels:

- **S1 supervised ASR-ready:** audio plus transcripts, already packaged as speech-recognition data or close to it.
- **S2 supervised with conversion:** audio plus text/ELAN/annotations, but needs segmentation, alignment, normalization, or permission handling.
- **S3 unlabeled / weakly labeled audio:** useful for self-supervised continued pretraining, language ID, VAD, diarization, or later annotation.
- **S4 reservoir:** potentially large source, but requires agreements, scraping, archive access, transcription, or heavy curation.
- **S5 text-only / parallel text:** useful for language modeling, spelling normalization, lexicons, MT, pronunciation work, and decoder support, not acoustic training by itself.

## High-Level Takeaway

There is more data than the first report listed. The real constraint is not audio existence. It is **clean supervision, permissions, language/variant metadata, and packaging**.

Current best estimate:

- **Mexican indigenous supervised/near-supervised public data:** at least ~125+ hours with explicit hour counts before counting large OpenSLR Mixtec/Puebla-Nahuatl/Totonac deposits whose pages give archive sizes rather than clean hour totals.
- **Mexican indigenous unlabeled/weakly supervised data:** at least ~450-600+ hours from OpenSLR/Mozilla Nahuatl deposits and Tequila-Zongolica style resources, before counting archives, INPI/radio, GRN/Scripture, YouTube, or AILLA/ELAR/CLA.
- **Mexican Spanish supervised/commercial data:** thousands of hours if commercial catalogs are included; hundreds of hours if staying with public/open academic sources plus Common Voice.
- **Spanish backbone data:** easily thousands of hours if global Spanish is allowed, but this weakens the Mexico-specific claim unless used only for backbone pretraining.

## Tier 1: Mexico Indigenous Speech With Direct ASR Value

| Readiness | Source | Language / variety | Size | Supervision | License / constraints | Notes | Access |
|---|---|---|---:|---|---|---|---|
| S1 | OpenSLR SLR89 Yoloxochitl Mixtec | Yoloxochitl Mixtec `xty`, Guerrero | 86 GB data + 51 KB manifest + 1.3 GB novice-correction data | Time-coded transcripts; train/dev/test manifest | OpenSLR header: CC BY-NC-SA 3.0; page text also says CC BY-SA | Large, high-value tonal language corpus; include in first data pull | https://www.openslr.org/89/ |
| S1/S2 | OpenSLR SLR92 Puebla-Nahuatl | Sierra Norte / Nororiental Puebla Nahuatl | 10 x 8.4 GB audio parts + 874 MB manifest | ELAN time-coded transcriptions; Spanish translation manifest | OpenSLR header: CC BY-NC-SA 3.0; page text also says CC BY-SA | Major flagship Nahuatl corpus; likely one of the best public resources | https://www.openslr.org/92/ |
| S1 | OpenSLR SLR107 Totonac Resources | Totonac, northern Puebla and adjacent Veracruz | 4.2 GB corpus + metadata PDF/XML | Sound files and transcription | OpenSLR header: CC BY-NC-SA 3.0; page text says CC BY-SA | Important addition: Totonac should join first-wave indigenous targets | https://www.openslr.org/107/ |
| S1 | Mozilla Data Collective Zacatlan Tepetzintla Nahuatl ASR | Western Sierra Puebla Nahuatl `nhi` | About 14 h, 789.98 MB | FLAC/TSV Common Voice-style ASR | CC BY-ND-4.0 per MDC search snippet | Clean ASR packaging; likely the best `nhi` supervised seed | https://mozilladatacollective.com/datasets/cmls27zfd0043ma07mxvsz8zg |
| S1 | Common Voice v26 `cut` | Teutila Cuicatec | 10.34 h total, 10.09 h valid, 5,616 clips | Validated clips and splits | Common Voice/MDC release family; CC0 plus platform terms | Newly added to inventory; small but clean | https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-26.0-2026-06-12.json |
| S1 | Common Voice v26 `cux` | Tepeuxila Cuicatec | 10.64 h total, 10.26 h valid, 9,350 clips | Validated clips and splits | Common Voice/MDC release family; CC0 plus platform terms | Newly added to inventory | https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-26.0-2026-06-12.json |
| S1 | Common Voice v26 `mau` | Huautla Mazatec | 10.82 h total, 10.42 h valid, 6,269 clips | Validated clips and splits | Common Voice/MDC release family; CC0 plus platform terms | Oto-Manguean coverage | https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-26.0-2026-06-12.json |
| S1 | Common Voice v26 `ncx` | Central Puebla Nahuatl | 11.77 h total, 10.70 h valid, 9,509 clips | Validated clips and splits | Common Voice/MDC release family; CC0 plus platform terms | Nahuatl benchmark/fine-tune seed | https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-26.0-2026-06-12.json |
| S1 | Common Voice v26 `nlv` | Orizaba Nahuatl | 11.92 h total, 11.61 h valid, 6,844 clips | Validated clips and splits | Common Voice/MDC release family; CC0 plus platform terms | Nahuatl benchmark/fine-tune seed | https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-26.0-2026-06-12.json |
| S1 | Common Voice v26 `pua` | Western Highland Purepecha | 11.09 h total, 10.22 h valid, 8,176 clips | Validated clips and splits | Common Voice/MDC release family; CC0 plus platform terms | Newly added; isolate family coverage | https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-26.0-2026-06-12.json |
| S1 | Common Voice v26 `sei` | Seri | 10.46 h total, 10.08 h valid, 8,310 clips | Validated clips and splits | Common Voice/MDC release family; CC0 plus platform terms | Newly added; isolate language, Sonora | https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-26.0-2026-06-12.json |
| S1 | Common Voice v26 `tar` | Central Tarahumara | 10.01 h total, 9.97 h valid, 7,922 clips | Validated clips and splits | Common Voice/MDC release family; CC0 plus platform terms | Northern Mexico coverage | https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-26.0-2026-06-12.json |
| S1 | Common Voice v26 `yaq` | Yaqui | 11.46 h total, 10.21 h valid, 7,771 clips | Validated clips and splits | Common Voice/MDC release family; CC0 plus platform terms | Newly added; Sonora/Uto-Aztecan coverage | https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-26.0-2026-06-12.json |
| S1-small | Common Voice v26 `nhi` | Zacatlan-Ahuacatlan-Tepetzintla Nahuatl | 0.60 h total, 0.05 h valid, 427 clips | Validated clips and splits, but tiny | Common Voice/MDC release family; CC0 plus platform terms | Use only as eval/community-growth seed | https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-26.0-2026-06-12.json |
| S1 | Meta Omnilingual ASR Corpus | Central Nahuatl `nhn_Latn`; Chichicapan Zapotec `zpv_Latn` | `nhn`: 477 rows, ~9.99 h; `zpv`: 453 rows, ~9.91 h | Transcribed prompted speech | CC BY 4.0 | Useful breadth supplement; not Mexico field corpus | https://huggingface.co/datasets/facebook/omnilingual-asr-corpus |

Common Voice v26 Mexico-relevant subtotal above: **99.11 total hours / 93.61 validated hours** across 10 locales.

## Tier 2: Mexico Indigenous Audio For Continued Pretraining / Alignment

| Readiness | Source | Language / variety | Size | Supervision | License / constraints | Notes | Access |
|---|---|---|---:|---|---|---|---|
| S3/S2 | OpenSLR SLR147 Veracruz Orizaba Nahuatl | Orizaba Nahuatl `nlv` | 657 files, 119 h 26 m 59 s, 39 GB | Initial deposit focuses on audio; page mentions 10 h hand ELAN transcription as future enhancement | CC BY-SA according to page text | Large raw Nahuatl adaptation source | https://www.openslr.org/147/ |
| S3/S2 | OpenSLR SLR148 Tepetzintla Zacatlan Nahuatl | Western Sierra Puebla Nahuatl `nhi` | 578 recordings, 111 h 14 m 27 s, 38 GB | Initial deposit focuses on audio; page mentions 10 h hand ELAN transcription as future enhancement | CC BY-SA according to page text | Large raw Nahuatl adaptation source | https://www.openslr.org/148/ |
| S3/S2 | Mozilla Data Collective Zacatlan Tepetzintla Nahuatl Audio | Western Sierra Puebla Nahuatl `nhi` | 578 recordings, about 114 h, 31 speakers | Separate transcription release, about 13 h 18 m in first deposit | MDC page license/terms must be read at download | May overlap SLR148; still important acquisition path | https://mozilladatacollective.com/datasets/cmlcqxjwl01t8mm07wz7c08bz |
| S2/S3 | Mozilla Data Collective Zacatlan Transcriptions | Western Sierra Puebla Nahuatl `nhi` | 13 h 18 m in 55 files in first deposit | Transcriptions; future translations/annotations planned | MDC terms | Pair with the audio deposit for alignment | https://mozilladatacollective.com/datasets/cmlct0jzu01s4nv07023lv3m3 |
| S2/S3 | Mozilla Data Collective Tequila-Zongolica Nahuatl | Orizaba-Zongolica Nahuatl | Search snippet reports ~122:02:38 | Snippet says transcriptions, translations, annotations | Snippet indicates derivative works may need consent; write down exact terms after download-page review | Potentially major Veracruz Nahuatl source | https://mozilladatacollective.com/datasets/cmpo51atc000mnu07idjb21pw |
| S2 | Mozilla Data Collective Tetelancingo Nahuatl | Western Sierra Puebla Nahuatl | 952.98 MB | Audio with annotated transcriptions, normalization, translation, tags | CC BY-NC-4.0; voice cloning forbidden per snippet | Richly annotated, compact | https://mozilladatacollective.com/datasets/cmhkl8z2a007rnr07p9bm5kmz |
| S4 | AILLA | Many Latin American indigenous languages, including Mexican languages | Archive-scale, source-dependent | Audio, video, text, transcripts vary by collection | Access/permissions vary by depositor | Key reservoir for Mixtec, Zapotec, Nahuatl, Mayan, etc.; needs collection-level audit | https://www.ailla.utexas.org/ |
| S4 | ELAR | Endangered language documentation; includes Mexican collections such as Nusavi/Mixtec | Collection-dependent | Audio/video/transcripts vary | Access and reuse vary | Good for targeted low-resource expansion | https://www.elararchive.org/ |
| S4 | California Language Archive | Includes Mixtec Sound Recordings and other documentary collections | Collection-dependent | Audio/transcriptions vary | Archive terms vary | Useful for Mixtec expansion; needs item-level export | https://cla.berkeley.edu/collection/?collid=11167%3DMixtec+Sound+Recordings |
| S4 | INPI / Ecos Indigenas | Indigenous radio and cultural programming in Mexico | Potentially very large | Broadcast audio; likely no transcripts | Institutional permissions, copyright, speaker consent | Highest-upside reservoir for unlabeled pretraining and language ID | https://ecos.inpi.gob.mx/ |
| S4 | Ricardo Montejano Collection / UCLA MEAP | Mexican social movements and indigenous cultures | Project page says 3,300 audio recordings | Mostly archival audio; transcript status unknown | Archive/project permissions | Large historical/cultural speech reservoir | https://meap.library.ucla.edu/projects/the-ricardo-montejano-collection/ |
| S4 | Library of Congress PALABRA Indigenous Voices | Indigenous-language poetry/literature audio | Collection-dependent | Read literature audio; text may exist | LOC item-level rights vary | Useful for read-speech and language ID, not conversational ASR | https://blogs.loc.gov/international-collections/2023/11/journey-of-indigenous-words-between-mexico-and-the-palabra-archive-loclr-blogint/ |
| S4 | Indiana Nahuatl Recording Archive | Nahuatl Puebla pattern drills and folktales | Small | Audio and PDF/textbook/transcription materials | Site terms unclear | Good for phonetic/read-speech seed data | https://celt.indiana.edu/portal/Nahuatl/recording.html |

## Tier 3: Scripture / Evangelism Audio-Text Reservoirs

These are domain-biased and licensing must be checked carefully, but they are highly relevant if the goal is "as much audio as possible" and weak supervision/alignment is allowed.

| Readiness | Source | Languages | Size | Supervision | License / constraints | Notes | Access |
|---|---|---|---:|---|---|---|---|
| S2/S4 | ScriptureEarth | Many Mexican indigenous languages | Varies by language | Often text plus audio/video/app links | Copyright and provider terms vary | Example: Western Huasteca Nahuatl `nhw` page exposes text, audio, video, app links | https://www.scriptureearth.org/00i-Scripture_Index.php?iso=nhw |
| S2/S4 | Faith Comes By Hearing / Bible.is | Many indigenous languages globally, including Mexico | Varies by language, often NT audio | Audio and text may be aligned by book/chapter/verse | Partner/API terms required | Potential forced-alignment source; religious domain | https://www.faithcomesbyhearing.com/audio-bible-resources/recordings-database |
| S2/S4 | Global Recordings Network | Many Mexican indigenous varieties | Usually tens of minutes to several hours per variety | Audio, sometimes scripts/downloads | GRN terms; religious content | Example: Highland Puebla Nahuatl `azz` 44:50; Metlatonoc Mixtec `mxv` has many programs totaling several hours | https://globalrecordings.net/en/language/azz |
| S2/S4 | Global Recordings Network Mixtec variants | Mixtec variants such as Metlatonoc `mxv`, Ayutla `miy`, Tezoatlan `mxb` | Metlatonoc page alone lists multiple programs and MP3 ZIP 403.5 MB | Audio, program titles, sometimes related text/scripts | GRN terms; religious content | Good for language ID and weak supervision; domain mismatch | https://globalrecordings.net/en/language/mxv |

## Tier 4: Mexican Spanish Public / Academic Data

| Readiness | Source | Size | Supervision | License / constraints | Notes | Access |
|---|---|---:|---|---|---|---|
| S1 | Common Voice Spanish v26, Mexico-accent subset | Full Spanish: 2,278.66 h total, 595.45 h valid; metadata reports `mexicano` accent count 879,480 | Transcripts and validation metadata | Common Voice/MDC release family; CC0 plus terms | Biggest public Spanish source; filter by accent | https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-26.0-2026-06-12.json |
| S1 | CIEMPIESS original | 17 h | Radio-IUS spontaneous speech plus transcriptions/CMU-Sphinx files | CIEMPIESS terms / downloads | Add separately from HF mirrors | https://ciempiess.org/downloads |
| S1 | CIEMPIESS Light | 18 h 25 m | Mexican Spanish broadcast conversation | HF tag CC BY-SA 4.0; LDC version has LDC terms | Core train set | https://huggingface.co/datasets/ciempiess/ciempiess_light |
| S1 | CIEMPIESS Balance | 18 h 20 m | Mexican Spanish broadcast conversation | CC BY-SA 4.0 on HF | Balances Light | https://huggingface.co/datasets/ciempiess/ciempiess_balance |
| S1 | CIEMPIESS Test | 8 h 8 m | Mexican Spanish broadcast conversation | CC BY-SA 4.0 on HF | Held-out benchmark | https://huggingface.co/datasets/ciempiess/ciempiess_test |
| S1 | CIEMPIESS Fem | 13 h 54 m | Female speakers, mostly Mexico | CC BY-SA 4.0 on HF | Gender balance | https://huggingface.co/datasets/ciempiess/ciempiess_fem |
| S1 | TELEconCIENCIA | 28 h 16 m | Mexican science/technology radio | CC BY-SA 4.0 on HF | Mexican topical speech | https://huggingface.co/datasets/ciempiess/tele_con_ciencia |
| S1 | CHM150 ASR | 1 h 38 m | Spontaneous Mexican Spanish, 150 speakers | CC BY-SA 4.0 | Mic/spontaneous eval | https://huggingface.co/datasets/carlosdanielhernandezmena/chm150_asr |
| S2 | CIEMPIESS Complementary | 520 isolated-word files | Isolated words, phonetic coverage | CC BY-SA 4.0 | Pronunciation/lexicon support | https://huggingface.co/datasets/ciempiess/ciempiess_complementary |
| S2 | DIMEx100 | 100 Mexican Spanish speakers | Phonetic corpus | Free academic use; commercial agreement needed | Good for phones/pronunciation, not generic ASR | https://turing.iimas.unam.mx/~luis/DIME/CORPUS-DIMEX.html |
| S1 | OpenSLR SLR39 Heroico | Heroico subcorpus 11.8 h; total package 2.1 GB | Speech and transcripts | Apache 2.0 | Mexican Military Academy subcorpus; add to Spanish pool | https://www.openslr.org/39/ |
| S1 | OpenSLR SLR67 TEDx Spanish | 24 h 29 m | Spanish TEDx transcripts | CC BY-NC-ND 4.0 | Includes Spanish talks; not necessarily Mexico-specific | https://www.openslr.org/67/ |
| S1 | OpenSLR SLR108 MediaSpeech Spanish | 10 h Spanish media speech | Manual transcripts | CC BY 4.0 | General Spanish media benchmark | https://www.openslr.org/108/ |
| S1 | LibriVox Spanish / CIEMPIESS HF | 73 h 1 m | Read audiobooks | CC BY-SA 4.0 | Read-speech backbone | https://huggingface.co/datasets/ciempiess/librivox_spanish |
| S1 | Wikipedia Spanish / CIEMPIESS HF | 25 h 37 m | Read Wikipedia | CC BY-SA 3.0 | Read-speech backbone | https://huggingface.co/datasets/ciempiess/wikipedia_spanish |
| S1 | VoxForge Spanish / CIEMPIESS HF | 49 h 42 m | Read speech | GPL-3.0 | Useful but copyleft implications | https://huggingface.co/datasets/ciempiess/voxforge_spanish |

## Tier 5: Commercial Mexican Spanish Data

These are useful if budget is allowed. Some entries may overlap or be syndicated across catalogs, so do not sum them until vendor provenance is checked.

| Readiness | Source | Size | Supervision | License / constraints | Notes | Access |
|---|---|---:|---|---|---|---|
| S1-commercial | DataoceanAI Mexican Spanish Speech Recognition Corpus (Mobile) | 1,327.59 h, 826 speakers | ASR transcripts; mobile quiet-office recordings | Commercial catalog | Largest specific Mexican Spanish listing found | https://dataoceanai.com/datasets/asr/mexican-spanish-speech-recognition-corpus-mobile/ |
| S1-commercial | ELRA Mexican Spanish Speech Recognition Corpus | 442.53 h per channel, 826 speakers, 3 channels | Speech samples/transcripts | ELRA paid/licensed corpus | Likely related to same 826-speaker corpus; check duplicate with Dataocean | https://catalogue.elra.info/en-us/repository/browse/ELRA-S0228_104/ |
| S1-commercial | Shaip Mexican Spanish Language Dataset | 608:42:53, 4,203 speakers | Media data: telephony, interviews, podcasts, scripted monologues | Commercial license | Good domain diversity | https://www.shaip.com/offerings/speech-data-catalog/spanish-mexico-dataset/ |
| S1-commercial | MagicData MDT-AC012 Mexican Spanish Speech Corpus | 199 h | WAV/TXT daily-use sentences | CC BY-NC 4.0 per page | Downloadable/open-ish but noncommercial | https://www.magicdatatech.com/datasets/asr/mdt-asr-c012-mexican-spanish-speech-corpus |
| S1-commercial | Nexdata 107 h Mexican Spanish Conversational Speech by Mobile Phone | 107 h, 126 speakers | Conversational speech | Commercial license | GitHub marketing page; useful vendor target | https://github.com/Nexdata-AI/107-Hours-Mexican-Spanish-Conversational-Speech-Data-by-Mobile-Phone |
| S1-commercial | Nexdata Mexican Spanish Conversational Speech by Mobile Phone | 346 h | Spontaneous dialogue | Commercial license | Data.nexdata listing | https://data.nexdata.ai/products/nexdata-mexican-spanish-conversational-speech-data-by-mobil-nexdata |
| S1-commercial | Nexdata Mexican Spanish Conversational Speech by Telephone | 88 h | Telephone conversation | Commercial license; Datarade listing says starts at USD 20,000 | Telephony domain | https://datarade.ai/data-products/nexdata-mexican-spanish-conversational-speech-data-by-telep-nexdata |
| S1-commercial | FutureBeeAI Mexican Spanish General Conversation | 30 h, 60 native speakers | Natural dialogue | Commercial license | Smaller, conversational | https://www.futurebeeai.com/dataset/speech-dataset/general-conversation-spanish-mexico |
| S2-commercial | Nexdata Mexican Spanish Average Tone TTS Corpus | 2 speakers | Word/phoneme transcription, prosody | Commercial license | TTS/pronunciation/prosody, not ASR diversity | https://github.com/Nexdata-AI/2-People-Mexican-Spanish-Average-Tone-Speech-Synthesis-Corpus |
| S1-commercial | Appen / Summa Linguae / other catalogs | Varies | Usually ASR-ready | Commercial license | Search/procurement path; verify exact Mexico split | https://www.appen.com/blog/make-your-speech-recognition-system-sing-with-prelabeled-datasets |

## Tier 6: Spanish / Latin American Backbone Data

Use this to improve the Spanish acoustic/language backbone, not to claim Mexico-specific indigenous coverage.

| Readiness | Source | Size | License / constraints | Notes | Access |
|---|---|---:|---|---|---|
| S1 | OpenSLR SLR61 Argentinian Spanish | 5,739 recordings | Attribution-ShareAlike 4.0 | Latin American Spanish TTS/ASR support | https://www.openslr.org/61/ |
| S1 | OpenSLR SLR71 Chilean Spanish | Page-specific recordings | Attribution-ShareAlike 4.0 | Latin American Spanish support | https://www.openslr.org/71/ |
| S1 | OpenSLR SLR72 Colombian Spanish | Page-specific recordings | Attribution-ShareAlike 4.0 | Latin American Spanish support | https://www.openslr.org/72/ |
| S1 | OpenSLR SLR73 Peruvian Spanish | Page-specific recordings | Attribution-ShareAlike 4.0 | Latin American Spanish support | https://www.openslr.org/73/ |
| S1 | OpenSLR SLR74 Puerto Rico Spanish | Page-specific recordings | Attribution-ShareAlike 4.0 | Caribbean Spanish support | https://www.openslr.org/74/ |
| S1 | OpenSLR SLR75 Venezuelan Spanish | Page-specific recordings | Attribution-ShareAlike 4.0 | Latin American Spanish support | https://www.openslr.org/75/ |
| S1 | OpenSLR SLR94 MLS Spanish | Large read audiobook corpus | OpenSLR/MLS terms | Big Spanish backbone source | https://www.openslr.org/94/ |
| S1 | OpenSLR SLR100 Multilingual TEDx Spanish | Spanish in 35 GB multilingual archive | CC BY-NC-ND 4.0 | Research baseline; no-derivatives caution | https://www.openslr.org/100/ |
| S1 | Google FLEURS `es_419` | Standard small benchmark | CC BY 4.0 | Cross-paper Latin American Spanish eval | https://huggingface.co/datasets/google/fleurs |
| S1 | VoxPopuli Spanish | European Parliament Spanish | CC0-1.0 and other terms | Large but European/domain mismatch | https://huggingface.co/datasets/facebook/voxpopuli |

## Tier 7: Text / Lexicon / Parallel Data To Pair With Speech

| Readiness | Source | Languages | Size | License / constraints | ASR use | Access |
|---|---|---|---:|---|---|---|
| S5 | Axolotl Spanish-Nahuatl | Spanish-Nahuatl | Parallel text | HF dataset terms | Decoder LM, spelling normalization, MT, lexicon | https://huggingface.co/datasets/somosnlp-hackathon-2022/Axolotl-Spanish-Nahuatl |
| S5 | Mixtec-Spanish parallel text datasets | Mixtec-Spanish | Paper/dataset dependent | Verify source | Decoder/translation support | https://www.researchgate.net/publication/392997222_Mixtec-Spanish_Parallel_Text_Dataset_for_Language_Technology_Development |
| S5 | OSCAR / Common Crawl language text | Spanish and some indigenous language text if classified | Large | OSCAR terms | Spanish LM; indigenous text if available/clean | https://huggingface.co/datasets/oscar-corpus/oscar |
| S5 | Santiago Spanish Lexicon / OpenSLR SLR34 | Spanish pronouncing dictionary | Text lexicon | OpenSLR terms | Pronunciation lexicon | https://www.openslr.org/resources.php |
| S5 | DEM / Mexican Spanish dictionaries and corpora | Mexican Spanish | Large lexical/text resources, access varies | Institutional terms | Mexican vocabulary, normalization | See El Colegio de Mexico / DEM references |

## Acquisition Order If The Only Goal Is Maximum Data

1. **Immediately pull public ASR-ready data:** Common Voice v26 all 10 Mexico-relevant indigenous locales, SLR89, SLR92, SLR107, SLR39, SLR108, CIEMPIESS/CHM150/TELEconCIENCIA, Omnilingual `nhn`/`zpv`, MagicData MDT-AC012 if accessible.
2. **Pull large raw indigenous audio:** SLR147, SLR148, Zacatlan MDC audio/transcriptions, Tequila-Zongolica MDC, Tetelancingo MDC.
3. **Start archive audits:** AILLA, ELAR, CLA, PALABRA, Indiana Nahuatl, UCLA Ricardo Montejano. Make an item-level spreadsheet: language, hours, transcript availability, access status, rights.
4. **Start institutional outreach:** INPI/Ecos Indigenas, radio stations, universities, community language houses, Scripture/GRN/FCBH partners.
5. **Budget commercial Spanish:** Dataocean/Shaip/MagicData/Nexdata/FutureBeeAI if the project needs thousands of Mexican Spanish hours quickly.
6. **Build weak-supervision pipeline:** VAD, speaker diarization, language ID, forced alignment, pseudo-labeling with Whisper/MMS, confidence filtering, human review loops.

## Practical Training Buckets

- **Supervised ASR bucket:** SLR89, SLR92, SLR107, Common Voice v26 indigenous, Zacatlan ASR, Omnilingual, CIEMPIESS family, Heroico, MagicData, Dataocean/Shaip/Nexdata if purchased.
- **Self-supervised bucket:** SLR147/148, Zacatlan audio, Tequila-Zongolica, INPI/Ecos, AILLA/ELAR/CLA audio, GRN/Scripture audio, YouTube/radio after source review.
- **Weakly supervised bucket:** Scripture/Faith Comes By Hearing, GRN, broadcast with captions/transcripts, archived audio with field notes.
- **Decoder/text bucket:** Axolotl, Bible text, dictionaries, parallel corpora, OSCAR, Mexican Spanish text.

## Bottom Line

If licenses are ignored for discovery but recorded for later, the data story is stronger:

- There is **enough to build a serious continued-pretraining and supervised-fine-tuning stack now**.
- There is **not enough clean supervised indigenous ASR for a from-scratch frontier foundation model**, but there is enough raw/weakly supervised audio to justify a foundation-lab data program.
- The highest-impact new finding for the immediate inventory is **Common Voice v26 has 10 Mexico-relevant indigenous locales totaling 93.61 validated hours**, and **OpenSLR SLR107 Totonac** should be added as a core first-wave dataset.
