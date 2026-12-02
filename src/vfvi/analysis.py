"""Error analysis on the unmodified recordings, from results/per_query.csv. Exploratory (not planned before the runs)."""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
from scipy.stats import spearmanr

METHODS = {"livi": "LIVI", "clews": "CLEWS", "clews_bpwr": "CLEWS best-pair",
           "clews_calibrated": "LIVI + CLEWS routed, calibrated"}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", type=Path, default=Path("results"))
    d = ap.parse_args().dir
    q = pd.read_csv(d / "per_query.csv")
    q = q[q.condition == "original"]
    q["song"] = q.track_id.str.split("__").str[0]
    q["min_vocal"] = q.groupby(["song", "method"]).vocal_frac_of_original.transform("min")
    L = ["# Error analysis, original recordings", "",
         "## Do LIVI and CLEWS fail on the same searches?", "",
         "First result correct, out of 160 searches (one averaged vector per track for both models).", ""]
    w = q.pivot(index="track_id", columns="method", values="HR@1").astype(bool)
    L += ["| | CLEWS right | CLEWS wrong |", "|---|---|---|",
          f"| LIVI right | {(w.livi & w.clews).sum()} | {(w.livi & ~w.clews).sum()} |",
          f"| LIVI wrong | {(~w.livi & w.clews).sum()} | {(~w.livi & ~w.clews).sum()} |", "",
          "## MAP@10 by amount of natural singing", "",
          "Songs split into quartiles (20 songs each) by the vocal energy share of the less sung of the two "
          "recordings. No audio was modified here.", "",
          "| Method | least sung | 2nd | 3rd | most sung | Spearman rho | p |", "|---|---|---|---|---|---|---|"]
    for m, name in METHODS.items():
        s = q[q.method == m].groupby("song").agg(ap=("AP@10", "mean"), v=("min_vocal", "first"))
        bins = s.ap.groupby(pd.qcut(s.v, 4, labels=False)).mean()
        rho, p = spearmanr(s.v, s.ap)
        L.append(f"| {name} | " + " | ".join(f"{x:.3f}" for x in bins) + f" | {rho:.2f} | {p:.3f} |")
    (d / "error_analysis.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
