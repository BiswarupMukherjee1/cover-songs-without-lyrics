"""Harmonic embedding from chroma with a 2D Fourier transform magnitude (2DFTM).

Classical, training-free baseline after Bertin-Mahieux & Ellis (ISMIR 2012):
  1. chroma: energy of the 12 pitch classes (C, C#, ..., B) over time,
     from a constant-Q transform (log-spaced frequency bins, one per semitone)
  2. beat-synchronous: one chroma vector per beat, so tempo changes matter less
  3. 2D FFT magnitude of 75-beat patches: a key change is a circular shift along
     the pitch-class axis and a time offset is a shift along the beat axis;
     the FFT magnitude ignores both shifts
  4. median over all patches -> one fixed-size vector per track (12 x 75 = 900 values)
One vector per track means search over a catalogue is a single nearest-neighbour lookup.
"""
from __future__ import annotations

import argparse
import json
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import librosa
import numpy as np

from .audio import SOURCES, SR, source_paths

HOP = 512
PATCH = 75


def beat_chroma(y: np.ndarray, sr: int = SR) -> np.ndarray:
    chroma = librosa.feature.chroma_cqt(y=y, sr=sr, hop_length=HOP)  # (12, frames)
    _, beats = librosa.beat.beat_track(y=y, sr=sr, hop_length=HOP)
    if len(beats) < 8:  # no reliable beat: fall back to ~0.5 s frames
        beats = np.arange(0, chroma.shape[1], max(1, int(0.5 * sr / HOP)))
    bc = librosa.util.sync(chroma, beats, aggregate=np.median)
    return bc / (bc.max(axis=0, keepdims=True) + 1e-9)


def ftm2d(bc: np.ndarray, patch: int = PATCH, power: float = 2.0) -> np.ndarray:
    """Median 2D-FFT magnitude over sliding patches of beat chroma -> flat vector."""
    x = bc ** power
    if x.shape[1] < patch:  # short track: repeat it to fill one patch
        x = np.tile(x, (1, int(np.ceil(patch / x.shape[1]))))[:, :patch]
    mags = [np.abs(np.fft.fftshift(np.fft.fft2(x[:, s:s + patch])))
            for s in range(0, x.shape[1] - patch + 1)]
    v = np.log1p(np.median(np.stack(mags), axis=0)).ravel()
    return v.astype(np.float32)


def embed_file(path: str) -> tuple[np.ndarray, float]:
    t0 = time.perf_counter()
    y, _ = librosa.load(path, sr=SR, mono=True)
    v = ftm2d(beat_chroma(y))
    return v, time.perf_counter() - t0


def main() -> None:
    ap = argparse.ArgumentParser(description="2DFTM chroma embeddings")
    ap.add_argument("--out-dir", type=Path, default=Path("results/emb"))
    ap.add_argument("--sources", nargs="+", default=SOURCES)
    ap.add_argument("--jobs", type=int, default=8)
    args = ap.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    for source in args.sources:
        paths = source_paths(source)
        with ProcessPoolExecutor(args.jobs) as ex:
            res = list(ex.map(embed_file, paths.values()))
        embs = {t: v[None] for t, (v, _) in zip(paths, res)}  # (1, 900): same layout as the other models
        info = {"model": "chroma", "source": source, "tracks": len(embs), "dim": int(res[0][0].shape[0]),
                "vectors_per_track_mean": 1.0,
                "sec_per_track_mean": float(np.mean([s for _, s in res]))}
        np.savez(args.out_dir / f"chroma_{source}.npz", **embs)
        (args.out_dir / f"chroma_{source}.json").write_text(json.dumps(info, indent=2))
        print(f"[chroma] {info}", flush=True)


if __name__ == "__main__":
    main()
