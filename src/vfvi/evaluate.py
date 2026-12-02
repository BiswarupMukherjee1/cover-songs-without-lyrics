"""Every method under every test condition: tables, paired tests, gate sweep, cost, per-query file.

The plots are drawn by plots.py from the csv files written here.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
import torch

from . import fusion
from .audio import SOURCES
from .retrieval import bootstrap_ci, covers80_score, maxsim, paired_diff_ci, per_query, pool

# condition -> audio source of the set-A and of the set-B recording of each song
CONDITIONS = {
    "original": ("mix", "mix"),
    "one_instrumental": ("instrumental", "mix"),
    "both_instrumental": ("instrumental", "instrumental"),
    "vocals_only": ("vocals", "vocals"),
    "pitch_up2": ("pitch_up2", "mix"),
    "pitch_down2": ("pitch_down2", "mix"),
    "tempo_110": ("tempo_110", "mix"),
    "pitch_up2_sox": ("pitch_up2_sox", "mix"),
    "pitch_down2_sox": ("pitch_down2_sox", "mix"),
    "tempo_110_sox": ("tempo_110_sox", "mix"),
    # half the songs original, a quarter one_instrumental, a quarter both_instrumental; 10 random draws averaged
    **{f"mixed_catalogue#{k}": None for k in range(10)},
}
TUNE_ON = ["original", "one_instrumental", "both_instrumental"]
GATE = 0.15  # fixed before seeing any result
GATES = [0.0, 0.02, 0.05, 0.10, 0.15, 0.20, 0.30]
NAMES = {
    "livi": "LIVI, mean of all chunks (public release)",
    "livi_gated": "LIVI, mean of sung chunks only (gate 0.15)",
    "livi_maxsim": "LIVI, MaxSim over chunks",
    "chroma": "Chroma 2D-FTM (no training)",
    "clews": "CLEWS, mean of windows",
    "clews_bpwr": "CLEWS, best-pair matching (bpwr-10)",
    "livi_gate_cv": "LIVI, sung chunks only, gate chosen on other songs",
    "chroma_fixed": "LIVI + chroma, fixed weight",
    "chroma_routed": "LIVI + chroma, routed by singing",
    "clews_fixed": "LIVI + CLEWS, fixed weight",
    "clews_routed": "LIVI + CLEWS, routed by singing",
    "chroma_calibrated": "LIVI + chroma, routed, calibrated",
    "clews_calibrated": "LIVI + CLEWS, routed, calibrated",
    "clews_bpwr_calibrated": "LIVI + CLEWS best-pair, routed, calibrated",
}
# paired comparisons on MAP@10, decided before the runs: (a, b) means a minus b
PAIRS = [("livi_gated", "livi"), ("livi_maxsim", "livi"), ("clews", "livi"), ("chroma", "livi"),
         ("chroma_fixed", "livi"), ("chroma_routed", "chroma_fixed"),
         ("clews_fixed", "livi"), ("clews_fixed", "clews"), ("clews_routed", "clews_fixed")]
# added after seeing the first complete run (exploratory)
PAIRS_LATER = [("livi_gate_cv", "livi"), ("clews_bpwr", "clews"), ("clews_routed", "livi"), ("clews_routed", "clews"),
               ("clews_calibrated", "clews_routed"), ("clews_calibrated", "livi"), ("clews_calibrated", "clews"),
               ("clews_calibrated", "clews_bpwr"), ("clews_bpwr_calibrated", "clews_bpwr")]


def assign_sources(meta: pd.DataFrame, cond: str) -> list[str]:
    if CONDITIONS[cond]:
        a, b = CONDITIONS[cond]
        return [a if s == "A" else b for s in meta.set]
    songs = np.random.default_rng(int(cond.split("#")[1])).permutation(meta.version_id.unique())
    n = len(songs)
    kind = {s: "original" if i < n // 2 else "one_instrumental" if i < 3 * n // 4 else "both_instrumental"
            for i, s in enumerate(songs)}
    return [CONDITIONS[kind[v]][0 if s == "A" else 1] for v, s in zip(meta.version_id, meta.set)]


def gate_mask(fracs: list[float], n: int, gate: float) -> np.ndarray:
    """Windows with enough singing; the most sung window when none passes."""
    f = np.array((list(fracs) + [0.0] * n)[:n])
    keep = np.where(f >= gate)[0]
    return keep if len(keep) else np.array([int(f.argmax())])


def clews_bpwr(windows: list[np.ndarray], clews_root: Path) -> np.ndarray:
    """Official CLEWS track distance (bpwr-10), computed pair by pair on the GPU, as a similarity."""
    import sys
    sys.path.insert(0, str(clews_root.resolve()))
    from lib import tensor_ops as tops
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    torch.manual_seed(0)  # the official code adds tiny random jitter against ties
    n_max = max(len(w) for w in windows)
    z = torch.zeros(len(windows), n_max, windows[0].shape[1], device=dev)
    pad = torch.ones(len(windows), n_max, dtype=torch.bool, device=dev)
    for i, w in enumerate(windows):
        z[i, :len(w)], pad[i, :len(w)] = torch.from_numpy(w).to(dev), False
    sims = []
    for i, w in enumerate(windows):
        q = torch.from_numpy(w).to(dev)
        d = tops.pairwise_distance_matrix(q, z.flatten(0, 1), mode="nsqeuc")
        d = d.view(len(q), len(windows), n_max).permute(1, 0, 2)[None]  # (1, tracks, query windows, windows)
        m = pad[None, :, None, :].expand_as(d)
        sims.append(-tops.distance_tensor_redux(d, "bpwr-10", mask=m).view(-1).cpu().numpy())
    return np.stack(sims)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", type=Path, default=Path("data"))
    ap.add_argument("--emb-dir", type=Path, default=Path("results/emb"))
    ap.add_argument("--out-dir", type=Path, default=Path("results"))
    ap.add_argument("--clews-root", type=Path, default=Path("ext/clews"))
    args = ap.parse_args()

    meta = pd.read_csv(args.data_dir / "metadata.csv")
    labels, sets = meta.version_id.to_numpy(), meta.set.to_numpy()
    stats = {"mix": pd.read_csv(args.data_dir / "vocal_stats.csv").set_index("track_id"),
             "instrumental": pd.read_csv(args.data_dir / "vocal_stats_instrumental.csv").set_index("track_id")}
    emb = {}
    for model in ("livi", "chroma", "clews"):
        for src in SOURCES:
            p = args.emb_dir / f"{model}_{src}.npz"
            if p.exists():
                with np.load(p) as z:
                    emb[model, src] = {k: z[k] for k in z.files}
    print("[eval] embeddings:", sorted("_".join(k) for k in emb))
    models = sorted({m for m, _ in emb})

    sims: dict[str, dict[str, np.ndarray]] = {}
    pq: dict[str, dict[str, dict]] = {}
    vocal: dict[str, np.ndarray] = {}
    sweep = []
    gated: dict[str, dict] = {}
    for cond in CONDITIONS:
        srcs = assign_sources(meta, cond)
        if not all((m, s) in emb for m in models for s in set(srcs)):
            print(f"[eval] skipping {cond}: embeddings missing")
            continue
        win = {m: [emb[m, s][t] for t, s in zip(meta.track_id, srcs)] for m in models}
        # singing share measured on the audio actually used. Augmented copies keep the original's value
        # (pitch and tempo changes do not remove singing); pure vocal stems count as fully sung.
        rows = [stats["instrumental" if s == "instrumental" else "mix"].loc[t] for t, s in zip(meta.track_id, srcs)]
        vocal[cond] = np.array([1.0 if s == "vocals" else r.vocal_frac for r, s in zip(rows, srcs)])
        s = sims[cond] = {}
        g = pool(win["livi"])
        s["livi"] = g @ g.T
        s["livi_maxsim"] = maxsim(win["livi"])
        if cond in TUNE_ON or "#" in cond:
            fracs = [json.loads(r.chunk_vocal_frac) for r in rows]
            gated[cond] = {}
            for gate in GATES:
                keep = [gate_mask(f, len(w), gate) for f, w in zip(fracs, win["livi"])]
                x = pool(win["livi"], keep)
                m = gated[cond][(gate,)] = per_query(x @ x.T, labels)
                if "#" in cond and gate != GATE:
                    continue
                if "#" in cond:
                    s["livi_gated"] = x @ x.T
                    continue
                d, lo, hi = paired_diff_ci(m["MAP@10"], per_query(s["livi"], labels)["MAP@10"], labels)
                sweep.append({"condition": cond, "gate": gate, "MAP@10": m["MAP@10"].mean(),
                              "HR@1": m["HR@1"].mean(), "diff_vs_all": d, "lo": lo, "hi": hi,
                              "chunks_kept": sum(map(len, keep)) / sum(map(len, win["livi"])),
                              "tracks_without_sung_chunk": int(sum(max(f) < gate for f in fracs))})
                if gate == GATE:
                    s["livi_gated"] = x @ x.T
        if "chroma" in win:
            x = pool(win["chroma"], center=True)
            s["chroma"] = x @ x.T
        if "clews" in win:
            x = pool(win["clews"])
            s["clews"] = x @ x.T
            s["clews_bpwr"] = clews_bpwr(win["clews"], args.clews_root)
        pq[cond] = {k: per_query(v, labels) for k, v in s.items()}

    chosen = {}
    # gate tuned on the original condition only: it is a setting of the lyrics branch
    res, chosen["livi_gate_cv"] = fusion.select_cv(gated, [(g,) for g in GATES], labels, ["original"])
    for c in res:
        pq[c]["livi_gate_cv"] = res[c]
    for har in ("chroma", "clews", "clews_bpwr"):
        if har not in sims["original"]:
            continue
        conds = {c: (fusion.zrows(s["livi"]), fusion.zrows(s[har]), vocal[c]) for c, s in sims.items()}
        for kind in ("fixed", "routed", "calibrated") if har != "clews_bpwr" else ("calibrated",):
            res, chosen[f"{har}_{kind}"] = fusion.cv_fuse(conds, labels, kind, [c for c in TUNE_ON if c in conds])
            for c in res:
                pq[c][f"{har}_{kind}"] = res[c]
    # average the random mixed catalogues, query by query
    draws = [c for c in pq if "#" in c]
    if draws:
        pq["mixed_catalogue"] = {m: {k: np.mean([pq[c][m][k] for c in draws], axis=0) for k in pq[draws[0]][m]}
                                 for m in pq[draws[0]]}
        for c in draws:
            del pq[c]
        sims["mixed_catalogue"] = {}
    own_vocal = [stats["mix"].vocal_frac[t] for t in meta.track_id]

    metrics, pairs, long = [], [], []
    for cond in pq:
        for m in NAMES:
            if m not in pq[cond]:
                continue
            row = {"condition": cond, "method": m}
            for k, v in pq[cond][m].items():
                row[k] = v.mean()
                row[k + "_lo"], row[k + "_hi"] = bootstrap_ci(v, labels)
            row["covers80_score"] = covers80_score(sims[cond][m], labels, sets) if m in sims[cond] else np.nan
            metrics.append(row)
            long += [{"condition": cond, "method": m, "track_id": t, "set": st, "vocal_frac_of_original": vf,
                      "HR@1": h, "AP@10": a, "first_rank": r}
                     for t, st, vf, h, a, r in zip(meta.track_id, sets, own_vocal, pq[cond][m]["HR@1"],
                                                   pq[cond][m]["MAP@10"], pq[cond][m]["MR1"])]
        for planned, (a, b) in [(True, p) for p in PAIRS] + [(False, p) for p in PAIRS_LATER]:
            if a in pq[cond] and b in pq[cond]:
                d, lo, hi = paired_diff_ci(pq[cond][a]["MAP@10"], pq[cond][b]["MAP@10"], labels)
                pairs.append({"condition": cond, "a": a, "b": b, "diff": d, "lo": lo, "hi": hi,
                              "excludes_zero": bool(lo > 0 or hi < 0), "planned": planned})
    cost = []
    for p in sorted(args.emb_dir.glob("*_mix.json")):
        i = json.loads(p.read_text())
        cost.append({"model": i["model"], "sec_per_track": i["sec_per_track_mean"], "dim": i["dim"],
                     "vectors_per_track": i["vectors_per_track_mean"],
                     "kB_one_vector": 4 * i["dim"] / 1e3,
                     "kB_all_vectors": 4 * i["dim"] * i["vectors_per_track_mean"] / 1e3})
    out = args.out_dir
    out.mkdir(parents=True, exist_ok=True)
    res, comp, sw, co = map(pd.DataFrame, (metrics, pairs, sweep, cost))
    res.to_csv(out / "metrics.csv", index=False, float_format="%.4f")
    comp.to_csv(out / "paired_tests.csv", index=False, float_format="%.4f")
    sw.to_csv(out / "gate_sweep.csv", index=False, float_format="%.4f")
    co.to_csv(out / "cost.csv", index=False, float_format="%.4f")
    pd.DataFrame(long).to_csv(out / "per_query.csv", index=False, float_format="%.4f")
    (out / "fusion_params.json").write_text(json.dumps(chosen, indent=1))
    write_summary(res, comp, sw, co, out, len(meta))


def write_summary(res, comp, sw, co, out: Path, n: int) -> None:
    L = [f"# Results on Covers80 ({n} recordings, each one searches all the others)", "",
         "Written by `vfvi.evaluate`. Square brackets: 95% bootstrap interval over songs. "
         "Fusion rows: parameters chosen on other songs, once for all conditions.", ""]
    for c in res.condition.unique():
        L += [f"## {c}", "", "| Method | MAP@10 | HR@1 | MR1 | Covers80 score /80 |", "|---|---|---|---|---|"]
        for r in res[res.condition == c].to_dict("records"):
            s = "" if pd.isna(r["covers80_score"]) else int(r["covers80_score"])
            L.append(f"| {NAMES[r['method']]} | {r['MAP@10']:.3f} [{r['MAP@10_lo']:.3f}, {r['MAP@10_hi']:.3f}] "
                     f"| {r['HR@1']:.3f} | {r['MR1']:.1f} | {s} |")
        L.append("")
    L += ["## Paired differences in MAP@10", "", "| Condition | A | B | A minus B | interval excludes 0 | planned |",
          "|---|---|---|---|---|---|"]
    for r in comp.to_dict("records"):
        L.append(f"| {r['condition']} | {NAMES[r['a']]} | {NAMES[r['b']]} | {r['diff']:+.3f} "
                 f"[{r['lo']:+.3f}, {r['hi']:+.3f}] | {'yes' if r['excludes_zero'] else 'no'} "
                 f"| {'yes' if r['planned'] else 'added later'} |")
    L += ["", "## Vocal gate sweep", "", sw.round(3).to_markdown(index=False), "",
          "## Cost", "", co.round(3).to_markdown(index=False), ""]
    (out / "summary.md").write_text("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
