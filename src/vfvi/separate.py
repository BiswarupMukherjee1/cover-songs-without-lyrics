"""Vocal / accompaniment separation with Demucs, plus a vocal-energy profile.

Two uses:
1. The stems give recordings without singing, or with singing only.
2. The vocal-energy share per 30 s chunk decides which chunks LIVI averages (vocal gate) and how much
   to trust the lyrics branch (routing). The public LIVI release has no vocal detector.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import librosa
import numpy as np
import pandas as pd

SR = 16_000
CHUNK_SEC = 30.0  # same chunk length as LIVI


def vocal_fraction(vocals: np.ndarray, accomp: np.ndarray, sr: int = SR,
                   chunk_sec: float = CHUNK_SEC) -> tuple[float, list[float]]:
    """Share of signal energy carried by the vocal stem, for the whole track and per chunk.

    fraction = E_vocals / (E_vocals + E_accompaniment), E = sum of squared samples.
    0 means no singing, values near 0.5 mean vocals as loud as the band.
    Chunks follow LIVI's non-overlapping 30 s grid, so chunk k here is chunk k in LIVI.
    """
    n = min(len(vocals), len(accomp))
    v, a = vocals[:n].astype(np.float64), accomp[:n].astype(np.float64)
    eps = 1e-12
    track = float((v ** 2).sum() / ((v ** 2).sum() + (a ** 2).sum() + eps))
    step = int(sr * chunk_sec)
    chunks = []
    for s in range(0, n, step):
        ev, ea = (v[s:s + step] ** 2).sum(), (a[s:s + step] ** 2).sum()
        chunks.append(float(ev / (ev + ea + eps)))
    return track, chunks


def run_demucs(meta: pd.DataFrame, out_dir: Path, model: str, device: str) -> None:
    """Separate every track. Inputs are symlinked as <track_id>.mp3 so outputs never collide."""
    with tempfile.TemporaryDirectory() as tmp:
        links = []
        for r in meta.itertuples():
            dst = Path(tmp) / f"{r.track_id}{Path(r.path).suffix}"
            os.symlink(r.path, dst)
            links.append(str(dst))
        todo = [p for p in links if not (out_dir / model / Path(p).stem / "no_vocals.mp3").exists()]
        if not todo:
            print("[separate] all stems already present")
            return
        cmd = [sys.executable, "-m", "demucs", "--two-stems", "vocals", "-n", model,
               "-o", str(out_dir), "--mp3", "--mp3-bitrate", "128", "-d", device, *todo]
        print(f"[separate] demucs on {len(todo)} tracks ({model}, {device})")
        subprocess.run(cmd, check=True)


def main() -> None:
    ap = argparse.ArgumentParser(description="Demucs separation + vocal-energy profile")
    ap.add_argument("--metadata", type=Path, default=Path("data/metadata.csv"))
    ap.add_argument("--stems-dir", type=Path, default=Path("data/stems"))
    ap.add_argument("--out", type=Path, default=Path("data/vocal_stats.csv"))
    ap.add_argument("--model", default="htdemucs")
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--from-stats", type=Path, default=None,
                    help="separate the instrumental stems listed in this vocal_stats.csv instead of the "
                         "original mixes; measures leftover singing so routing sees what a real "
                         "system would see on an instrumental track")
    args = ap.parse_args()

    meta = pd.read_csv(args.metadata)
    if args.from_stats is not None:
        instr = pd.read_csv(args.from_stats).set_index("track_id")["path_instrumental"]
        meta = meta.assign(path=meta.track_id.map(instr)).dropna(subset=["path"])
    run_demucs(meta, args.stems_dir, args.model, args.device)

    rows = []
    for r in meta.itertuples():
        d = args.stems_dir / args.model / r.track_id
        pv, pa = d / "vocals.mp3", d / "no_vocals.mp3"
        v, _ = librosa.load(pv, sr=SR, mono=True)
        a, _ = librosa.load(pa, sr=SR, mono=True)
        track, chunks = vocal_fraction(v, a)
        rows.append({"track_id": r.track_id, "vocal_frac": track,
                     "chunk_vocal_frac": json.dumps([round(c, 4) for c in chunks]),
                     "path_vocals": str(pv.resolve()), "path_instrumental": str(pa.resolve())})
    out = pd.DataFrame(rows)
    out.to_csv(args.out, index=False)
    print(f"[separate] vocal fraction: median {out.vocal_frac.median():.3f}, "
          f"{(out.vocal_frac < 0.05).sum()} tracks under 0.05 -> {args.out}")


if __name__ == "__main__":
    main()
