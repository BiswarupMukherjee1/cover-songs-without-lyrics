"""Key and tempo changes applied to the set-A recording of each song (16 kHz wav copies).

Every change is rendered twice: with librosa (phase vocoder) and with sox (time-domain overlap-add).
The two leave different artefacts, so a score drop seen with both comes from the change itself.
"""
from __future__ import annotations

import argparse
import subprocess
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import librosa
import pandas as pd
import soundfile as sf

from .audio import SR

CHANGES = {"pitch_up2": ("pitch", 2), "pitch_down2": ("pitch", -2), "tempo_110": ("tempo", 1.10)}
SOX = {"pitch": lambda v: ["pitch", str(100 * v)], "tempo": lambda v: ["tempo", "-m", str(v)]}


def render(job: tuple[str, str, str]) -> dict:
    track_id, path, out_dir = job
    row = {"track_id": track_id}
    y = None
    for name, (kind, val) in CHANGES.items():
        dst = Path(out_dir) / name / f"{track_id}.wav"
        if not dst.exists():
            if y is None:
                y, _ = librosa.load(path, sr=SR, mono=True)
            z = (librosa.effects.pitch_shift(y, sr=SR, n_steps=val) if kind == "pitch"
                 else librosa.effects.time_stretch(y, rate=val))
            dst.parent.mkdir(parents=True, exist_ok=True)
            sf.write(dst, z, SR)
        row[name] = str(dst.resolve())
        dst2 = Path(out_dir) / f"{name}_sox" / f"{track_id}.wav"
        if not dst2.exists():
            if y is None:
                y, _ = librosa.load(path, sr=SR, mono=True)
            dst2.parent.mkdir(parents=True, exist_ok=True)
            src = dst2.with_suffix(".src.wav")
            sf.write(src, y, SR)
            subprocess.run(["sox", "-G", str(src), str(dst2), *SOX[kind](val)], check=True)
            src.unlink()
        row[f"{name}_sox"] = str(dst2.resolve())
    return row


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--metadata", type=Path, default=Path("data/metadata.csv"))
    ap.add_argument("--out-dir", type=Path, default=Path("data/augmented"))
    ap.add_argument("--out", type=Path, default=Path("data/augmented_paths.csv"))
    ap.add_argument("--jobs", type=int, default=8)
    args = ap.parse_args()
    meta = pd.read_csv(args.metadata)
    jobs = [(r.track_id, r.path, str(args.out_dir)) for r in meta[meta.set == "A"].itertuples()]
    with ProcessPoolExecutor(args.jobs) as ex:
        rows = list(ex.map(render, jobs))
    pd.DataFrame(rows).to_csv(args.out, index=False)
    print(f"[augment] {len(rows)} recordings x {list(CHANGES)} -> {args.out}")


if __name__ == "__main__":
    main()
