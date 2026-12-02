"""Figures from the csv files written by evaluate.py."""
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

INK, MUTED, GRID = "#191919", "#666666", "#e7e7e7"
STYLE = {  # method: (label, colour, marker)
    "livi": ("LIVI (lyrics)", "#257de0", "o"),
    "clews": ("CLEWS (harmony/melody)", "#f47230", "s"),
    "chroma": ("Chroma 2D-FTM (no training)", "#00b894", "^"),
    "clews_calibrated": ("LIVI + CLEWS, routed, calibrated", INK, "D"),
}
COND = {"original": "original", "one_instrumental": "one version\nwithout vocals",
        "both_instrumental": "both versions\nwithout vocals", "mixed_catalogue": "mixed\ncatalogue",
        "vocals_only": "vocals only\n(both versions)"}
CHANGES = {"pitch_up2": "+2 semitones", "pitch_down2": "−2 semitones", "tempo_110": "10% faster"}


def base(ax) -> None:
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#c2c2c2")
    ax.tick_params(colors=MUTED, length=0)
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", type=Path, default=Path("results"))
    d = ap.parse_args().dir
    plt.rcParams.update({"font.size": 10, "text.color": INK, "axes.labelcolor": MUTED})

    res = pd.read_csv(d / "metrics.csv")
    conds = [c for c in COND if c in set(res.condition)]
    fig, ax = plt.subplots(figsize=(10, 4.6))
    methods = [m for m in STYLE if m in set(res.method)]
    for j, m in enumerate(methods):
        lab, col, mk = STYLE[m]
        r = res[res.method == m].set_index("condition").reindex(conds)
        x = [i + (j - (len(methods) - 1) / 2) * 0.17 for i in range(len(conds))]
        ax.errorbar(x, r["MAP@10"], yerr=[r["MAP@10"] - r["MAP@10_lo"], r["MAP@10_hi"] - r["MAP@10"]],
                    fmt=mk, color=col, ms=8, lw=2, mec="white", mew=1, label=lab)
    base(ax)
    ax.set_xticks(range(len(conds)), [COND[c] for c in conds])
    ax.set_ylim(0, 1.02)
    ax.set_ylabel("MAP@10")
    ax.set_title("Retrieval by test condition (bars: 95% interval over songs)", loc="left", pad=30)
    ax.legend(ncol=4, frameon=False, loc="lower left", bbox_to_anchor=(0, 1.0), fontsize=9)
    fig.tight_layout()
    fig.savefig(d / "map10_by_condition.png", dpi=160)

    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8), sharey=True)
    for ax, m in zip(axes, ("livi", "clews")):
        r = res[res.method == m].set_index("condition")
        base(ax)
        ax.axhline(r.loc["original", "MAP@10"], color=MUTED, lw=1, ls="--", label="unmodified audio")
        for off, suf, lab, col, mk in ((-0.1, "", "librosa (phase vocoder)", "#257de0", "o"),
                                       (0.1, "_sox", "sox (overlap-add)", "#f47230", "s")):
            t = r.reindex([c + suf for c in CHANGES])
            ax.errorbar([i + off for i in range(3)], t["MAP@10"],
                        yerr=[t["MAP@10"] - t["MAP@10_lo"], t["MAP@10_hi"] - t["MAP@10"]],
                        fmt=mk, color=col, ms=8, lw=2, mec="white", mew=1, label=lab)
        ax.set_xticks(range(3), CHANGES.values())
        ax.set_ylim(0.5, 1.0)
        ax.set_title(STYLE[m][0], loc="left")
    axes[0].set_ylabel("MAP@10 (axis starts at 0.5)")
    h, lab = axes[0].get_legend_handles_labels()
    fig.legend(h, lab, ncol=3, frameon=False, loc="upper center", fontsize=9)
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(d / "key_tempo_by_tool.png", dpi=160)

    sw = pd.read_csv(d / "gate_sweep.csv")
    cs = [c for c in ("original", "one_instrumental", "both_instrumental") if c in set(sw.condition)]
    fig, axes = plt.subplots(1, len(cs), figsize=(3.6 * len(cs), 3.4), sharey=True)
    for ax, c in zip(axes, cs):
        s = sw[sw.condition == c]
        base(ax)
        ax.axhline(0, color=MUTED, lw=1)
        ax.errorbar(s.gate, s.diff_vs_all, yerr=[s.diff_vs_all - s.lo, s.hi - s.diff_vs_all], fmt="o-",
                    color="#257de0", ms=8, lw=2, mec="white", elinewidth=1.2)
        ax.set_title(COND[c].replace("\n", " "), loc="left", fontsize=10)
        ax.set_xlabel("gate: minimum vocal energy share")
    axes[0].set_ylabel("MAP@10 change vs all chunks")
    fig.tight_layout()
    fig.savefig(d / "gate_sweep.png", dpi=160)


if __name__ == "__main__":
    main()
