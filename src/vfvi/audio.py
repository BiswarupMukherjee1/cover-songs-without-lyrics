"""Which audio file each recording uses, for every audio source.

mix          original recording
instrumental Demucs accompaniment stem (singing removed)
vocals       Demucs vocal stem (accompaniment removed)
pitch_up2, pitch_down2, tempo_110   altered copies of the set-A recordings (augment.py),
             each also rendered by a second tool (*_sox)
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

SR = 16_000
SOURCES = ["mix", "instrumental", "vocals", "pitch_up2", "pitch_down2", "tempo_110",
           "pitch_up2_sox", "pitch_down2_sox", "tempo_110_sox"]


def source_paths(source: str, data_dir: Path = Path("data")) -> dict[str, str]:
    """track_id -> audio file. Augmented sources exist for set-A recordings only."""
    meta = pd.read_csv(data_dir / "metadata.csv")
    if source == "mix":
        return dict(zip(meta.track_id, meta.path))
    if source in ("instrumental", "vocals"):
        st = pd.read_csv(data_dir / "vocal_stats.csv")
        return dict(zip(st.track_id, st[f"path_{source}"]))
    aug = pd.read_csv(data_dir / "augmented_paths.csv")
    return dict(zip(aug.track_id, aug[source]))
