"""Materialize re-hostable open sources to local disk (16 kHz mono wav + manifest).

Replaces the Common Voice path (dropped due to the MDC no-re-host clickwrap) with
sources we can legally re-host:
  - Omnilingual ASR corpus (CC BY 4.0) — 23 Mexican-indigenous configs
  - CIEMPIESS family (CC BY-SA 4.0) — Mexican Spanish

Output layout:
  data/materialized/<source_key>/<split>/<uid>.wav
  data/materialized/<source_key>/<split>.tsv   (uid, speaker_id, prompt_id, text, duration)

Usage (remote box):
  uv run python scripts/materialize.py omni --splits test
  uv run python scripts/materialize.py omni --configs nhn_Latn,zpv_Latn --splits test,dev,train
  uv run python scripts/materialize.py ciempiess
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
from pathlib import Path

import numpy as np
import soundfile as sf
from datasets import load_dataset

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "materialized"
SR = 16_000

OMNI = "facebook/omnilingual-asr-corpus"
# The 23 Mexican-indigenous Omnilingual configs (ISO 639-3 _ script), CC BY 4.0.
OMNI_MX = [
    "amu_Latn", "chq_Latn", "mig_Latn", "ncf_Latn", "nhg_Latn", "nhn_Latn",
    "nhq_Latn", "pmq_Latn", "tcf_Latn", "tlp_Latn", "trq_Latn", "vmc_Latn",
    "vmj_Latn", "vmp_Latn", "vmz_Latn", "xti_Latn", "zoh_Latn", "zor_Latn",
    "zpv_Latn", "ztn_Latn", "ztp_Latn", "zts_Latn", "ztu_Latn",
]
# CIEMPIESS pieces: (hf_id, source_key, out_split). The benchmark only needs the
# held-out test; light/balance are the (large) training pool, materialized later.
CIEMPIESS = [
    ("ciempiess/ciempiess_test", "ciempiess_spa", "test"),
]


def _uid(*parts) -> str:
    return hashlib.sha1("|".join(map(str, parts)).encode()).hexdigest()[:16]


def _save_wav(path: Path, array, sr) -> float:
    x = np.asarray(array, dtype=np.float32)
    if x.ndim > 1:
        x = x.mean(axis=1)
    if sr != SR:
        import librosa
        x = librosa.resample(x, orig_sr=sr, target_sr=SR)
    sf.write(str(path), x, SR)
    return len(x) / SR


def _write_manifest(rows, mpath: Path):
    with open(mpath, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter="\t")
        w.writerow(["uid", "speaker_id", "prompt_id", "text", "duration"])
        for r in rows:
            w.writerow([r["uid"], r["speaker_id"], r["prompt_id"], r["text"], f'{r["duration"]:.3f}'])


def materialize_omni(configs, splits):
    for cfg in configs:
        iso = cfg.split("_")[0]
        for split in splits:
            key = f"omni_{iso}"
            sdir = OUT / key / split
            mpath = OUT / key / f"{split}.tsv"
            if mpath.exists():
                print(f"  {key}/{split}: exists, skip", flush=True)
                continue
            sdir.mkdir(parents=True, exist_ok=True)
            print(f"  {key}/{split}: loading {cfg} …", flush=True)
            # decode=False: datasets' Audio decoder needs torchcodec (broken on this
            # CUDA-13 box); read the raw bytes with soundfile instead (same bypass we
            # use in training/eval). Falls back to the on-disk path if bytes is None.
            from datasets import Audio
            ds = load_dataset(OMNI, cfg, split=split).cast_column("audio", Audio(decode=False))
            rows = []
            for ex in ds:
                text = ex.get("raw_text") or ex.get("text") or ""
                if not text.strip():
                    continue
                uid = _uid("omni", iso, ex.get("segment_id") or ex.get("speaker_id"), len(rows))
                aud = ex["audio"]
                src = io.BytesIO(aud["bytes"]) if aud.get("bytes") else aud["path"]
                arr, sr = sf.read(src, dtype="float32")
                dur = _save_wav(sdir / f"{uid}.wav", arr, sr)
                rows.append({"uid": uid, "speaker_id": ex.get("speaker_id", ""),
                             "prompt_id": ex.get("prompt_id", ""), "text": text, "duration": dur})
            _write_manifest(rows, mpath)
            hrs = sum(r["duration"] for r in rows) / 3600
            print(f"    {key}/{split}: {len(rows)} clips, {hrs:.2f}h", flush=True)


def materialize_ciempiess():
    from datasets import get_dataset_split_names
    for hf_id, key, split in CIEMPIESS:
        sdir = OUT / key / split
        mpath = OUT / key / f"{split}.tsv"
        if mpath.exists():
            print(f"  {key}/{split}: exists, skip", flush=True)
            continue
        sdir.mkdir(parents=True, exist_ok=True)
        # CIEMPIESS pieces expose different HF split names (ciempiess_test -> "test",
        # light/balance -> "train"); auto-detect rather than assume.
        avail = get_dataset_split_names(hf_id, trust_remote_code=True)
        hf_split = "test" if "test" in avail else avail[0]
        print(f"  {key}/{split}: loading {hf_id} (hf split={hf_split}) …", flush=True)
        ds = load_dataset(hf_id, split=hf_split, trust_remote_code=True)
        rows = []
        for ex in ds:
            text = (ex.get("normalized_text") or ex.get("sentence")
                    or ex.get("transcription") or ex.get("text") or "")
            if not text.strip():
                continue
            uid = _uid("ciempiess", key, ex.get("audio_id") or len(rows), len(rows))
            aud = ex["audio"]
            spk = str(ex.get("speaker_id") or ex.get("client_id") or "")
            dur = _save_wav(sdir / f"{uid}.wav", aud["array"], aud["sampling_rate"])
            rows.append({"uid": uid, "speaker_id": spk, "prompt_id": "", "text": text, "duration": dur})
        _write_manifest(rows, mpath)
        hrs = sum(r["duration"] for r in rows) / 3600
        print(f"    {key}/{split}: {len(rows)} clips, {hrs:.2f}h", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("source", choices=["omni", "ciempiess"])
    ap.add_argument("--configs", default=None, help="comma list (omni); default all 23 MX")
    ap.add_argument("--splits", default="test", help="comma list: test,dev,train")
    args = ap.parse_args()
    if args.source == "omni":
        cfgs = args.configs.split(",") if args.configs else OMNI_MX
        materialize_omni(cfgs, args.splits.split(","))
    else:
        materialize_ciempiess()
