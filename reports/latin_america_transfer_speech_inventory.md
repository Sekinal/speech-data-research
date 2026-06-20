# Latin America Transfer Speech Data Inventory

Date: 2026-06-17

Scope: maximize speech data useful for a foundational ASR model anchored on
Mexico, but not limited to Mexico. Licenses are recorded but not used as a
filter. Priority is transcripted speech first, then aligned/alignable speech,
then reservoirs that need scraping, forced alignment, or community agreements.

## Bottom Line

There is more data than the Mexico-only pass suggested. The best currently
identified transfer pool is:

| Bucket | Supervised / ASR-ready hours found | Notes |
|---|---:|---|
| Latin America Indigenous Common Voice v26 | 317.04 validated / 378.09 total | 31 locales across Nahuatl, Quechua/Quichua, Mazatec, Cuicatec, Purepecha, Seri, Tarahumara, Yaqui, Guarani, Huarijio, Jaqaru, Matses, and Huitoto. |
| Common Voice Spontaneous Indigenous corpora | 52.27 validated / 52.88 total | Wixárika, Mixteco Yucuhiti, Michoacán Mazahua, Toba Qom, and Papantla Totonac; CC0-1.0. Older shared-task train+dev split sums ~41.05h. |
| Omnilingual ASR Latin America hits | 367.47 | 36 CC BY 4.0 configs across Amuzgo, Chinantec, Huave, Itza', Mixtec, Nahuatl, Pame, Popoloca, Quichua, Mayan Guatemala languages, Me'phaa, Totonac, Triqui, Mazatec, and Zapotec; exact duration-column sum from HF parquet. |
| Huqariq Peru | 220.00 validated / 382.00 collected | Peruvian Indigenous speech: Southern Quechua 180h validated, Central Quechua 20h, Aymara 14h, Shipibo-Konibo 6h. Paper says July 2021 corpus was privately licensed, with a future CC0 release goal. |
| Mapuzugun / Mapudungun AVENUE / IWSLT | 142.00 public AVENUE corpus / 130.00+ IWSLT task | Fully transcribed and Spanish-translated conversations. IWSLT 2026 HF is public but gated: 41,092 train, 1,201 validation, 7,411 test rows, CC BY-NC-SA 3.0 gated terms. Likely task packaging/subset of AVENUE, so dedupe before summing. |
| CORAA Brazilian Portuguese | 290.77 | Regional Portuguese backbone, spontaneous and prepared speech. |
| Common Voice Spanish and Portuguese | 783.47 validated / 2,507.98 total | Strong regional accent coverage, especially Mexican Spanish in CV Spanish. |
| Spanish CV17 `other` automatically verified | 784.83 weak-validated | 581,680 Common Voice Spanish `other` clips verified by Whisper-large exact prompt match; overlaps raw CV Spanish and is not human-reviewed. |
| WorldSpeech Latin American Spanish + pt-BR | 6,457.70 | New 2026 public HF ASR/TTS corpus with human transcripts and country-region configs: 4,694.2h Latin American Spanish plus 1,763.5h Brazilian Portuguese. Parliamentary/public-institution domain; CC-BY-NC-4.0 overall with source-specific terms. |
| Speech Wikimedia es/pt | 7.53 ASR + 98.07 ST hours | Public Wikimedia Commons speech/subtitles. Direct Spanish+Portuguese same-language ASR is tiny (6.184720h es + 1.344584h pt), but there are useful English-audio ST pairs into Spanish/Portuguese. CC-BY-SA aggregate with source-level PD/CC attribution. |
| CMU Wilderness Latin America hits | ~2,364.51 aligned hours | 111 geographically filtered entries; scripture audio/text alignment rebuilt from Bible.is. |
| Meta MMS / MMS-lab Latin America coverage | 49,000 labeled scripture hours globally; LA subset to compute | MMS-lab has 1,130 languages with text+audio; ASR model supports many LA codes including Aymara, Guarani, Kaqchikel, Mam, Nahuatl, Quechua, Mixtec, Zapotec, Bribri, Wayuu, Garifuna, Kuna, Mapudungun, Shipibo, Toba, and Yucatec Maya. |
| MLS Spanish and Portuguese | ~1,106.30 | Audiobook backbone: Spanish 938.30h; Portuguese ~168h from secondary documentation. |
| VoxPopuli Spanish | 166.00 | European Parliament Spanish, transcribed; useful backbone, not Latin American. Unlabeled reservoir now verified as Spanish 4.4K/21.4K h v1/v2 and Portuguese 4.4K/17.5K h v1/v2. |
| NURC-SP Brazilian Portuguese | 239.30 | Spontaneous Paulistano speech; likely not in CORAA v1.1 because CORAA used NURC-Recife. |
| Southern Quechua Siminchik + Lurin | 180.80 | Fully transcribed Quechua speech; IWSLT Quechua repos provide subsets/access paths. |
| Puno Quechua ASR resources | 66.00 total / 36.00 manually validated / 30.00 silver | 2026 paper reconciles scripted Common Voice v25, spontaneous Common Voice v3, 0.27h OOD, and silver spontaneous data. Add only the spontaneous/OOD/silver portions beyond the scripted qxp CV row. |
| Killkan Kichwa | 3.8568 HF-derived hours / 3,753 rows; paper says 4h | Ecuadorian Kichwa ASR dataset with Spanish translation and morphosyntactic annotation in the source GitHub/ELAN workflow. |
| FLEURS es_419 and pt_br | 27.96 | Latin American Spanish 13.25h and Brazilian Portuguese 14.71h from HF split duration statistics; clean multilingual evaluation/fine-tuning data. |
| AmericasNLP 2022 Indigenous ASR/ST | 9.62 transcribed train/dev + 5.34 public ASR test audio | Official public TrainDev bundle measured from 5,849 TSV rows / 5,861 wavs: Bribri 0.68h, Guarani 0.45h, Kotiria 2.99h, Quechua 3.75h, Wa'ikhana 1.77h. Public test-input archives add 3,573 unlabeled wavs / 5.34h. Later ASR paper reports ~36.65h after external data and augmentation; keep separate. |
| Quechua Collao speech corpus | 15h15m15s / 12,420 WAV segments | Public CC BY 4.0 Figshare emotion/read-speech corpus; useful for Quechua Collao transfer and mirrored by the CS224S emotion HF lead. |
| Aymara archive expansion | unknown hours; CLA search 211 audio items / 444 summed assets; AILLA 15 audio+transcript+translation recordings | New archive-heavy Aymara lead beyond Huqariq/Common Voice/CMU Wilderness: CLA has Berkeley Field Methods, Joseph O. Davidson Jr., and Rosemary Beam de Azcona Aymara sound-recording collections; AILLA has Geraldine Quartararo's Central Aymara collection with audio, transcripts, and translations. Needs file-level access/duration/transcript audit before counting hours. |
| Amazonian Tupi/Cariban/Xingu archive expansion | unknown hours; Kawahiva 46 audio items / 715 assets; Mỹky-Manoki 85 audio items / 182 assets; Kuikuro DOBES 99 audio / 18 video / 41 annotation records; Kawaiwete 11 audio items / 47 assets | New archive-heavy reservoirs from CLA and TLA/DOBES across Kawahiva, Kawaiwete, Mỹky/Manoki, Xavante, Kuikuro, and Awetí. These are not clean ASR-hour counts yet, but several sampled descriptions mention narratives, oral histories, elicitation, field notes, and annotations. |
| SIL Bloom Speech Latin America configs | Counted cuts only; per-language hours gated | Gated HF ASR/TTS dataset with Kaqchikel, Q'eqchi', Q'anjob'al, Mam, K'iche', Tz'utujil, Epera Pedea, Oaxaca Chontal, Western Juxtlahuaca Mixtec, Spanish, and Portuguese configs; licenses are sample-level Creative Commons with non-commercial gated access. |
| Jopara / Jophara Guarani text support | 0 speech hours; 51,971-52,002 public text rows in visible HF variants | HF now exposes public Guarani-Jopara instruction/conversation datasets, including an Apache-2.0 Capibara mirror, but they are text/parquet resources with no audio modality. Useful for transcript normalization, LM adaptation, prompts, and synthetic text; still no direct public Jopara ASR corpus found. |
| IARPA Babel Guarani | ~198.00 | Restricted Paraguayan Guarani conversational/scripted telephone speech. |
| Bribri oral corpus | ~1.13 | Public oral corpus; CC BY-NC-ND 4.0. |
| Bribri/Cabecar Chibchan ASR leads | 3.28h reported experiment data + 52.93h Kuna/Guna scripture alignments already in CMU Wilderness | NAACL 2024 paper reports Bribri 143 minutes and Cabecar 54 minutes of transcribed audio, with related-language transfer improving Bribri. Bribri is described as open; Cabecar is only partially available/future-release. Follow-up found ELDP/ELAR leads for Naso/Teribe, Kuna/Guna, Talamancan Bribri, and Bastimentos Creole, plus a Malecu forced-alignment provenance lead. |
| Wayuunaiki / Wayuu HF seeds | 0.8766 measured public ASR rows + missing train lead | `orkidea/wayuu_CO_test` has 810 audio+transcription rows / 0.7781h; `orkidea/palabrero-guc-draft` adds 17 rows / 0.0985h. `orkidea/wayuu_CO_train` is referenced by a model card but currently inaccessible/missing through the HF dataset API. |
| Mexican Indigenous OpenSLR/MDC/HF additions | 98.99h SLR89 Mixtec expert ASR + 8.36h paired novice/expert correction; 156.12h SLR92 Puebla Nahuatl ASR / 45.95h ST subset; ~10h SLR107 Totonac ASR; +122.04h MDC Tequila-Zongolica Nahuatl lead; +14h MDC Zacatlan/Tepetzintla ASR-ready derivative; +3.40h Tetelancingo Nahuatl; +4.50h Otomi/Hnahnu TTS; +3.00h GELED Cuicatec; +0.315h Huave transcribed / 19.58h Huave raw | Yoloxochitl Mixtec, Puebla Nahuatl, Totonac, Zacatlan/Zongolica Nahuatl, Cuicatec, Huave, Otomi/Hnahnu, Yucatec Maya, and raw Nahuatl deposits. MDC 2026 rows need dedupe against OpenSLR/Common Voice and file-level transcript audits. |
| MDC Guatemala Mayan read-story additions | 3.23 | K'iche' 1h51m / 726 sentences and Mam 1h23m / 958 sentences from Guatemala CNB read-story collections; CC-BY-SA-4.0, long-form story audio needs segmentation before ASR. |
| CLA Mayan archive follow-up | unknown hours; Quiche/K'iche' search 108 audio items / 110 assets; Mam search 425 audio items / 999 assets | California Language Archive API found large online audio leads for Quiche/K'iche'an and Mam field-methods/narrative/elicitation collections. HF and CLA searches for Kaqchikel, Q'eqchi', Nawat/Pipil, Itza, Mopan, Poqomchi, Poqomam, Achi, Awakateko, and Uspanteko found no public ASR/audio package in this pass. |
| Shipibo-Konibo TTS seed | 4.6206 | Public Drive ZIP lead (`SK001.zip`, 1.9G) with 3,025 labeled single-speaker sentences recorded for a Peru Panoan TTS model; dataset license not stated and overlap with Huqariq/CMU Wilderness Shipibo still needs inspection before additive counting. |
| Enenlhet Paraguay documentation + HF derivatives | 6.3851h derived Wav2Vec2 feature rows; paper says ~5h usable / >120h raw archive | Public HF derivative datasets now expose model-ready Enenlhet features and label IDs: Wav2Vec2 has 7,628 rows and Whisper has 3,393 rows, both CC BY-NC 4.0. Original audio/transcript corpus still needs provenance and archive audit. |
| Mocho' + Upper Napo Kichwa fieldwork ASR leads | 11.18 cleaned / 20.45 archived | 2025 Field Matters paper reports cleaned transcribed subsets from ELAR documentation corpora; access/rights need archive review. |
| Collection Bank / TLA Latin America archive leads | 465h+ cataloged audio leads | Matsigenka 250h, Ecuador Spanish 110h, Siona-Spanish 47h, Awa Pit-Spanish 17h, Purepecha 27h, and Mawayana/Wayana 14h. Mostly transcription-type-unknown archive leads, not clean ASR-ready data yet. |
| CLA Ticuna archive leads | unknown hours; 234 audio item hits / 2,453 summed assets | California Language Archive API search returned 5 Ticuna collection hits and 302 item hits; 234 items expose `has_audio=true`, including online Box-backed conversation, task-oriented talk, experiment, elicitation, and religious-discourse recordings. Several sampled items explicitly point to transcription bundles, so this is an S3/S4 forced-alignment target before counting hours. |
| CLA Ashaninka / Awajun / Shuar archive leads | unknown hours; Ashaninka/Campa 35+ audio items across sampled CLA collections; Awajun 9 audio items / 16 assets; Shuar restricted lead | CLA search found online Ashaninka conversation/elicitation/music leads, online Awajun sound recordings, and restricted Jibaro/Shuar music-and-speech descriptions. HF searches for Wichi, Nheengatu, Shuar, Ashaninka, Pilaga, Mocovi, and Ayoreo were negative or unrelated; archive routes matter here. |
| Mexican Nahuatl raw/audio-documentation deposits | ~230.69 raw hours public; ~190h LDC restricted lead | OpenSLR SLR147/148 plus LDC ethnobotanical Nahuatl; partial/future transcripts, not all ASR-ready. |
| CIEMPIESS / HF Spanish corpora | ~251.70 known hours | Mexican Spanish plus broader Spanish ASR corpora on Hugging Face; overlap audit required before adding all rows. |
| OpenSLR / Google i18n Latin American Spanish dialect packs | 37.79 | Argentina 8.03h, Chile 7.15h, Colombia 7.58h, Peru 9.22h, Puerto Rico 1.00h, Venezuela 4.81h. Clean read/TTS-style speech with transcripts. |
| LDC Fisher + CALLHOME Spanish | ~201.00 | Restricted telephone Spanish; Fisher includes Caribbean/non-Caribbean speakers and CALLHOME now has a 2026 speech+transcript re-release. |
| Additional LDC Spanish/Portuguese telephone corpora | 23.60 Spanish LID + 79.60 LA/Caribbean Spanish and pt-BR LID + 106 transcribed HUB5 calls | CALLFRIEND/HUB5 Spanish plus Multi-Language CTS 2011/2014; mostly restricted and partly LID-only. |
| Additional Spanish/Guarani contact corpora | +20.9h Patagonia Welsh-Spanish; +~14h CEGPA lead; 500k-word Spanish in Texas lead; 48-interview Vale future lead | Adds South America and border/diaspora code-switching/contact reservoirs. Only Patagonia has a direct verified hour count in this pass; CEGPA hours are inferred from 14 approximately one-hour interviews and require archive audit. |
| CO.RA.PAN pan-Hispanic radio Spanish | 152.40h restricted full corpus / 128.20h Latin America subset | 2026 Zenodo restricted audio+JSON transcript corpus with 146 recordings and 1.488M words. Public CC-BY metadata exposes 122 Latin America recordings / 1.222M words after excluding Spain and US Spanish. |
| RTVE / Albayzin Spanish broadcast backbone | 793h+ Spanish broadcast before 2024 | RTVE2018 569h22m, RTVE2020 55h40m, and RTVE2022 168h aligned train plus 50h test lead; research license, Spain Spanish not Latin America. |
| Paid Latin American/diaspora Spanish catalog corpora | ~8,200.00+ before dedupe | ELRA, Dataocean, Shaip, MagicData/MagicHub, Nexdata, FutureBeeAI, Speech-data.ai, UsergyAI, and other catalog rows; many may be syndicated duplicates or US Spanish transfer rather than Latin America geography. |
| Radio Haiti-Inter Haitian Creole | 49.25 public VAD / 59.45 public raw; 1,165.28 VAD / 1,377.53 Kreyòl raw corpus; ~2,400 raw archive | Public Zenodo sample has audio plus time-aligned ASR transcripts, POS tags, and confidence scores. Full Kreyòl subset is 3,054 recordings; wider Duke archive is 5,000+ recordings / ~2,400h mixed Haitian Creole/French/other audio. |
| Haitian Creole/French paid catalog rows | 111.70 | DataoceanAI Haitian Creole mobile conversation 106.1h plus Haiti French mobile 5.6h; commercial terms, useful Caribbean transfer if acquired. |
| TAGARELA Portuguese podcasts | 8,972.00+ transcripted / 8,130.00 pt-BR | 2026 public Portuguese podcast corpus; bootstrapped transcripts, not human-only labels. |
| GARAGEM Brazilian Portuguese automotive ASR | 9.75h real + 24.07h synthetic = 33.82h | 2026 domain-specific pt-BR automotive-repair corpus; real YouTube metadata/timestamps plus Gemini and Google Cloud TTS synthetic subsets. CC BY 4.0 Zenodo package; useful for domain transfer and synthetic-data recipes. |
| Additional Brazilian Portuguese corpora | 531h+ supervised/classic + ~800h raw lead + 446.31h alignable Roda Viva PT-BR video lead | MuPe, CETUC, C-ORAL, Spoltech, West Point, VoxForge, Sidney, THLS, FalaBrasil HF small packs, LapsStory legacy lead, Tugao, Nexdata, and Roda Viva; much overlaps CORAA/TaRSila/FalaBrasil packages and must be deduped. |
| Brazilian Portuguese commercial catalog expansion | 5,500h+ before dedupe | DataoceanAI pt-BR mobile/desktop/telephone rows alone sum to ~3,526h; MagicHub scripted BP adds 396h; ELRA/Nexdata-style Brazilian mobile and conversation rows add 1,200h+ more before overlap checks; FutureBeeAI and Speech-data add additional paid/mixed Portuguese leads. |
| Portugal Portuguese paid transfer rows | ~969h before dedupe | DataoceanAI Portugal Portuguese desktop, desktop+mobile, and telephone catalog rows; not Latin American but useful Portuguese transfer if licenses/access allow. |
| CAMOES Portuguese ASR benchmark | 46h European Portuguese eval + 3.4h African/Asian Portuguese eval + 13.2h Brazilian Portuguese eval; 425h curated EP training pool | Gated HF benchmark/model framework for Portuguese ASR; not Latin-America-centered, but useful for Portuguese variety transfer and evaluation. |
| Additional Spanish/Portuguese read/TTS/LID corpora | 650h+ direct es/pt before dedupe; +523.15h CML-TTS es/pt all splits / 3,176.13h CML-TTS multilingual train context; +201h LID-only | GlobalPhone, M-AILABS, CSS10, CML-TTS, TTS-Portuguese, OGI-22, VoxLingua107. Mostly read/TTS/LID and overlaps audiobook reservoirs. |
| Small Spanish conversational/audiovisual additions | ~30h+ | ASR-SpCSC 5.56h, LIP-RTVE 13h plus 11h extension, and Common Voice Spontaneous Spanish v3 0.63h total / 0.03h validated. |
| Small ASR/SLU benchmark additions | 4.21 | MInDS-14 es-ES 1.53h and pt-PT 2.69h; non-Latin-American banking/intent speech, useful for evaluation and contact-center transfer. |
| MLCommons Spoken Words es/pt/gn | 408.30 derived word-clip hours / 1,408,480 exact metadata rows | Spanish 349h / 1,208,209 clips; Portuguese 58h / 199,986 clips; Guarani 1.3h / 285 clips. CC BY 4.0 keyword/lexical speech corpus derived from Common Voice, non-additive to CV. |
| Newly measured HF Quechua/Zapotec/Haitian/CIEMPIESS leads | ~77.03 computed transcripted/text-bearing hours + ~1.05h unlabeled/classification seed audio | Quechua AudioSet, CS224S Quechua, Cuzco Quechua Bible, CMU Haitian HF, CIEMPIESS Test, CIEMPIESS Complementary, Juchitan Zapotec, and Quechua Ocongate now have HF/API-derived duration estimates or manifests. Several rows are mirrors, scripture, class-project, benchmark/test data, or classification seeds, so keep them in provenance/dedupe review before treating as additive. |
| CoVoST 2 es/pt speech translation | 143.06h Spanish + 17.71h Portuguese, non-additive to Common Voice | Common Voice v4-derived speech translation data with English translations. Useful for ASR/ST multitask training, but it is not new audio. |
| SIFT-50M Spanish instruction data | 3.326M Spanish instruction examples; 242,215 main Spanish source-audio IDs | CDLA-Sharing-1.0 annotation dataset over MLS and Common Voice 15 source audio. Non-additive to MLS/CV hours, but valuable for speech-text LLM instruction tuning, ASR question-answer tasks, acoustic QA, and controllable generation experiments. |
| Faithful Transcription / Bible.is ASR extraction | Bribri 24.92h and Quechua 22.93h examples | Updated Bible.is extraction/alignment recipe; useful as a reproducible path but likely overlaps CMU Wilderness/Bible.is scripture data. |
| MLCommons Unsupervised People's Speech | 1M+ audio hours / 821k+ detected speech hours globally | Archive.org-derived CC-BY/CC-BY-SA audio across 89+ languages. Treat as SSL/LID reservoir; extract Spanish, Portuguese, Haitian, and any LA language hits before counting. |
| malaysia-ai Multilingual-TTS meta-aggregation | 141,718.73 global audio hours; LA-relevant configs present but not additive | Public HF CC-BY-NC-4.0 aggregate with 23.26B speech tokens and 150+ language coverage. Contains Spanish/Portuguese tags plus configs such as Google Argentinian/Colombian Spanish, CMU Haitian, Omnilingual ASR, and ORAA-MUPE-ASR, mostly mirrors/packaging of known sources. |
| MMS unlabeled ultra-low-resource mirror | 8,900 unlabeled hours globally / 22,169 examples; 930 likely LA-code examples found | `espnet/mms_ulab_v2` public HF mirror is CC BY-NC-SA 4.0 on HF. Full-shard scan found 2,813 ISO/code values and 136 likely Latin America-relevant codes; exact LA hours require MP3 duration extraction from embedded audio bytes. |
| Whisper-large-v3 pseudo-labeled Spanish/Portuguese | 17,983.95h at WER<20; 8,900.43h at WER<10; 4,065.25h at WER<5 | Spanish 9,959.76h and Portuguese 8,024.19h at the broad WER<20 cut. Weak labels from Common Voice, MLS, VoxPopuli, mTEDx, and YODAS; non-additive to those source pools. |
| MOSEL Spanish/Portuguese transfer | 62,015h es+pt total in MOSEL collection; 39,052h unlabeled/pseudo-label tier | EU-focused open-source-compliant speech collection and HF CC-BY-4.0 pseudo-label release. Spanish 38,997h total (17,471 labeled + 21,526 unlabeled) and Portuguese 23,018h total (5,492 labeled + 17,526 unlabeled). Strong transfer reservoir, not Latin-America-specific and non-additive with VoxPopuli/YouTube-Commons/MLS/Common Voice/Granary. |
| Distilled YODAS Spanish | 7,997.00 validated weak-label | High-confidence YouTube-derived Spanish subset; not clean human-transcribed ASR. |
| YODAS Spanish full pool | 37,000.00+ weak-label | Full Spanish portion of YODAS; 43M files, automatic/manual captions, needs heavy filtering. |
| mTEDx Spanish and Portuguese | 189.00 Spanish / 164.00 Portuguese | Prepared TEDx speech; may overlap with standalone TEDx Spanish rows, so count only after dedupe. |

Conservative total from the clearly hour-counted rows above is now roughly
12,700 hours if WorldSpeech Latin America/pt-BR, CMU Wilderness, MLS Spanish/Portuguese, VoxPopuli Spanish,
NURC-SP, Siminchik/Lurin, Puno spontaneous expansion, and the additional
Common Voice v26, Omnilingual ASR, and spontaneous shared-task rows are accepted.
This deliberately avoids adding IWSLT Quechua subsets on top of Siminchik and
keeps OpenSLR Latin American Spanish dialect packs as a small clean transfer
tier rather than a major source; it still does not count VoxPopuli unlabeled
Spanish/Portuguese, YouTube/radio, or language-documentation archives. With
weak labels and unlabeled reservoirs, the
accessible training pool is plausibly well above this.
The Spanish CV17 `other` automatic-verification lead adds 784.83 hours to the
weak-label planning pool, but it should stay outside the clean supervised total
because it overlaps raw Common Voice Spanish and was validated by ASR agreement
rather than human review.

If restricted/paid corpora and newly found Spanish/Portuguese/Haitian Creole
rows are allowed into the planning pool, the hour-counted
supervised/restricted leads now exceed roughly 13,000 hours before any web-scale
weak labels, and the catalog lead pool is over 14,000 hours if Mixer 7 and
non-deduped commercial rows are included. If weak labels are allowed, Distilled
YODAS Spanish alone adds about
7,997 high-confidence Spanish hours, Spanish CV17 `other` adds another 784.83
weak-validated hours, and the full YODAS Spanish reservoir is over 37,000 hours
before dialect/source filtering.

If large bootstrapped transcript corpora are allowed, TAGARELA adds 8,972+
Portuguese hours, including 8,130h labeled Brazilian Portuguese. That pushes the
practical transfer-pretraining pool into the mid-five-figure-hour range even
before mining the full YODAS Spanish reservoir.

Several additional LDC telephone corpora are better treated as LID/SSL reservoirs
than supervised ASR until transcripts are found or generated: Multi-Language CTS
2011 Spanish adds 23.6h, and Multi-Language CTS 2014 adds 79.6h of Brazilian
Portuguese, Caribbean Spanish, and Latin American Spanish, plus 44.2h European
Spanish.

This is still not enough to train a frontier-scale speech foundation model from
scratch, but it is enough to start a serious multilingual ASR pretraining and
continued-pretraining program, especially if combined with unlabeled audio and
weak transcription.

## Readiness Scale

| Code | Meaning |
|---|---|
| S1 | Downloadable ASR-ready audio plus transcripts. |
| S2 | Downloadable and useful, but needs conversion, filtering, alignment, or split work. |
| S3 | Public or academic corpus with ASR value, but access/licensing/data structure needs verification. |
| S4 | Archive/reservoir likely to contain useful speech, but requires manual cataloging or scraping. |
| S5 | Lead only; useful for outreach or future data creation. |

## Indigenous And Regional Transfer Logic

Mexico-specific transfer remains strongest from Oto-Manguean, Nahuan, Mayan,
Uto-Aztecan, and Mexican Spanish. But a foundation model benefits from wider
Latin American speech because it learns robust acoustic, phonotactic,
orthographic, and code-switching representations under low-resource conditions.

Useful transfer clusters:

| Cluster | Transfer value |
|---|---|
| Nahuan and Zapotec/Oto-Manguean | Closest to Mexico target families; very high priority. |
| Quechuan and Aymaran | Large Indigenous ASR pool, many varieties, strong low-resource multilingual value. |
| Guarani / Tupian | Major living Indigenous language, useful non-Spanish substrate and phonology. |
| Mapuzugun / Mapudungun | Large non-Mexican Indigenous corpus; typologically valuable because it is a language isolate. |
| Chibchan / Bribri-Cabecar area | Very low-resource Central American transfer; useful for robustness and benchmark coverage. |
| Arawakan / Panoan / Amazonian corpora | Useful for diversity; usually smaller and archive-heavy. |
| Spanish / Portuguese | Essential acoustic backbone, regional accents, code-switching, noisy web/radio transfer. |

## Common Voice v26 - Latin America Indigenous Locales

Local metadata was parsed from Common Voice v26, then cross-checked against
Mozilla Data Collective search results to catch Indigenous locales missed by
the first name filter. These are the 31 Latin America-relevant Indigenous
locales found in the release metadata.

| Code | Name | Total h | Valid h | Clips | Users | Train | Dev | Test | License / source | Stage |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| qxp | Puno Quechua | 34.88 | 31.18 | 25,423 | 81 | 709 | 679 | 679 | CC0 / Common Voice | S1 |
| qup | Southern Pastaza Quechua | 15.92 | 11.86 | 9,668 | 15 | 449 | 288 | 254 | CC0 / Common Voice | S1 |
| qxw | Jauja Wanca Quechua | 13.49 | 11.69 | 9,252 | 14 | 608 | 167 | 227 | CC0 / Common Voice | S1 |
| nlv | Orizaba Nahuatl | 11.92 | 11.61 | 6,844 | 16 | 467 | 252 | 287 | CC0 / Common Voice | S1 |
| qvi | Imbabura Highland Quichua | 12.53 | 11.39 | 10,196 | 15 | 406 | 363 | 379 | CC0 / Common Voice | S1 |
| qvj | Loja Highland Quichua | 11.17 | 10.84 | 6,746 | 16 | 362 | 349 | 348 | CC0 / Common Voice | S1 |
| qus | Santiago del Estero Quichua | 11.28 | 10.75 | 10,832 | 24 | 354 | 314 | 330 | CC0 / Common Voice | S1 |
| ncx | Central Puebla Nahuatl | 11.77 | 10.70 | 9,509 | 41 | 359 | 340 | 345 | CC0 / Common Voice | S1 |
| mau | Huautla Mazatec | 10.82 | 10.42 | 6,269 | 7 | 555 | 252 | 312 | CC0 / Common Voice | S1 |
| qxt | Santa Ana de Tusi Pasco Quechua | 13.26 | 10.30 | 11,128 | 16 | 616 | 60 | 321 | CC0 / Common Voice | S1 |
| cux | Tepeuxila Cuicatec | 10.64 | 10.26 | 9,350 | 11 | 1,107 | 647 | 494 | CC0 / Common Voice | S1 |
| qws | Sihuas Ancash Quechua | 10.38 | 10.26 | 8,977 | 12 | 937 | 0 | 61 | CC0 / Common Voice | S1 |
| mcf | Matses | 10.32 | 10.24 | 13,990 | 21 | 677 | 0 | 320 | CC0 / Common Voice | S1 |
| pua | Western Highland Purepecha | 11.09 | 10.22 | 8,176 | 9 | 1,153 | 495 | 547 | CC0 / Common Voice | S1 |
| yaq | Yaqui | 11.46 | 10.21 | 7,771 | 5 | 1,897 | 131 | 800 | CC0 / Common Voice | S1 |
| qxu | Arequipa-La Union Quechua | 12.65 | 10.14 | 10,882 | 16 | 675 | 0 | 323 | CC0 / Common Voice | S1 |
| cut | Teutila Cuicatec | 10.34 | 10.09 | 5,616 | 15 | 378 | 290 | 325 | CC0 / Common Voice | S1 |
| var | Huarijio | 11.80 | 10.09 | 8,006 | 12 | 752 | 546 | 611 | CC0 / Common Voice | S1 |
| qxa | Chiquian Ancash Quechua | 10.51 | 10.08 | 8,719 | 18 | 451 | 233 | 315 | CC0 / Common Voice | S1 |
| sei | Seri | 10.46 | 10.08 | 8,310 | 17 | 728 | 435 | 452 | CC0 / Common Voice | S1 |
| qur | Yanahuanca Pasco Quechua | 10.09 | 10.03 | 10,476 | 12 | 977 | 0 | 32 | CC0 / Common Voice | S1 |
| hux | Nüpode Huitoto | 11.42 | 9.99 | 10,608 | 13 | 637 | 25 | 326 | CC0 / Common Voice | S1 |
| qvl | Cajatambo North Lima Quechua | 10.00 | 9.98 | 9,097 | 19 | 457 | 222 | 321 | CC0 / Common Voice | S1 |
| tar | Central Tarahumara | 10.01 | 9.97 | 7,922 | 17 | 430 | 406 | 404 | CC0 / Common Voice | S1 |
| qwa | Corongo Ancash Quechua | 11.50 | 9.92 | 8,363 | 13 | 586 | 106 | 308 | CC0 / Common Voice | S1 |
| jqr | Jaqaru | 10.24 | 9.92 | 6,254 | 12 | 403 | 323 | 273 | CC0 / Common Voice | S1 |
| qva | Ambo-Pasco Quechua | 9.83 | 9.79 | 8,254 | 13 | 473 | 200 | 326 | CC0 / Common Voice | S1 |
| qux | Yauyos Quechua | 12.99 | 9.78 | 8,174 | 15 | 399 | 280 | 299 | CC0 / Common Voice | S1 |
| gn | Guarani | 33.02 | 5.15 | 25,864 | 314 | 1,725 | 662 | 1,106 | CC0 / Common Voice | S1 |
| nhi | Zacatlan-Ahuacatlan-Tepetzintla Nahuatl | 0.60 | 0.05 | 427 | 6 | 24 | 10 | 6 | CC0 / Common Voice | S1 |
| quy | Ayacucho Quechua | 1.70 | 0.05 | 1,229 | 8 | 27 | 0 | 10 | CC0 / Common Voice | S1 |

Subtotal: 378.09 total hours, 317.04 validated hours.

Not found in Common Voice v26 metadata during this pass: K'iche', Kaqchikel,
Mam, Yucatec Maya, Tzeltal, Tzotzil, Aymara proper, Mapudungun, Ashaninka,
Shipibo-Konibo, Cabecar, and Pipil/Nawat.

## Common Voice Spontaneous Indigenous Corpora

Mozilla Data Collective's current Common Voice Spontaneous Speech 3.0 pages give
more precise totals than the older 2025 shared-task train/dev bundle. These rows
are separate from the scripted Common Voice v26 table above. Keep the older
train/dev bundle as a benchmark/acquisition path, but use the v3.0 per-language
pages as the first totals to reconcile during download.

| Code | Name | Total h | Valid h | Clips / validated | Contributors | License / source | Stage | Notes |
|---|---|---:|---:|---|---:|---|---|---|
| hch | Huichol / Wixárika | 11.00 | 10.96 | 5,055 / 4,975 | 10 | CC0-1.0; v3: https://mozilladatacollective.com/datasets/cmn1pqa0900w9mm074zrq7tbr ; older shared-task: https://datacollective.mozillafoundation.org/datasets/cmflnuzz30cvnzohbhwchy6im | S1/S2 | Uto-Aztecan Mexican Indigenous spontaneous speech; older shared-task train+dev split lists 8.00h. |
| meh | Mixteco Yucuhiti / Southwestern Tlaxiaco Mixtec | 10.15 | 10.05 | 3,027 / 3,021 | 5 | CC0-1.0; v3: https://datacollective.mozillafoundation.org/datasets/cmmyt1ceg00gnmf07ynjd0avk ; older shared-task: https://datacollective.mozillafoundation.org/datasets/cmflnuzz4k7dxqixum94ltueg | S1/S2 | Direct Oto-Manguean Mexican transfer; older shared-task train+dev split lists 8.47h. |
| mmc | Mazahua de Michoacan / Jñatjo | 11.23 | 11.23 | 4,442 / 4,442 | 15 | CC0-1.0; v3: https://mozilladatacollective.com/datasets/cmmytg00z00h6mf076gsilniw ; older shared-task: https://datacollective.mozillafoundation.org/datasets/cmflnuzz4o68p1jzp1i8bhcr9 | S1/S2 | Oto-Manguean Mexican transfer; older shared-task train+dev split lists 9.45h. |
| tob | Toba-Qom | 10.00 | 9.67 | 1,572 / 1,528 | 16 | CC0-1.0; v3: https://mozilladatacollective.com/datasets/cmn1ppks200u7o1078xxw5izl ; older shared-task: https://datacollective.mozillafoundation.org/datasets/cmflnuzz4hdum6fm7fr1cc73u | S1/S2 | Chaco/Argentina-Paraguay-Bolivia transfer; older shared-task train+dev split lists 7.17h. |
| top | Totonac de Papantla | 10.50 | 10.36 | 2,216 / 2,204 | 10 | CC0-1.0; v3: https://mozilladatacollective.com/datasets/cmn1ptaru00ufo107w2z6gzub ; older shared-task: https://datacollective.mozillafoundation.org/datasets/cmflnuzz4wyrkutthowtknout | S1/S2 | Direct Mexican Totonacan transfer, separate from OpenSLR SLR107 unless content overlaps; older shared-task train+dev split lists 7.97h. |

Subtotal: 52.88 total hours, 52.27 validated hours. The older shared-task
train+dev split table sums to about 41.05 hours for these five languages.

## Omnilingual ASR Latin America Hits

| Code | Name | Rows | Approx h | License / source | Stage | Notes |
|---|---|---:|---:|---|---|---|
| amu_Latn | Guerrero Amuzgo | 604 | 10.67 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Oto-Manguean transfer. |
| chq_Latn | Quiotepec Chinantec | 549 | 10.36 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Oto-Manguean transfer. |
| cte_Latn | Tepinapa Chinantec | 788 | 9.99 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Oto-Manguean transfer. |
| ctl_Latn | Tlacoatzintepec Chinantec | 449 | 10.04 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Oto-Manguean transfer. |
| hue_Latn | San Francisco Del Mar Huave | 551 | 10.22 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican language-isolate transfer. |
| itz_Latn | Itza' | 565 | 10.05 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Mayan transfer; Guatemala/Belize region. |
| jmx_Latn | Western Juxtlahuaca Mixtec | 495 | 10.53 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Mixtec transfer. |
| nhg_Latn | Tetelcingo Nahuatl | 564 | 9.90 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Nahuan transfer. |
| nhn_Latn | Central Nahuatl | 477 | 9.99 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Nahuan transfer. |
| nhq_Latn | Huaxcaleca Nahuatl | 324 | 9.93 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Nahuan transfer. |
| pbs_Latn | Central Pame | 510 | 10.78 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Oto-Pamean transfer. |
| pmq_Latn | Northern Pame | 484 | 10.24 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Oto-Pamean transfer. |
| poc_Latn | Poqomam | 702 | 10.21 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Mayan Guatemala transfer. |
| poe_Latn | San Juan Atzingo Popoloca | 435 | 10.04 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Oto-Manguean transfer. |
| pow_Latn | San Felipe Otlaltepec Popoloca | 562 | 10.24 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Oto-Manguean transfer. |
| qug_Latn | Chimborazo Highland Quichua | 451 | 10.12 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Ecuadorian Quichua transfer. |
| qum_Latn | Sipacapense | 563 | 10.04 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Mayan Guatemala transfer. |
| quv_Latn | Sacapulteco | 602 | 10.02 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Mayan Guatemala transfer. |
| tcf_Latn | Malinaltepec Me'phaa | 543 | 10.12 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Oto-Manguean transfer. |
| tlp_Latn | Filomena Mata-Coahuitlan Totonac | 531 | 11.68 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Totonacan transfer. |
| tpl_Latn | Tlacoapa Me'phaa | 567 | 10.61 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Oto-Manguean transfer. |
| trq_Latn | San Martin Itunyoso Triqui | 485 | 9.50 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Oto-Manguean transfer. |
| vmc_Latn | Juxtlahuaca Mixtec | 539 | 10.03 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Mixtec transfer. |
| vmj_Latn | Ixtayutla Mixtec | 452 | 10.23 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Mixtec transfer. |
| vmm_Latn | Mitlatongo Mixtec | 983 | 10.31 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Mixtec transfer. |
| vmp_Latn | Soyaltepec Mazatec | 492 | 10.66 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Oto-Manguean transfer. |
| vmz_Latn | Mazatlan Mazatec | 446 | 10.16 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Oto-Manguean transfer. |
| xti_Latn | Sinicahua Mixtec | 886 | 9.99 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Mixtec transfer. |
| xtu_Latn | Cuyamecalco Mixtec | 565 | 10.07 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Mixtec transfer. |
| zpv_Latn | Chichicapan Zapotec | 453 | 9.91 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Zapotec transfer. |
| zpy_Latn | Mazaltepec Zapotec | 552 | 9.93 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Zapotec transfer. |
| ztg_Latn | Xanaguia Zapotec | 1,185 | 10.23 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Zapotec transfer. |
| ztn_Latn | Santa Catarina Albarradas Zapotec | 490 | 10.20 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Zapotec transfer. |
| ztp_Latn | Loxicha Zapotec | 630 | 10.34 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Zapotec transfer. |
| zts_Latn | Tilquiapan Zapotec | 585 | 10.02 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Zapotec transfer. |
| ztu_Latn | Güilá Zapotec | 692 | 10.10 | CC BY 4.0 / Meta Omnilingual ASR Corpus | S1/S2 | Direct Mexican Zapotec transfer. |

Subtotal: 20,751 rows and 367.466755 hours across 36 Latin
America-relevant configs. Durations are exact sums of the HF parquet
`duration` column over train/dev/test, read with DuckDB HTTP parquet scans.
Excluded false ISO matches from the first grep pass: `pip_Latn` is Pero and
`tpz_Latn` is Tinputz.

## Project Corpora And Benchmarks

| Dataset | Languages / region | Hours | License recorded | Source | Stage | Acquisition notes |
|---|---|---:|---|---|---|---|
| Huqariq | Southern Quechua, Central Quechua, Aymara, Shipibo-Konibo; Peru | 220.00 validated / 382.00 collected. Validated train/dev/test: Southern Quechua 144/18/18h, Central Quechua 16/2/2h, Aymara 12/1/1h, Shipibo 4/1/1h | GitHub app code MPL-2.0; paper says July 2021 corpus was currently private-license and interested users should contact authors; paper states future CC0/public-domain release goal | ACL Anthology: https://aclanthology.org/2022.lrec-1.537/ ; PDF: https://aclanthology.org/2022.lrec-1.537.pdf ; GitHub: https://github.com/rjzevallos/Huqariq | S2/S3 | Paper Table 3: Southern Quechua 480 volunteers / 340h total / 180h validated; Central Quechua 20 volunteers / 20h total / 20h validated; Aymara 8 volunteers / 15h total / 14h validated; Shipibo 2 volunteers / 7h total / 6h validated. Table 4 gives the train/dev/test hour splits above. App repo exposes code/docs but not a direct downloadable corpus artifact in this pass. |
| Mapuzugun to Spanish IWSLT 2026 | Mapudungun / Mapuzugun, Chile and Argentina | 130.00+; HF gated metadata exposes 49,704 rows: 41,092 train / 1,201 validation / 7,411 test | CC BY-NC-SA 3.0 gated terms on HF API/card; research/IWSLT shared-task use only | IWSLT: https://iwslt.org/2026/low-resource ; HF: https://huggingface.co/datasets/mengct00/Mapudungun_iwslt26 | S2/S3 | Dataset is public but gated, so file-level duration sums require accepting the gate/authentication. HF API exposes audio plus `arn`, `arn_clean`, and Spanish `spa` fields, 29.71GB download size, and 64.18GB expanded dataset size. Likely overlaps AVENUE; do not add to AVENUE total without manifest/file ID dedupe. |
| Mapudungun AVENUE corpus | Mapudungun / Mapuzugun, Chile and Argentina | 142.00 | CC BY-NC-SA 3.0 in GitHub `License.txt` | GitHub: https://github.com/mingjund/mapudungun-corpus ; ACL: https://aclanthology.org/2020.lrec-1.350/ ; arXiv: https://arxiv.org/abs/1912.01772 | S1/S2 | Public cleaned AVENUE corpus with raw audio download, transcriptions, Spanish translations, and train/dev/test splits. Likely the underlying source for the IWSLT Mapudungun task; do not add to IWSLT hours until manifests prove non-overlap. |
| Siminchik | Southern Quechua, Peru | 97.50 | Source/release terms need direct artifact check; IWSLT derived repos use CC BY-NC-ND 3.0 for audio | Zenodo: https://zenodo.org/records/3595354 ; paper PDF: https://lrec-conf.org/workshops/lrec2018/W14/pdf/4_W14.pdf | S2/S3 | Spontaneous conversations from radio programs, fully transcribed. IWSLT 2023/2024/2025/2026 Quechua repos expose translated and ASR subsets. |
| Lurin corpus | Southern Quechua, Peru | 83.30 | License/source terms to verify; paper says found at Llamacha Quechua resources | Interspeech paper: https://www.isca-archive.org/interspeech_2022/zevallos22_interspeech.pdf ; resources lead: https://github.com/Llamacha/quechua_resources | S3 | Read-speech corpus of ~8,000 sentences from lexicographic/literary sources; separate from Siminchik in papers. |
| IWSLT Quechua shared-task data | Quechua-Spanish speech translation; Siminchik/Huqariq/Collao access path | Repeated public repo subsets: 2.7056h transcripted Siminchik train+valid + 1.0417h test audio in 2023-2025; 2025/2026 add 8.0867h Huqariq-derived synthetic-translation audio; README external leads include 48-60h Siminchik ASR and Collao 15h15m | Audio recordings property of Siminchikkunarayku/Llamacha; READMEs state CC BY-NC-ND 3.0. Repo metadata license only appears for 2023 code as Apache-2.0, not the audio. | 2023: https://github.com/Llamacha/IWSLT2023_Quechua_data ; 2024: https://github.com/Llamacha/IWSLT2024_Quechua_data ; 2025: https://github.com/Llamacha/IWSLT2025_Quechua_data ; 2026: https://github.com/johneortega/IWSLT2026_Quechua_data | S2 | GitHub tree audit shows the 573 train and 125 validation WAV/text blobs repeat across repos and match the CS224S Quechua HF mirror pattern; do not count them on top of Siminchik/CS224S. 2023 has duplicated `all_files/` and `que_spa_clean/` audio by SHA. 2024 test has audio plus Spanish target text but no observed Quechua source transcript; 2026 has test text but no observed test WAVs. Summary artifact: `reports/iwslt_quechua_github_summary.tsv`. |
| Puno Quechua ASR resources | Puno Quechua `qxp`, Peru | 66.00 total; 36.00 manually transcribed/validated; 30.00 silver | Mozilla Data Collective / Common Voice datasets licensed CC0-1.0 per QuechuaBase repo | Paper: https://arxiv.org/abs/2605.28253 ; repo: https://github.com/QuechuaBase/asr-puno-quechua | S1/S2 | Scripted qxp overlaps Common Voice row above; spontaneous v3 adds 35.3h total, 5.18h validated, 30h silver. |
| Killkan | Kichwa, Ecuador | 3.8568 HF-derived ASR hours / 3,753 rows: train 3.0801h / 3,002 rows, valid 0.3895h / 375 rows, test 0.3873h / 376 rows. Paper says 4h. | CC BY 4.0 on HF and GitHub README; ACL paper page CC BY 4.0 | ACL: https://aclanthology.org/2024.lrec-main.852/ ; HF: https://huggingface.co/datasets/ctaguchi/killkan ; GitHub: https://github.com/ctaguchi/killkan | S1 | HF exposes ASR-ready MP3 audio plus `sentence`, with no missing sentence values in train/valid/test. GitHub source repo is richer: 8,356 files including 4,172 `.eaf`, 4,143 `.mp4`, 20 master `.mp3`, one CoNLL-U file, and scripts to segment ELAN and convert to UD-style annotation. Source is `Jaboneropak Ayllullaktapi` by Radialistas Apasionadas y Apasionados. Summary artifact: `reports/killkan_hf_github_summary.tsv`. |
| Quechua Collao speech corpus | Quechua Collao, Peru/Bolivia area | 15h15m15s / 12,420 WAV segments | Figshare data CC BY 4.0; Scientific Data paper CC BY 4.0; qccData baseline code GPL-3.0 | Figshare: https://doi.org/10.6084/m9.figshare.20292516.v4 ; Paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC9789950/ ; GitHub: https://github.com/qccData/qccCorpus | S2/S3 | Controlled acted emotion corpus with 7 speakers, 4 women and 3 men, age 24-49, recorded as mono 44kHz WAV. Figshare API exposes one 3,790,543,552-byte ZIP under CC BY 4.0. Paper says ZIP contains audio, `Data.csv` with `Audio`, `Emotion`, `Actor`, `File`, and `Duration (s)`, label CSVs for valence/arousal/dominance from four annotators, and the Quechua recording script. It is useful as read/acted speech and emotion transfer, not conversational ASR. Summary artifact: `reports/quechua_collao_figshare_summary.tsv`. |
| Guarani-Jopara HF text datasets | Guarani / Jopara text support | 0 speech hours; 51,971-52,002 text rows in visible public variants | Capibara mirror is Apache-2.0; rubuntu/Emilio variants have no clear API license; no audio modality | Capibara: https://huggingface.co/datasets/Capibara-LLM/dataset-guarani-jopara-v01 ; rubuntu: https://huggingface.co/datasets/rubuntu/dataset-guarani-jopara-v01 ; Emilio: https://huggingface.co/datasets/Emilio407/dataset-guarani-jopara-v01-cnv | S3 for text / S5 for speech | HF API now confirms Jopara text-only instruction/conversation datasets. Earlier search snippets suggested ~19.29h of speech, but this pass still did not find a direct public Jopara ASR/audio corpus. Keep the text rows for normalization and LM adaptation; do not count as speech. Summary artifact: `reports/aymara_guarani_mapuche_archive_followup_summary.tsv`. |
| IARPA Babel Guarani | Paraguayan Guarani telephone speech | ~198.00 | LDC/IARPA restricted | https://catalog.ldc.upenn.edu/LDC2019S08 | S3 | Conversational and scripted telephone speech with transcripts, collected in 2014-2015. Very high-value Guarani transfer if access exists. |
| Enenlhet ASR documentation corpus + HF feature derivatives | Enenlhet `enm`/`tmf`, Paraguayan Chaco | 6.3851h derived from public Wav2Vec2 feature sample counts; paper reports ~5h speech from ~10h timestamped/transcribed recordings and >120h raw archive | HF derivatives CC BY-NC 4.0; original AILLA/research archive access/public release to verify | ACL: https://aclanthology.org/2024.americasnlp-1.15/ ; Wav2Vec2 HF: https://huggingface.co/datasets/sjhuskey/enenlhet-wav2vec2-dataset ; Whisper HF: https://huggingface.co/datasets/sjhuskey/enenlhet-whisper-dataset | S2/S4 | The Wav2Vec2 derivative has 7,628 rows: train 6,865, validation 381, test 382. Dataset-server `input_values` lengths at 16 kHz imply 5.7643h train, 0.3057h validation, and 0.3150h test. The Whisper derivative has 3,393 rows of mel features and tokenized labels, but fixed feature statistics do not expose duration directly. Both are model-ready feature datasets, not raw transcript tables, so recover original audio/text for general preprocessing. Summary artifact: `reports/chaco_amazon_followup_leads_summary.tsv`. |
| Bribri oral corpus | Bribri, Costa Rica | ~1.13 | CC BY-NC-ND 4.0 | https://bribri.net/ | S3 | Public oral corpus with audio and transcripts; ASR use constrained by ND/NC terms, but user asked to record not filter. |
| Bribri/Cabecar Chibchan ASR | Bribri and Cabecar, Costa Rica | 3.2833h total reported: Bribri 143 minutes / 2.3833h and Cabecar 54 minutes / 0.9000h | Bribri described as open in the NAACL paper; Cabecar only partially available and future-release; source corpus terms still need audit | NAACL 2024 paper: https://aclanthology.org/2024.naacl-long.471.pdf ; Bribri tone ASR paper: https://aclanthology.org/2021.americasnlp-1.20.pdf | S3/S4 | NAACL 2024 reports Bribri from an online oral corpus plus Bribri book recordings: 28 speakers, 20,674 words, 2,653 utterances, three dialects. Cabecar comes from dictionary interviews: 13 speakers, 8,602 words, 594 utterances, Chirripo dialect. Related-language transfer improved Bribri, making this a direct low-resource transfer proof point. Summary artifact: `reports/central_america_chibchan_garifuna_leads_summary.tsv`. |
| AmericasNLP 2022 ASR/ST | Bribri-Spanish, Guarani-Spanish, Kotiria-Portuguese, Wa'ikhana-Portuguese, Quechua-Spanish | Official public TrainDev: 9.6234h transcribed from 5,849 TSV rows; 9.6377h if 12 unlisted wavs are also included. Public ASR test inputs: 5.3431h unlabeled from 3,573 wavs. Later paper setup reports ~36.65h after external data and augmentation. | Page does not state a reusable data license; competition/source restrictions apply. Later paper says some primary databases were restricted during the competition. | Page: https://turing.iimas.unam.mx/americasnlp/st.html ; data host: https://rcweb.dartmouth.edu/homes/f00458c/americasnlp2/ ; GitHub: https://github.com/AmericasNLP/americasnlp2022 ; test inputs: https://turing.iimas.unam.mx/americasnlp/TestInputs/download_test.html ; paper: https://arxiv.org/abs/2404.08368 | S1/S2 | Downloaded public TrainDev archives to `/tmp` and measured wav durations from RIFF chunks because Guarani headers expose a sentinel frame count. Train/dev rows and hours: Bribri 495/250 rows, 0.4848/0.1944h; Guarani 293/93, 0.3231/0.1227h; Kotiria 1,974/254, 2.6868/0.2984h plus 10 unlisted train wavs / 0.0125h; Quechua 573/250, 1.6715/2.0758h; Wa'ikhana 1,417/250, 1.5535/0.2123h plus 2 unlisted train wavs / 0.0018h. Test-input hours: Bribri 0.6989h, Guarani 0.2165h, Kotiria 1.2934h, Quechua 2.1632h, Wa'ikhana 0.9711h. |
| CMU Wilderness Latin America filtered subset | Bible.is languages across Mexico, Central America, Andes, Amazonia, Paraguay/Bolivia/Argentina/Chile | ~2,364.51 | Varies; Bible.is/source terms need verification | https://github.com/festvox/datasets-CMU_Wilderness | S2/S3 | README says aligned waveforms plus transcripts can be rebuilt for ASR; local audit found 111 likely Latin America Indigenous entries after name and geography filtering. |
| SIL Bloom Speech Latin America configs | Kaqchikel `cak`, Highland Oaxaca Chontal `chd`, Lowland Oaxaca Chontal `clo`, Western Juxtlahuaca Mixtec `jmx`, Q'eqchi' `kek`, Q'anjob'al `kjb`, Mam `mam`, K'iche' `quc`, Epera Pedea `tdc`, Tz'utujil `tzj`, Spanish `spa`, Portuguese `por` | Per-language hours gated; public split counts include cak 1,154 cuts, chd 305, clo 200, jmx 89, kek 1,915, kjb 911, mam 1,514, quc 1,677, tdc 19, tzj 41, spa 2,073, por 34 | Gated HF non-commercial access except portions labeled `cc-by-sa`; sample-level license field; card lists CC BY-NC 4.0, CC BY-SA 4.0, CC BY-NC-ND 4.0, plus one other license | https://huggingface.co/datasets/sil-ai/bloom-speech ; paper: https://aclanthology.org/2022.emnlp-main.590/ | S3 | Public card says the full Bloom Speech release has ASR/TTS data from 56 languages, audio+text fields, and sample-level license metadata; paper reports 428h total across 56 languages. Direct dataset-server/API file access is gated, so authenticate before duration sums. Summary artifact: `reports/latin_contact_and_bloom_leads_summary.tsv`. |
| OpenSLR SLR89 Yoloxochitl Mixtec | Yoloxochitl Mixtec `xty`, Guerrero, Mexico | 98.99h YMC-EXP expert ASR: 92.46h train / 4.01h validation / 2.52h test; +8.36h YMC-NT paired novice/expert correction | OpenSLR header CC BY-NC-SA 3.0; page text says CC BY-SA | https://www.openslr.org/89/ ; paper: https://ar5iv.labs.arxiv.org/html/2101.10877 | S1/S2 | Time-coded transcripts and train/dev/test manifest; high-value tonal Oto-Manguean corpus. Paper reports 505 expert-transcribed recordings from 34 speakers and 56,810 expert ASR utterances. YMC-NT adds 3.45h clean-dev, 3.31h clean-test, and 1.60h noise-test for novice-transcription correction, not ordinary ASR train data. |
| OpenSLR SLR92 Puebla Nahuatl | Sierra Norte / Nororiental Puebla Nahuatl, Mexico | 156.12h HPN-ASR: 123.67h train / 11.48h validation / 20.97h test; ST/MT subset 45.95h | OpenSLR header CC BY-NC-SA 3.0; paper/repo terms CC BY-NC-ND 3.0 | https://www.openslr.org/92/ ; paper: https://aclanthology.org/2021.americasnlp-1.7/ | S1/S2 | ELAN time-coded transcriptions plus Spanish translations. Paper table lists 120,980 ASR utterances and 37,981 ST/MT utterances; ST subset has 36.17h train, 3.13h validation, and 6.65h test. Use ASR and ST labels as overlapping views, not additive audio. |
| OpenSLR SLR107 Totonac Resources | Totonac, northern Puebla and adjacent Veracruz, Mexico | ~10.00h ASR corpus / 86 long recordings in paper; OpenSLR deposit PDF lists 9:05:16 narrative/conversation total, 7:03:57 transcribed Zongozotla as of Mar 2021, and 17:09:48 untranscribed ethnobotanical lead | OpenSLR header and PDF CC BY-NC-SA 3.0; page text says CC BY-SA | https://www.openslr.org/107/ ; paper: https://arxiv.org/abs/2204.02470 | S1/S2 | Sound files with transcription and speaker metadata. Paper reports official 70/8/8 train/validation/test recording split. Deposit PDF says only 87 Zongozotla files were transcribed at deposit time and remaining 18 narrative files were planned; keep the 17.16h ethnobotanical recordings as raw/untranscribed until transcripts are found. |
| Mayan Voice | Yucatec Maya `yua`, Yucatan/Campeche, Mexico | 4.36 from HF audio statistics / 2,535 utterances | CC BY-NC-SA 4.0; card says YouTube-derived material is included for educational/research fair-use and original audio rights remain with source channels | https://huggingface.co/datasets/mau-cr/mayan-voice | S1/S2 | Public ungated HF parquet, 503.13MB, single `train` split, 32 speakers, mono 16kHz audio, and orthographic Yucatec Maya transcripts. HF stats report 6.19819s mean duration, 0.61s min, 15.0s max, for 4.3646h derived total. Sources mix Campeche oral narratives, educational YouTube, and local recordings; no official eval split, so a proposed source-diverse speaker-heldout sketch is in `reports/mayan_voice_speaker_split_sketch.tsv` (train 1,973 rows, dev 256, test 306). |
| Mocho' fieldwork ASR subset | Mocho' Mayan `mhc`, Chiapas, Mexico | 4.21 cleaned / 7.26 archived in Field Matters setup; ELAR project page states broader target of 75h audio/video with 15h ELAN/FLEX annotation | ELAR collection online; direct file-level access tiers/consent still need audit | Field Matters 2025: https://aclanthology.org/2025.fieldmatters-1.3/ ; ELAR: https://www.elararchive.org/dk0463 | S3/S4 | Field Matters Table 2 reports 6 speakers, 2.0s average utterance length, and 29-character transcription inventory; Table 6 reports 7.26h archived and 4.21h cleaned after filtering. Existing inventory notes 1,825 total utterances and 1,170 kept after filtering, but this pass did not recover those hidden table columns from PDF text extraction. ELAR collection 0463 / grant IGS0301 is online, depositor Jaime Pérez González, location Mexico, landing handle `http://hdl.handle.net/2196/aabc9f00-66d3-4d97-8aa7-e72ec3a10d86`, citation handle `http://hdl.handle.net/2196/00-0000-0000-0010-7985-9`. Summary artifact: `reports/fieldmatters_mocho_upper_napo_summary.tsv`. |
| Shipibo-Konibo TTS corpus | Shipibo-Konibo `shp`, Peru | 4.6206 / 3,025 labeled clips | Dataset license not stated in paper/thesis/Drive warning page; PUCP item is openAccess; ACL paper page is CC BY 4.0 for the paper, not proof of corpus license | ACL: https://aclanthology.org/2025.americasnlp-1.1/ ; PUCP thesis: https://tesis.pucp.edu.pe/items/4872fc29-c95f-4035-b46f-2c9afd344577 ; corpus Drive: https://drive.google.com/file/d/1QpVnGTuXiSFM0T1M4u_mrjDonwKp_2aY/view?usp=sharing | S2/S3 | AmericasNLP 2025 and the PUCP thesis report a single native Shipibo-Konibo speaker, 3,025 sentences, and 4h37m14s of audio, trimmed/resampled to 22.05kHz after recording. Text sources are the Shipibo-Konibo translation of `El Principito` and Peruvian Ministry of Education bilingual materials. The public Drive warning exposes `SK001.zip` at 1.9G. Useful as read/TTS speech and likely ASR-supervised after manifest inspection, but dedupe against Huqariq Shipibo and CMU Wilderness/Bible.is Shipibo before adding as new audio. Summary artifact: `reports/shipibo_konibo_tts_summary.tsv`. |
| Juchitan Zapotec HF | Isthmus Zapotec / Juchitan Zapotec, Oaxaca, Mexico | 0.1545 unique transcripted hours / 110 WAVs: 100 train rows + 10 test rows | CC BY-NC-ND 4.0 | https://huggingface.co/datasets/ChiangLz/zapotecojuchitan | S2/S3 | HF repo has `train.csv` and `test.csv` with `path,sentence` transcripts, but the CSVs are Latin-1 rather than UTF-8 and need normalization. Full HF tree exposes 110 unique WAVs under `data/` plus an identical `data.data/` duplicate by LFS OID; do not double-count the duplicate copy. Duration is derived from WAV sizes assuming 44-byte headers and 16kHz mono 16-bit PCM: train 0.140477760h, test 0.014031823h. Summary artifact: `reports/juchitan_zapotec_hf_summary.tsv`. |
| Wayuunaiki / Wayuu HF seeds | Wayuunaiki / Wayuu `guc`, Colombia/Venezuela | 0.8766 measured public ASR rows: 0.7781h / 810 clips in `wayuu_CO_test` + 0.0985h / 17 clips in `palabrero-guc-draft`; train lead missing | `wayuu_CO_test` license `other`; `palabrero-guc-draft` no license declared; `training-guc` Apache-2.0 text-only | https://huggingface.co/datasets/orkidea/wayuu_CO_test ; https://huggingface.co/datasets/orkidea/palabrero-guc-draft | S2/S3 | Dataset-server statistics confirm audio+transcription fields with no transcription nulls for both public audio repos. `training-guc` exposes 1,831 text rows but a null audio column, and the `whisper-small-guc` model card references `orkidea/wayuu_CO_train`, which is currently inaccessible/missing through the HF dataset API. Likely scripture/provenance overlap with CMU Wilderness/MMS, so dedupe before additive counting. Summary artifact: `reports/arawakan_amazonian_archive_leads_summary.tsv`. |
| California Language Archive Ticuna leads | Ticuna `tca`, Cushillococha/Loreto Peru and related Amazonian materials | unknown hours; 302 item hits, 234 `has_audio=true` items, 2,453 summed assets across audio items | CLA terms: nonprofit educational, personal, or research use only; no commercial use or copying/distribution/display/transmission without legal authorization or written permission | https://cla.berkeley.edu/list/index.html?langid=1840=Ticuna | S3/S4 | CLA API search found Ticuna conversations, experiments, field materials, and elicitation/texts collections. Sampled online audio items include conversations between adults, task-oriented family talk, and Ticuna-only religious discourse; several descriptions explicitly point to transcription bundles for named WAV/MP4 files. Enumerate Box assets and align against transcription bundles before counting hours. Summary artifact: `reports/arawakan_amazonian_archive_leads_summary.tsv`. |
| Huni Kuin HF seed | Huni Kuin / Kaxinawa, likely Brazil/Peru Amazon | 0.2662h / 2 MP3 files; no transcript fields observed | HF license not declared | https://huggingface.co/datasets/yanpeba/hunin | S5 | HF repo has `rrr.zip` with two MP3 files and dataset-server exposes two rows with an audio feature only. Local ffprobe measured 489.469388s and 468.858776s, 958.328164s total. Useful as an audio-only LID/SSL/contact lead, not ASR-supervised data. Summary artifact: `reports/corapan_and_hunin_leads_summary.tsv`. |
| OpenSLR SLR147 Veracruz Orizaba Nahuatl | Orizaba Nahuatl `nlv`, Veracruz, Mexico | 119.45 raw hours | CC BY-SA 3.0 | https://www.openslr.org/147/ | S2/S3 | 657 files; initial deposit focuses on audio and metadata, with 10h hand ELAN transcription described as future enhancement. Use for SSL/adaptation until transcripts land. |
| OpenSLR SLR148 Tepetzintla Zacatlan Nahuatl | Zacatlan-Ahuacatlan-Tepetzintla Nahuatl `nhi`, Puebla, Mexico | 111.24 primary raw hours; up to ~114.26 including botany field recordings | CC BY-SA 3.0 | https://www.openslr.org/148/ | S2/S3 | 578 recordings; initial audio deposit, future 10h hand transcription and ASR transcriptions described. May overlap MDC Zacatlan audio. |
| HF mirror: OpenSLR SLR147 HQ Nahuatl | Orizaba Nahuatl `nlv`, Veracruz, Mexico | 119.45 raw hours / 656 HF rows | CC BY-SA 3.0 via OpenSLR README | https://huggingface.co/datasets/voice-biomarkers/openslr-147-hq-Nahuatl | S2 | 48kHz parquet mirror of SLR147 with ~52GB download size. Acquisition shortcut; not additive to SLR147. |
| HF mirror: OpenSLR SLR148 HQ Nahuatl | Zacatlan-Ahuacatlan-Tepetzintla Nahuatl `nhi`, Puebla, Mexico | SLR148 mirror; exact HF card missing | Same as SLR148 until verified | https://huggingface.co/datasets/voice-biomarkers/openslr-148-hq-Nahuatl | S3 | HF repo appears to hold a ~47GB mirror but lacks a dataset card; use only as acquisition shortcut after checksums/provenance review. |
| MDC Zacatlan Tepetzintla Nahuatl Audio | Western Sierra Puebla Nahuatl `nhi`, Puebla, Mexico | 114.25 audio hours / 578 recordings; current separate transcription package covers 13.30h | CC-BY-ND-4.0; derivative works require express consent of Jonathan Amith | https://mozilladatacollective.com/datasets/cmlcqxjwl01t8mm07wz7c08bz | S2/S3 | Released 2026-02-07 as `zacatl-n-tepetzintla-nahuatl-audio-f7c7ae62.tar.gz` (50.19GB), WAV, task ASR. Audio page reports 31 speakers from Zacatlan and Tepetzintla communities, with 13h18m in 55 files published separately as transcriptions and future ASR-assisted human correction planned for all 114.25h. Likely overlaps OpenSLR SLR148; keep acquisition path but dedupe by filename/speaker/date. Summary artifact: `reports/mdc_nahuatl_2026_summary.tsv`. |
| MDC Zacatlan Tepetzintla Nahuatl ASR | Western Sierra Puebla Nahuatl `nhi`, Puebla, Mexico | ~14.00 ASR-ready derivative | CC-BY-ND-4.0; derivative distributed with permission and same terms as source material | https://mozilladatacollective.com/datasets/cmls27zfd0043ma07mxvsz8zg | S1/S2 | Released 2026-02-18 as `zacatl-n-tepetzintla-nahuatl-asr-dataset-f5e3fc35.tar.gz` (789.98MB), FLAC+TSV, formatted like Mozilla Common Voice Scripted Speech. It segments full-length stereo audio by transcription timestamps, separates speaker channels where appropriate, includes raw and optional normalized text, and provides train/dev/test TSVs with no speaker overlap (train 28 speakers, dev 4, test 5). Treat as an acquisition/training view of the 13h18m transcription source, not additive audio. Summary artifact: `reports/mdc_mexico_guatemala_small_corpora_summary.tsv`. |
| MDC Zacatlan Transcriptions | Western Sierra Puebla Nahuatl `nhi`, Puebla, Mexico | 13.30 transcripted hours / 55 TRS files | CC-BY-ND-4.0; derivative works of both audio and transcriptions require express consent of Jonathan Amith | https://mozilladatacollective.com/datasets/cmlct0jzu01s4nv07023lv3m3 | S1/S2 | Released 2026-02-07 as `zacatl-n-tepetzintla-nahuatl-transcripti-6fdb6e0a.tar.gz` (320.28KB), Transcriber XML. Pair with the Zacatlan/Tepetzintla audio deposit. Page says 55 of 308 recordings, while the audio page says 578 recordings; reconcile this count during manifest audit. Summary artifact: `reports/mdc_nahuatl_2026_summary.tsv`. |
| MDC Tequila-Zongolica Nahuatl | Orizaba-Zongolica Nahuatl `nlv` / Glottocode `oriz1235`, Veracruz, Mexico | 122.0439 audio hours (`122:02:38`) | CC-BY-ND-4.0; derivative works require express consent of Jonathan Amith | https://mozilladatacollective.com/datasets/cmpo51atc000mnu07idjb21pw | S2/S3 | Released 2026-05-27 as `tequila-zongolica-nahuatl-audio-b0ce0a65.tar.gz` (52.63GB), WAV, task ASR. MDC page says the corpus is intended for speech/language technologies and citation describes spoken Nahuatl from Atlahuilco, Rafael Delgado, Tequila, and Zongolica with transcriptions, translations, and annotations. Need download/manifest audit to confirm whether all 122.04h are transcript-aligned. Summary artifact: `reports/mdc_nahuatl_2026_summary.tsv`. |
| MDC Tetelancingo Nahuatl | Western Sierra Puebla Nahuatl `nhi`, Puebla, Mexico | 3.40 transcripted hours / 2,681 sentences | CC-BY-NC-4.0; voice cloning/voice imitation forbidden | https://mozilladatacollective.com/datasets/cmhkl8z2a007rnr07p9bm5kmz ; paper: https://aclanthology.org/2025.naacl-long.181/ ; GitHub: https://github.com/Lguyogiro/nahuatl-tetelahtzincocah | S1/S2 | Released 2025-11-04 as `tetelancingo-nahuatl-4dd81077.tar.gz` (952.98MB), WAV+TSV. NAACL paper reports 3h24m from 5 speakers and 2,681 timestamped sentences; labels include original transcription, normalized San Miguel Tenango orthography, Spanish translation, and word-level language tags. ASR setup uses about 3h train / 0.5h eval. Summary artifact: `reports/mdc_nahuatl_2026_summary.tsv`. |
| MDC Otomi/Hnahnu TTS Voz Masculina | Hnahnu/Otomi, Valle del Mezquital, Hidalgo, Mexico | 4.50 aligned read-speech hours | CC-BY-SA-4.0 | https://mozilladatacollective.com/datasets/cmo0cro1g00hlmr07oichasyk | S2 | Released 2026-04-15 as `otom-h-h-u-tts-voz-masculina-e36eadde.tar.gz` (119.54MB), MP3+TXT+TSV. MDC page says 4.5h read speech aligned with text from one book, intended for synthetic voice/TTS systems. Need download to verify ISO code, segmentation, speaker metadata, and exact duration. Summary artifact: `reports/mdc_mexico_guatemala_small_corpora_summary.tsv`. |
| MDC Trabajo de Campo - Huave | San Mateo del Mar Huave / Ombeayiuts `huv`, Oaxaca, Mexico | 0.315 transcripted hours / 19.90 total hours; 19.58 raw hours | CC-BY-4.0; download condition says do not determine speaker identity | https://mozilladatacollective.com/datasets/cmll3ucql00mfmn07x1oeiygu ; Apertium: https://github.com/apertium/apertium-huv/ ; ComputEL paper: https://aclanthology.org/2023.computel-1.5/ | S2/S3 | Released 2026-02-13 as `trabajo-de-campo-huave-6b3677c0.tar.gz` (538.25MB), MP3+TSV. Page reports 18.9 minutes labeled/transcribed audio, 1175 minutes raw audio, and 1194 minutes total. TSV has audio IDs/path/metadata; some rows have translations and POS tags. Raw audio includes word lists, narratives, elicitations, and transcribed/translated files. Summary artifact: `reports/mdc_mexico_guatemala_small_corpora_summary.tsv`. |
| MDC Archivo GELED: Cuicatec audio sample | Cuicatec, mostly central Cuicatec / likely `cux`, Oaxaca, Mexico | 3.00 phonetically transcribed hours | CC-BY-NC-SA-4.0; request access; non-community technology developers should contact creators; commercial/privacy/autonomy-harming use forbidden | https://mozilladatacollective.com/datasets/cmo29qkrl00g5o207hash6gk2 | S2/S3 | Released 2026-04-17 as `archivo-geled-muestra-general-de-audios-5f021a04.tar.gz` (819.45MB), WAV+TSV. GELED/UNAM sample from Oaxaca's Canada region, covering central Cuicatec communities San Juan Tepeuxila, Santos Reyes Papalo, San Lorenzo Papalo, plus northern San Andres Teotilalpam and eastern Colonia Constitucion. Transcriptions are narrow phonetic PRAAT-derived segments, mainly words/phrases/some sentences; future versions may add orthographic/phonemic normalization and more processed hours. Summary artifact: `reports/mdc_mexico_guatemala_small_corpora_summary.tsv`. |
| MDC Cuentos en K'iche' leidos en voz alta | K'iche' / Quiche, Guatemala | 1.85 / 726 sentences / 8,283 words | CC-BY-SA-4.0 | https://mozilladatacollective.com/datasets/cmm3j5gyb00l9nt073masycl3 | S2 | Released 2026-02-26 as `cuentos-en-k-iche-le-dos-en-voz-alta-c0115cd8.tar.gz` (152.62MB), MP3+TSV. Guatemala CNB read-story collection with one audio per story; TSV columns include `audio_id`, `audio_file`, `duracion_ms`, `titulo_cuento`, and `transcripcion`. Page notes audio is not sentence-segmented, so segment before utterance-level ASR. Summary artifact: `reports/mdc_mexico_guatemala_small_corpora_summary.tsv`. |
| MDC Cuentos en Mam leidos en voz alta | Mam, Guatemala | 1.3833 / 40 stories / 958 sentences / 7,441 words | CC-BY-SA-4.0 | https://mozilladatacollective.com/datasets/cmm3oy19w004umh071icuxao8 | S2 | Released 2026-02-26 as `cuentos-en-mam-le-dos-en-voz-alta-f3ad8ae1.tar.gz` (110.28MB), MP3+TSV. Guatemala CNB read-story collection with one audio per story; TSV columns include `audio_id`, `audio_file`, `duracion_ms`, `titulo_cuento`, and `transcripcion`. Page notes audio is not sentence-segmented. Summary artifact: `reports/mdc_mexico_guatemala_small_corpora_summary.tsv`. |
| LDC Ethnobotanical Research and Language Documentation of Nahuatl | Highland Puebla Nahuatl, Mexico | ~190.00 field-recording hours | LDC paid/restricted | https://catalog.ldc.upenn.edu/LDC2021S06 | S3 | Audio/video, partial Nahuatl and Spanish transcripts, dictionary, ethnobotanical data, and speaker metadata. Likely related to SLR92 lineage; dedupe carefully. |
| Quechua AudioSet HF | Quechua, likely Peru/Bolivia varieties | 22.9508 currently indexed text-bearing hours / 220 rows; README/card says 500 rows / 10.15GB download | HF license not declared | https://huggingface.co/datasets/Zeal-Nir/quechua-audioset-4GB | S3 | Audio+text parquet dataset. Duration computed from current HF dataset-server `audios` mean; row count differs from README/card metadata and statistics are marked partial, so inspect files and provenance before adding to clean total. Summary artifact: `reports/quechua_hf_leads_summary.tsv`. |
| CS224S Quechua Project HF | Quechua | 2.7056 transcripted train+validation hours / 698 labeled rows; +1.0417h unlabeled test audio / 125 rows | HF license not declared | https://huggingface.co/datasets/cportoca/CS224S_Quechua_Project | S2/S3 | Audio, duration, offset, speaker_id, sentence fields across train/validation/test. Dataset-server statistics show train 573 rows / 1.6715h and validation 125 rows / 1.0342h with sentences present, but test has sentence nan_count=125 / nan_proportion=1.0, so test is not supervised ASR unless labels are recovered. Likely class-project derivative; inspect source and overlap before additive use. Summary artifact: `reports/quechua_hf_leads_summary.tsv`. |
| CS224S Quechua emotion HF | Quechua Collao / emotion mirror-like HF derivative | 15.2401 transcripted/emotion hours / 12,420 rows | HF license not declared; likely source corpus is Figshare CC BY 4.0 Quechua Collao | https://huggingface.co/datasets/cportoca/CS224S_Quechua_Project_emotion_dataset | S2/S3 | Includes emotion, speaker, sentence, translation, and audio. Duration computed from HF `audio` stats because the `duration` field is a string. Row count and task match Quechua Collao exactly, so treat as an acquisition/mirror path for the Figshare corpus, not additive new audio. Summary artifacts: `reports/quechua_hf_leads_summary.tsv` and `reports/quechua_collao_figshare_summary.tsv`. |
| Cuzco Quechua Bible Audio HF | Cuzco Quechua | 9.5354 transcripted scripture hours / 159 rows | HF license not declared | https://huggingface.co/datasets/pollitoconpapass/quechua-cuzco-bible-audio-dataset | S3 | Audio+text scripture-domain dataset. Treat as small CMU-Wilderness/Bible.is/MMS-like transfer, not target-domain ASR, and dedupe against scripture reservoirs before adding. Summary artifact: `reports/quechua_hf_leads_summary.tsv`. |
| Quechua Ocongate Speech Dataset | Quechua Ocongate / Chanka labels, Peru | 0.0052h / 4 WAV rows, but no transcript text visible | CC BY 4.0 | https://huggingface.co/datasets/LuiyiA/quechua_ocongate_speech | S5 | HF repo has train/test metadata with two rows each and no README. Dataset-server schema exposes `audio,label` only; train labels are null and test labels are class labels, not transcripts. Do not count as ASR hours, but keep as a contact/collection seed. Summary artifact: `reports/quechua_hf_leads_summary.tsv`. |
| Quechua Chanka Speech HF empty lead | Quechua Chanka | 0; HF dataset-server reports empty dataset | HF license not declared | https://huggingface.co/datasets/LuiyiA/quechua_chanka_speech | S5 | Public HF repo updated 2025-10-21, but the tree currently contains only `.gitattributes` and dataset-server returns `The dataset is empty.` Keep only as a false/contact lead. Summary artifact: `reports/corapan_and_hunin_leads_summary.tsv`. |
| Upper Napo Kichwa fieldwork ASR subset | Upper Napo Kichwa `quw`, Ecuador | 6.97 cleaned / 13.19 archived in Field Matters setup | ELAR collection online; direct file-level access tiers/consent still need audit | Field Matters 2025: https://aclanthology.org/2025.fieldmatters-1.3/ ; ELAR handle: http://hdl.handle.net/2196/00-0000-0000-000C-F5FB-A | S3/S4 | Field Matters Table 2 reports 16 speakers, 3.79s average utterance length, and 33-character transcription inventory; Table 6 reports 13.19h archived and 6.97h cleaned. Existing inventory notes 2,257 total utterances and 1,793 kept after filtering, but this pass did not recover those hidden table columns from PDF text extraction. ELAR metadata resolves to `tenakichwa-grzech-0312`, title "Upper Napo Kichwa: documentation of language and culture", depositor Karolina Grzech, project IGS0166, location Nuevo Paraiso, Ecuador. Summary artifact: `reports/fieldmatters_mocho_upper_napo_summary.tsv`. |
| Radio Haiti-Inter Haitian Creole | Haitian Creole, Haiti | Public sample: 49h15m VAD / 59h27m raw, train/val/test VAD 40h54m / 3h24m / 4h56m. Full Kreyòl corpus: 1,165h17m VAD / 1,377h32m raw from 3,054 recordings. Wider Duke archive: ~2,400h raw spoken content from 5,000+ recordings. | License conflict to preserve: Zenodo API metadata says CC BY 4.0; paper says Duke recordings are CC BY-NC-SA 4.0 and annotations are distributed under the same license. Duke archive is open for research, with digital access through Duke repository. | HAL: https://hal.science/hal-05628085v1 ; Zenodo: https://doi.org/10.5281/zenodo.17818122 ; Duke digital archive: https://repository.duke.edu/dc/radiohaiti ; Duke collection guide: https://archives.lib.duke.edu/catalog/radiohaiti | S1/S2 for public sample; S3/S4 for full/raw archive | Zenodo files: `recordings.zip` 6.02GB, `transcriptions.zip` 34.30MB, `eaf.zip` 108.82MB. Downloaded `transcriptions.zip` to `/tmp` and found 219 CSV/JSON pairs, 47,185 utterance rows, fields `hypothesis`, `ctc_score`, `confidence`, `recording_id`, `segment_start`, `segment_end`, `speaker`; raw segment-span sum is 49.9797h before overlap adjustment. Paper table reports public sample 217 recordings / 223 speakers and overlap duration 7m12s; use paper's 49h15m VAD as the official public ASR-ready count. Derived split summary: `reports/radio_haiti_inter_sample_summary.tsv`. Duke page exposes 5,314 online components and language facets: Haitian Creole 4,284, French 2,097, English 91, Spanish 63. |
| CMU Haitian Creole Speech | Haitian Creole, Haiti | <20.00 transcribed read speech | Freely accessible lead; exact terms to verify | https://www.speech.cs.cmu.edu/haitian/ | S2/S3 | Known Haiti-CMU read-speech corpus, mainly Bible sections. Lower domain value than Radio Haiti-Inter but useful for ASR bootstrapping. |
| CMU Haitian Creole Speech HF mirror | Haitian Creole, Haiti | 17.37 / 6,385 examples | MIT-style permission text on HF card | https://huggingface.co/datasets/jsbeaudry/cmu_haitian_creole_speech | S2 | Public HF parquet mirror of CMU Haitian Creole with audio, text, normalized_text, speaker_id, gender, and 16kHz audio. Download size ~1.98GB; likely the same corpus as the CMU row above, so not additive. |
| Zilora Haitian Creole Natural Speech Corpus | Haitian Creole, Haiti/diaspora | 0.049h currently published / 30 MP3 rows | MIT on HF card | https://huggingface.co/datasets/ZiloraSystems/zilora-haitian-creole-speech | S5 | New 2026 HF lead whose public repo currently exposes only 30 audiofolder rows, 30 MP3s, one speaker (`sp_001`), and 2.57MB of parquet/original files. HF stats report 5.93676s mean duration, 4.12735s min, 9.03837s max, dialect labels Pòtoprens 20 / Okap 10, and code-switch labels fr 4 / en 3 / none 23. Treat as a provenance/contact seed, not a countable training source yet; summary artifact: `reports/zilora_haitian_creole_sample_summary.tsv`. |
| IARPA Babel Haitian Creole | Haitian Creole telephone speech | ~203.00 | Proprietary/restricted Babel terms | ComputEL paper lead: https://aclanthology.org/2025.computel-main.5/ | S3 | Conversational and scripted telephone speech. Restricted, but important if institutional access exists. |
| DataoceanAI Haitian Creole mobile conversation | Haitian Creole, Haiti/diaspora likely | 106.10 | Commercial terms | https://dataoceanai.com/datasets/asr/haitian-creole-speech-recognition-corpus-conversation/ | S3 | King-ASR-968; 106 speakers, 16kHz/16bit mobile quiet office/home free-dialogue/call-center speech, 95% word accuracy. Paid catalog row; dedupe against any Babel-derived or vendor-syndicated Haitian Creole packages before counting. |
| DataoceanAI Haiti French mobile ASR | Haiti French | 5.60 | Commercial terms | https://dataoceanai.com/datasets/asr/haiti-french-speech-recognition-corpus-mobile/ | S3 | King-ASR-763-4; 10 speakers, 16kHz/16bit mobile quiet-office recordings, 95% sentence accuracy. Small but useful for Haiti French/Haitian Creole code-switch and Caribbean-accent transfer. |
| Common Voice v26 Haitian Creole | Haitian Creole `ht` | 0.04 validated / 0.04 total | CC0 / Common Voice | Common Voice v26 metadata | S1-small | Only 30 clips / 3 users; use as a seed/eval sanity check, not training data. |

## CMU Wilderness Latin America Filter

This is the largest new expansion target from this pass. CMU Wilderness provides
indices to rebuild aligned sentence-length audio and transcriptions mined from
Bible.is. The repository README says each language averages around 20 hours and
that ASR-ready punctuation-free transcripts can be generated from the aligned
data. The audit below filtered `LangList.txt` for relevant names/codes and
Americas coordinates. It will include duplicate varieties and scripture-domain
speech, so it should be treated as high-volume transfer data rather than clean
target-domain ASR.

| Family / cluster | Approx h |
|---|---:|
| Mayan | 620.25 |
| Quechua / Quichua | 550.64 |
| Other Latin America Indigenous | 300.58 |
| Nahuatl | 271.65 |
| Mixtec | 248.28 |
| Chinantec | 56.14 |
| Kuna / Guna | 52.93 |
| Totonac | 52.86 |
| Guarani | 51.17 |
| Cora | 50.50 |
| Tucano / Tukano | 41.89 |
| Aymara | 34.93 |
| Mazatec | 32.70 |

Top CMU Wilderness entries by aligned duration:

| ID | ISO | Name | Duration | Hours |
|---|---|---|---:|---:|
| POBWYI | poh | Poqomchi Occidental | 39:45:16 | 39.75 |
| AZZTBL | azz | Nahuatl, Highland Puebla | 36:43:32 | 36.73 |
| QUPTBL | qup | Quechua, Southern Pastaza | 35:55:09 | 35.92 |
| TOSTBL | tos | Totonaco de la Sierra | 32:57:15 | 32.95 |
| ACUTBL | acu | Achuar-Shiwiar | 32:42:58 | 32.72 |
| CAAWBT | caa | Chorti | 31:51:53 | 31.86 |
| XTDTBL | xtd | Mixtec Diuxi-Tilantongo | 30:30:37 | 30.51 |
| QVSTBL | qvs | Quechua, San Martin | 30:05:49 | 30.10 |
| COKWBT | cok | Cora, Santa Teresa | 29:25:55 | 29.43 |
| MVJWBT | mam | Mam, Todos Santos | 29:00:53 | 29.01 |
| NCJTBL | ncj | Nahuatl Norte Puebla | 28:46:07 | 28.77 |
| NHETBL | nhe | Nahuatl Huasteca, Eastern | 27:56:06 | 27.93 |
| CA1WBT | cak | Cakchiquel, South Central | 27:50:24 | 27.84 |
| QUFLLB | quf | Quechua, Lambayeque | 27:46:09 | 27.77 |
| QUHRBV | quh | Quechua, South Bolivian | 27:40:41 | 27.68 |
| SHPTBL | shp | Shipibo | 27:06:01 | 27.10 |
| MITTBL | mit | Mixteco del Sur de Puebla | 27:02:47 | 27.05 |
| KVNWBT | kvn | Kuna Border | 27:02:29 | 27.04 |
| CK1WBT | cak | Cakchiquel Santo Domingo Xenacoj | 26:40:16 | 26.67 |
| MOPWBT | mop | Maya, Mopan | 26:21:28 | 26.36 |

## Spanish And Portuguese Backbone

These should not replace Indigenous data, but they are essential for acoustic
robustness, accent transfer, bilingual/code-switching behavior, and bootstrapping
forced alignment.

| Dataset | Language / region | Hours | License recorded | Source | Stage | Notes |
|---|---|---:|---|---|---|---|
| Common Voice v26 Spanish | Spanish, including many Mexican and Latin American accent labels | 595.45 validated / 2,278.66 total | CC0 | Common Voice; metadata parsed locally | S1 | Accent counts include a large Mexican subset in CV Spanish metadata. |
| Spanish CV17 `other` automatically verified | Spanish Common Voice `other` split; mixed accents including Latin America | 784.83 weak-validated | HF card CC BY 4.0; source audio from Common Voice v17 | HF: https://huggingface.co/datasets/projecte-aina/cv17_es_other_automatically_verified ; paper: https://dspace.ut.ee/server/api/core/bitstreams/918ec35c-a079-4258-b20d-07275ea28ae4/content | S2/S3 | 581,680 files from Common Voice 17.0 `other`, accepted by Whisper-large exact prompt match. This upgrades otherwise unvalidated CV Spanish into a weak ASR tier, but it is not new audio and not human-reviewed. |
| Common Voice Spontaneous Speech 3.0 Spanish | Spanish spontaneous responses | 0.03 validated / 0.63 total | CC0-1.0 | MDC: https://mozilladatacollective.com/datasets/cmmysoeaj00g4mf074e6j5cw5 ; metadata: https://github.com/common-voice/cv-dataset/blob/main/datasets/spontaneous-speech/sps-corpus-3.0-2026-03-09.json | S1/S2 | Tiny but clean spontaneous Spanish lead: 332 clips, 12 users, 14 validated transcriptions. Keep separate from scripted CV Spanish and CV17 weak validation. |
| Common Voice v26 Portuguese | Portuguese, likely mixed pt-BR/pt-PT depending metadata | 188.02 validated / 229.32 total | CC0 | Common Voice; metadata parsed locally | S1 | Useful but should be split/audited for Brazilian Portuguese. |
| CoVoST 2 Spanish-English / Portuguese-English | Spanish 143:03:25 / 105,460 clips; Portuguese 17:42:24 / 16,502 clips | CC BY-NC 4.0 on MDC pages; HF tag CC BY-NC 4.0 | MDC Spanish: https://mozilladatacollective.com/datasets/cmp704ive02qymp075orb8ok4 ; MDC Portuguese: https://mozilladatacollective.com/datasets/cmp72jw8l02sgo007cvzf77lu ; HF: https://huggingface.co/datasets/facebook/covost2 ; GitHub: https://github.com/facebookresearch/covost | S2/S3 | Common Voice v4-derived ST corpus with source transcripts and English translations. Non-additive to Common Voice audio, but useful for multitask ASR/ST and translation-aligned evaluation. |
| WorldSpeech Latin American Spanish + pt-BR | Argentina, Chile, Colombia, Mexico, Peru, Puerto Rico, Paraguay, Uruguay Spanish; Brazilian Portuguese | 6,457.70 total: 4,694.20 Latin American Spanish + 1,763.50 Brazilian Portuguese | HF dataset license CC BY-NC 4.0; individual source licenses apply per config, mostly parliamentary proceedings/public records for these rows | https://huggingface.co/datasets/disco-eth/WorldSpeech ; arXiv: https://arxiv.org/abs/2605.09167 | S1/S2 | Public ungated HF dataset released 2026-05-18. Card says 65,072h total across 127 language-region variants, rows contain 24kHz speech, human transcripts, aligned ASR transcripts, CER, WADA-SNR, DNSMOS-P.835 scores, source URLs, timestamps, country and language tags, with train/test splits. Latin America rows: es_ar 251.7h, es_cl 1,740.5h, es_co 156.8h, es_mx 901.6h, es_pe 387.4h, es_pr 228.6h, es_py 133.2h, es_uy 894.4h, pt_br 1,763.5h. Summary artifact: `reports/worldspeech_latin_america_summary.tsv`. |
| Speech Wikimedia | Spanish/Portuguese ASR plus English-audio ST into Spanish/Portuguese | 7.529304 direct es/pt ASR hours; 98.068483 English-audio ST hours into es/pt | Dataset licensed CC-BY-SA 4.0; source data is public domain, CC-BY, or CC-BY-SA with attribution metadata | HF: https://huggingface.co/datasets/MLCommons/speech-wikimedia ; paper: https://arxiv.org/abs/2308.15710 ; Factored page: https://www.factored.ai/publications/multilingual-speech-dataset-77-languages | S1/S2/S3 | Public ungated Wikimedia Commons corpus. Paper reports 1,780h total across 77 languages, but Spanish and Portuguese same-language ASR rows are only 6.184720h and 1.344584h. English-audio ST pairs add 67.115705h to Spanish and 30.952778h to Portuguese; useful for multitask ST/MT, not Spanish/Portuguese speech-accent hours. Summary artifact: `reports/speech_wikimedia_summary.tsv`. |
| CORAA ASR v1.1 | Brazilian Portuguese | 290.77 | Repo/data license to verify; public dataset | https://github.com/nilc-nlp/CORAA | S1/S2 | 400k+ segmented audios, spontaneous and prepared speech from five corpora. |
| NURC-SP Audio Corpus | Brazilian Portuguese, Sao Paulo/Paulistano accent | 239.30 | License to verify; GitHub/HF public release | GitHub: https://github.com/nilc-nlp/nurc-sp-audio-corpus ; HF: https://huggingface.co/datasets/nilc-nlp/CORAA-NURC-SP-Audio-Corpus | S1/S2 | 401 speakers and 170k+ segmented audios; spontaneous speech. Likely additive to CORAA v1.1 because CORAA used NURC-Recife rather than NURC-SP. |
| MuPe Life Stories / CORAA-MUPE-ASR | Brazilian Portuguese spontaneous life-story interviews | 365.00 | HF card has no explicit license tag; paper/README say publicly available; exact reuse license still to verify | ACL: https://aclanthology.org/2025.coling-main.407/ ; HF: https://huggingface.co/datasets/nilc-nlp/CORAA-MUPE-ASR ; GitHub: https://github.com/nilc-nlp/coling-mupe-asr ; TaRSila: https://sites.google.com/view/tarsila-c4ai/coraa-versions | S2 | Direct ungated HF acquisition path now found. HF exposes 317,743 rows and 19 metadata columns across train/validation/test: train 276,881, validation 9,894, test 30,968; 41.83GB download size, 42.18GB dataset size, 74 train shards, 3 validation shards, 8 test shards. Includes 16kHz audio, `duration`, timestamps, normalized/original text, speaker metadata, age, education, birth state/country, racial category, and audio-quality labels. TaRSila says 289 MuPe life stories / 365 valid hours were processed/anonymized, WhisperX large-v2 transcripts were revised by ten students, and diarization labels were evaluated by two trained students. Derived summary: `reports/mupe_hf_manifest_summary.tsv`. |
| Roda Viva transcribed interviews | Brazilian Portuguese TV interviews | 713 transcript documents / 556,671 V0.1 sentences; 364 interviews with video; 308 PT-BR video interviews with 446h18m49s in Table 4 | Portal/source terms still to verify; ACL paper page is CC BY 4.0, but that does not establish video or portal transcript reuse rights | Portal: https://rodaviva.fapesp.br/ ; PROPOR paper: https://aclanthology.org/2024.propor-2.22/ | S3/S4 | Public portal has complete interview transcriptions from January 1986 to July 2009. The PROPOR paper says the corpus is currently text-only and future versions will include audio/videos; it identifies videos via YouTube and the show website. Use as an alignable BP reservoir after media extraction and transcript cleaning. Table 4 gives all-language video duration 522h06m46s and PT-BR duration 446h18m49s; nearby prose says 466h, so the exact table value is recorded until resolved. Summary artifact: `reports/roda_viva_boundaries_summary.tsv`. |
| TaRSila raw BP speech collection | Brazilian Portuguese raw audio: ALIP, C-Oral, SP2010, NURC-Recife, NURC-SP, Programa Certas Palavras | ~800.00 raw / 31,694,742,226 bytes across 16 Zenodo tarballs | CC BY 4.0; Zenodo access right open; raw MP3 audio without transcriptions | https://zenodo.org/records/6794924 | S3/S4 | SSL reservoir. Zenodo description says these are the original raw audios used for transformer pretraining and explicitly published without transcriptions. Overlaps CORAA, NURC-SP, C-ORAL, and other TaRSila/CORAA lineage corpora; do not add to supervised total without transcript alignment and dedupe. File/checksum manifest: `reports/tarsila_raw_bp_zenodo_file_manifest.tsv`. |
| ASR-BPCSC | Brazilian Portuguese conversational speech | 10.00 | CC BY-NC-ND 4.0 per MagicHub page | https://magichub.com/datasets/brazilian-portuguese-conversational-speech-corpus/ | S1/S2 | 30 conversations between five speaker pairs. |
| MagicHub ASR-SBPSC Brazilian Portuguese scripted | Brazilian Portuguese scripted speech | 396.00 | Proprietary / MagicHub commercial terms | https://magichub.com/datasets/brazilian-portuguese-scripted-speech-corpus/ | S3 | MDT-ASR-E085; daily-use sentences, news, commands, wake words, keyword spotting, and digit strings from 500 speakers. Paid/catalog row; dedupe against any MagicData/Dataocean syndicated listings. |
| DataoceanAI Brazilian Portuguese mobile ASR | Brazilian Portuguese, Brazil | 2,321.00 | Commercial terms | https://dataoceanai.com/datasets/asr/brazilian-portuguese-speech-recognition-corpus-mobile/ | S3 | King-ASR-816; 2,006 speakers, 16kHz/16bit mobile recordings in quiet office, sentence accuracy 95%. Huge paid pt-BR backbone if purchasable. |
| DataoceanAI Brazilian Portuguese conversational mobile | Brazilian Portuguese, Brazil | 427.70 | Commercial terms | https://dataoceanai.com/datasets/asr/brazilian-portuguese-conversational-speech-recognition-corpus-mobile/ | S3 | King-ASR-634; 198 speakers, 16kHz/16bit mobile in quiet office/home, word accuracy 95%. Catalog row; possible vendor overlap with other Dataocean/Nexdata pt-BR conversation products. |
| DataoceanAI Brazilian Portuguese desktop ASR | Brazilian Portuguese, Brazil | 223.70 | Commercial terms | https://dataoceanai.com/datasets/asr/brazilian-portuguese-speech-recognition-corpus-desktop-2/ | S3 | King-ASR-207; 200 speakers, 44.1kHz desktop quiet-office recordings, sentence accuracy 95%. |
| DataoceanAI Brazilian Portuguese telephone conversation | Brazilian Portuguese, Brazil | 217.30 | Commercial terms | https://dataoceanai.com/datasets/asr/brazilian-portuguese-conversational-speech-recognition-corpus-telephone/ | S3 | King-ASR-331; 200 speakers, 8kHz telephone in quiet office/home, word accuracy 95%. |
| DataoceanAI Brazilian Portuguese mobile noisy ASR | Brazilian Portuguese, Brazil | 174.07 | Commercial terms | https://dataoceanai.com/datasets/asr/brazilian-portuguese-speech-recognition-corpus-mobile-2/ | S3 | King-ASR-154; 301 speakers, 16kHz mobile recordings in quiet home plus noisy restaurant/street/car conditions. |
| DataoceanAI Brazilian Portuguese desktop ASR alternate | Brazilian Portuguese, Brazil | 149.20 | Commercial terms | https://dataoceanai.com/datasets/asr/brazilian-portuguese-speech-recognition-corpus-desktop/ | S3 | King-ASR-082; 50 speakers and 4 desktop channels. This likely overlaps or matches ELRA-S0228-74, which reports 37.3h per channel; do not sum both without vendor confirmation. |
| DataoceanAI Brazilian Portuguese ITN mobile | Brazilian Portuguese, Brazil | 13.20 | Commercial terms | https://dataoceanai.com/datasets/asr/brazilian-portuguese-speech-recognition-corpus-itn-training-set-mobile/ | S3 | King-ASR-868-9; 50 speakers, 16kHz mobile ITN/enhanced-display training set. Small but useful for normalization and spoken-form/display-form work. |
| ELRA Brazilian Portuguese mobile speech | Brazilian Portuguese, Brazil | 1,044.00 | ELRA paid/restricted | https://catalog.elra.info/en-us/repository/browse/ELRA-S0445/ | S3 | 2,038 speakers, 16kHz/16bit mobile read speech covering oral, news, HMI, smart-home, in-car, and numbers prompts. Very likely same vendor family as Nexdata/Dataocean mobile catalog rows; do not add to the training-hour total until speaker/script IDs prove non-overlap. |
| FutureBeeAI Portuguese Brazil conversation | Brazilian Portuguese, Brazil | 150.00 lead | Commercial terms | https://www.futurebeeai.com/dataset/speech-dataset/general-conversation-portuguese-brazil | S3 | Page advertises unscripted Portuguese-Brazil conversation audio with transcripts/metadata; visible similar-dataset cards include 150h/160 speakers and 50h/70 speakers variants, so confirm exact purchasable package before counting. |
| Speech-data Portuguese Speech Dataset | Portuguese, multi-country including Brazil | 195.00 | CC BY-NC-ND 4.0 on HF card; likely paid/source terms | https://huggingface.co/datasets/Speech-data/Portuguese-Speech-Dataset ; source: https://speech-data.ai/datasets/portuguese/ | S3 | HF card says 894 files, MP3/WAV, Brazil/Portugal/African/Asian Portuguese regions. Country split not exposed; treat as mixed Portuguese transfer and verify whether full data is actually accessible. |
| ud-nlp Portuguese telephone dialogues | Portugal Portuguese telephone speech | 10.00 | CC BY-NC-ND 4.0 on HF card; commercial full-access terms | https://huggingface.co/datasets/ud-nlp/portuguese-speech-recognition-dataset | S3 | HF README says 10h, 20+ native speakers, Portugal; search/GitHub snippets elsewhere mention 406h/590 speakers, but the current card says 10h, so keep the conservative value until the vendor resolves the conflict. |
| DataoceanAI Portugal Portuguese paid catalog rows | Portugal Portuguese | 617.40 desktop + 152.00 desktop/mobile + 200.00 telephone | Commercial terms | Desktop: https://dataoceanai.com/datasets/asr/portuguese-speech-recognition-corpus-desktop/ ; desktop+mobile: https://dataoceanai.com/datasets/asr/portuguese-speech-recognition-corpus-desktopmobile/ ; telephone: https://dataoceanai.com/datasets/asr/portuguese-conversational-speech-recognition-corpus-telephone/ | S3 | Non-Latin-American Portuguese transfer only. Useful if the training mix needs more Portuguese acoustic coverage, but keep separate from Brazilian Portuguese and audit overlap with other Dataocean Portuguese rows. |
| TAGARELA | Portuguese podcasts, mostly Brazilian Portuguese plus European Portuguese | 8,972.00+ total; 8,130.00 pt-BR; 842.00 pt-PT; 2,800.00 clean-speech subset | CC BY-NC-SA 4.0 | HF: https://huggingface.co/datasets/freds0/TAGARELA ; project: https://freds0.github.io/TAGARELA/ ; paper: https://arxiv.org/abs/2603.15326 | S2/S3 | Public ungated 2026 corpus derived from Cem Mil Podcasts. HF reports one train split, 7,111,196 rows, 1,764 parquet shards, 1.212TB download size, and 1.763TB expanded dataset size. Paper/project report 16,806 episodes, 2,094 shows, ~13,368 speaker labels, 6,368.34 male-speaker hours, 2,604.37 female-speaker hours, and transcription via a 1,000h ElevenLabs Scribe seed plus fine-tuned Whisper large-v3 pseudo-labeling and agreement filtering. Preserve one inconsistency: 7.11M rows times the paper's 9.30s mean segment duration implies ~18,374h, not 8,972h; use paper/project hours until a full-shard duration scan is run. Derived summary: `reports/tagarela_hf_manifest_summary.tsv`. |
| GARAGEM | Brazilian Portuguese automotive repair domain | 9.75h real transcribed + 12.8167h Gemini TTS + 11.25h Google Cloud TTS = 33.8167h total | CC BY 4.0 Zenodo record; real subset reconstructs from YouTube links/timestamps/transcripts, so source-video terms still matter | ACL: https://aclanthology.org/2026.propor-1.83/ ; PDF: https://aclanthology.org/2026.propor-1.83.pdf ; Zenodo: https://zenodo.org/records/18202081 | S2/S3 | 2026 PROPOR corpus for pt-BR auto-repair ASR adaptation. Real data: 4,412 segments, split into 3,121 train / 6h51m and 1,291 test / 2h54m. Synthetic data: two 6,367-file, 18-speaker subsets at 16kHz. Dictionary has 721 technical terms. Zenodo package is `garagem_v1.zip` (2,404,278,783 bytes, md5:86e9ee622c3638f211b5e6d0c18cc507). Summary artifact: `reports/garagem_brazilian_portuguese_summary.tsv`. |
| CETUC Brazilian Portuguese | Brazilian Portuguese read speech | 144.65-145.00 | MIT on current `falabrasil/cetuc` HF card; original CETUC/LaPS terms still verify | Dataset index: https://igormq.github.io/datasets/ ; HF: https://huggingface.co/datasets/falabrasil/cetuc ; FalaBrasil GitHub: https://github.com/falabrasil/speech-datasets ; wav2vec4bp lead: https://github.com/lucasgris/wav2vec4bp | S3 | 100-101 speakers, about 1,000 phonetically balanced sentences per speaker, controlled 16kHz recording. HF size API reports 50,800 indexed rows plus 103,099 estimated rows and partial train indexing, so keep the older 144.65-145h total until full manifest duration is recomputed. |
| Sidney / SID Brazilian Portuguese | Brazilian Portuguese read/prompted speech | 7.38 | Research-use terms via dataset index; verify before use | Dataset index: https://igormq.github.io/datasets/ ; wav2vec4bp lead: https://github.com/lucasgris/wav2vec4bp | S3 | 5,777 utterances from 72 speakers; word-level transcriptions, uncontrolled environment, demographics. |
| VoxForge Portuguese / MDC mirror | Portuguese, likely mostly Brazilian Portuguese | 4.50 | VoxForge terms / MDC terms to verify | https://mozilladatacollective.com/datasets/cmp2gp36800m9mp072hodigy6 | S2/S3 | Volunteer read speech, 4,571 utterances and at least 116 speakers per MDC snippet. |
| C-ORAL-BRASIL I | Brazilian Portuguese informal spontaneous speech | 21.15 | License/access terms to verify; likely restricted by original corpus | https://aclanthology.org/L12-1358/ | S3 | Audio, transcripts, and text-to-speech alignment. Likely already represented inside CORAA and TaRSila raw audio; mark as non-additive unless corpus IDs prove otherwise. |
| CSLU Spoltech Brazilian Portuguese | Brazilian Portuguese microphone speech | 5.00 | LDC paid/restricted | https://catalog.ldc.upenn.edu/LDC2006S16 | S3 | 480 speakers, read speech plus responses to questions, phonetic and orthographic transcriptions. |
| OGI-22 / 22 Language Telephone Speech Corpus | Brazilian Portuguese telephone speech | 2,500 files; only about 100 originally transcribed | Commercial/restricted legacy corpus; exact distributor terms to verify | OGI paper lead: https://www.researchgate.net/publication/221487629_The_OGI_22_language_telephone_speech_corpus ; BP ASR paper snippet: https://biblioteca.sbrt.org.br/articlefile/2656.pdf | S3 | Legacy spontaneous telephone corpus. Useful if corrected/expanded transcripts from Spoltech+OGI baseline work can be recovered; do not count as supervised hours until transcripts are present. |
| West Point Brazilian Portuguese Speech | Brazilian Portuguese read speech | ~1.60 | LDC paid/restricted | https://catalog.ldc.upenn.edu/LDC2008S04 | S3 | Native and non-native read speech from Brazilian military academy informants; prompt script and pronunciation dictionary included. |
| Tugao 1.0 | Portuguese TTS/read speech | ~1.50 | CC0-1.0 per MDC page | https://mozilladatacollective.com/datasets/cmiui8v3101cpnv074qwggdsj | S2/S3 | Single-speaker TTS-style read speech; small, but useful for Portuguese phonetic coverage and TTS/ASR augmentation tests. |
| THLS | Brazilian Portuguese phonetically balanced read speech | 1.088359 from 1,000 WAV files measured with ffprobe | Zenodo CC BY 4.0; GitLab LICENSE is MIT-style text | Zenodo: https://zenodo.org/records/10416917 ; GitLab: https://gitlab.com/lfelipesv/1000-sentences-thls-dataset ; blog: https://lfelipesv.github.io/2018-10-23-thls-dataset/ | S1/S2 | 1,000 phonetically balanced Brazilian Portuguese sentences from one speaker. GitLab clone measured 3,918.094 seconds total, mean 3.918s, min 2.364s, max 6.742s. WAVs are 48kHz 16-bit mono PCM; `sentences.txt` is ISO-8859 text and needs UTF-8 normalization. Summary artifact: `reports/pt_transfer_recent_small_and_benchmark_summary.tsv`. |
| Nexdata Brazilian Portuguese telephone conversation | Brazilian Portuguese telephone dialogue | 104.00 | Commercial terms | https://github.com/Nexdata-AI/104-Hours-Brazilian-Portuguese-Conversational-Speech-Data-by-Telephone | S3 | 118 native speakers, 8kHz telephone conversations across familiar topics; commercial catalog lead. |
| Nexdata Brazilian Portuguese mobile conversation | Brazilian Portuguese mobile dialogue | 127.00 | Commercial license | HF: https://huggingface.co/datasets/Nexdata/Brazilian_Portuguese_Conversational_Speech_Data_by_Mobile_Phone ; GitHub: https://github.com/Nexdata-AI/127-Hours-Brazilian-Portuguese-Conversational-Speech-Data-by-Mobile-Phone ; product: https://www.nexdata.ai/datasets/1209?source=Huggingface | S3 | 142 native speakers, balanced gender, 16kHz/16bit WAV mobile recordings in quiet indoor conditions, manual transcripts with effective-sentence times and speaker IDs. Treat as possibly overlapping with Dataocean/Nexdata Brazilian conversation products until vendor confirms provenance. |
| G Neutral Speech | Brazilian Portuguese read neutral speech | ~20.00 | Kaggle/source terms to verify | Kaggle lead: https://www.kaggle.com/datasets/mediatechlab/g-neutral-speech-female ; paper summary: https://link.springer.com/article/10.1186/s13636-024-00388-w | S3 | Single-speaker neutral read speech from news text; useful as TTS/read-speech transfer, not conversational ASR. |
| TTS-Portuguese Corpus | Brazilian Portuguese single-speaker TTS/read speech | 10.47 | CC BY 4.0 | GitHub: https://github.com/Edresson/TTS-Portuguese-Corpus ; arXiv: https://arxiv.org/abs/2005.05144 | S2/S3 | 3,632 WAV files recorded at 48kHz from public-domain/Wikipedia/chatbot/phonetically balanced prompts. TTS-style, but directly Brazilian Portuguese and easy to normalize. |
| FalaBrasil HF small public packages | Brazilian Portuguese read/noisy/reprocessed speech and alignment seed | 11.29 ASR h excluding CETUC: 8.97 Constituicao / 0.90 LapsBM / 1.41 CodDef; plus 0.26 MF phoneme-aligned | MIT on current HF cards; original/source terms still verify; older LapsStory lead remains GitHub/paper-only | HF org: https://huggingface.co/falabrasil ; Constituicao: https://huggingface.co/datasets/falabrasil/constituicao ; LapsBM: https://huggingface.co/datasets/falabrasil/lapsbm ; CodDef: https://huggingface.co/datasets/falabrasil/coddef ; MF: https://huggingface.co/datasets/falabrasil/mf ; GitHub: https://github.com/falabrasil/speech-datasets ; paper: https://link.springer.com/content/pdf/10.1007/s13173-010-0023-1.pdf | S2/S3 | HF dataset-server confirms 1,255 Constituicao rows, 700 LapsBM rows, 252 CodDef rows, and 399 MF rows; durations computed from split row counts and `wav` mean-duration stats. Keep CETUC as its own row and dedupe any FalaBrasil repackages of CETUC, Spoltech, WestPoint, VoxForge, and Sidney by original corpus ID. Legacy FalaBrasil notes still list LapsStory as 5.30h public / 16.28h full lead; verify separately before counting. |
| FalAR European Portuguese | European Portuguese parliamentary speech | 5,800.00 | Public corpus; release terms to verify | https://arxiv.org/abs/2605.27062 | S3 | Not Latin American, but large Portuguese backbone for representation learning; keep separate from Brazilian/Latin American evaluation. |
| CAMOES ASR benchmark | European Portuguese primary benchmark; includes African/Asian Portuguese and Brazilian Portuguese evaluation subsets | 46h EP test + 3.4h AAP + 13.2h BP evaluation data; paper also reports 425h curated EP for fine-tuning/training | HF gated auto repository, card license `other`; source terms not fully visible without accepting gated access | HF: https://huggingface.co/datasets/inesc-id/camoes_asr ; paper: https://arxiv.org/abs/2508.19721 | S3 | Comprehensive Portuguese ASR evaluation framework across read speech, broadcast news, talks/lectures, conversational speech, and sociolinguistic interviews. Useful for Portuguese transfer and model selection, but do not add to Brazilian/Latin America supervised totals except the 13.2h BP eval slice after access. Summary artifact: `reports/pt_transfer_recent_small_and_benchmark_summary.tsv`. |
| MLS Spanish | Read Spanish audiobooks | 938.30 | CC BY 4.0 | OpenSLR: https://openslr.org/94/ ; MFA summary: https://mfa-models.readthedocs.io/en/latest/corpus/Spanish/Multilingual%20LibriSpeech%20Spanish.html | S1 | Good supervised backbone, less regional Latin American; Peninsular Spanish per MFA metadata. |
| MLS Portuguese | Read Portuguese audiobooks | ~168.00 | CC BY 4.0 | OpenSLR: https://openslr.org/94/ ; Portuguese-hours secondary source: https://dspace.uevora.pt/rdpc/bitstream/10174/34466/1/RECPAD22_Speech2Text.pdf | S1 | Good supervised backbone, less spontaneous; exact manifest calculation still preferred. |
| GlobalPhone Spanish (Latin American) | Latin American Spanish read news | 22.12 | ELRA paid/restricted | MFA summary: https://mfa-models.readthedocs.io/en/latest/corpus/Spanish/GlobalPhone%20Spanish%20%28Latin%20American%29%20v3_1.html ; ELRA: https://catalogue.elra.info/en-us/repository/browse/ELRA-S0203/ | S3 | 6,898 utterances from 100 speakers. Small but clean Latin American Spanish read-speech backbone if ELRA access exists. |
| GlobalPhone Portuguese (Brazilian) | Brazilian Portuguese read news | 26.26 | ELRA paid/restricted | MFA summary: https://mfa-models.readthedocs.io/en/latest/corpus/Portuguese/GlobalPhone%20Portuguese%20%28Brazilian%29%20v3_1.html ; ELRA: https://catalogue.elra.info/en-us/repository/browse/ELRA-S0201/ | S3 | 10,344 utterances from 102 speakers. Clean pt-BR read-speech corpus; restricted, but high-quality for alignment/bootstrap. |
| M-AILABS Spanish | Spanish read audiobooks; Peninsular and Americas dialects | 108.57 | M-AILABS License | MFA summary: https://mfa-models.readthedocs.io/en/latest/corpus/Spanish/M-AILABS%20Spanish.html ; GitHub mirror/readme: https://github.com/i-celeste-aurora/m-ailabs-dataset | S2/S3 | 59,296 utterances from 21 speakers. Mostly LibriVox/Gutenberg style; MFA metadata explicitly includes Spanish in the Americas, and the readme notes Mexican/Argentinian speakers. |
| CSS10 Spanish | Spanish single-speaker audiobook TTS | 23.83 | Source terms through LibriVox/Gutenberg/Kaggle; exact dataset license to verify | https://github.com/Kyubyong/css10 | S3 | 23:49:49 from one reader over three Spanish audiobooks. TTS-style and likely Spain-oriented, but useful for clean Spanish phonetic coverage after dedupe against MLS/M-AILABS. |
| CML-TTS Spanish/Portuguese | MLS-derived multilingual TTS/read audiobooks, includes Spanish and Portuguese | 523.15 es+pt all splits; 511.18 train only; 3,176.13 multilingual train context | CC BY 4.0 | Project: https://fredso.com.br/CML-TTS-Dataset/ ; HF: https://huggingface.co/datasets/ylacombe/cml-tts ; OpenSLR: https://www.openslr.org/146/ ; arXiv table: https://arxiv.org/html/2306.10097 | S2/S3 | Paper table: Spanish 443.23h train / 453.80h all splits; Portuguese 67.95h train / 69.35h all splits. HF mirror has 174,752 Spanish rows and 36,696 Portuguese rows. Dataset is MLS-derived and restructured for TTS, so it is not additive to MLS without utterance/book overlap audit. |
| FLEURS es_419 | Latin American Spanish | 13.25 | CC BY 4.0 | https://huggingface.co/datasets/google/fleurs | S1 | 4,112 rows: train 2,796, validation 408, test 908. Duration computed from HF dataset-server split row counts and `audio` mean duration statistics. |
| FLEURS pt_br | Brazilian Portuguese | 14.71 | CC BY 4.0 | https://huggingface.co/datasets/google/fleurs | S1 | 4,098 rows: train 2,793, validation 386, test 919. Duration computed from HF dataset-server split row counts and `audio` mean duration statistics. |
| MInDS-14 es-ES / pt-PT | Spain Spanish and Portugal Portuguese banking/intent speech | 1.53 es-ES + 2.69 pt-PT = 4.21 | CC BY 4.0 | https://huggingface.co/datasets/PolyAI/minds14 | S1/S2 | 8kHz audio with transcription, English translation, intent class, and language ID. Not Latin American, but useful as a compact SLU/contact-center benchmark and ASR sanity set. |
| CIEMPIESS Light | Mexican Spanish, central Mexico | 18.42 | CC BY-SA 4.0 | HF: https://huggingface.co/datasets/ciempiess/ciempiess_light ; LDC: https://catalog.ldc.upenn.edu/LDC2017S23 | S1 | 16,663 short manually transcribed radio/TV files; enhanced version of original CIEMPIESS, so audit overlap with LDC2015S07. |
| CIEMPIESS Balance | Mexican Spanish, central Mexico | 18.33 | CC BY-SA 4.0 | https://huggingface.co/datasets/ciempiess/ciempiess_balance | S1 | Designed to gender-balance CIEMPIESS Light; 8,555 files. Likely additive to Light, but verify source show overlap. |
| CIEMPIESS FEM | Mexican/Latin American Spanish, mostly central Mexico | 13.90 | CC BY-SA 4.0 | https://huggingface.co/datasets/ciempiess/ciempiess_fem | S1 | 6,505 files from 21 women, 16 Mexican and the rest Latin American. Also part of LDC CIEMPIESS Experimentation. |
| CIEMPIESS TEST | Mexican Spanish broadcast conversations | 8.13 / 3,558 rows | CC BY-SA 4.0 | HF: https://huggingface.co/datasets/ciempiess/ciempiess_test ; LDC: https://catalog.ldc.upenn.edu/LDC2019S07 | S1 | Updated 2022 transcripts on HF; mostly central Mexico, with one El Salvador speaker noted in the card. Count carefully because LDC2019S07 also includes FEM and Complementary. |
| CIEMPIESS Complementary | Mexican Spanish isolated words | 0.94 / 520 rows | CC BY-SA 4.0 | https://huggingface.co/datasets/ciempiess/ciempiess_complementary | S1 | Phonetically balanced isolated words for Mexbet coverage; small but useful for phone/allophone coverage. |
| Tele con Ciencia Spanish | Mexican Spanish radio/science programs | 28.27 | CC BY-SA 4.0 | https://huggingface.co/datasets/ciempiess/tele_con_ciencia | S1 | 12,073 files, mostly Mexican accent; spontaneous radio conversations. |
| CHM150 ASR | Mexican Spanish spontaneous microphone speech | 1.637 from HF duration statistics / 2,663 clips | CC BY-SA 4.0 | https://huggingface.co/datasets/carlosdanielhernandezmena/chm150_asr | S1 | 150 speakers, 75 male and 75 female, Central Mexico accent, 16kHz mono audio, one train split, 110.06MB download. HF stats report 2.2135s mean duration, 0.952s min, 9.741s max, 1,464 female-labeled clips and 1,199 male-labeled clips. LDC source is LDC2016S04; utterances are spontaneous responses to open questions or painting descriptions, manually segmented/transcribed. Derived summary: `reports/chm150_hf_manifest_summary.tsv`. |
| OpenSLR SLR39 Heroico | Mexican Spanish / USMA Spanish learner speech | 11.80 Heroico + 2.20 USMA | Apache 2.0 | https://www.openslr.org/39/ | S1 | Heroico subcorpus from Mexico's Military Academy; prompted/recited speech and transcripts. |
| OpenSLR SLR108 MediaSpeech Spanish | Spanish media speech | 10.00 | CC BY 4.0 | https://www.openslr.org/108/ | S1 | Manual transcripts; one of four 10h MediaSpeech languages. Useful general Spanish media benchmark. |
| CIEMPIESS TEDx Spanish | Spanish TEDx talks | 24.48 | CC BY-NC-ND 4.0 | https://huggingface.co/datasets/ciempiess/tedx_spanish | S1/S2 | HF mirror/segmentation of TEDx Spanish; similar domain to OpenSLR SLR67, so check duplicate content before summing with SLR67. |
| CIEMPIESS Wikipedia Spanish | Read Spanish Wikipedia | 25.62 | CC BY-SA 3.0 | https://huggingface.co/datasets/ciempiess/wikipedia_spanish | S1 | Read speech from Spanish Wikipedia Grabada; generic Spanish backbone. |
| CIEMPIESS LibriVox Spanish | Read Spanish audiobooks | 73.02 | CC BY-SA 4.0 | https://huggingface.co/datasets/ciempiess/librivox_spanish | S1 | 36,338 manually segmented files from 300 Spanish titles. Check overlap with MLS Spanish before adding to train mix. |
| CIEMPIESS VoxForge Spanish | Read Spanish, country labels include Argentina/Chile/LatinAmerica/Mexico/Spain/Unknown | 49.70 | GPLv3 | https://huggingface.co/datasets/ciempiess/voxforge_spanish | S1/S2 | 21,692 files, 2k+ speakers; split by country where possible and use non-Spain subsets first. |
| OpenSLR SLR61 / Google i18n Argentina | Argentinian Spanish | 8.03 / 5,739 rows | CC BY-SA 4.0 via OpenSLR; HF mirror card lacks explicit license tag | OpenSLR: https://www.openslr.org/61/ ; HF: https://huggingface.co/datasets/ylacombe/google-argentinian-spanish | S1 | High-quality crowdsourced dialect pack. Duration computed from HF female/male split row counts and `audio` mean duration statistics. |
| OpenSLR SLR71 / Google i18n Chile | Chilean Spanish | 7.15 / 4,374 rows | CC BY-SA 4.0 | OpenSLR: https://www.openslr.org/71/ ; HF: https://huggingface.co/datasets/ylacombe/google-chilean-spanish ; MFA: https://mfa-models.readthedocs.io/en/latest/acoustic/Spanish/Spanish%20MFA%20acoustic%20model%20v2_0_0.html | S1 | High-quality crowdsourced dialect pack. HF mirror duration computes to 7.15h from female/male split audio statistics, matching the MFA summary. |
| OpenSLR SLR72 / Google i18n Colombia | Colombian Spanish | 7.58 / 4,903 rows | CC BY-SA 4.0 via OpenSLR; HF mirror card lacks explicit license tag | OpenSLR: https://www.openslr.org/72/ ; HF: https://huggingface.co/datasets/ylacombe/google-colombian-spanish ; MFA: https://mfa-models.readthedocs.io/en/latest/corpus/Spanish/Google%20i18n%20Columbia.html | S1 | High-quality crowdsourced dialect pack. HF mirror duration computes to 7.58h from female/male split audio statistics, matching the MFA summary. |
| OpenSLR SLR73 / Google i18n Peru | Peruvian Spanish | 9.22 per MFA corpus summary | CC BY-SA 4.0 | https://www.openslr.org/73/ ; https://mfa-models.readthedocs.io/en/latest/acoustic/Spanish/Spanish%20MFA%20acoustic%20model%20v2_0_0.html | S1 | Useful for Andean Spanish transfer. |
| OpenSLR SLR74 / Google i18n Puerto Rico | Puerto Rican Spanish | 1.00 per MFA corpus summary | CC BY-SA 4.0 | https://www.openslr.org/74/ ; https://mfa-models.readthedocs.io/en/latest/acoustic/Spanish/Spanish%20MFA%20acoustic%20model%20v2_0_0.html | S1 | Caribbean Spanish; small but clean. |
| OpenSLR SLR75 / Google i18n Venezuela | Venezuelan Spanish | 4.81 per MFA corpus summary | CC BY-SA 4.0 | https://www.openslr.org/75/ ; https://mfa-models.readthedocs.io/en/latest/acoustic/Spanish/Spanish%20MFA%20acoustic%20model%20v2_0_0.html | S1 | High-quality crowdsourced dialect pack. |
| OpenSLR SLR67 TEDx Spanish | Spanish TEDx talks | 24.00 | License on OpenSLR page to verify | https://www.openslr.org/67/ | S1 | Spontaneous/public speech style, useful domain diversity. |
| OpenSLR SLR100 mTEDx Spanish | Spanish TEDx talks | 189.00 | CC BY-NC-ND 4.0 | https://www.openslr.org/100/ ; paper table: https://www.isca-archive.org/interspeech_2021/salesky21_interspeech.pdf | S1/S2 | Sentence-aligned manual transcripts and translations. Check overlap with SLR67/CIEMPIESS TEDx Spanish. |
| OpenSLR SLR100 mTEDx Portuguese | Portuguese TEDx talks | 164.00 | CC BY-NC-ND 4.0 | https://www.openslr.org/100/ ; paper table: https://www.isca-archive.org/interspeech_2021/salesky21_interspeech.pdf | S1/S2 | Mostly useful Portuguese transfer; not necessarily Brazilian, but large prepared-speech pool. |
| RTVE / Albayzin Spanish broadcast databases | Spain Spanish TV/radio broadcast | 569.37 RTVE2018; 55.67 RTVE2020; 168.00 RTVE2022 aligned train; 50.00 RTVE2022 test lead; 2024 test lead | RTVE research license agreement; CCMA/CARTV organizer contact for non-RTVE data | RTVE DB: https://catedrartve.unizar.es/rtvedatabase.html ; Albayzin DB: https://catedrartve.unizar.es/albayzindatabases.html ; 2022 release: https://catedrartve.unizar.es/albayzin2022results.html | S3 | Strong Spanish broadcast transfer source, but not Latin American. RTVE2018 includes 460h with broadcast subtitles and 109h human-revised; RTVE2020 is fully human-revised; RTVE2022 adds 168h phrase-aligned training data and 50h test. |
| LIP-RTVE audiovisual Spanish | Spain Spanish broadcast audiovisual speech | ~13.00 original + 11.00 extension | GitHub/source terms to verify | GitHub: https://github.com/david-gimeno/LIP-RTVE ; LREC: https://aclanthology.org/2022.lrec-1.294/ ; extension: https://www.isca-archive.org/iberspeech_2024/zaragozaportoles24_iberspeech.html | S2/S3 | Semi-automatically annotated in-the-wild Spanish broadcast audio/video: original ~13h and an additional 11h extension. Useful multimodal/noisy broadcast transfer; may overlap RTVE source programs. |
| ASR-SpCSC Spanish conversational speech corpus | Peninsular Spanish conversational speech | 5.56 | CC BY-NC-ND 4.0 per MagicHub | https://magichub.com/datasets/spanish-conversational-speech-corpus/ | S2/S3 | 17 conversations between four speaker pairs. Small, Spain-oriented, but useful for conversational-domain transfer after license flags. |
| VoxPopuli Spanish | European Parliament Spanish | 166.00 transcribed published; 54,081 HF rows compute to 161.97h from split mean durations | CC0-1.0 / other on HF card; VoxPopuli repo terms to verify | HF: https://huggingface.co/datasets/facebook/voxpopuli ; GitHub: https://github.com/facebookresearch/voxpopuli | S2 | Less Latin American, but useful for multilingual pretraining and semi-supervised recipes. GitHub README lists Spanish as 166h, 305 speakers; HF exposes train/validation/test Spanish splits but no Portuguese supervised ASR config. |
| VoxPopuli unlabeled Spanish/Portuguese | European Parliament speech | Spanish 4.4K v1 / 21.4K v2 unlabeled; Portuguese 4.4K v1 / 17.5K v2 unlabeled | VoxPopuli repo terms to verify | GitHub: https://github.com/facebookresearch/voxpopuli ; Meta blog: https://ai.meta.com/blog/voxpopuli-the-largest-open-multilingual-speech-corpus-for-ai-translation-and-more/ | S3 | Do not count in supervised total; useful for SSL/continued pretraining. Exact values are from the VoxPopuli README table, replacing the earlier broad 9K-18K row. |
| LDC Fisher Spanish | Caribbean and non-Caribbean Spanish telephone speech | 163.00 | LDC paid/restricted | Speech: https://catalog.ldc.upenn.edu/LDC2010S01 ; transcripts: https://catalog.ldc.upenn.edu/LDC2010T04 | S3 | 819 telephone conversations from 136 speakers; full orthographic transcripts are separate LDC item. High-value conversational backbone. |
| LDC CALLHOME Spanish Second Edition | Spanish telephone conversations | 38.00 | LDC paid/restricted | 2026 edition: https://catalog.ldc.upenn.edu/LDC2026S04 ; original speech: https://catalog.ldc.upenn.edu/LDC96S35 ; transcripts: https://catalog.ldc.upenn.edu/LDC96T17 ; TalkBank lead: https://talkbank.org/ca/access/CallHome/spa.html | S3 | 120 spontaneous calls with original and revised UTF-8 transcripts in the 2026 re-release. Earlier ST recipes often use only a ~20h subset, but the full speech corpus is ~38h. |
| LDC HUB5 / CALLFRIEND Spanish | Caribbean and non-Caribbean Spanish telephone speech | 106 transcribed calls; raw CALLFRIEND has 60 calls per dialect, each up to 30m | LDC paid/restricted; TalkBank/CABank access rules for shared transcripts/media | HUB5 speech: https://catalog.ldc.upenn.edu/LDC98S70 ; HUB5 transcripts: https://catalog.ldc.upenn.edu/LDC98T27 ; CALLFRIEND Caribbean: https://catalog.ldc.upenn.edu/LDC96S57 ; CALLFRIEND non-Caribbean: https://catalog.ldc.upenn.edu/LDC96S58 ; TalkBank: https://talkbank.org/ca/access/CallFriend/spa.html | S3 | HUB5 is the ASR-ready path: 106 CALLFRIEND-derived calls with 10-30 minute transcribed segments. Raw CALLFRIEND is larger but was collected for LID. |
| LDC Multi-Language CTS 2011 Spanish | Spanish telephone LID speech | 23.60 | LDC paid/restricted | https://catalog.ldc.upenn.edu/LDC2018S12 | S3/S4 | 125 calls, up to 15 minutes each, collected for language recognition. Human labels include dialect/noise, but this is not an ASR-transcribed corpus. |
| LDC Multi-Language CTS 2014 Spanish & Portuguese | Brazilian Portuguese, Caribbean Spanish, Latin American Spanish, European Spanish telephone LID speech | 123.80 total; 4.78 pt-BR + 23.69 Caribbean Spanish + 51.13 Latin American Spanish + 44.20 European Spanish | LDC paid/restricted | https://catalog.ldc.upenn.edu/LDC2026S07 | S3/S4 | Released June 15, 2026. 569 recordings collected for NIST LRE-style language/dialect discrimination. Useful for SSL, LID, dialect routing, and pseudo-labeling; no ASR transcripts indicated. |
| LDC Mixer 7 Spanish | Spanish speech | 9,600.00 | LDC paid/restricted | https://catalog.ldc.upenn.edu/LDC2023S04 | S3 | Huge, but restricted and not obviously Latin American. Record as possible if access exists. |
| LDC Spoken Language Sampler Sixth Release | Brazilian Portuguese; Spanish Caribbean, European, and Latin American Continental among 14 varieties | ~2,100.00 total multilingual; es/pt split to compute | LDC paid/restricted | https://catalog.ldc.upenn.edu/LDC2023S07 | S3 | Conversational telephone, broadcast, and video speech. Potentially useful sampler/seed for pt-BR and Latin American Spanish if access exists. |
| ELRA Mexican Spanish Speech Recognition Corpus Mobile | Mexican Spanish | 442.53 | ELRA paid/restricted | https://catalogue.elra.info/en-us/repository/browse/ELRA-S0228_104/ | S3 | Mobile corpus, 16kHz; very high-value if purchasable/accessible. |
| ELRA Argentina Spanish Speech Recognition Corpus Mobile | Argentinian Spanish | 190.00 | ELRA paid/restricted | https://catalogue.elra.info/en-us/repository/browse/ELRA-S0228_129/ | S3 | 300 speakers; quiet office mobile recordings; paid catalog row. |
| ELRA Argentina Spanish Speech Recognition Corpus Desktop | Argentinian Spanish | 118.50 | ELRA paid/restricted | https://catalogue.elda.org/en-us/repository/browse/ELRA-S0228_124/ | S3 | 200 speakers in quiet office over four desktop channels, 16-bit 44.1kHz. Likely same vendor family as other ELRA/Dataocean Spanish desktop rows; dedupe before summing. |
| ELRA Chilean Spanish Speech Recognition Corpus Mobile | Chilean Spanish | 161.47 | ELRA paid/restricted | https://catalogue.elra.info/en-us/repository/browse/ELRA-S0228_128/ | S3 | 300 speakers; quiet office/home mobile recordings; paid catalog row. |
| ELRA mixed Spanish mobile speech data | Spain, Mexico, Argentina | 338.00 | ELRA paid/restricted | https://catalogue.elda.org/en-us/repository/browse/ELRA-S0462/ | S3 | 800 Spanish-speaking native speakers, quiet mobile recordings, manual transcripts, 95% sentence accuracy. Split Mexico/Argentina from Spain if acquired; possible Nexdata/Dataocean syndicated overlap. |
| ELRA American Spanish Recognition Corpus | US American Spanish | 14.70 per channel; 2 channels | ELRA paid/restricted | https://catalogue.elra.info/en-us/repository/browse/ELRA-S0228_68/ | S3 | Desktop quiet-office plus mobile noisy-restaurant channels from 40 speakers. Useful diaspora/accent transfer, not Latin America geographically. |
| ELRA American Spanish Speech Recognition Corpus Mobile | US American Spanish | 14.67 | ELRA paid/restricted | https://catalog.elda.org/en-us/repository/search/?page=1&q=&selected_facets=licenceFilter_exact%3AcommercialUse&selected_facets=lingualityTypeFilter_exact%3AMonolingual&selected_facets=resourceTypeFilter_exact%3Acorpus | S3 | 14,988 mobile-network entries from 50 speakers. Possible catalog sibling/overlap with ELRA-S0228 American Spanish rows; do not sum until ELRA IDs are reconciled. |
| US Spanish Speecon database | US Spanish / diaspora Spanish | ~208.00 adult set + child set | ELRA paid/restricted | https://catalogue.elra.info/en-us/repository/browse/ELRA-S0211/ | S3 | 550 adult US Spanish speakers over four microphone channels and four environments, plus 50 child speakers. Diaspora transfer, useful for Mexican/US accent robustness; not Latin America geography. |
| FutureBeeAI Argentinian Spanish conversation | Argentinian Spanish | 30.00 | Commercial terms | https://www.futurebeeai.com/dataset/speech-dataset/general-conversation-spanish-argentina | S3 | Paid general-conversation ASR dataset; 60 verified native speakers. |
| FutureBeeAI Colombian Spanish conversation | Colombian Spanish | 30.00 | Commercial terms | https://www.futurebeeai.com/dataset/speech-dataset/general-conversation-spanish-colombia | S3 | Paid general-conversation ASR dataset; 60 verified native speakers. |
| Nexdata 227h Spanish mobile reading | Spain, Mexico, Venezuela Spanish | 227.00 | Commercial terms | GitHub: https://github.com/Nexdata-AI/227-Hours-Spanish-Speech-Data-by-Mobile-Phone_Reading ; ELRA: https://catalogue.elda.org/en-us/repository/browse/ELRA-S0464/ | S3 | Manual transcripts; mixed Spain/Mexico/Venezuela, so split by speaker metadata if acquired. ELRA-S0464 appears to describe the same 227h mobile reading package. |
| Nexdata 500h Spanish conversational mobile | Spanish, country mix unspecified | 500.00 | Commercial terms | GitHub: https://github.com/Nexdata-AI/Conversational_Speech_Dataset ; product: https://www.nexdata.ai/datasets/speechrecog/1147 | S3 | About 700 speakers in natural face-to-face mobile conversations with manual transcripts. Need country/dialect split and overlap audit against Nexdata 762h, 227h, and other syndicated vendor rows. |
| Nexdata 762h Latin American Spanish scripted smartphone | Latin American Spanish: Mexico, Colombia, Chile, Venezuela, etc. | 762.00 | Commercial terms | https://www.nexdata.ai/datasets/speechrecog/970 | S3 | 1,630 speakers, 16kHz mono smartphone recordings, low-background-noise indoor condition, transcription text, 95% sentence accuracy. Strong paid transfer row; dedupe against Nexdata/Datatang syndicated catalog entries. |
| Nexdata Latin American Spanish children's spontaneous speech | Latin American Spanish, children 12 and under | 189.00 paid full corpus; HF sample has 22 rows | Commercial license | HF sample: https://huggingface.co/datasets/Nexdata/Latin_American_Spanish_Children_Spontaneous_Speech_Data ; product: https://www.nexdata.ai/datasets/speechrecog/1250?source=Huggingface | S3 | Spontaneous clips from interview, self-media, variety-show, and related child-speech content; manually transcribed with speaker ID and gender, 16kHz/16bit mono, claimed >=98% word accuracy. Strong child-speech robustness lead, but keep out of additive totals until full package and country mix are verified. |
| DataoceanAI Mexican Spanish mobile ASR | Mexican Spanish | 1,327.59 | Commercial terms | https://dataoceanai.com/datasets/asr/mexican-spanish-speech-recognition-corpus-mobile/ | S3 | 826 speakers, 16kHz mobile quiet-office recordings, 95% sentence accuracy. Likely same/syndicated family as ELRA Mexican row; dedupe before summing. |
| DataoceanAI Mexican Spanish mobile ASR alternate listing | Mexican Spanish | 301.70 | Commercial terms | https://dataoceanai.com/datasets/asr/mexican-spanish-speech-recognition-corpus-mobile-2/ | S3 | King-ASR-101 listing with 196 speakers and quiet-office mobile recordings. Treat as alternate/older product in the Dataocean Mexican family until vendor confirms non-overlap with the 1,327.59h listing. |
| DataoceanAI Mexican Spanish in-car ASR | Mexican Spanish | 357.00 | Commercial terms | https://dataoceanai.com/datasets/asr/mexican-spanish-speech-recognition-corpus-incar/ | S3 | King-ASR-144; 303 speakers, 16kHz/16bit in-car noisy recordings, numbers/dates/times/personal-name style prompts, 95% sentence accuracy. Valuable noisy-domain Mexican transfer; likely related to other Dataocean mobile/read rows and must be deduped by speakers/scripts. |
| DataoceanAI Latin American Spanish mobile ASR | Latin American Spanish, country mix unspecified | 89.00 | Commercial terms | https://dataoceanai.com/datasets/asr/latin-american-spanish-speech-recognition-corpus-mobile/ | S3 | King-ASR-302; 60 speakers, 16kHz/16bit mobile quiet office/home recordings, 95% sentence accuracy. Country mix is not published on the page; keep as regional catalog lead until vendor metadata is inspected. |
| DataoceanAI Argentina Spanish mobile/desktop/telephone ASR | Argentinian Spanish | 570.00 mobile + 474.00 desktop + 21.81 telephone = 1,065.81 | Commercial terms | Mobile: https://dataoceanai.com/datasets/asr/argentina-spanish-speech-recognition-corpus-mobile/ ; desktop: https://dataoceanai.com/datasets/asr/argentina-spanish-speech-recognition-corpus-desktop/ ; telephone: https://dataoceanai.com/datasets/asr/argentina-spanish-conversational-speech-recognition-corpus-telephone/ | S3 | King-ASR-291 mobile, King-ASR-281 desktop, King-ASR-335 telephone. Much larger than the ELRA Argentina rows already listed; treat as likely same vendor family or expanded catalog versions until IDs, speakers, scripts, and channel metadata prove non-overlap. |
| DataoceanAI American Spanish mobile ASR | US American Spanish | 429.80 | Commercial terms | https://dataoceanai.com/datasets/asr/american-spanish-conversational-speech-recognition-corpus-mobile/ | S3 | 260 speakers, quiet office/home mobile speech, 95% word accuracy. Diaspora Spanish transfer only; possible catalog/vendor overlap with ELRA American Spanish rows. |
| DataoceanAI Colombian Spanish conversation | Colombian Spanish | 200.00 | Commercial terms | HF card: https://huggingface.co/datasets/DataoceanAI/Colombian_Spanish_Speech_Recognition_Corpus ; product: https://dataoceanai.com/datasets/asr/colombian-spanish-speech-recognition-corpus-conversations-mobile/ | S3 | King-ASR-711; 200 speakers, 44.1kHz/16bit mobile conversations. Paid catalog row; likely not downloadable from HF beyond the card. |
| DataoceanAI Colombian Spanish conversational mobile | Colombian Spanish title; page country field says Denmark | 225.50 | Commercial terms | https://dataoceanai.com/datasets/asr/colombian-spanish-conversational-speech-recognition-corpus-mobile/ | S3 | King-ASR-713; 100 speakers, 16kHz/16bit mobile quiet office/home family/work/food topics, 95% word accuracy. The page has a country-field typo/inconsistency, and it may overlap King-ASR-711; verify vendor metadata before summing. |
| DataoceanAI Spanish business meeting conversations | Spanish business meetings; region/dialect unspecified | 212.00 product page / 200.00 HF card | Commercial terms | HF card: https://huggingface.co/datasets/DataoceanAI/Spanish_Business_Meeting_Speech_Recognition_Corpus_Conversations ; product: https://dataoceanai.com/datasets/asr/spanish-business-meeting-speech-recognition-corpus-conversations-mobile/ | S3 | King-ASR-687; product page says 206 speakers and 212h, while the HF card says 200 speakers/200h and has an obvious `Language: English` inconsistency despite Spanish title/URL. Verify dialect and transcript language before acquisition. |
| DataoceanAI Mexican Spanish emotion conversation | Mexican Spanish emotional/conversational speech | 170.00 + 33.18 alternate | Commercial terms | 170h HF card: https://huggingface.co/datasets/DataoceanAI/Mexican-Spanish_Emotion_Speech_Recognition_Corpus ; 33.18h HF card: https://huggingface.co/datasets/DataoceanAI/Mexican_Spanish_Speech_Recognition_Corpus ; product: https://dataoceanai.com/datasets/asr/mexican-spanish-emotion-speech-recognition-corpus-conversations-mobile/ | S3 | King-ASR-689 and King-ASR-936. Both cards show mobile 16kHz/16bit emotional conversations but one card has a `Language: English` typo. Treat as possible related product family until vendor confirms non-overlap. |
| DataoceanAI American Spanish emotion conversation | US American Spanish emotional/conversational speech | 100.00 + 30.50 alternate | Commercial terms | 100h HF card: https://huggingface.co/datasets/DataoceanAI/American_Spanish_Emotion_Speech_Recognition_Corpus ; 30.5h HF card: https://huggingface.co/datasets/DataoceanAI/American_Spanish_Speech_Recognition_Corpus_Emotional ; product: https://dataoceanai.com/datasets/asr/american-spanish-speech-recognition-corpus-emotional-conversations-mobile/ | S3 | Diaspora Spanish transfer only. King-ASR-688 and King-ASR-935 may be overlapping/alternate emotion products; keep out of additive totals until reconciled. |
| Shaip Mexican Spanish media dataset | Mexican Spanish | 608.71 | Commercial terms | https://www.shaip.com/offerings/speech-data-catalog/spanish-mexico-dataset/ | S3 | 4,203 speakers, 16kHz mono, telephony/interviews/podcasts/scripted monologues. |
| MagicData / MagicHub MDT-AC012 Latin American Spanish | Latin American Spanish `es-America` | 199.00 | MagicData page says CC BY-NC 4.0; MagicHub page says proprietary | MagicData: https://www.magicdatatech.com/datasets/asr/mdt-asr-c012-mexican-spanish-speech-corpus ; MagicHub: https://magichub.com/datasets/latin-american-spanish-scripted-speech-corpus/ | S2/S3 | Daily-use scripted sentences with WAV/TXT, 16kHz mono mobile recordings, 306 speakers. Treat MagicData/MagicHub pages as the same MDT-ASR-C012 family until provenance says otherwise. |
| Speech-data.ai Spanish Speech Dataset | Spanish across Spain, Mexico, Colombia, Argentina, Peru, Venezuela, Chile, Ecuador, Guatemala, Cuba, US, and broader Spanish-speaking regions | 170.00 catalog claim; HF exposes only 1 sample row | CC BY-NC-ND 4.0 on HF sample card; commercial/source terms to verify | HF: https://huggingface.co/datasets/Speech-data/Spanish-Speech-Dataset ; product: https://speech-data.ai/datasets/spanish/ | S3/S5 | 624 claimed MP3/WAV files with demographic balance and broad dialectal coverage. Treat as preview/catalog lead until full manifest is available; likely overlaps other vendor Spanish catalog pools. |
| Nexdata Mexican Spanish mobile conversation | Mexican Spanish | 107.00 GitHub lead; 346.00 product listing lead | Commercial terms | https://github.com/Nexdata-AI/107-Hours-Mexican-Spanish-Conversational-Speech-Data-by-Mobile-Phone ; https://data.nexdata.ai/products/nexdata-mexican-spanish-conversational-speech-data-by-mobil-nexdata | S3 | Treat 107h and 346h as possibly overlapping until vendor confirms provenance. |
| Nexdata Mexican Spanish telephone conversation | Mexican Spanish | 88.00 | Commercial terms | https://datarade.ai/data-products/nexdata-mexican-spanish-conversational-speech-data-by-telep-nexdata | S3 | Telephone domain; Datarade listing indicates paid access. |
| FutureBeeAI Mexican Spanish conversation | Mexican Spanish | 30.00 | Commercial terms | https://www.futurebeeai.com/dataset/speech-dataset/general-conversation-spanish-mexico | S3 | Paid general-conversation ASR dataset; 60 native speakers. |
| UsergyAI Global Conversational Speech | es-MX and pt-BR | 28.00 es-MX + 30.00 pt-BR | Commercial/HF terms to verify | https://huggingface.co/datasets/UsergyAI/Global-Conversational-Speech | S3 | Healthcare/meeting style; useful if accessible, likely sample/marketing dataset. |
| ud-nlp Spanish Telephone Dialogues | Spanish telephone speech | 10.00 | HF/vendor terms to verify | https://huggingface.co/datasets/ud-nlp/spanish-speech-recognition-dataset | S3 | 20 native speakers; dialect not specified, so lower priority than country-tagged corpora. |
| WAR-WIN multilingual call center | Spanish and Portuguese among 7 languages | 10,000.00 commercial full corpus claim; HF sample is 11 rows / ~1.76h total with one ES and one Portuguese sample label visible | CC BY-NC 4.0 on HF sample card; full corpus commercial | https://huggingface.co/datasets/WAR-WIN/multilingual-call-center-speech-dataset | S3/S5 | Real-world support/sales/billing call-center speech. HF exposes only an 11-row sample, not the full 10,000h corpus; dataset-server statistics give 576.83s mean audio duration across the sample. Use only as a vendor lead until full es/pt split is acquired. |
| New Mexico Spanish-English codeswitching corpus | US border Spanish-English | 29.00 | Access/terms to verify | https://nmcode-switching.la.psu.edu/bilingual-corpus/ | S3/S4 | Not Latin America geographically, but very relevant for Mexican Spanish-English code-switch transfer. |
| Bangor Miami Spanish-English Corpus | Miami Spanish-English bilingual speech | 35.00 | GPL-3.0-or-later on MDC page | https://mozilladatacollective.com/datasets/cmmfulo4r018bnz07py4q9t09 | S2/S3 | Around 240k words over 35h of recorded bilingual conversations, with audio, CHAT transcriptions/glosses, and word-level TSV analyses. Useful code-switching/diaspora transfer; not Latin America geographically. |
| Bangor Patagonia Welsh-Spanish Corpus | Welsh-Spanish bilingual speech, Chubut/Patagonia Argentina | just under 21.00 | GPL-3.0-or-later on MDC page; TalkBank/BilingBank access terms also apply | MDC: https://mozilladatacollective.com/datasets/cmmccfc5000efmu07ommi3zfr ; TalkBank: https://talkbank.org/biling/access/Bangor/Patagonia.html | S2/S3 | Audio, CHAT transcriptions/glosses, and word-level TSV analyses. TalkBank says 195,190 words from just under 21h of recorded conversation; MDC/TalkBank describe about 78% Welsh, 17% Spanish, and 5% indeterminate. Useful South America code-switch/contact speech; do not count the full corpus as Spanish-only hours. Summary artifact: `reports/latin_contact_and_bloom_leads_summary.tsv`. |
| Spanish in Texas Corpus | Spanish-English bilingual speech, Texas border/diaspora with diverse regional origins | Hours not stated publicly; over 500,000 words / 97 bilingual speakers | Free researcher/educator access after code-of-ethics agreement; derived SpinTX materials are non-commercial Creative Commons | Corpus: https://corpus.spanishintexas.org/ ; SpinTX: https://spintx.org/about/ | S3 | Public site says video files, audio files, full transcripts, and POS annotations are downloadable through Texas Data Repository after registration. Strong Mexican/US Spanish-English contact transfer and evaluation lead; compute actual hours after access. Summary artifact: `reports/latin_contact_and_bloom_leads_summary.tsv`. |
| CEGPA | Paraguayan Spanish and Guarani, Asuncion Paraguay | ~14.00 inferred lead from 14 approximately one-hour audio-only interviews | California Language Archive terms: nonprofit educational/personal/research use only; no commercial use; no copying/distribution without authorization | CLA: https://cla.berkeley.edu/collection/?collid=11307 ; CLA update: https://lx.berkeley.edu/news/cla-updates-27 | S3/S4 | CLA/search snippets describe 14 sociolinguistic interviews in Paraguayan Guarani and Spanish from 2015; CLA person pages describe audio-only interviews of approximately one hour each. Item-level access/transcript/download audit still needed. Summary artifact: `reports/latin_contact_and_bloom_leads_summary.tsv`. |
| Vale Corpus | Guarani-Spanish bilingual speech from Paraguayan immigrants in Spain | 48 interviews; hours not yet published | Public release planned; current access not established | https://sites.google.com/ucsc.edu/multiling-corpus-of-paraguay/about-the-project | S5 | Project page says 48 interviews were conducted September-November 2024 with Paraguayan immigrants in Barcelona, Madrid, and Bilbao, then transcribed with Sonix and annotated in ELAN, with a goal of public release. Future contact lead only. Summary artifact: `reports/latin_contact_and_bloom_leads_summary.tsv`. |
| CO.RA.PAN | Pan-Hispanic radio news Spanish: Latin America, Spain, and US Spanish | 152.3975h / 1,488,019 words total; 128.2028h / 1,222,369 words Latin America subset after excluding Spain and US Spanish | Full audio+transcripts restricted; public metadata CC BY 4.0; public sample record CC BY 4.0 while sample JSON reports CC BY-NC 4.0 | Restricted full corpus: https://zenodo.org/records/18782190 ; public metadata: https://zenodo.org/records/17843470 ; public sample: https://zenodo.org/records/17847425 ; project page: https://hispanistica.com/projects/corapan/ | S3/S4 | Restricted country ZIPs contain MP3 audio and linguistically annotated JSON transcripts with tokenization, sentence segmentation, POS, lemmas, morphology, dependencies, automatic tense features, and utterance/token time alignment. Public `corapan_recordings.tsv` has 146 recordings across 25 country/variety codes; Latin America subtotal is 122 recordings. Summary artifact: `reports/corapan_and_hunin_leads_summary.tsv`. |
| MDC English Learners from Mexico | English L2 speech from Mexican residents | nearly 8h / 8 speakers | CC-BY-SA-4.0; voice cloning or speaker imitation forbidden; do not attempt speaker identification | https://mozilladatacollective.com/datasets/cmo29suhm00gjo2078rhmqn3p | S3 | Released 2026-04-17 as `speech-corpus-of-english-learners-from-m-02e15f4e.tar.gz` (201.79MB), MP3+TSV. Read English from 8 English learners living in Mexico, ages 18-40; all but one speaker are Spanish L1, and one is Nahuatl-Spanish bilingual. Useful for Mexican Spanish L1 accent/contact robustness, not for Latin America language ASR totals. Summary artifact: `reports/mdc_mexico_guatemala_small_corpora_summary.tsv`. |
| MLCommons Multilingual Spoken Words | Derived Spanish, Portuguese, and Guarani word clips from Common Voice | 349h Spanish + 58h Portuguese + 1.3h Guarani = 408.3h subset; 1,408,480 exact metadata rows | CC BY 4.0 | https://huggingface.co/datasets/MLCommons/ml_spoken_words | S2/S3 | Keyword-spotting/spoken-term-search corpus with alignments and both WAV/OPUS packaging. Derived from Common Voice sentence audio, so it is not additive to CV hours. Downloaded split metadata tarballs only, not audio, and counted Spanish 1,208,209 rows / 24,878 unique keywords / 12,461 speakers; Portuguese 199,986 rows / 5,654 keywords / 716 speakers; Guarani 285 rows / 23 keywords / 29 speakers. Useful for lexical/phonetic coverage, KWS, forced-alignment sanity checks, and Guarani keyword coverage. Derived summary: `reports/mlcommons_spoken_words_es_pt_gn_summary.tsv`. |
| SIFT-50M Spanish instruction data | Spanish speech-text instruction tuning over MLS and Common Voice 15 source audio | 3.326M Spanish instruction examples: 2.9M closed-ended + 190K open-ended + 236K controllable-generation. Main Spanish source-audio ID lists contain 242,215 IDs; research-filtered Spanish MLS list adds 91,591 IDs. | CDLA-Sharing-1.0 for SIFT annotations; MLS and CV15 terms apply to source audio | HF: https://huggingface.co/datasets/amazon-agi/SIFT-50M ; paper: https://arxiv.org/abs/2504.09081 ; ACL PDF: https://aclanthology.org/2025.acl-long.681.pdf | S3 | Not additive audio. SIFT ships instruction JSONL and audio IDs, not the audio files. Global HF dataset-server reports 55,507,868 indexed rows across six configs and about 5.827GB parquet. Useful for instruction-tuned ASR/speech-text LLM stages after the acoustic backbone exists. Summary artifact: `reports/sift50m_spanish_instruction_summary.tsv`. |
| Distilled YODAS Spanish | YouTube Spanish, dialect mix unknown | 7,997.00 validated weak-label | CC BY 3.0 | https://huggingface.co/datasets/BSC-LT/distilled-yodas-spanish | S2/S3 | High-confidence subset of Spanish YODAS; 7,997h training/validation/test, derived by agreement among two verification models and YODAS references. Not all Latin American and not purely human-transcribed. |
| YODAS full Spanish portion | YouTube Spanish, dialect mix unknown | 37,000.00+ weak-label | CC BY 3.0 | https://huggingface.co/datasets/espnet/yodas | S3 | Full Spanish reservoir across 43M files. Use language ID, country/channel metadata, WER filtering, and dedupe before training. |
| MSR-86K / Whisper-large-v3 pseudo-labeled multilingual | Includes Spanish and Portuguese | Whisper pseudo-label HF table: Spanish 9,959.76h + Portuguese 8,024.19h = 17,983.95h at WER<20; stricter cuts 8,900.43h at WER<10, 4,065.25h at WER<5, 944.05h at exact-match/0% | CC BY 3.0 on Whisper pseudo-label HF card; MSR-86K gated/restricted from this environment | Whisper pseudo-label HF: https://huggingface.co/datasets/bofenghuang/stt-pseudo-labeled-whisper-large-v3-multilingual ; MSR-86K: https://huggingface.co/datasets/Alex-Song/MSR-86K | S3 | Web-scale pseudo-label source. Spanish subsets: MCV 446.01h, MLS 844.79h, VoxPopuli 139.52h, mTEDx 150.89h, YODAS shards 8,378.54h at WER<20. Portuguese subsets: MCV 21.75h, MLS 147.01h, mTEDx 131.71h, YODAS shards 7,723.72h at WER<20. Non-additive to source corpora and YODAS/Granary; use for weak ASR pretraining after dedupe and stricter WER thresholds. |
| MOSEL | European Spanish and Portuguese plus broader EU-language transfer | Spanish 38,997h total: 17,471 labeled + 21,526 unlabeled/pseudo-label. Portuguese 23,018h total: 5,492 labeled + 17,526 unlabeled/pseudo-label. HF pseudo-label release is 441,206h globally. | HF pseudo-label release CC BY 4.0; collection is open-source-compliant per paper, with source-level terms | HF: https://huggingface.co/datasets/FBK-MT/mosel ; GitHub: https://github.com/hlt-mt/mosel ; paper: https://arxiv.org/abs/2410.01036 | S3 | Large transfer reservoir for weak ASR/SSL, not Latin America-specific. HF is public/ungated and exposes es/pt `train_voxpopuli` and `train_youtubecommons` TSVs with text, duration, LID, hallucination flags, source id, offsets, and translation fields where available. Non-additive with Common Voice, CoVoST2, FLEURS, MLS, VoxPopuli, YouTube-Commons, Granary/YODAS, and Whisper-pseudo-label rows. Summary artifact: `reports/mosel_es_pt_summary.tsv`. |
| NVIDIA Granary / YODAS-Granary | Spanish and Portuguese weak ASR/AST transfer; mostly European and web-video sources | NVIDIA Granary YouTube-caption ASR: 2,133.51h es + 959.46h pt; AST: 2,048.61h es + 940.30h pt. NVIDIA VoxPopuli rows: 2.79M es ASR / 2.23M es AST / 2.28M pt ASR / 2.02M pt AST, hours still to compute. ESPnet YODAS-Granary Spanish: 1,151.34h ASR-only + 28,739.81h AST | CC BY 3.0 | NVIDIA: https://huggingface.co/datasets/nvidia/Granary ; ESPnet: https://huggingface.co/datasets/espnet/yodas-granary | S3 | Less Latin American, but large weak ASR/AST reservoir for transfer. Hours above are computed from HF dataset-server row counts and `duration` means where available; VoxPopuli configs exposed row counts but not duration stats in this pass. Keep separate from LA evaluation and audit overlap with VoxPopuli, YODAS, and Distilled YODAS before training. |

## Archive And Reservoir Leads

These are not yet counted as training hours. They are where the next order of
magnitude may come from, especially for weakly supervised pretraining.

| Reservoir | Geography / languages | License / access | Stage | How to exploit |
|---|---|---|---|---|
| AILLA | Americas Indigenous language documentation | Mixed archive terms | S4 | Search by ISO/language, prioritize audio with ELAN/EAF, Toolbox, Praat, or PDF transcripts. |
| ELAR / Endangered Languages Archive | Global, many Latin American collections | Mixed archive terms, often login | S4 | Same as AILLA; extract aligned tiers where present. |
| PARADISEC | Pacific-heavy but has Americas leads | Mixed | S4 | Lower priority for Latin America but worth language-code sweep. |
| CLARIN.SI and CLARIN VLO | Bribri, Huqariq-related, other curated corpora | Mixed | S4 | Use metadata search for speech/audio/transcripts. |
| University repositories | UCR, PUCP, Universidad de Chile, UNAM, etc. | Mixed | S4 | Search theses and supplementary corpora for ASR, phonetics, oral corpus, emotion speech. |
| Community radio and Indigenous media | Mexico, Guatemala, Peru, Bolivia, Paraguay, Chile, Brazil, Colombia, Ecuador | Usually no clean license | S4 | Build unlabeled pretraining set; use Whisper/ASR bootstrap, language ID, VAD, diarization, then human spot checks. |
| YouTube channels and podcasts | Indigenous-language education, sermons, news, oral histories | Usually no clean license | S4 | Highest-volume source if licenses ignored; record URLs, channel names, inferred language, and whether subtitles exist. |
| YODAS / Distilled YODAS / Granary | Spanish and Portuguese web video speech | CC BY 3.0 on HF datasets; source YouTube terms still need review | S3/S4 | Start with Distilled YODAS Spanish, then mine full YODAS for Mexican/Latin American channels via metadata, language ID, and ASR agreement filters. |
| MSR-86K and Whisper pseudo-label collections | Spanish/Portuguese web video speech | CC BY 3.0 on HF mirrors; source terms mixed; MSR-86K gated | S3/S4 | Use Whisper pseudo-label es/pt table as a weak-label reservoir after source overlap and quality estimation; revisit MSR-86K if access is granted. |
| SIFT-50M | Speech instruction data for speech-text LLMs; Spanish among five languages | CDLA-Sharing-1.0 annotations; source-audio terms from MLS, Common Voice 15, and VCTK | S3 | Use after acoustic pretraining for instruction-following ASR, acoustic QA, and controllable-generation experiments. Non-additive to MLS/Common Voice hours because SIFT references existing audio IDs. Summary artifact: `reports/sift50m_spanish_instruction_summary.tsv`. |
| MOSEL | EU-language open-source-compliant collection, including Spanish and Portuguese | HF pseudo-label release CC BY 4.0; source-level terms vary but curated for open-source-compliant use | S3/S4 | Use as a deduped European Spanish/Portuguese transfer pool. The es+pt total is 62,015h in the paper collection, but it overlaps several already recorded sources and is not Latin America-specific. Summary artifact: `reports/mosel_es_pt_summary.tsv`. |
| WorldSpeech | Human-transcribed parliamentary/public-institution speech from 127 language-region variants | CC BY-NC 4.0 overall; source-specific licenses per config | S1/S2 | Immediate supervised acquisition target for country-tagged Latin American Spanish and Brazilian Portuguese. Summary artifact: `reports/worldspeech_latin_america_summary.tsv`. |
| malaysia-ai Multilingual-TTS | Global TTS/speech-token meta-aggregation; includes Spanish, Portuguese, Haitian Creole, and mirrored Latin America-relevant configs | CC-BY-NC-4.0 aggregate on HF card; bundled source terms need per-config audit | S3/S4 | 141,718.7275 audio hours and 23.262B speech tokens across 150+ languages. Use as a packaging/acquisition shortcut and broad speech-token pretraining reservoir; do not count Latin America-relevant configs additively because several mirror existing sources. Summary artifact: `reports/multilingual_tts_meta_summary.tsv`. |
| VoxLingua107 | Spoken LID data from YouTube: Spanish 39h, Portuguese 64h, Guarani 2h, Haitian 96h | CC BY 4.0; source video copyright remains with original owners | S3/S4 | No ASR transcripts, but useful for language-ID, SSL, and routing/filtering. Official training archives sum to 201h for these four Latin America-relevant labels; total corpus is 6,628h across 107 languages plus a 1,609-segment manually verified dev set across 33 languages. Summary artifact: `reports/voxlingua107_latin_relevant_summary.tsv`. |
| SIL Bloom Speech | Read/story speech in 56 languages, including Mayan, Oto-Manguean, Chocoan, Spanish, and Portuguese configs relevant to Latin America | Gated HF non-commercial terms with sample-level Creative Commons license fields | S3 | Public card lists Latin America-relevant configs and split counts; paper reports 428h globally. Accept gated HF terms and run per-config duration/license extraction before counting hours. Summary artifact: `reports/latin_contact_and_bloom_leads_summary.tsv`. |
| MLCommons Unsupervised People's Speech | Archive.org audio, multilingual including Spanish/Portuguese likely but exact LA split unknown | CC-BY and CC-BY-SA per MLCommons/HF card | S3/S4 | Over 1M hours of audio and 821,412+ detected speech hours across 89+ languages. HF card currently has weak language metadata, so mine manifests with LID for Spanish, Portuguese, Haitian Creole, Guarani, and Indigenous-language hits before counting. |
| Meta MMS / MMS-lab | New Testament readings, many Latin America Indigenous languages | MMS code/model weights CC BY-NC 4.0; underlying scripture audio/text source terms from Faith Comes By Hearing, goto.bible, bible.com need audit | S3/S4 | Paper reports 55k hours in MMS-lab-U and 49k hours with text+audio in MMS-lab across 1,130 languages; broader pretraining used 491k hours across 1,406 languages. MMS ASR coverage page confirms many LA languages/codes, including Aymara `ayr`, Guarani `grn`, Garifuna `cab`, Wayuu `guc`, Mapudungun `arn`, Bribri `bzd`, Toba `tob`, Shipibo `shp`, Kaqchikel/Mam/Poqomchi, multiple Nahuatl, Mixtec, Mazatec, Zapotec, Totonac, Quechua, and Yucatec Maya varieties. Treat as scripture-domain and likely overlapping with CMU Wilderness/Bible.is until manifests are compared. |
| MMS unlab / `espnet/mms_ulab_v2` | Unlabeled speech across 4,023 language tags / 2,813 observed ISO-code values in full parquet scan | HF dataset card license CC BY-NC-SA 4.0; MMS model/code license is CC BY-NC 4.0; underlying scripture audio source terms still need audit | S3/S4 | Public HF mirror reports 8,900h unlabeled speech and exposes 115 parquet shards with 22,169 train examples. Full-shard DuckDB scan of `iso3` found 930 examples across 136 likely Latin America-relevant codes; see `reports/mms_ulab_v2_latin_america_iso_counts.tsv`. Top counts include `quh` 49, `vmk` 28, `guc` 27, `jmx` 27, `qvm` 25, `zab` 23, `qxu` 22, `top` 22, `ayr` 21, and `ngu`/`nhr` 20 each. Exact LA duration is not in metadata because audio is embedded MP3 bytes; compute with a dedicated decode/header pass before adding hours. |
| Bible/audio scripture sites | Many Indigenous languages | Highly variable | S4 | CMU Wilderness is the structured path; otherwise forced-align text/audio where possible. |
| Faithful Transcription Bible.is extraction | Bribri and Quechua examples; broader Bible.is languages | Source Bible.is terms; recipe/code terms to verify | S3/S4 | 2025 IJCNLP paper reports reproducible Bible.is extraction with Bribri 1,495 minutes and Quechua 1,376 minutes. Useful to refresh/validate CMU Wilderness-style scripture alignments; non-additive until IDs prove new audio. |
| Radio Haiti-Inter raw archive | Haitian Creole, French, mixed speech | Duke/HAL terms to verify | S4 | Use existing 50h transcribed corpus first; use VAD/raw archive for SSL and weak-label expansion. |
| Dialect/accent teaching archives | Spanish/Portuguese world, Latin America, Caribbean, diaspora speakers | Mixed site terms; often streaming-oriented | S4/S5 | OSU Voices of the Hispanic World has audio/video with transcripts and dialectological annotations. PALABRA has close to 850 Luso-Hispanic literary recordings and Indigenous Voices leads. IDEA and Speech Accent Archive are mostly English accent corpora but include Latin American speaker metadata/native-language snippets; useful for accent robustness and contact discovery. |
| Collection Bank / TLA Latin America archive leads | Matsigenka, Siona-Spanish, Awa Pit-Spanish, Ecuador Spanish, Purepecha, Mawayana/Wayana | Mixed/unclear; availability is public or other depending on record; terms not specified | S3/S4 | Cataloged leads sum to 465h with several transcription-type-unknown entries. Highest-value follow-up is the 250h Southern Peruvian Matsigenka lead, then Ecuador Spanish 110h, Siona-Spanish 47h, Awa Pit-Spanish 17h, Purepecha 27h, and Mawayana/Wayana 14h. Contact/access path points through `leiland@hum.leidenuniv.nl`. Summary artifact: `reports/collbank_latin_america_archive_leads_summary.tsv`. |
| Garifuna ELAN/archive leads | Garifuna, Belize/Honduras/Central America diaspora | Mixed/unclear; full corpus package not found yet | S4/S5 | A Grammar of Garifuna describes a database of WAV/MP4 media tied to EAF files with time-aligned Garifuna transcription and Spanish free translation tiers. ELDP also lists a Garifuna traditional song documentation project across Dangriga and New York. Find the corpus package/archive landing page and metadata spreadsheet before counting hours. Summary artifact: `reports/central_america_chibchan_garifuna_leads_summary.tsv`. |
| Chibchan and Panama/Caribbean archive follow-up | Naso/Teribe, Kuna/Guna, Talamancan Bribri, Bastimentos Creole, Malecu | ELDP/ELAR/community access terms to verify; HF search negative for public ASR packages | S4/S5 | ELDP project search found Naso/Teribe, Kuna/Guna, Talamancan Bribri, and Bastimentos Creole documentation leads. A forced-alignment workflow paper mentions Bribri, Cabecar, and Malecu recordings as Costa Rica test data. HF API searches for Malecu, Teribe, Ngabere, Kuna/Guna, and Kogi found no stable public ASR dataset. Summary artifact: `reports/central_america_chibchan_garifuna_leads_summary.tsv`. |
| Wayuunaiki and Ticuna Arawakan/Amazonian leads | Wayuunaiki/Wayuu and Ticuna | HF public seeds; CLA nonprofit educational/personal/research terms for Ticuna | S2-S4 | Wayuunaiki adds 0.8766h measured public ASR rows from two HF repos, plus a missing/inaccessible train lead from a Whisper model card. CLA Ticuna search returned 302 item hits, 234 audio items, and several sampled audio bundles linked to transcription bundles. Summary artifact: `reports/arawakan_amazonian_archive_leads_summary.tsv`. |
| Chaco and Amazon follow-up leads | Enenlhet, Ashaninka/Campa, Awajun, Shuar/Jibaro; negative HF sweep for Wichi, Nheengatu, Pilaga, Mocovi, Ayoreo | HF CC BY-NC 4.0 for Enenlhet derivatives; CLA terms for archive items; restricted Shuar/Jibaro lead | S2-S5 | Enenlhet now has public Wav2Vec2 and Whisper feature datasets. CLA search found Ashaninka conversation, elicitation, music, and restricted transcribed/translated myth leads; Awajun online sound recordings; and restricted Shuar/Jibaro music-and-speech items. HF search was negative for Wichi/Mataco, Nheengatu/YRL, Shuar/Jivaro, Ashaninka/Asheninka, Pilaga, Mocovi, and Ayoreo. Summary artifact: `reports/chaco_amazon_followup_leads_summary.tsv`. |
| Mayan/Nawat follow-up leads | Quiche/K'iche', Sakapulteko, Mam, Tseltal text support; negative HF/CLA sweep for several Mayan/Nawat targets | CLA terms for audio archives; HF text-only rows have mixed/no license and no speech modality | S3-S5 | CLA Quiche search returned 114 item hits with 108 audio items / 110 assets; Mam search returned 498 item hits with 425 audio items / 999 assets. Tseltal HF hits are text-only translation resources. Kaqchikel, Q'eqchi', Nawat/Pipil, Itza/Mopan/Lacandon, Poqomchi/Poqomam, Achi, Awakateko, and Uspanteko remain search-negative for public speech in this pass. Summary artifact: `reports/mayan_nawat_followup_leads_summary.tsv`. |
| Aymara / Guarani-Jopara / Mapuche archive follow-up | Aymara archive positives; CEGPA audited counts; Jopara text-only HF; weak/negative Mapudungun, Miskitu, Wichi/Qom, Nawat/Pipil, Lenca public search results | CLA terms for archive items; AILLA terms to audit; HF Jopara text license is Apache-2.0 for the Capibara mirror and unclear for some variants | S3-S5 | CLA Aymara search returned 231 item hits, 211 audio items, and 444 summed audio assets; AILLA Aymara adds 15 audio+transcript+translation recordings. CEGPA now has audited CLA counts of 15 items, 14 audio items, and 56 assets. HF Jopara resources are text-only. Public HF/CLA search remained negative or non-countable for Wichi/Qom/Toba, Nawat/Pipil, Mapudungun beyond existing AVENUE/IWSLT, and Lenca. Summary artifact: `reports/aymara_guarani_mapuche_archive_followup_summary.tsv`. |
| Amazonian Tupi/Cariban/Xingu follow-up | Kawahiva, Kawaiwete, Mỹky/Manoki, Xavante, Kuikuro, Awetí; weak/negative HF/CLA for several Tukanoan/Naduhup/Cariban names | CLA terms for archive items; TLA/DOBES access levels and Code of Conduct for Kuikuro/Awetí; no relevant HF speech licenses found | S3-S5 | CLA collection-filter counts found Kawahiva 55 items / 46 audio / 715 assets; Kawaiwete 14 items / 11 audio / 47 assets; Mỹky/Manoki 93 items / 85 audio / 182 assets across three collections; Xavante 2 collection items / 1 audio / 8 assets. TLA/DOBES Kuikuro reports 113 sessions, 99 audio recordings, 18 videos, and 41 annotations; Awetí TLA says much spoken-text material has at least transcription. HF search was negative for public ASR/audio packages across this cluster. Summary artifact: `reports/amazonian_tupi_cariban_xingu_archive_leads_summary.tsv`. |
| Government language institutes | INALI, Peru Ministry of Culture, Paraguay language bodies, Chile Mapuche resources | Mixed | S5 | Often useful for text prompts, dictionaries, sentence corpora, outreach. |

## Acquisition Order

1. Pull S1/S2 data with transcripts: Common Voice v26 Indigenous, CV Spanish,
   CV Portuguese, Common Voice Spontaneous v3 Indigenous corpora plus the
   older shared-task bundle for split/evaluation manifests,
   Omnilingual Nahuatl/Zapotec, Huqariq, Mapudungun AVENUE/IWSLT,
   CORAA, NURC-SP, MuPe, TAGARELA, Killkan, Mocho'/Upper Napo Kichwa
   fieldwork leads, FLEURS es_419/pt_br, MLS
   Spanish/Portuguese, CIEMPIESS/HF Spanish corpora, Juchitan Zapotec HF,
   Quechua HF leads, GlobalPhone/M-AILABS/CSS10/CML-TTS/TTS-Portuguese
   read-speech leads, Common Voice Spontaneous Spanish, Spanish CV17 `other`
   automatic verification metadata, Bangor/New Mexico code-switching corpora,
   MLCommons Spoken Words es/pt/gn, and Distilled YODAS Spanish.
2. Pull AmericasNLP 2022 competition scripts and data. Normalize Bribri,
   Guarani, Kotiria, Wa'ikhana, and Quechua into a shared manifest format.
3. Pull Siminchik/Lurin/IWSLT Quechua access paths, but mark overlaps so the
   1h40 translated IWSLT sets and 48-60h ASR subsets are not double-counted
   against Siminchik.
4. Keep searching for a direct Jopara/Jophara Guarani speech artifact. HF now
   has public Jopara/Guarani text-only instruction datasets, but no ASR/audio
   package from this pass. Pull IARPA Babel Guarani if access exists,
   Enenlhet via AILLA/community permission if available, Wayuu CO test,
   Quechua Collao, and Bribri oral corpus. Mark
   restricted/ND/NC/provenance-awkward licenses in the manifest, but still
   preserve metadata.
5. Download OpenSLR Latin American Spanish packs SLR61, SLR71-SLR75, SLR67,
   plus OpenSLR SLR89, SLR92, SLR107, SLR147, and SLR148 for Mexican
   Indigenous speech, then compute exact durations from audio manifests. SLR61,
   SLR71, and SLR72 now have HF-derived duration checks; still pull original
   OpenSLR manifests for file-level provenance and dedupe.
6. Pull restricted/paid leads if access exists: LDC Fisher/CALLHOME Spanish,
   HUB5/CALLFRIEND Spanish, Multi-Language CTS 2011 Spanish,
   Multi-Language CTS 2014 Spanish & Portuguese, LDC Nahuatl, ELRA
   Mexican/Argentina/Chile Spanish mobile corpora, CO.RA.PAN restricted
   pan-Hispanic radio corpus, RTVE/Albayzin broadcast,
   Dataocean,
   Shaip, MagicData, Nexdata Mexico and mixed Spain/Mexico/Venezuela Spanish,
   FutureBeeAI, UsergyAI, ud-nlp, WAR-WIN, LDC Spoltech/West Point Brazilian
   Portuguese, OGI-22 Brazilian Portuguese, GlobalPhone es/pt, LDC Spoken
   Language Sampler, IARPA Babel Haitian Creole, and Nexdata Brazilian
   Portuguese catalog rows.
7. Radio Haiti-Inter public sample and source paths are now verified; next pull
   the 6GB recordings and EAF bundle for checksums, local manifests, and audio
   duration verification, then mine the Duke archive beyond the 49h15m public
   sample.
8. Rebuild the highest-value CMU Wilderness alignments first: Nahuatl, Mixtec,
   Mayan, Quechua/Quichua, Aymara, Guarani, Totonac, Shipibo, Cora, and
   Cabecar. Keep scripture-domain flags separate from conversational/read
   prompt corpora.
9. MMS unlabeled full-shard row counts are now computed for likely Latin America
   ISO codes; next compute MP3 durations and compare scripture audio/text IDs
   against CMU Wilderness and Faithful Transcription before adding any hours.
10. VoxLingua107 es/pt/gn/ht official archives are now summarized in
   `reports/voxlingua107_latin_relevant_summary.tsv` with 201h total; next use
   them to improve LID/routing filters before large YouTube/radio/podcast
   expansion.
11. Pull Roda Viva interview metadata/transcripts, sample audio/video extraction,
    and test forced alignment before deciding whether to scale it as BP ASR data.
12. Refresh Bible.is extraction paths with the Faithful Transcription scripts
    and compare Bribri/Quechua IDs against CMU Wilderness before counting hours.
13. Start archive sweep by ISO code: AILLA, ELAR, CLARIN VLO, institutional
    repositories, then YouTube/radio/podcast reservoirs.
14. Sweep dialect/accent archives for small but clean evaluation clips: OSU
    Voices of the Hispanic World, PALABRA/Indigenous Voices, IDEA, and Speech
    Accent Archive.

## Manifest Fields To Capture

Minimum fields for every corpus:

| Field | Reason |
|---|---|
| dataset_id | Stable internal ID. |
| source_url | Reproducibility and license audit. |
| license | Record even if not filtering. |
| language_code | ISO 639-3/BCP-47 where possible. |
| language_name | Human-readable display. |
| country_region | Mexico/Peru/Bolivia/etc. |
| family | Transfer grouping. |
| split | train/dev/test/raw/unlabeled. |
| audio_path | Local or object-store path. |
| duration_sec | Required for training budget. |
| transcript | Normalized transcript. |
| raw_transcript | Original transcript before normalization. |
| speaker_id | If available. |
| source_type | read, prompted, conversational, radio, scripture, interview, etc. |
| quality_flags | clipping, music, overlap, noise, language mismatch. |
| permission_notes | Any constraints or provenance notes. |

## Immediate Search Backlog

High priority:

- Huqariq paper-level language/hour splits are now recorded; still need direct
  corpus access or author contact for file-level metadata, checksums, and the
  current release/license state.
- Re-run the Common Voice v26 Latin America locale audit from ISO/family lists,
  not only language-name filters; the second pass added Huarijio, Jaqaru,
  Matses, and Nüpode Huitoto.
- Pull Common Voice Spontaneous v3 Indigenous corpora and reconcile v3 totals
  against the older shared-task train/dev split table.
- Pull the 36 Latin America Omnilingual ASR configs for acquisition manifests
  and dedupe; exact duration-column sums are now recorded, but file-level
  checksums/source IDs still need to be preserved.
- Pull Spanish CV17 `other` automatic-verification metadata; compute accent,
  country, speaker, and source-audio overlap against Common Voice v17/v26.
- Pull Common Voice Spontaneous Speech 3.0 Spanish and keep it separate from
  scripted CV Spanish because its validated subset is only 0.03h.
- Pull CoVoST 2 es/pt metadata and map clip IDs back to Common Voice v4 so the
  English translations can be used without double-counting audio.
- Search AILLA for Enenlhet `tmf` and the Le Ferrand 2024 corpus; record
  access restrictions, consent terms, and whether the ~5h ASR subset can be
  obtained separately from the >120h raw archive.
- Pull Bangor Miami and New Mexico Spanish-English code-switching corpora and
  normalize CHAT/prosodic transcription into the common ASR manifest schema.
- Keep searching for a direct Jopara/Jophara Guarani speech artifact; current
  HF search found only text/parquet instruction or conversation datasets, so
  the earlier ~19.29h speech lead is still uncounted.
- Compute exact MLS Portuguese duration from the downloaded manifest rather than
  relying on the secondary ~168h citation.
- Download NURC-SP and compare source corpus IDs against CORAA v1.1 to confirm
  non-overlap.
- Killkan is now summarized in `reports/killkan_hf_github_summary.tsv`: HF has
  3,753 ASR-ready MP3+sentence rows / 3.8568h by dataset-server stats, while
  the GitHub source repo preserves ELAN, media segments, 20 master MP3 files,
  and one UD-style CoNLL-U file.
- IWSLT 2023-2026 Quechua GitHub repos are now summarized in
  `reports/iwslt_quechua_github_summary.tsv`. The public repo audio is mostly
  repeated Siminchik train/valid/test material plus 2025/2026 Huqariq-derived
  synthetic-translation audio; 48-60h Siminchik ASR remains an external Drive/
  website lead, and 2026 cross-links the Quechua Collao Figshare corpus.
- Pull Mapudungun AVENUE from GitHub/CMU audio URL and inspect Mapuzugun HF
  files for exact train/dev/test duration and overlap with AVENUE. IWSLT 2026
  HF is now confirmed gated CC BY-NC-SA 3.0 with 49,704 rows, but duration sums
  require gated access/authentication.
- Field Matters 2025 Mocho' and Upper Napo Kichwa rows are now tied to ELAR
  archive identifiers in `reports/fieldmatters_mocho_upper_napo_summary.tsv`.
  Remaining work is login/file-level audit of access tiers, speaker consent,
  and original EAF/TextGrid/transcription formats before adding the 11.18
  cleaned hours to the clean total.
- Shipibo-Konibo TTS corpus artifact is now identified as a public Google Drive
  ZIP (`SK001.zip`, 1.9G) and summarized in
  `reports/shipibo_konibo_tts_summary.tsv`; remaining work is downloading or
  listing the ZIP manifest, checking text/audio license beyond open-access
  thesis/paper metadata, and deduping against Huqariq and CMU Wilderness
  Shipibo before additive counting.
- Rebuild and inspect CMU Wilderness alignments for the top 20 duration entries
  and every Mexico-relevant entry.
- MMS unlabeled full-shard ISO row counts are in
  `reports/mms_ulab_v2_latin_america_iso_counts.tsv` (930 examples across 136
  likely LA-relevant codes); remaining MMS work is exact MP3 duration extraction,
  model-support joins (`mms1b_l1107`, `mms1b_all`, LID 4017), and overlap flags.
- For MMS/MMS-lab, specifically inspect Aymara, Guarani, Garifuna, Wayuu,
  Bribri, Toba/Qom, Shipibo, Mapudungun, Kaqchikel, Mam, Poqomchi, Yucatec
  Maya, Nahuatl, Mixtec, Mazatec, Zapotec, Totonac, and Quechua varieties.
- AmericasNLP TrainDev and public ASR test-input archives are now measured
  exactly from wav durations. Remaining work is dedupe against source corpora
  (Bribri oral corpus, Guarani CV/Babel leads, ELAR Kotiria/Wa'ikhana,
  Siminchik/Quechua) and recovery of any official test labels if released.
- CIEMPIESS TEST and Complementary now have HF duration estimates
  (8.13h and 0.94h); dedupe CIEMPIESS Light, LDC2015S07, LDC2017S23,
  and LDC2019S07 before adding all CIEMPIESS rows together.
- Download OpenSLR SLR89, SLR92, and SLR107 audio/manifests for acquisition
  and checksums; public papers/PDF now record exact supervised-hour counts,
  but we still need file-level manifests for dedupe and train/dev/test rebuilds.
- Mayan Voice is now verified from HF API/statistics: 2,535 rows, 32 speakers,
  4.3646h derived from the HF audio mean, and a proposed source-diverse
  speaker-heldout split sketch is in
  `reports/mayan_voice_speaker_split_sketch.tsv`. Remaining work is to download
  the parquet and compute exact per-speaker durations from audio bytes.
- Download SLR147/SLR148 and the MDC Nahuatl audio/transcript packages, then
  dedupe by filename, speaker, date, and language variety.
- TAGARELA HF/project/paper metadata is now summarized in
  `reports/tagarela_hf_manifest_summary.tsv`: one train split, 7,111,196 rows,
  1,764 parquet shards, 1.212TB download size, 8,972h project/paper hours,
  8,130h pt-BR, 842h pt-PT, and 2,800h clean-speech subset. Remaining work is a
  full-shard duration/accent scan because source metadata has an unresolved
  row-count versus mean-duration inconsistency.
- Audit the expanded Brazilian Portuguese vendor catalog: DataoceanAI
  King-ASR-816/634/207/331/154/082/868-9, MagicHub ASR-SBPSC, FutureBeeAI
  pt-BR, Speech-data Portuguese, ELRA-S0445, Nexdata 104h telephone, Nexdata
  127h mobile conversation, and ud-nlp Portuguese. Mark likely duplicates
  against ELRA-S0228-74/S0445, Nexdata, MagicHub, and existing Dataocean rows
  before any additive count.
- Audit the expanded Spanish DataoceanAI catalog/HF cards: Mexican mobile/in-car
  1,327.59h/301.7h/357h, Argentina 570h/474h/21.81h, Latin American Spanish
  89h, Colombian Spanish 200h/225.5h, Spanish business meetings 200-212h,
  Mexican Spanish emotion 170h/33.18h, and American Spanish emotion
  100h/30.5h. Verify dialect, transcript language, and whether HF cards are
  only catalog stubs.
- Audit the expanded paid Spanish catalog family: ELRA desktop/mobile
  Argentina/Mexico/Chile, ELRA-S0462/S0464, US Spanish Speecon, Nexdata
  227h/500h/762h/Mexico rows, Nexdata 189h Latin American child speech,
  Speech-data.ai Spanish, DataoceanAI, Shaip, MagicData/MagicHub, FutureBeeAI,
  and UsergyAI. Treat all as possibly syndicated until IDs, speakers, and
  scripts prove non-overlap.
- Roda Viva paper metrics are now captured: 713 transcript documents, 556,671
  V0.1 sentences, 364 interviews with video, and 308 PT-BR video interviews
  totaling 446h18m49s by Table 4. Remaining work is portal/GitHub corpus
  acquisition, media URL extraction, exact per-episode duration validation, and
  transcript/video alignment on 5-10 episodes.
- MuPe Life Stories direct HF path is now found as `nilc-nlp/CORAA-MUPE-ASR`;
  manifest summary is in `reports/mupe_hf_manifest_summary.tsv`. Remaining
  work is a full duration-column sum by split/speaker group and explicit license
  confirmation, because the HF card has no license tag.
- TaRSila raw BP Zenodo is now file-manifested: 16 open CC BY 4.0 tarballs,
  31,694,742,226 bytes, and about 800 raw MP3 hours without transcriptions.
  Remaining work is download/extract sampling, exact decoded-duration audit, and
  corpus-ID dedupe against CORAA/NURC/C-ORAL before supervised use.
- Juchitan Zapotec HF transcripts are verified in `train.csv`/`test.csv`;
  remaining work is provenance/source confirmation, Latin-1 transcript
  normalization, and dedupe against any upstream Juchitan Zapotec collection.
- Quechua HF leads are now summarized in
  `reports/quechua_hf_leads_summary.tsv`: 50.4319h transcript-bearing across
  current Zeal-Nir, CS224S train+validation, CS224S emotion/Quechua Collao mirror,
  and Cuzco Bible
  rows, plus 1.0469h of CS224S/Ocongate unlabeled or classification seed audio.
  Remaining work is provenance/source recovery and dedupe against
  Siminchik/Huqariq/Bible.is/IWSLT.
- Quechua Collao Figshare is now verified: 12,420 WAV segments, 15h15m15s,
  public CC BY 4.0, one 3,790,543,552-byte ZIP, 7 speakers, acted emotion/read
  speech. The CS224S emotion HF dataset is best treated as a mirror-like
  derivative/acquisition path, not additive new audio.
- Verify CETUC access and terms, then decide whether to use it as controlled
  read-speech Portuguese transfer.
- Pull FalaBrasil HF/GitHub manifests and separate additive corpora
  (Constituicao, LapsBM, CodDef, MF alignment seed, and the older LapsStory
  public/full lead) from repackaged CETUC, Spoltech, WestPoint, VoxForge, and
  Sidney copies.
- Verify Sidney/SID, VoxForge Portuguese MDC, Tugao, G Neutral Speech, CSLU
  Spoltech, West Point Brazilian Portuguese, and FalAR access/licensing.
- Inspect LDC CALLHOME Spanish Second Edition, HUB5/CALLFRIEND Spanish, and
  Multi-Language CTS 2011/2014 if institutional access exists; keep ASR
  transcripts separate from LID-only telephone audio.
- Request/inspect RTVE/Albayzin database access and build a non-Latin-America
  Spanish broadcast tier: RTVE2018/2020/2022/2024, LIP-RTVE, and any CCMA/CARTV
  partitions with transcript/alignment metadata.
- Pull LIP-RTVE and ASR-SpCSC if available without custom approval; mark overlap
  with RTVE source material and Spain-only domain flags.
- Run a vendor/procurement dedupe audit for ELRA, Dataocean, Shaip, MagicData,
  Nexdata, FutureBeeAI, UsergyAI, ud-nlp, WAR-WIN, and Brazilian Portuguese
  commercial rows before treating catalog hours as additive.
- Pull Distilled YODAS Spanish manifests and compute channel/country/domain
  metadata if available; keep it in a weak-label tier separate from clean ASR.
- MLCommons Spoken Words metadata for Spanish, Portuguese, and Guarani is now
  counted in `reports/mlcommons_spoken_words_es_pt_gn_summary.tsv`: 1,408,480
  exact word-clip rows across 30,555 language-specific keyword counts. Remaining
  work is Common Voice source-release overlap mapping before using the 408.3h
  derived word-clip subset as lexical/phonetic augmentation.
- Mine MLCommons Unsupervised People's Speech manifests for Spanish,
  Portuguese, Haitian Creole, Guarani, and Indigenous-language hits; compute VAD
  speech hours and source Archive.org IDs before treating it as SSL data.
- Pull MInDS-14 es-ES and pt-PT only as compact ASR/SLU benchmark data; it is
  Spain/Portugal banking-intent speech, not Latin America, and should not affect
  regional training totals.
- Re-run Bible.is extraction using Faithful Transcription for Bribri and Quechua
  first, then compare file IDs, durations, and transcripts against CMU Wilderness.
- Radio Haiti-Inter public Zenodo sample is verified with direct audio,
  transcription, and EAF files; next download `recordings.zip` and `eaf.zip`,
  compute checksums/manifests, and mine Duke's 5,314 online components beyond
  the 49h15m public VAD sample.
- Pull CMU Haitian Creole, starting with the `jsbeaudry` HF mirror, and dedupe
  the now-computed 17.37h mirror against the CMU original before merging it with
  the Radio Haiti-Inter manifest.
- Zilora Haitian Creole is now verified as a 30-row public HF sample in the
  current repo, with one speaker and 0.049h derived from HF audio statistics.
  Treat as a contact/provenance lead until a larger release appears.
- Check institutional access for IARPA Babel Haitian Creole and LDC Spoken
  Language Sampler Sixth Release; compute exact es/pt/ht splits if available.
- Compute exact es/pt splits for gated MSR-86K if access is granted. For the
  Whisper-large-v3 pseudo-labeled multilingual collection, exact README table
  splits are recorded; next step is dedupe/source-ID reconciliation. For
  Granary, pull manifests for VoxPopuli es/pt configs because HF statistics
  exposed row counts but not duration means.
- `QomSSLab/multi_speaker_dataset*` is now treated as a false-positive/name
  collision, not Toba Qom data: the HF repos expose only 11.01GB and 6.21GB zip
  files, no README/card language metadata, no dataset-server rows, and no
  external Toba Qom evidence. Summary:
  `reports/qomsslab_false_positive_summary.tsv`.
- Search AILLA by these families first: Nahuan, Zapotec, Mixtec, Mixe-Zoque,
  Mayan, Quechuan, Aymaran, Tupian/Guarani, Mapuche, Chibchan, Arawakan,
  Panoan. Repeat the same family sweep in Collection Bank/TLA because this pass
  found 465h+ there, including the 250h Matsigenka lead.

Secondary:

- Search for Cabecar, Ngabere, Kuna/Guna, Garifuna, Pipil/Nawat, Kichwa,
  Shipibo-Konibo, Matsigenka, Huni Kuin, Qom, Mapuche/Mapuzugun alternate
  spellings. Shuar, Ashaninka, Tikuna/Ticuna, Nheengatu, Wichi, Pilaga,
  Mocovi, and Ayoreo now have at least one HF/CLA search pass recorded; follow
  CLA/AILLA/archive routes for the positives and keep the HF-negative results
  explicit.
- For Aymara, prioritize CLA collections 11099, 10003, and 10004 plus AILLA
  collection `ailla:274454`: enumerate files, recover transcripts/EAF/TextGrid
  or text attachments, compute audio durations, and dedupe against Huqariq,
  Common Voice, CMU Wilderness, and MMS scripture.
- For Mayan/Nawat, CLA/HF searches now record strong Quiche/K'iche'an and Mam
  archive positives, text-only Tseltal/K'iche' support, and negative public
  speech results for Kaqchikel, Q'eqchi', Nawat/Pipil, Itza, Mopan, Lacandon,
  Poqomchi/Poqomam, Achi, Awakateko, and Uspanteko in this pass.
- For Chibchan transfer, follow the NAACL 2024 Bribri/Cabecar sources:
  recover the exact Bribri oral/book audio manifests and watch for the Cabecar
  future release. Naso/Teribe, Kuna/Guna, Talamancan Bribri, Bastimentos
  Creole, and Malecu leads are now recorded; Kogi and Ngabere still need deeper
  archive/MMS/CMU sweeps because the HF API search was negative.
- For Garifuna, find the grammar database package or author/archive deposit
  containing the WAV/MP4+EAF files and metadata spreadsheet before counting
  hours.
- For Ticuna, enumerate or download the CLA Box-backed assets for collections
  2018-19, 2018-20, 2015-06, and 2019-12, then match audio file names to
  transcription bundles before counting hours.
- For Amazonian Tupi/Cariban/Xingu data, prioritize CLA Kawahiva collection
  11205, CLA Mỹky/Manoki collections 11313/11341/11388, CLA Kawaiwete 11195,
  then TLA/DOBES Kuikuro and Awetí. For each, enumerate files, detect EAF/
  transcript/field-note pairings, compute duration, and tag language provenance
  carefully because keyword hits can be cross-language or topic-only.
- Search national and university repositories for "corpus oral", "corpus de
  habla", "automatic speech recognition", "reconocimiento automatico del habla",
  "speech corpus", "audio transcriptions", and "ELAN".
- Search paid/restricted catalogs by country names too: Mexican, Argentinian,
  Chilean, Colombian, Peruvian, Puerto Rican, Venezuelan, Costa Rican,
  Dominican, Paraguayan, Bolivian, Ecuadorian, Uruguayan.

## Sources Used In This Pass

- Huqariq ACL Anthology: https://aclanthology.org/2022.lrec-1.537/
- Huqariq ACL PDF: https://aclanthology.org/2022.lrec-1.537.pdf
- Huqariq GitHub: https://github.com/rjzevallos/Huqariq
- Siminchik Zenodo: https://zenodo.org/records/3595354
- Siminchik paper PDF: https://lrec-conf.org/workshops/lrec2018/W14/pdf/4_W14.pdf
- Lurin/Southern Quechua augmentation paper: https://www.isca-archive.org/interspeech_2022/zevallos22_interspeech.pdf
- IWSLT 2023 Quechua data: https://github.com/Llamacha/IWSLT2023_Quechua_data
- IWSLT 2023 Quechua data GitHub API: https://api.github.com/repos/Llamacha/IWSLT2023_Quechua_data
- IWSLT 2023 Quechua data recursive tree API: https://api.github.com/repos/Llamacha/IWSLT2023_Quechua_data/git/trees/main?recursive=1
- IWSLT 2024 Quechua data: https://github.com/Llamacha/IWSLT2024_Quechua_data
- IWSLT 2024 Quechua data GitHub API: https://api.github.com/repos/Llamacha/IWSLT2024_Quechua_data
- IWSLT 2024 Quechua data recursive tree API: https://api.github.com/repos/Llamacha/IWSLT2024_Quechua_data/git/trees/main?recursive=1
- IWSLT 2025 Quechua data: https://github.com/Llamacha/IWSLT2025_Quechua_data
- IWSLT 2025 Quechua data GitHub API: https://api.github.com/repos/Llamacha/IWSLT2025_Quechua_data
- IWSLT 2025 Quechua data recursive tree API: https://api.github.com/repos/Llamacha/IWSLT2025_Quechua_data/git/trees/main?recursive=1
- IWSLT 2026 Quechua data: https://github.com/johneortega/IWSLT2026_Quechua_data
- IWSLT 2026 Quechua data GitHub API: https://api.github.com/repos/johneortega/IWSLT2026_Quechua_data
- IWSLT 2026 Quechua data recursive tree API: https://api.github.com/repos/johneortega/IWSLT2026_Quechua_data/git/trees/main?recursive=1
- Puno Quechua ASR paper: https://arxiv.org/abs/2605.28253
- Puno Quechua ASR repo: https://github.com/QuechuaBase/asr-puno-quechua
- Puno Quechua scripted MDC page: https://mozilladatacollective.com/datasets/cmn2cxfs801dvo107r5rkzmvx
- Puno Quechua spontaneous MDC page: https://mozilladatacollective.com/datasets/cmn1pujk200uno107g6el5r9y
- SIL Bloom Speech HF dataset: https://huggingface.co/datasets/sil-ai/bloom-speech
- SIL Bloom Library paper: https://aclanthology.org/2022.emnlp-main.590/
- Bangor Patagonia Welsh-Spanish MDC page: https://mozilladatacollective.com/datasets/cmmccfc5000efmu07ommi3zfr
- Bangor Patagonia TalkBank page: https://talkbank.org/biling/access/Bangor/Patagonia.html
- Spanish in Texas Corpus: https://corpus.spanishintexas.org/
- SpinTX about/terms page: https://spintx.org/about/
- CEGPA California Language Archive collection: https://cla.berkeley.edu/collection/?collid=11307
- California Language Archive terms: https://cla.berkeley.edu/using-cla.html
- California Language Archive CEGPA update: https://lx.berkeley.edu/news/cla-updates-27
- Vale Corpus project page: https://sites.google.com/ucsc.edu/multiling-corpus-of-paraguay/about-the-project
- Quechua Collao Figshare article API: https://api.figshare.com/v2/articles/20292516
- Quechua Collao Figshare file API: https://api.figshare.com/v2/articles/20292516/files
- Quechua Collao Figshare DOI: https://doi.org/10.6084/m9.figshare.20292516.v4
- Quechua Collao Figshare ZIP: https://ndownloader.figshare.com/files/37361143
- Quechua Collao Scientific Data paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC9789950/
- Quechua Collao qccCorpus GitHub: https://github.com/qccData/qccCorpus
- Quechua Collao qccCorpus GitHub API: https://api.github.com/repos/qccData/qccCorpus
- Quechua Collao qccCorpus recursive tree API: https://api.github.com/repos/qccData/qccCorpus/git/trees/main?recursive=1
- Killkan paper: https://aclanthology.org/2024.lrec-main.852/
- Killkan HF dataset: https://huggingface.co/datasets/ctaguchi/killkan
- Killkan HF API: https://huggingface.co/api/datasets/ctaguchi/killkan
- Killkan HF dataset-server size API: https://datasets-server.huggingface.co/size?dataset=ctaguchi%2Fkillkan
- Killkan HF dataset-server train statistics API: https://datasets-server.huggingface.co/statistics?dataset=ctaguchi%2Fkillkan&config=default&split=train
- Killkan HF dataset-server valid statistics API: https://datasets-server.huggingface.co/statistics?dataset=ctaguchi%2Fkillkan&config=default&split=valid
- Killkan HF dataset-server test statistics API: https://datasets-server.huggingface.co/statistics?dataset=ctaguchi%2Fkillkan&config=default&split=test
- Killkan GitHub: https://github.com/ctaguchi/killkan
- Killkan GitHub API: https://api.github.com/repos/ctaguchi/killkan
- Killkan GitHub recursive tree API: https://api.github.com/repos/ctaguchi/killkan/git/trees/main?recursive=1
- Killkan GitHub README: https://raw.githubusercontent.com/ctaguchi/killkan/main/README.md
- Field Matters 2025 paper with Mocho' and Upper Napo Kichwa ASR subsets: https://aclanthology.org/2025.fieldmatters-1.3/
- Field Matters 2025 paper PDF: https://aclanthology.org/2025.fieldmatters-1.3.pdf
- Mocho' ELAR collection: https://www.elararchive.org/dk0463
- Mocho' ELAR landing handle: http://hdl.handle.net/2196/aabc9f00-66d3-4d97-8aa7-e72ec3a10d86
- Mocho' ELAR citation handle: http://hdl.handle.net/2196/00-0000-0000-0010-7985-9
- Upper Napo Kichwa ELAR handle: http://hdl.handle.net/2196/00-0000-0000-000C-F5FB-A
- IWSLT 2026 low-resource track: https://iwslt.org/2026/low-resource
- Mapuzugun IWSLT 2026 dataset: https://huggingface.co/datasets/mengct00/Mapudungun_iwslt26
- Mapuzugun IWSLT 2026 HF API metadata: https://huggingface.co/api/datasets/mengct00/Mapudungun_iwslt26
- Mapudungun AVENUE corpus GitHub: https://github.com/mingjund/mapudungun-corpus
- Mapudungun AVENUE corpus paper: https://aclanthology.org/2020.lrec-1.350/
- Mapudungun AVENUE arXiv: https://arxiv.org/abs/1912.01772
- Shipibo-Konibo TTS paper: https://aclanthology.org/2025.americasnlp-1.1/
- Shipibo-Konibo TTS paper PDF: https://aclanthology.org/2025.americasnlp-1.1.pdf
- Shipibo-Konibo TTS PUCP thesis page: https://tesis.pucp.edu.pe/items/4872fc29-c95f-4035-b46f-2c9afd344577
- Shipibo-Konibo TTS PUCP thesis PDF: https://tesis.pucp.edu.pe/bitstreams/9b908efb-985e-44f4-80cf-c81aa4f8568b/download
- Shipibo-Konibo TTS corpus Drive: https://drive.google.com/file/d/1QpVnGTuXiSFM0T1M4u_mrjDonwKp_2aY/view?usp=sharing
- Bribri oral corpus: https://bribri.net/
- IARPA Babel Guarani LDC catalog: https://catalog.ldc.upenn.edu/LDC2019S08
- MDC Guarani search page: https://mozilladatacollective.com/datasets?q=Guarani
- MDC Jophara search page: https://mozilladatacollective.com/datasets?q=Jophara
- Guarani-Jopara HF text dataset, Capibara mirror: https://huggingface.co/datasets/Capibara-LLM/dataset-guarani-jopara-v01
- Guarani-Jopara HF text dataset, rubuntu source variant: https://huggingface.co/datasets/rubuntu/dataset-guarani-jopara-v01
- Guarani-Jopara HF text dataset, conversation variant: https://huggingface.co/datasets/Emilio407/dataset-guarani-jopara-v01-cnv
- AILLA Aymara Collection of Geraldine Quartararo PDF snapshot: https://iris.unipa.it/retrieve/3b5908c2-a329-4f09-a3be-196f19c3993f/Aymara%20Collection%20of%20Geraldine%20Quartararo%20%7C%20The%20Archive%20of%20the%20Indigenous%20Languages%20of%20Latin%20America.pdf
- CLA Berkeley Field Methods: Aymara collection: https://cla.berkeley.edu/collection/?collid=11099
- CLA Joseph O. Davidson, Jr. Aymara sound recordings collection: https://cla.berkeley.edu/collection/?collid=10003
- CLA Rosemary Beam de Azcona Aymara sound recordings collection: https://cla.berkeley.edu/collection/?collid=10004
- CLA Aymara sample elicitation item: https://cla.berkeley.edu/item/?bndlid=22278
- CLA CEGPA Guarani-Spanish collection: https://cla.berkeley.edu/collection/?collid=11307
- CLA Anne F. Foster Miskitu sound recordings collection: https://cla.berkeley.edu/collection/?collid=10219
- Wayuu CO test HF: https://huggingface.co/datasets/orkidea/wayuu_CO_test
- AmericasNLP 2022 ST/ASR page: https://turing.iimas.unam.mx/americasnlp/st.html
- AmericasNLP 2022 GitHub: https://github.com/AmericasNLP/americasnlp2022
- AmericasNLP 2022 public TrainDev data host: https://rcweb.dartmouth.edu/homes/f00458c/americasnlp2/
- AmericasNLP 2022 download script: https://raw.githubusercontent.com/AmericasNLP/americasnlp2022/master/scripts/download_data.sh
- AmericasNLP 2022 ASR test-input page: https://turing.iimas.unam.mx/americasnlp/TestInputs/download_test.html
- ESPnet AmericasNLP 2022 ASR baseline: https://github.com/espnet/espnet/tree/master/egs2/americasnlp22/asr1
- ASR advancements paper: https://arxiv.org/abs/2404.08368
- Meta Omnilingual ASR Corpus HF: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Meta Omnilingual ASR paper tag on HF: https://arxiv.org/abs/2511.09690
- HF dataset-server size API used for Omnilingual row counts: https://datasets-server.huggingface.co/size?dataset=facebook%2Fomnilingual-asr-corpus&config=amu_Latn
- HF dataset-server statistics API used for Omnilingual spot checks: https://datasets-server.huggingface.co/statistics?dataset=facebook%2Fomnilingual-asr-corpus&config=amu_Latn&split=train
- HF dataset tree used for Omnilingual parquet duration sums: https://huggingface.co/api/datasets/facebook/omnilingual-asr-corpus/tree/main/data/amu_Latn?recursive=false
- SIL ISO 639-3 code table used for Omnilingual code-name checks: https://iso639-3.sil.org/code_tables/download_tables
- CORAA GitHub: https://github.com/nilc-nlp/CORAA
- NURC-SP Audio Corpus GitHub: https://github.com/nilc-nlp/nurc-sp-audio-corpus
- NURC-SP Audio Corpus HF: https://huggingface.co/datasets/nilc-nlp/CORAA-NURC-SP-Audio-Corpus
- ASR-BPCSC MagicHub: https://magichub.com/datasets/brazilian-portuguese-conversational-speech-corpus/
- MuPe Life Stories paper: https://aclanthology.org/2025.coling-main.407/
- MuPe Life Stories GitHub: https://github.com/nilc-nlp/coling-mupe-asr
- MuPe Life Stories HF dataset: https://huggingface.co/datasets/nilc-nlp/CORAA-MUPE-ASR
- MuPe Life Stories HF API: https://huggingface.co/api/datasets/nilc-nlp/CORAA-MUPE-ASR
- MuPe Life Stories HF size API: https://datasets-server.huggingface.co/size?dataset=nilc-nlp%2FCORAA-MUPE-ASR
- MuPe Life Stories HF statistics API: https://datasets-server.huggingface.co/statistics?dataset=nilc-nlp%2FCORAA-MUPE-ASR&config=default&split=train
- TaRSila CORAA Versions page: https://sites.google.com/view/tarsila-c4ai/coraa-versions
- Roda Viva portal: https://rodaviva.fapesp.br/
- Roda Viva boundaries paper: https://aclanthology.org/2024.propor-2.22/
- Roda Viva boundaries paper PDF: https://aclanthology.org/2024.propor-2.22.pdf
- TaRSila raw BP speech Zenodo: https://zenodo.org/records/6794924
- TaRSila raw BP speech Zenodo API: https://zenodo.org/api/records/6794924
- C-ORAL-BRASIL I paper: https://aclanthology.org/L12-1358/
- CSLU Spoltech Brazilian Portuguese: https://catalog.ldc.upenn.edu/LDC2006S16
- West Point Brazilian Portuguese Speech: https://catalog.ldc.upenn.edu/LDC2008S04
- VoxForge Portuguese MDC: https://mozilladatacollective.com/datasets/cmp2gp36800m9mp072hodigy6
- Tugao 1.0 MDC: https://mozilladatacollective.com/datasets/cmiui8v3101cpnv074qwggdsj
- THLS GitLab repository: https://gitlab.com/lfelipesv/1000-sentences-thls-dataset
- THLS Zenodo record: https://zenodo.org/records/10416917
- THLS Zenodo API metadata: https://zenodo.org/api/records/10416917
- THLS blog page: https://lfelipesv.github.io/2018-10-23-thls-dataset/
- Nexdata Brazilian Portuguese telephone conversation: https://github.com/Nexdata-AI/104-Hours-Brazilian-Portuguese-Conversational-Speech-Data-by-Telephone
- Nexdata Brazilian Portuguese mobile conversation HF sample: https://huggingface.co/datasets/Nexdata/Brazilian_Portuguese_Conversational_Speech_Data_by_Mobile_Phone
- Nexdata Brazilian Portuguese mobile conversation GitHub: https://github.com/Nexdata-AI/127-Hours-Brazilian-Portuguese-Conversational-Speech-Data-by-Mobile-Phone
- Nexdata Brazilian Portuguese mobile conversation product: https://www.nexdata.ai/datasets/1209?source=Huggingface
- ELRA Brazilian Portuguese mobile speech 1,044h: https://catalog.elra.info/en-us/repository/browse/ELRA-S0445/
- Nexdata Brazilian Portuguese catalog/news page: https://www.nexdata.ai/company/news/885
- G Neutral Speech Kaggle lead: https://www.kaggle.com/datasets/mediatechlab/g-neutral-speech-female
- Brazilian Portuguese ASR dataset survey/summary: https://link.springer.com/article/10.1186/s13636-024-00388-w
- FalAR European Portuguese paper: https://arxiv.org/abs/2605.27062
- CAMOES ASR benchmark HF: https://huggingface.co/datasets/inesc-id/camoes_asr
- CAMOES ASR benchmark paper: https://arxiv.org/abs/2508.19721
- CAMOES ASR benchmark arXiv HTML: https://arxiv.org/html/2508.19721
- MLS OpenSLR SLR94: https://openslr.org/94/
- MLS Spanish MFA summary: https://mfa-models.readthedocs.io/en/latest/corpus/Spanish/Multilingual%20LibriSpeech%20Spanish.html
- GlobalPhone Spanish Latin American MFA summary: https://mfa-models.readthedocs.io/en/latest/corpus/Spanish/GlobalPhone%20Spanish%20%28Latin%20American%29%20v3_1.html
- GlobalPhone Spanish Latin American ELRA: https://catalogue.elra.info/en-us/repository/browse/ELRA-S0203/
- GlobalPhone Portuguese Brazilian MFA summary: https://mfa-models.readthedocs.io/en/latest/corpus/Portuguese/GlobalPhone%20Portuguese%20%28Brazilian%29%20v3_1.html
- GlobalPhone Portuguese Brazilian ELRA: https://catalogue.elra.info/en-us/repository/browse/ELRA-S0201/
- M-AILABS Spanish MFA summary: https://mfa-models.readthedocs.io/en/latest/corpus/Spanish/M-AILABS%20Spanish.html
- M-AILABS dataset mirror/readme: https://github.com/i-celeste-aurora/m-ailabs-dataset
- CSS10 Spanish: https://github.com/Kyubyong/css10
- CML-TTS project page: https://fredso.com.br/CML-TTS-Dataset/
- CML-TTS Hugging Face: https://huggingface.co/datasets/ylacombe/cml-tts
- CML-TTS OpenSLR SLR146: https://www.openslr.org/146/
- CML-TTS paper: https://arxiv.org/abs/2306.10097
- CML-TTS arXiv HTML statistics table: https://arxiv.org/html/2306.10097
- CML-TTS HF dataset-server size API: https://datasets-server.huggingface.co/size?dataset=ylacombe%2Fcml-tts
- CML-TTS HF Spanish train duration statistics API: https://datasets-server.huggingface.co/statistics?dataset=ylacombe%2Fcml-tts&config=spanish&split=train
- CML-TTS HF Portuguese train duration statistics API: https://datasets-server.huggingface.co/statistics?dataset=ylacombe%2Fcml-tts&config=portuguese&split=train
- TTS-Portuguese Corpus GitHub: https://github.com/Edresson/TTS-Portuguese-Corpus
- TTS-Portuguese Corpus paper: https://arxiv.org/abs/2005.05144
- MagicHub ASR-SBPSC Brazilian Portuguese scripted speech: https://magichub.com/datasets/brazilian-portuguese-scripted-speech-corpus/
- DataoceanAI Brazilian Portuguese mobile ASR King-ASR-816: https://dataoceanai.com/datasets/asr/brazilian-portuguese-speech-recognition-corpus-mobile/
- DataoceanAI Brazilian Portuguese conversational mobile King-ASR-634: https://dataoceanai.com/datasets/asr/brazilian-portuguese-conversational-speech-recognition-corpus-mobile/
- DataoceanAI Brazilian Portuguese desktop ASR King-ASR-207: https://dataoceanai.com/datasets/asr/brazilian-portuguese-speech-recognition-corpus-desktop-2/
- DataoceanAI Brazilian Portuguese telephone conversation King-ASR-331: https://dataoceanai.com/datasets/asr/brazilian-portuguese-conversational-speech-recognition-corpus-telephone/
- DataoceanAI Brazilian Portuguese mobile noisy ASR King-ASR-154: https://dataoceanai.com/datasets/asr/brazilian-portuguese-speech-recognition-corpus-mobile-2/
- DataoceanAI Brazilian Portuguese desktop ASR King-ASR-082: https://dataoceanai.com/datasets/asr/brazilian-portuguese-speech-recognition-corpus-desktop/
- DataoceanAI Brazilian Portuguese ITN mobile King-ASR-868-9: https://dataoceanai.com/datasets/asr/brazilian-portuguese-speech-recognition-corpus-itn-training-set-mobile/
- FutureBeeAI Portuguese Brazil conversation: https://www.futurebeeai.com/dataset/speech-dataset/general-conversation-portuguese-brazil
- Speech-data Portuguese Speech Dataset HF: https://huggingface.co/datasets/Speech-data/Portuguese-Speech-Dataset
- Speech-data Portuguese source page: https://speech-data.ai/datasets/portuguese/
- ud-nlp Portuguese telephone dialogues: https://huggingface.co/datasets/ud-nlp/portuguese-speech-recognition-dataset
- DataoceanAI Portugal Portuguese desktop: https://dataoceanai.com/datasets/asr/portuguese-speech-recognition-corpus-desktop/
- DataoceanAI Portugal Portuguese desktop+mobile: https://dataoceanai.com/datasets/asr/portuguese-speech-recognition-corpus-desktopmobile/
- DataoceanAI Portugal Portuguese telephone: https://dataoceanai.com/datasets/asr/portuguese-conversational-speech-recognition-corpus-telephone/
- OGI-22 paper lead: https://www.researchgate.net/publication/221487629_The_OGI_22_language_telephone_speech_corpus
- Spoltech/OGI-22 Brazilian Portuguese ASR paper: https://biblioteca.sbrt.org.br/articlefile/2656.pdf
- VoxLingua107 project page: https://cs.taltech.ee/staff/tanel.alumae/data/voxlingua107/
- VoxLingua107 bulk zip URL list: https://cs.taltech.ee/staff/tanel.alumae/data/voxlingua107/zip_urls.txt
- VoxLingua107 verified dev set: https://cs.taltech.ee/staff/tanel.alumae/data/voxlingua107/dev.zip
- VoxLingua107 paper: https://arxiv.org/abs/2011.12998
- OSU Voices of the Hispanic World: https://dialectos.osu.edu/
- PALABRA Archive streaming release note: https://blogs.loc.gov/international-collections/2022/10/national-hispanic-heritage-month-2022-palabra-archive-releases-50-new-streaming-recordings-loclr-blogint/
- PALABRA Indigenous Voices: https://guides.loc.gov/palabra-archive/indigenous-voices
- IDEA International Dialects of English Archive: https://www.dialectsarchive.com/
- Speech Accent Archive: https://accent.gmu.edu/
- FLEURS Hugging Face: https://huggingface.co/datasets/google/fleurs
- CIEMPIESS downloads: https://ciempiess.org/downloads
- CIEMPIESS Light HF: https://huggingface.co/datasets/ciempiess/ciempiess_light
- CIEMPIESS Balance HF: https://huggingface.co/datasets/ciempiess/ciempiess_balance
- CIEMPIESS FEM HF: https://huggingface.co/datasets/ciempiess/ciempiess_fem
- CIEMPIESS TEST HF: https://huggingface.co/datasets/ciempiess/ciempiess_test
- CIEMPIESS TEST HF dataset-server size API: https://datasets-server.huggingface.co/size?dataset=ciempiess%2Fciempiess_test&config=ciempiess_test
- CIEMPIESS TEST HF dataset-server statistics API: https://datasets-server.huggingface.co/statistics?dataset=ciempiess%2Fciempiess_test&config=ciempiess_test&split=test
- CIEMPIESS Complementary HF: https://huggingface.co/datasets/ciempiess/ciempiess_complementary
- CIEMPIESS Complementary HF dataset-server statistics API: https://datasets-server.huggingface.co/statistics?dataset=ciempiess%2Fciempiess_complementary&config=ciempiess_complementary&split=train
- Tele con Ciencia HF: https://huggingface.co/datasets/ciempiess/tele_con_ciencia
- CIEMPIESS TEDx Spanish HF: https://huggingface.co/datasets/ciempiess/tedx_spanish
- CIEMPIESS Wikipedia Spanish HF: https://huggingface.co/datasets/ciempiess/wikipedia_spanish
- CIEMPIESS LibriVox Spanish HF: https://huggingface.co/datasets/ciempiess/librivox_spanish
- CIEMPIESS VoxForge Spanish HF: https://huggingface.co/datasets/ciempiess/voxforge_spanish
- OpenSLR SLR61: https://www.openslr.org/61/
- Google i18n Argentina Spanish HF mirror: https://huggingface.co/datasets/ylacombe/google-argentinian-spanish
- Google i18n Argentina Spanish HF size API: https://datasets-server.huggingface.co/size?dataset=ylacombe%2Fgoogle-argentinian-spanish
- Google i18n Argentina Spanish HF female statistics API: https://datasets-server.huggingface.co/statistics?dataset=ylacombe%2Fgoogle-argentinian-spanish&config=female&split=train
- Google i18n Argentina Spanish HF male statistics API: https://datasets-server.huggingface.co/statistics?dataset=ylacombe%2Fgoogle-argentinian-spanish&config=male&split=train
- OpenSLR SLR71: https://www.openslr.org/71/
- Google i18n Chilean Spanish HF mirror: https://huggingface.co/datasets/ylacombe/google-chilean-spanish
- Google i18n Chilean Spanish HF female statistics API: https://datasets-server.huggingface.co/statistics?dataset=ylacombe%2Fgoogle-chilean-spanish&config=female&split=train
- Google i18n Chilean Spanish HF male statistics API: https://datasets-server.huggingface.co/statistics?dataset=ylacombe%2Fgoogle-chilean-spanish&config=male&split=train
- OpenSLR SLR72: https://www.openslr.org/72/
- Google i18n Colombian Spanish HF mirror: https://huggingface.co/datasets/ylacombe/google-colombian-spanish
- Google i18n Colombian Spanish HF female statistics API: https://datasets-server.huggingface.co/statistics?dataset=ylacombe%2Fgoogle-colombian-spanish&config=female&split=train
- Google i18n Colombian Spanish HF male statistics API: https://datasets-server.huggingface.co/statistics?dataset=ylacombe%2Fgoogle-colombian-spanish&config=male&split=train
- OpenSLR SLR73: https://www.openslr.org/73/
- OpenSLR SLR74: https://www.openslr.org/74/
- OpenSLR SLR75: https://www.openslr.org/75/
- OpenSLR SLR67 TEDx Spanish: https://www.openslr.org/67/
- OpenSLR SLR89 Yoloxochitl Mixtec: https://www.openslr.org/89/
- YMC / SLR89 Mixtec ASR paper: https://ar5iv.labs.arxiv.org/html/2101.10877
- YMC / SLR89 ACL Anthology paper: https://aclanthology.org/2021.eacl-main.96/
- OpenSLR SLR92 Puebla Nahuatl: https://www.openslr.org/92/
- Highland Puebla Nahuatl ASR/ST paper: https://aclanthology.org/2021.americasnlp-1.7/
- Highland Puebla Nahuatl ASR/ST PDF: https://aclanthology.org/2021.americasnlp-1.7.pdf
- OpenSLR SLR100 mTEDx: https://www.openslr.org/100/
- mTEDx paper: https://www.isca-archive.org/interspeech_2021/salesky21_interspeech.pdf
- RTVE databases: https://catedrartve.unizar.es/rtvedatabase.html
- Albayzin databases: https://catedrartve.unizar.es/albayzindatabases.html
- Albayzin/RTVE 2022 results and dataset summary: https://catedrartve.unizar.es/albayzin2022results.html
- LIP-RTVE GitHub: https://github.com/david-gimeno/LIP-RTVE
- LIP-RTVE LREC paper: https://aclanthology.org/2022.lrec-1.294/
- LIP-RTVE extension paper: https://www.isca-archive.org/iberspeech_2024/zaragozaportoles24_iberspeech.html
- ASR-SpCSC Spanish conversational speech corpus: https://magichub.com/datasets/spanish-conversational-speech-corpus/
- OpenSLR SLR107 Totonac Resources: https://www.openslr.org/107/
- SLR107 Totonac deposit PDF: https://openslr.trmal.net/resources/107/Deposit-Totonaco-for-ASR-Community.pdf
- Totonac ASR/SSL paper: https://arxiv.org/abs/2204.02470
- OpenSLR SLR108 MediaSpeech Spanish: https://www.openslr.org/108/
- OpenSLR SLR147 Veracruz Orizaba Nahuatl: https://www.openslr.org/147/
- OpenSLR SLR148 Tepetzintla Zacatlan Nahuatl: https://www.openslr.org/148/
- OpenSLR SLR39 Heroico: https://www.openslr.org/39/
- HF mirror SLR147 HQ Nahuatl: https://huggingface.co/datasets/voice-biomarkers/openslr-147-hq-Nahuatl
- HF mirror SLR148 HQ Nahuatl: https://huggingface.co/datasets/voice-biomarkers/openslr-148-hq-Nahuatl
- Juchitan Zapotec HF: https://huggingface.co/datasets/ChiangLz/zapotecojuchitan
- Juchitan Zapotec HF API: https://huggingface.co/api/datasets/ChiangLz/zapotecojuchitan
- Juchitan Zapotec HF file tree: https://huggingface.co/datasets/ChiangLz/zapotecojuchitan/tree/main
- Juchitan Zapotec HF recursive tree API: https://huggingface.co/api/datasets/ChiangLz/zapotecojuchitan/tree/main?recursive=1&expand=1
- Juchitan Zapotec HF train CSV: https://huggingface.co/datasets/ChiangLz/zapotecojuchitan/raw/main/train.csv
- Juchitan Zapotec HF test CSV: https://huggingface.co/datasets/ChiangLz/zapotecojuchitan/raw/main/test.csv
- Quechua AudioSet HF: https://huggingface.co/datasets/Zeal-Nir/quechua-audioset-4GB
- Quechua AudioSet HF API: https://huggingface.co/api/datasets/Zeal-Nir/quechua-audioset-4GB
- Quechua AudioSet HF dataset-server size API: https://datasets-server.huggingface.co/size?dataset=Zeal-Nir%2Fquechua-audioset-4GB&config=default
- Quechua AudioSet HF dataset-server statistics API: https://datasets-server.huggingface.co/statistics?dataset=Zeal-Nir%2Fquechua-audioset-4GB&config=default&split=train
- CS224S Quechua Project HF: https://huggingface.co/datasets/cportoca/CS224S_Quechua_Project
- CS224S Quechua Project HF API: https://huggingface.co/api/datasets/cportoca/CS224S_Quechua_Project
- CS224S Quechua Project HF dataset-server size API: https://datasets-server.huggingface.co/size?dataset=cportoca%2FCS224S_Quechua_Project
- CS224S Quechua Project HF dataset-server train statistics API: https://datasets-server.huggingface.co/statistics?dataset=cportoca%2FCS224S_Quechua_Project&config=default&split=train
- CS224S Quechua Project HF dataset-server validation statistics API: https://datasets-server.huggingface.co/statistics?dataset=cportoca%2FCS224S_Quechua_Project&config=default&split=validation
- CS224S Quechua Project HF dataset-server test statistics API: https://datasets-server.huggingface.co/statistics?dataset=cportoca%2FCS224S_Quechua_Project&config=default&split=test
- CS224S Quechua emotion HF: https://huggingface.co/datasets/cportoca/CS224S_Quechua_Project_emotion_dataset
- CS224S Quechua emotion HF API: https://huggingface.co/api/datasets/cportoca/CS224S_Quechua_Project_emotion_dataset
- CS224S Quechua emotion HF dataset-server statistics API: https://datasets-server.huggingface.co/statistics?dataset=cportoca%2FCS224S_Quechua_Project_emotion_dataset&config=default&split=train
- Cuzco Quechua Bible Audio HF: https://huggingface.co/datasets/pollitoconpapass/quechua-cuzco-bible-audio-dataset
- Cuzco Quechua Bible Audio HF API: https://huggingface.co/api/datasets/pollitoconpapass/quechua-cuzco-bible-audio-dataset
- Cuzco Quechua Bible Audio HF dataset-server statistics API: https://datasets-server.huggingface.co/statistics?dataset=pollitoconpapass%2Fquechua-cuzco-bible-audio-dataset&config=default&split=train
- Spanish MFA acoustic-model corpus summaries: https://mfa-models.readthedocs.io/en/latest/acoustic/Spanish/Spanish%20MFA%20acoustic%20model%20v2_0_0.html
- Google i18n Colombia MFA corpus summary: https://mfa-models.readthedocs.io/en/latest/corpus/Spanish/Google%20i18n%20Columbia.html
- VoxPopuli GitHub: https://github.com/facebookresearch/voxpopuli
- VoxPopuli HF dataset: https://huggingface.co/datasets/facebook/voxpopuli
- VoxPopuli HF size API: https://datasets-server.huggingface.co/size?dataset=facebook%2Fvoxpopuli
- VoxPopuli Spanish train statistics API: https://datasets-server.huggingface.co/statistics?dataset=facebook%2Fvoxpopuli&config=es&split=train
- VoxPopuli Spanish validation statistics API: https://datasets-server.huggingface.co/statistics?dataset=facebook%2Fvoxpopuli&config=es&split=validation
- VoxPopuli Spanish test statistics API: https://datasets-server.huggingface.co/statistics?dataset=facebook%2Fvoxpopuli&config=es&split=test
- FLEURS HF dataset-server size API for es_419: https://datasets-server.huggingface.co/size?dataset=google%2Ffleurs&config=es_419
- FLEURS HF dataset-server statistics API for es_419 train: https://datasets-server.huggingface.co/statistics?dataset=google%2Ffleurs&config=es_419&split=train
- FLEURS HF dataset-server size API for pt_br: https://datasets-server.huggingface.co/size?dataset=google%2Ffleurs&config=pt_br
- FLEURS HF dataset-server statistics API for pt_br train: https://datasets-server.huggingface.co/statistics?dataset=google%2Ffleurs&config=pt_br&split=train
- MInDS-14 HF dataset: https://huggingface.co/datasets/PolyAI/minds14
- MInDS-14 paper tag on HF: https://arxiv.org/abs/2104.08524
- MInDS-14 HF dataset-server size API for es-ES: https://datasets-server.huggingface.co/size?dataset=PolyAI%2Fminds14&config=es-ES
- MInDS-14 HF dataset-server statistics API for es-ES: https://datasets-server.huggingface.co/statistics?dataset=PolyAI%2Fminds14&config=es-ES&split=train
- MInDS-14 HF dataset-server size API for pt-PT: https://datasets-server.huggingface.co/size?dataset=PolyAI%2Fminds14&config=pt-PT
- MInDS-14 HF dataset-server statistics API for pt-PT: https://datasets-server.huggingface.co/statistics?dataset=PolyAI%2Fminds14&config=pt-PT&split=train
- CMU Wilderness GitHub: https://github.com/festvox/datasets-CMU_Wilderness
- LDC Fisher Spanish Speech: https://catalog.ldc.upenn.edu/LDC2010S01
- LDC Fisher Spanish Transcripts: https://catalog.ldc.upenn.edu/LDC2010T04
- LDC Fisher/CALLHOME Spanish-English ST: https://catalog.ldc.upenn.edu/LDC2014T23
- TalkBank CALLHOME Spanish lead: https://talkbank.org/ca/access/CallHome/spa.html
- LDC CALLHOME Spanish Second Edition: https://catalog.ldc.upenn.edu/LDC2026S04
- LDC CALLHOME Spanish Speech: https://catalog.ldc.upenn.edu/LDC96S35
- LDC CALLHOME Spanish Transcripts: https://catalog.ldc.upenn.edu/LDC96T17
- LDC HUB5 Spanish Telephone Speech Corpus: https://catalog.ldc.upenn.edu/LDC98S70
- LDC HUB5 Spanish Transcripts: https://catalog.ldc.upenn.edu/LDC98T27
- LDC CALLFRIEND Spanish Caribbean: https://catalog.ldc.upenn.edu/LDC96S57
- LDC CALLFRIEND Spanish Non-Caribbean: https://catalog.ldc.upenn.edu/LDC96S58
- TalkBank CALLFRIEND Spanish: https://talkbank.org/ca/access/CallFriend/spa.html
- LDC Multi-Language CTS 2011 Spanish: https://catalog.ldc.upenn.edu/LDC2018S12
- LDC Multi-Language CTS 2014 Spanish & Portuguese: https://catalog.ldc.upenn.edu/LDC2026S07
- LDC Spoken Language Sampler Sixth Release: https://catalog.ldc.upenn.edu/LDC2023S07
- LDC Nahuatl ethnobotanical corpus: https://catalog.ldc.upenn.edu/LDC2021S06
- MDC Zacatlan Tepetzintla Nahuatl Audio: https://mozilladatacollective.com/datasets/cmlcqxjwl01t8mm07wz7c08bz
- MDC Zacatlan Tepetzintla Nahuatl ASR: https://mozilladatacollective.com/datasets/cmls27zfd0043ma07mxvsz8zg
- MDC Zacatlan Transcriptions: https://mozilladatacollective.com/datasets/cmlct0jzu01s4nv07023lv3m3
- MDC Tequila-Zongolica Nahuatl: https://mozilladatacollective.com/datasets/cmpo51atc000mnu07idjb21pw
- MDC Tetelancingo Nahuatl: https://mozilladatacollective.com/datasets/cmhkl8z2a007rnr07p9bm5kmz
- MDC Otomi/Hnahnu TTS Voz Masculina: https://mozilladatacollective.com/datasets/cmo0cro1g00hlmr07oichasyk
- MDC Trabajo de Campo - Huave: https://mozilladatacollective.com/datasets/cmll3ucql00mfmn07x1oeiygu
- MDC Archivo GELED Cuicatec: https://mozilladatacollective.com/datasets/cmo29qkrl00g5o207hash6gk2
- MDC Cuentos en K'iche' leidos en voz alta: https://mozilladatacollective.com/datasets/cmm3j5gyb00l9nt073masycl3
- MDC Cuentos en Mam leidos en voz alta: https://mozilladatacollective.com/datasets/cmm3oy19w004umh071icuxao8
- MDC English Learners from Mexico: https://mozilladatacollective.com/datasets/cmo29suhm00gjo2078rhmqn3p
- CLA Central K'iche' language search: https://cla.berkeley.edu/list/index.html?langid=1920=Central%20K%27iche%27
- CLA John William DuBois Quiche collection LA101: https://cla.berkeley.edu/collection/?collid=10043
- CLA Quiche marimba/discussion sample item: https://cla.berkeley.edu/item/15209
- CLA John William DuBois Sacapulas/Quiche collection LA103: https://cla.berkeley.edu/collection/?collid=10045
- CLA Sacapulas/Sakapulteko sample item: https://cla.berkeley.edu/item/15211
- CLA Mam language search: https://cla.berkeley.edu/list/index.html?langid=1416=Mam
- CLA Mam Sound Recordings collection: https://cla.berkeley.edu/collection/?collid=11134
- CLA Mam conversation sample item: https://cla.berkeley.edu/item/23622
- CLA Berkeley Field Methods San Juan Atitan Mam collection: https://cla.berkeley.edu/collection/?collid=11153
- CLA Mam lexical elicitation sample item: https://cla.berkeley.edu/item/25324
- CLA Mam phonological elicitation sample item: https://cla.berkeley.edu/item/25256
- HF Tseltal text translation dataset: https://huggingface.co/datasets/danvazquez20/tseltal
- HF Tseltal MADLAD-format text dataset: https://huggingface.co/datasets/danvazquez20/tseltal-madlad
- HF gated K'iche' text lead: https://huggingface.co/datasets/catherinearnett/kiche
- Tetelancingo Nahuatl NAACL paper: https://aclanthology.org/2025.naacl-long.181/
- Tetelancingo Nahuatl GitHub: https://github.com/Lguyogiro/nahuatl-tetelahtzincocah
- ELRA Mexican Spanish mobile corpus: https://catalogue.elra.info/en-us/repository/browse/ELRA-S0228_104/
- ELRA Argentina Spanish mobile corpus: https://catalogue.elra.info/en-us/repository/browse/ELRA-S0228_129/
- ELRA Argentina Spanish desktop corpus: https://catalogue.elda.org/en-us/repository/browse/ELRA-S0228_124/
- ELRA Chilean Spanish mobile corpus: https://catalogue.elra.info/en-us/repository/browse/ELRA-S0228_128/
- ELRA mixed Spanish mobile speech data 338h: https://catalogue.elda.org/en-us/repository/browse/ELRA-S0462/
- ELRA Spanish mobile reading 227h / likely Nexdata sibling: https://catalogue.elda.org/en-us/repository/browse/ELRA-S0464/
- US Spanish Speecon database: https://catalogue.elra.info/en-us/repository/browse/ELRA-S0211/
- DataoceanAI Mexican Spanish mobile ASR: https://dataoceanai.com/datasets/asr/mexican-spanish-speech-recognition-corpus-mobile/
- DataoceanAI Mexican Spanish in-car ASR: https://dataoceanai.com/datasets/asr/mexican-spanish-speech-recognition-corpus-incar/
- DataoceanAI Latin American Spanish mobile ASR: https://dataoceanai.com/datasets/asr/latin-american-spanish-speech-recognition-corpus-mobile/
- DataoceanAI Argentina Spanish mobile ASR: https://dataoceanai.com/datasets/asr/argentina-spanish-speech-recognition-corpus-mobile/
- DataoceanAI Argentina Spanish desktop ASR: https://dataoceanai.com/datasets/asr/argentina-spanish-speech-recognition-corpus-desktop/
- DataoceanAI Argentina Spanish telephone conversation: https://dataoceanai.com/datasets/asr/argentina-spanish-conversational-speech-recognition-corpus-telephone/
- Shaip Mexican Spanish media dataset: https://www.shaip.com/offerings/speech-data-catalog/spanish-mexico-dataset/
- MagicData MDT-AC012 Mexican Spanish: https://www.magicdatatech.com/datasets/asr/mdt-asr-c012-mexican-spanish-speech-corpus
- MagicHub ASR-SLatASpDuSC / MDT-ASR-C012 Latin American Spanish: https://magichub.com/datasets/latin-american-spanish-scripted-speech-corpus/
- DataoceanAI Colombian Spanish HF card: https://huggingface.co/datasets/DataoceanAI/Colombian_Spanish_Speech_Recognition_Corpus
- DataoceanAI Colombian Spanish product page: https://dataoceanai.com/datasets/asr/colombian-spanish-speech-recognition-corpus-conversations-mobile/
- DataoceanAI Colombian Spanish conversational mobile product page: https://dataoceanai.com/datasets/asr/colombian-spanish-conversational-speech-recognition-corpus-mobile/
- DataoceanAI Spanish business meeting HF card: https://huggingface.co/datasets/DataoceanAI/Spanish_Business_Meeting_Speech_Recognition_Corpus_Conversations
- DataoceanAI Spanish business meeting product page: https://dataoceanai.com/datasets/asr/spanish-business-meeting-speech-recognition-corpus-conversations-mobile/
- DataoceanAI Mexican Spanish emotion 170h HF card: https://huggingface.co/datasets/DataoceanAI/Mexican-Spanish_Emotion_Speech_Recognition_Corpus
- DataoceanAI Mexican Spanish emotion 33.18h HF card: https://huggingface.co/datasets/DataoceanAI/Mexican_Spanish_Speech_Recognition_Corpus
- DataoceanAI Mexican Spanish emotion product page: https://dataoceanai.com/datasets/asr/mexican-spanish-emotion-speech-recognition-corpus-conversations-mobile/
- DataoceanAI American Spanish emotion 100h HF card: https://huggingface.co/datasets/DataoceanAI/American_Spanish_Emotion_Speech_Recognition_Corpus
- DataoceanAI American Spanish emotion 30.5h HF card: https://huggingface.co/datasets/DataoceanAI/American_Spanish_Speech_Recognition_Corpus_Emotional
- DataoceanAI American Spanish emotion product page: https://dataoceanai.com/datasets/asr/american-spanish-speech-recognition-corpus-emotional-conversations-mobile/
- FutureBeeAI Argentina Spanish conversation: https://www.futurebeeai.com/dataset/speech-dataset/general-conversation-spanish-argentina
- FutureBeeAI Colombian Spanish conversation: https://www.futurebeeai.com/dataset/speech-dataset/general-conversation-spanish-colombia
- FutureBeeAI Mexican Spanish conversation: https://www.futurebeeai.com/dataset/speech-dataset/general-conversation-spanish-mexico
- Nexdata mixed Spanish mobile reading GitHub: https://github.com/Nexdata-AI/227-Hours-Spanish-Speech-Data-by-Mobile-Phone_Reading
- Nexdata 500h conversational speech GitHub list: https://github.com/Nexdata-AI/Conversational_Speech_Dataset
- Nexdata 500h Spanish conversational product lead: https://www.nexdata.ai/datasets/speechrecog/1147
- Nexdata 762h Latin American Spanish scripted smartphone: https://www.nexdata.ai/datasets/speechrecog/970
- Nexdata Latin American Spanish children's spontaneous speech HF sample: https://huggingface.co/datasets/Nexdata/Latin_American_Spanish_Children_Spontaneous_Speech_Data
- Nexdata Latin American Spanish children's spontaneous speech product: https://www.nexdata.ai/datasets/speechrecog/1250?source=Huggingface
- Nexdata Mexican Spanish mobile conversation GitHub lead: https://github.com/Nexdata-AI/107-Hours-Mexican-Spanish-Conversational-Speech-Data-by-Mobile-Phone
- Nexdata Mexican Spanish mobile conversation product lead: https://data.nexdata.ai/products/nexdata-mexican-spanish-conversational-speech-data-by-mobil-nexdata
- Nexdata Mexican Spanish telephone conversation: https://datarade.ai/data-products/nexdata-mexican-spanish-conversational-speech-data-by-telep-nexdata
- UsergyAI Global Conversational Speech: https://huggingface.co/datasets/UsergyAI/Global-Conversational-Speech
- ud-nlp Spanish Telephone Dialogues: https://huggingface.co/datasets/ud-nlp/spanish-speech-recognition-dataset
- WAR-WIN multilingual call center: https://huggingface.co/datasets/WAR-WIN/multilingual-call-center-speech-dataset
- Speech-data.ai Spanish Speech Dataset HF sample: https://huggingface.co/datasets/Speech-data/Spanish-Speech-Dataset
- Speech-data.ai Spanish Speech Dataset product page: https://speech-data.ai/datasets/spanish/
- New Mexico Spanish-English codeswitching corpus: https://nmcode-switching.la.psu.edu/bilingual-corpus/
- DataoceanAI Haitian Creole mobile conversation: https://dataoceanai.com/datasets/asr/haitian-creole-speech-recognition-corpus-conversation/
- DataoceanAI Haiti French mobile ASR: https://dataoceanai.com/datasets/asr/haiti-french-speech-recognition-corpus-mobile/
- MLCommons Multilingual Spoken Words HF: https://huggingface.co/datasets/MLCommons/ml_spoken_words
- MLCommons Multilingual Spoken Words homepage: https://mlcommons.org/en/multilingual-spoken-words/
- MLCommons Multilingual Spoken Words paper: https://datasets-benchmarks-proceedings.neurips.cc/paper/2021/file/fe131d7f5a6b38b23cc967316c13dae2-Paper-round2.pdf
- Quechua Ocongate HF seed: https://huggingface.co/datasets/LuiyiA/quechua_ocongate_speech
- Quechua Ocongate HF API: https://huggingface.co/api/datasets/LuiyiA/quechua_ocongate_speech
- Quechua Ocongate HF dataset-server size API: https://datasets-server.huggingface.co/size?dataset=LuiyiA%2Fquechua_ocongate_speech
- Quechua Ocongate HF dataset-server train statistics API: https://datasets-server.huggingface.co/statistics?dataset=LuiyiA%2Fquechua_ocongate_speech&config=default&split=train
- Quechua Ocongate HF dataset-server test statistics API: https://datasets-server.huggingface.co/statistics?dataset=LuiyiA%2Fquechua_ocongate_speech&config=default&split=test
- Faithful Transcription / Bible.is extraction paper: https://aclanthology.org/2025.ijcnlp-short.28/
- MMS paper: https://arxiv.org/abs/2305.13516
- MMS JMLR paper page: https://jmlr.org/papers/v25/23-1318.html
- MMS Fairseq README: https://github.com/facebookresearch/fairseq/blob/main/examples/mms/README.md
- MMS overall language coverage: https://dl.fbaipublicfiles.com/mms/misc/language_coverage_mms.html
- MMS ASR L1107 language list: https://dl.fbaipublicfiles.com/mms/asr/mms1b_l1107_langs.html
- MMS LID 4017 language list: https://dl.fbaipublicfiles.com/mms/lid/mms1b_l4017_langs.html
- MMS unlabeled HF mirror: https://huggingface.co/datasets/espnet/mms_ulab_v2
- MMS unlabeled HF API metadata: https://huggingface.co/api/datasets/espnet/mms_ulab_v2
- MMS unlabeled HF data tree: https://huggingface.co/api/datasets/espnet/mms_ulab_v2/tree/main/data?recursive=false
- Radio Haiti-Inter HAL paper: https://hal.science/hal-05628085v1
- Radio Haiti-Inter LREC 2026 DOI: https://doi.org/10.63317/5kk3h4p3mp5d
- Radio Haiti-Inter Zenodo sample DOI: https://doi.org/10.5281/zenodo.17818122
- Radio Haiti-Inter Zenodo API metadata: https://zenodo.org/api/records/17818122
- Radio Haiti-Inter Duke archive: https://repository.duke.edu/dc/radiohaiti
- Radio Haiti-Inter Duke collection guide: https://archives.lib.duke.edu/catalog/radiohaiti
- CMU Haitian Creole Speech: https://www.speech.cs.cmu.edu/haitian/
- CMU Haitian Creole Speech HF mirror: https://huggingface.co/datasets/jsbeaudry/cmu_haitian_creole_speech
- CMU Haitian Creole Speech HF mirror dataset-server statistics API: https://datasets-server.huggingface.co/statistics?dataset=jsbeaudry%2Fcmu_haitian_creole_speech&config=default&split=train
- Zilora Haitian Creole Natural Speech HF: https://huggingface.co/datasets/ZiloraSystems/zilora-haitian-creole-speech
- Zilora Haitian Creole HF API: https://huggingface.co/api/datasets/ZiloraSystems/zilora-haitian-creole-speech
- Zilora Haitian Creole HF size API: https://datasets-server.huggingface.co/size?dataset=ZiloraSystems%2Fzilora-haitian-creole-speech
- Zilora Haitian Creole HF statistics API: https://datasets-server.huggingface.co/statistics?dataset=ZiloraSystems%2Fzilora-haitian-creole-speech&config=default&split=train
- ComputEL Haitian Creole fieldwork/Babel lead: https://aclanthology.org/2025.computel-main.5/
- Common Voice v26 metadata: https://github.com/common-voice/cv-dataset/blob/main/datasets/scripted-speech/cv-corpus-26.0-2026-06-12.json
- Mozilla Data Collective Common Voice organization/search page: https://mozilladatacollective.com/organization/cmfh0j9o10006ns07jq45h7xk
- Common Voice Scripted Speech 25.0 - Nüpode Huitoto MDC page: https://mozilladatacollective.com/datasets/cmn2c9jar01bio107d52mdzdl
- Common Voice Spontaneous Speech ASR Shared Task Train/Dev bundle: https://mozilladatacollective.com/datasets/cmfzu8u8wa555eq8onrk334h4
- Common Voice Spontaneous Speech 3.0 Huichol: https://mozilladatacollective.com/datasets/cmn1pqa0900w9mm074zrq7tbr
- Common Voice Spontaneous Speech 3.0 Mixteco Yucuhiti: https://datacollective.mozillafoundation.org/datasets/cmmyt1ceg00gnmf07ynjd0avk
- Common Voice Spontaneous Speech 3.0 Mazahua de Michoacan: https://mozilladatacollective.com/datasets/cmmytg00z00h6mf076gsilniw
- Common Voice Spontaneous Speech 3.0 Toba-Qom: https://mozilladatacollective.com/datasets/cmn1ppks200u7o1078xxw5izl
- Common Voice Spontaneous Speech 3.0 Totonac de Papantla: https://mozilladatacollective.com/datasets/cmn1ptaru00ufo107w2z6gzub
- Common Voice Spontaneous Speech 3.0 Spanish MDC page: https://mozilladatacollective.com/datasets/cmmysoeaj00g4mf074e6j5cw5
- Common Voice Spontaneous Speech 3.0 release metadata: https://github.com/common-voice/cv-dataset/blob/main/datasets/spontaneous-speech/sps-corpus-3.0-2026-03-09.json
- Common Voice Spontaneous Wixárika individual datasheet: https://datacollective.mozillafoundation.org/datasets/cmflnuzz30cvnzohbhwchy6im
- Common Voice Spontaneous Mixteco Yucuhiti individual datasheet: https://datacollective.mozillafoundation.org/datasets/cmflnuzz4k7dxqixum94ltueg
- Common Voice Spontaneous Michoacán Mazahua individual datasheet: https://datacollective.mozillafoundation.org/datasets/cmflnuzz4o68p1jzp1i8bhcr9
- Common Voice Spontaneous Toba Qom individual datasheet: https://datacollective.mozillafoundation.org/datasets/cmflnuzz4hdum6fm7fr1cc73u
- Common Voice Spontaneous Toba Qom 3.0 MDC page: https://mozilladatacollective.com/datasets/cmn1ppks200u7o1078xxw5izl
- Common Voice Spontaneous Papantla Totonac individual datasheet: https://datacollective.mozillafoundation.org/datasets/cmflnuzz4wyrkutthowtknout
- Spanish CV17 `other` automatically verified HF: https://huggingface.co/datasets/projecte-aina/cv17_es_other_automatically_verified
- Spanish CV17 `other` automatically verified paper: https://dspace.ut.ee/server/api/core/bitstreams/918ec35c-a079-4258-b20d-07275ea28ae4/content
- CoVoST 2 Spanish-English MDC page: https://mozilladatacollective.com/datasets/cmp704ive02qymp075orb8ok4
- CoVoST 2 Portuguese-English MDC page: https://mozilladatacollective.com/datasets/cmp72jw8l02sgo007cvzf77lu
- CoVoST 2 HF dataset: https://huggingface.co/datasets/facebook/covost2
- CoVoST 2 GitHub: https://github.com/facebookresearch/covost
- WorldSpeech HF dataset: https://huggingface.co/datasets/disco-eth/WorldSpeech
- WorldSpeech arXiv paper: https://arxiv.org/abs/2605.09167
- WorldSpeech HF API metadata: https://huggingface.co/api/datasets/disco-eth/WorldSpeech
- WorldSpeech dataset-server splits API: https://datasets-server.huggingface.co/splits?dataset=disco-eth%2FWorldSpeech
- Enenlhet ASR/generalizability paper: https://aclanthology.org/2024.americasnlp-1.15/
- Bangor Miami Spanish-English MDC page: https://mozilladatacollective.com/datasets/cmmfulo4r018bnz07py4q9t09
- ELRA American Spanish Recognition Corpus: https://catalogue.elra.info/en-us/repository/browse/ELRA-S0228_68/
- ELRA American Spanish Speech Recognition Corpus Mobile search result: https://catalog.elda.org/en-us/repository/search/?page=1&q=&selected_facets=licenceFilter_exact%3AcommercialUse&selected_facets=lingualityTypeFilter_exact%3AMonolingual&selected_facets=resourceTypeFilter_exact%3Acorpus
- DataoceanAI Mexican Spanish mobile ASR alternate listing: https://dataoceanai.com/datasets/asr/mexican-spanish-speech-recognition-corpus-mobile-2/
- DataoceanAI American Spanish mobile ASR: https://dataoceanai.com/datasets/asr/american-spanish-conversational-speech-recognition-corpus-mobile/
- QomSSLab multi-speaker HF lead: https://huggingface.co/datasets/QomSSLab/multi_speaker_dataset
- QomSSLab multi-speaker HF API: https://huggingface.co/api/datasets/QomSSLab/multi_speaker_dataset
- QomSSLab VCTK-format HF lead: https://huggingface.co/datasets/QomSSLab/multi_speaker_dataset_VCTK_format
- QomSSLab VCTK-format HF API: https://huggingface.co/api/datasets/QomSSLab/multi_speaker_dataset_VCTK_format
- CHM150 ASR HF: https://huggingface.co/datasets/carlosdanielhernandezmena/chm150_asr
- CHM150 ASR HF API: https://huggingface.co/api/datasets/carlosdanielhernandezmena/chm150_asr
- CHM150 ASR HF size API: https://datasets-server.huggingface.co/size?dataset=carlosdanielhernandezmena%2Fchm150_asr
- CHM150 ASR HF statistics API: https://datasets-server.huggingface.co/statistics?dataset=carlosdanielhernandezmena%2Fchm150_asr&config=chm150_asr&split=train
- Mayan Voice HF: https://huggingface.co/datasets/mau-cr/mayan-voice
- Mayan Voice HF API: https://huggingface.co/api/datasets/mau-cr/mayan-voice
- Mayan Voice HF size API: https://datasets-server.huggingface.co/size?dataset=mau-cr%2Fmayan-voice
- Mayan Voice HF statistics API: https://datasets-server.huggingface.co/statistics?dataset=mau-cr%2Fmayan-voice&config=default&split=train
- Mayan Voice raw README: https://huggingface.co/datasets/mau-cr/mayan-voice/raw/main/README.md
- TAGARELA HF dataset: https://huggingface.co/datasets/freds0/TAGARELA
- TAGARELA HF API: https://huggingface.co/api/datasets/freds0/TAGARELA
- TAGARELA HF size API: https://datasets-server.huggingface.co/size?dataset=freds0%2FTAGARELA
- TAGARELA HF statistics API: https://datasets-server.huggingface.co/statistics?dataset=freds0%2FTAGARELA&config=default&split=train
- TAGARELA project page: https://freds0.github.io/TAGARELA/
- TAGARELA paper: https://arxiv.org/abs/2603.15326
- CETUC/Portuguese dataset index: https://igormq.github.io/datasets/
- FalaBrasil speech-datasets: https://github.com/falabrasil/speech-datasets
- FalaBrasil BP ASR resources paper: https://link.springer.com/content/pdf/10.1007/s13173-010-0023-1.pdf
- FalaBrasil HF organization: https://huggingface.co/falabrasil
- FalaBrasil Constituicao HF: https://huggingface.co/datasets/falabrasil/constituicao
- FalaBrasil LapsBM HF: https://huggingface.co/datasets/falabrasil/lapsbm
- FalaBrasil CodDef HF: https://huggingface.co/datasets/falabrasil/coddef
- FalaBrasil MF HF: https://huggingface.co/datasets/falabrasil/mf
- FalaBrasil CETUC HF: https://huggingface.co/datasets/falabrasil/cetuc
- FalaBrasil Constituicao HF size/statistics APIs: https://datasets-server.huggingface.co/size?dataset=falabrasil%2Fconstituicao ; https://datasets-server.huggingface.co/statistics?dataset=falabrasil%2Fconstituicao&config=default&split=train
- FalaBrasil LapsBM HF size/statistics APIs: https://datasets-server.huggingface.co/size?dataset=falabrasil%2Flapsbm ; https://datasets-server.huggingface.co/statistics?dataset=falabrasil%2Flapsbm&config=default&split=test
- FalaBrasil CodDef HF size/statistics APIs: https://datasets-server.huggingface.co/size?dataset=falabrasil%2Fcoddef ; https://datasets-server.huggingface.co/statistics?dataset=falabrasil%2Fcoddef&config=default&split=train
- FalaBrasil MF HF size/statistics APIs: https://datasets-server.huggingface.co/size?dataset=falabrasil%2Fmf ; https://datasets-server.huggingface.co/statistics?dataset=falabrasil%2Fmf&config=default&split=train
- FalaBrasil CETUC HF size/statistics APIs: https://datasets-server.huggingface.co/size?dataset=falabrasil%2Fcetuc ; https://datasets-server.huggingface.co/statistics?dataset=falabrasil%2Fcetuc&config=default&split=train
- wav2vec4bp resource lead: https://github.com/lucasgris/wav2vec4bp
- Distilled YODAS Spanish: https://huggingface.co/datasets/BSC-LT/distilled-yodas-spanish
- YODAS HF: https://huggingface.co/datasets/espnet/yodas
- YODAS paper: https://arxiv.org/abs/2406.00899
- MLCommons Unsupervised People's Speech HF: https://huggingface.co/datasets/MLCommons/unsupervised_peoples_speech
- MLCommons Unsupervised People's Speech dataset page: https://mlcommons.org/datasets/unsupervised-peoples-speech/
- MLCommons Unsupervised People's Speech release note: https://mlcommons.org/2025/01/new-unsupervised-peoples-speech/
- Speech Wikimedia HF: https://huggingface.co/datasets/MLCommons/speech-wikimedia
- Speech Wikimedia paper: https://arxiv.org/abs/2308.15710
- Speech Wikimedia Factored AI publication page: https://www.factored.ai/publications/multilingual-speech-dataset-77-languages
- Speech Wikimedia HF README: https://huggingface.co/datasets/MLCommons/speech-wikimedia/raw/main/README.md
- MLCommons Multilingual Spoken Words HF: https://huggingface.co/datasets/MLCommons/ml_spoken_words
- MLCommons Multilingual Spoken Words loader script: https://huggingface.co/datasets/MLCommons/ml_spoken_words/raw/main/ml_spoken_words.py
- MLCommons Spoken Words Spanish split metadata: https://huggingface.co/datasets/MLCommons/ml_spoken_words/resolve/main/data/splits/es/splits.tar.gz
- MLCommons Spoken Words Portuguese split metadata: https://huggingface.co/datasets/MLCommons/ml_spoken_words/resolve/main/data/splits/pt/splits.tar.gz
- MLCommons Spoken Words Guarani split metadata: https://huggingface.co/datasets/MLCommons/ml_spoken_words/resolve/main/data/splits/gn/splits.tar.gz
- SIFT-50M HF: https://huggingface.co/datasets/amazon-agi/SIFT-50M
- SIFT-50M HF size API: https://datasets-server.huggingface.co/size?dataset=amazon-agi%2FSIFT-50M
- SIFT-50M paper: https://arxiv.org/abs/2504.09081
- SIFT-50M ACL PDF: https://aclanthology.org/2025.acl-long.681.pdf
- SIFT-50M audio ID tree: https://huggingface.co/datasets/amazon-agi/SIFT-50M/tree/main/audio_ids
- GARAGEM ACL paper page: https://aclanthology.org/2026.propor-1.83/
- GARAGEM ACL PDF: https://aclanthology.org/2026.propor-1.83.pdf
- GARAGEM Zenodo record: https://zenodo.org/records/18202081
- GARAGEM Zenodo API metadata: https://zenodo.org/api/records/18202081
- CO.RA.PAN project page: https://hispanistica.com/projects/corapan/
- CO.RA.PAN Full Corpus restricted latest record: https://zenodo.org/records/18782190
- CO.RA.PAN Full Corpus restricted latest API metadata: https://zenodo.org/api/records/18782190
- CO.RA.PAN Full Corpus concept DOI: https://doi.org/10.5281/zenodo.15360942
- CO.RA.PAN public metadata latest record: https://zenodo.org/records/17843470
- CO.RA.PAN public metadata latest API metadata: https://zenodo.org/api/records/17843470
- CO.RA.PAN public metadata concept DOI: https://doi.org/10.5281/zenodo.17843469
- CO.RA.PAN public sample latest record: https://zenodo.org/records/17847425
- CO.RA.PAN public sample latest API metadata: https://zenodo.org/api/records/17847425
- CO.RA.PAN public sample concept DOI: https://doi.org/10.5281/zenodo.15378479
- CO.RA.PAN web app: https://corapan.online.uni-marburg.de
- Huni Kuin HF seed: https://huggingface.co/datasets/yanpeba/hunin
- Huni Kuin HF API: https://huggingface.co/api/datasets/yanpeba/hunin
- Huni Kuin HF dataset-server size API: https://datasets-server.huggingface.co/size?dataset=yanpeba%2Fhunin
- CLA Kawahiva Language Documentation Archive: https://cla.berkeley.edu/collection/?collid=11205
- CLA Kawahiva sample item Baira cria o fogo: https://cla.berkeley.edu/item/26634
- CLA Kawahiva / Karitiana-cross-reference sample item Dos Capivari: https://cla.berkeley.edu/item/26695
- CLA Kawaiwete Field Materials: https://cla.berkeley.edu/collection/?collid=11195
- CLA Kawaiwete lexical/grammatical elicitation sample item: https://cla.berkeley.edu/item/27376
- CLA Xavante Field Materials: https://cla.berkeley.edu/collection/?collid=11233
- CLA Xavante lexical elicitation sample item: https://cla.berkeley.edu/item/27401
- CLA Mỹky and Manoki Field Materials: https://cla.berkeley.edu/collection/?collid=11313
- CLA Mỹky/Manoki Canuto Jalukari sample item: https://cla.berkeley.edu/item/36037
- CLA Amarante-Monserrat Mỹky and other materials collection: https://cla.berkeley.edu/collection/?collid=11341
- CLA Gisela Pauli Mỹky materials collection: https://cla.berkeley.edu/collection/?collid=11388
- TLA/DOBES Kuikuro project: https://dobes.mpi.nl/projects/kuikuro/
- TLA Kuikuro Historical item/bundle: https://archive.mpi.nl/tla/islandora/object/tla%3A1839_00_0000_0000_0001_37DD_3
- Kuikuro 2002 DOBES project fieldwork PDF: https://titus.fkidg1.uni-frankfurt.de/curric/dobes/kuikuro.pdf
- TLA Awetí Language Documentation Project: https://archive.mpi.nl/tla/islandora/object/tla%3A1839_00_0000_0000_0001_305C_A
- Quechua Chanka Speech empty HF lead: https://huggingface.co/datasets/LuiyiA/quechua_chanka_speech
- Quechua Chanka Speech empty HF API: https://huggingface.co/api/datasets/LuiyiA/quechua_chanka_speech
- Quechua Chanka Speech empty HF dataset-server size API: https://datasets-server.huggingface.co/size?dataset=LuiyiA%2Fquechua_chanka_speech
- Collection Bank overview: https://applejack.science.ru.nl/collbank/overview/
- Collection Bank Awa Pit Spanish Dataset: https://applejack.science.ru.nl/collbank/collection/view/176
- Collection Bank Ecuador Spanish Dataset: https://applejack.science.ru.nl/collbank/collection/view/170
- Collection Bank Mawayana Dataset: https://applejack.science.ru.nl/collbank/collection/view/120
- Collection Bank Purepecha Dataset: https://applejack.science.ru.nl/collbank/collection/view/125
- Collection Bank Purepecha Dataset 2: https://applejack.science.ru.nl/collbank/collection/view/127
- Collection Bank Quechua/Matsigenka Dataset: https://applejack.science.ru.nl/collbank/collection/view/196
- Collection Bank Siona Spanish Dataset: https://applejack.science.ru.nl/collbank/collection/view/175
- California Language Archive Anna Lewington Matsigenka and Yine: https://cla.berkeley.edu/collections/matsigenka_yine.html
- NAACL 2024 Bribri/Cabecar Chibchan ASR paper: https://aclanthology.org/2024.naacl-long.471.pdf
- AmericasNLP 2021 Bribri tone ASR paper: https://aclanthology.org/2021.americasnlp-1.20.pdf
- A Grammar of Garifuna database lead: https://www.academia.edu/30535982/A_Grammar_of_Garifuna
- A Grammar of Garifuna PDF mirror: https://boris-portal.unibe.ch/bitstreams/28c258aa-785d-44ac-afd0-09e77c249ae5/download
- ELDP projects page with Garifuna, Naso/Teribe, Kuna, Talamancan Bribri, and Bastimentos Creole project leads: https://www.eldp.net/en/our%2Bprojects/
- Malecu/Bribri/Cabecar forced-alignment workflow lead: https://www.researchgate.net/publication/370684905_Managing_Data_Workflows_for_Untrained_Forced_Alignment_Examples_from_Costa_Rica_Mexico_the_Cook_Islands_and_Vanuatu
- Hugging Face dataset search API root used for Chibchan negative sweep: https://huggingface.co/api/datasets
- Wayuunaiki `orkidea/wayuu_CO_test` HF: https://huggingface.co/datasets/orkidea/wayuu_CO_test
- Wayuunaiki `orkidea/palabrero-guc-draft` HF: https://huggingface.co/datasets/orkidea/palabrero-guc-draft
- Wayuunaiki `orkidea/training-guc` text-only HF lead: https://huggingface.co/datasets/orkidea/training-guc
- Wayuunaiki `orkidea/whisper-small-guc` model card with missing train dataset reference: https://huggingface.co/orkidea/whisper-small-guc
- CLA Ticuna language search: https://cla.berkeley.edu/list/index.html?langid=1840=Ticuna
- CLA Ticuna conversations collection: https://cla.berkeley.edu/collection/?collid=11179
- CLA Ticuna sample conversation item: https://cla.berkeley.edu/item/25728
- CLA Ticuna sample conversation/task item: https://cla.berkeley.edu/item/25732
- CLA Ticuna sample religious-discourse item: https://cla.berkeley.edu/item/25743
- CLA terms and conditions: https://cla.berkeley.edu/using-cla.html
- Enenlhet Wav2Vec2 HF derivative dataset: https://huggingface.co/datasets/sjhuskey/enenlhet-wav2vec2-dataset
- Enenlhet Whisper HF derivative dataset: https://huggingface.co/datasets/sjhuskey/enenlhet-whisper-dataset
- Enenlhet AmericasNLP 2024 paper page: https://aclanthology.org/2024.americasnlp-1.15/
- Sam Noble Museum Enenlhet AILLA archive source note: https://samnoblemuseum.ou.edu/documenting-the-enenlhet-language/
- CLA Ashaninka Amador collection: https://cla.berkeley.edu/collection/?collid=11357
- CLA Ashaninka conversation sample item: https://cla.berkeley.edu/item/36453
- CLA Campa/Ashaninka Hinton collection: https://cla.berkeley.edu/collection/?collid=10173
- CLA Campa/Ashaninka introductory remarks sample item: https://cla.berkeley.edu/item/20773
- CLA Peruvian materials collection with Ashaninka-titled audio: https://cla.berkeley.edu/collection/?collid=11302
- CLA Ashaninka songs/music sample item: https://cla.berkeley.edu/item/32291
- CLA Awajun Sound Recordings collection: https://cla.berkeley.edu/collection/?collid=11136
- CLA Awajun whistle-talk sample item: https://cla.berkeley.edu/item/23675
- CLA Michael Harner Jibaro/Shuar recordings collection: https://cla.berkeley.edu/collection/?collid=11049
- CLA Shuar/Jibaro music-and-speech sample item: https://cla.berkeley.edu/item/13922
- malaysia-ai Multilingual-TTS HF: https://huggingface.co/datasets/malaysia-ai/Multilingual-TTS
- malaysia-ai Multilingual-TTS API metadata: https://huggingface.co/api/datasets/malaysia-ai/Multilingual-TTS
- malaysia-ai Multilingual-TTS splits API: https://datasets-server.huggingface.co/splits?dataset=malaysia-ai%2FMultilingual-TTS
- MSR-86K HF: https://huggingface.co/datasets/Alex-Song/MSR-86K
- MSR-86K paper: https://arxiv.org/abs/2406.18301
- Whisper-large-v3 pseudo-labeled multilingual HF: https://huggingface.co/datasets/bofenghuang/stt-pseudo-labeled-whisper-large-v3-multilingual
- Whisper-large-v3 pseudo-labeled multilingual README stats table: https://huggingface.co/datasets/bofenghuang/stt-pseudo-labeled-whisper-large-v3-multilingual/raw/main/README.md
- MOSEL HF: https://huggingface.co/datasets/FBK-MT/mosel
- MOSEL GitHub inventory: https://github.com/hlt-mt/mosel
- MOSEL paper: https://arxiv.org/abs/2410.01036
- NVIDIA Granary HF: https://huggingface.co/datasets/nvidia/Granary
- NVIDIA Granary HF size API: https://datasets-server.huggingface.co/size?dataset=nvidia%2FGranary
- NVIDIA Granary es_ytc ASR statistics API: https://datasets-server.huggingface.co/statistics?dataset=nvidia%2FGranary&config=es_ytc&split=asr
- NVIDIA Granary es_ytc AST statistics API: https://datasets-server.huggingface.co/statistics?dataset=nvidia%2FGranary&config=es_ytc&split=ast
- NVIDIA Granary pt_ytc ASR statistics API: https://datasets-server.huggingface.co/statistics?dataset=nvidia%2FGranary&config=pt_ytc&split=asr
- NVIDIA Granary pt_ytc AST statistics API: https://datasets-server.huggingface.co/statistics?dataset=nvidia%2FGranary&config=pt_ytc&split=ast
- ESPnet YODAS-Granary HF: https://huggingface.co/datasets/espnet/yodas-granary
- ESPnet YODAS-Granary HF size API: https://datasets-server.huggingface.co/size?dataset=espnet%2Fyodas-granary
- ESPnet YODAS-Granary Spanish ASR-only statistics API: https://datasets-server.huggingface.co/statistics?dataset=espnet%2Fyodas-granary&config=Spanish&split=asr_only
- ESPnet YODAS-Granary Spanish AST statistics API: https://datasets-server.huggingface.co/statistics?dataset=espnet%2Fyodas-granary&config=Spanish&split=ast
- WAR-WIN multilingual call center HF: https://huggingface.co/datasets/WAR-WIN/multilingual-call-center-speech-dataset
- WAR-WIN HF size/statistics APIs: https://datasets-server.huggingface.co/size?dataset=WAR-WIN%2Fmultilingual-call-center-speech-dataset ; https://datasets-server.huggingface.co/statistics?dataset=WAR-WIN%2Fmultilingual-call-center-speech-dataset&config=default&split=train
