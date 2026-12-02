"""Retrieval metrics for version identification, with song-level bootstrap.

Each recording queries all other recordings. Metrics (same as the LIVI paper, plus MRR):
  HR@1   hit rate at 1: share of queries whose top result is a version of the same song
  MAP@10 mean average precision over the top 10 results
  MR1    mean rank of the first correct version (lower is better)
  MRR    mean reciprocal rank of the first correct version
Covers80 score: the 80 set-A recordings query only the 80 set-B recordings;
number of correct top-1 results (the dataset's classic score, out of 80).
"""
from __future__ import annotations

import numpy as np

METRICS = ("HR@1", "MAP@10", "MR1", "MRR")


def l2n(x: np.ndarray) -> np.ndarray:
    return x / (np.linalg.norm(x, axis=1, keepdims=True) + 1e-12)


def pool(windows: list[np.ndarray], keep: list[np.ndarray] | None = None, center: bool = False) -> np.ndarray:
    """One unit vector per track: mean of its unit window vectors (optionally a subset of them).

    center=True subtracts the collection mean first; this uses no labels."""
    x = np.stack([l2n(w if k is None else w[k]).mean(0)
                  for w, k in zip(windows, keep or [None] * len(windows))]).astype(np.float64)
    return l2n(x - x.mean(0, keepdims=True) if center else x)


def maxsim(windows: list[np.ndarray]) -> np.ndarray:
    """Late interaction: each query window takes its best cosine in the candidate, then average."""
    w = [l2n(x) for x in windows]
    allw = np.concatenate(w)
    starts = np.concatenate([[0], np.cumsum([len(x) for x in w])[:-1]])
    return np.stack([np.maximum.reduceat(q @ allw.T, starts, axis=1).mean(0) for q in w])


def per_query(sim: np.ndarray, labels: np.ndarray, k: int = 10) -> dict[str, np.ndarray]:
    """sim: (n, n) query x database similarity over the same n recordings."""
    s = sim.astype(np.float64).copy()
    np.fill_diagonal(s, -np.inf)
    order = np.argsort(-s, axis=1)[:, :-1]  # drop self (ranked last)
    rel = labels[order] == labels[:, None]  # (n, n-1) relevance by rank
    n_rel = rel.sum(axis=1)
    first = np.where(n_rel > 0, rel.argmax(axis=1) + 1, s.shape[0])
    topk = rel[:, :k]
    prec = np.cumsum(topk, axis=1) / np.arange(1, topk.shape[1] + 1)
    ap = (prec * topk).sum(axis=1) / np.maximum(1, np.minimum(n_rel, k))
    return {"HR@1": (first == 1).astype(float), "MAP@10": ap,
            "MR1": first.astype(float), "MRR": 1.0 / first}


def covers80_score(sim: np.ndarray, labels: np.ndarray, sets: np.ndarray) -> int:
    a, b = np.where(sets == "A")[0], np.where(sets == "B")[0]
    top = b[np.argmax(sim[np.ix_(a, b)], axis=1)]
    return int((labels[top] == labels[a]).sum())


def bootstrap_ci(values: np.ndarray, groups: np.ndarray, n_boot: int = 10_000,
                 seed: int = 0) -> tuple[float, float]:
    """95% interval of the mean, resampling songs (not single queries) with replacement."""
    ug, inv = np.unique(groups, return_inverse=True)
    sums, counts = np.bincount(inv, weights=values), np.bincount(inv)
    pick = np.random.default_rng(seed).integers(0, len(ug), size=(n_boot, len(ug)))
    means = sums[pick].sum(1) / counts[pick].sum(1)
    return float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))


def paired_diff_ci(a: np.ndarray, b: np.ndarray, groups: np.ndarray, **kw) -> tuple[float, float, float]:
    """Mean of (a - b) per query with a song-level bootstrap interval. Excludes 0 -> real difference."""
    d = a - b
    lo, hi = bootstrap_ci(d, groups, **kw)
    return float(d.mean()), lo, hi
