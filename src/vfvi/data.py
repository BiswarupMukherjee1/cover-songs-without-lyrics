"""Covers80 metadata from the official lists.

The archive holds 164 mp3 files, but the benchmark is defined by list1.list and list2.list
(80 songs x 2 recordings). The 4 extra files (two more versions of All Along The Watchtower, and
one extra each of Let It Be and Take Me To The River) are not part of it and are ignored.
Set A = list1, set B = list2. Row i of both lists is the same song.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


def read_lists(root: Path) -> pd.DataFrame:
    """root: folder containing list1.list, list2.list and the song folders."""
    rows = []
    for name, set_ in (("list1.list", "A"), ("list2.list", "B")):
        for line in (root / name).read_text().splitlines():
            rel = line.strip()
            if not rel:
                continue
            path = root / f"{rel}.mp3"
            if not path.exists():
                raise FileNotFoundError(path)
            song, stem = rel.split("/")
            rows.append({"track_id": f"{song}__{stem}", "version_id": song, "set": set_,
                         "path": str(path.resolve())})
    df = pd.DataFrame(rows).sort_values(["version_id", "set"]).reset_index(drop=True)
    if not (df.groupby("version_id").set.agg("".join) == "AB").all():
        raise ValueError("every song must have exactly one A and one B recording")
    return df


def main() -> None:
    ap = argparse.ArgumentParser(description="Build metadata.csv for Covers80")
    ap.add_argument("--root", type=Path, default=Path("data/covers80/coversongs/covers32k"))
    ap.add_argument("--out", type=Path, default=Path("data/metadata.csv"))
    args = ap.parse_args()
    df = read_lists(args.root)
    df.to_csv(args.out, index=False)
    print(f"[data] {len(df)} recordings, {df.version_id.nunique()} songs -> {args.out}")


if __name__ == "__main__":
    main()
