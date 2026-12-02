"""Combining the lyrics branch (LIVI) with a harmonic branch.

Similarities from different models live on different scales, so each query row is standardised
first (z-score over the database, self excluded).

fixed fusion : S = w * S_lyrics + (1 - w) * S_harmonic, one w for every pair
routed fusion: the lyrics weight depends on how much singing the two recordings have,
               v_ij = min(vocal energy share of query i, of candidate j)
               w_ij = w_sung if v_ij >= tau else w_instr
calibrated   : routed, then divided by sqrt(w^2 + (1-w)^2). A blend of two standardised scores has a smaller
               spread than a single one, so without this, pairs scored by one branch only reach
               extreme values more often and push down blended pairs in a mixed catalogue.

Parameters are chosen once for all test conditions (a deployed system does not know which kind of
recording it receives): maximise MAP@10 pooled over the tuning conditions, on the queries of half
of the songs, then score the queries of the other half, and swap. Repeated over several random
splits and averaged. The database always holds all recordings, only the queries are split.
"""
from __future__ import annotations

import itertools

import numpy as np

from .retrieval import METRICS, per_query

W_GRID = [round(float(w), 2) for w in np.linspace(0, 1, 11)]
TAU_GRID = [0.02, 0.05, 0.10, 0.15, 0.20]


def zrows(sim: np.ndarray) -> np.ndarray:
    s = sim.astype(np.float64).copy()
    np.fill_diagonal(s, np.nan)
    z = (s - np.nanmean(s, axis=1, keepdims=True)) / (np.nanstd(s, axis=1, keepdims=True) + 1e-9)
    np.fill_diagonal(z, 0.0)
    return z


def combine(z_lyr, z_har, vocal, params: tuple, calibrate: bool = False) -> np.ndarray:
    """params = (w,) for fixed fusion or (w_sung, w_instr, tau) for routed fusion."""
    if len(params) == 1:
        w = params[0]
    else:
        w_sung, w_instr, tau = params
        w = np.where(np.minimum(vocal[:, None], vocal[None, :]) >= tau, w_sung, w_instr)
    s = w * z_lyr + (1 - w) * z_har
    return s / np.sqrt(w ** 2 + (1 - w) ** 2) if calibrate else s


def song_folds(labels: np.ndarray, seed: int) -> tuple[np.ndarray, np.ndarray]:
    songs = np.random.default_rng(seed).permutation(np.unique(labels))
    m = np.isin(labels, songs[: len(songs) // 2])
    return m, ~m


def grid(kind: str) -> list[tuple]:
    if kind == "fixed":
        return [(w,) for w in W_GRID]
    return list(itertools.product(W_GRID, W_GRID, TAU_GRID))


def cv_fuse(conds: dict, labels: np.ndarray, kind: str, tune_on: list[str],
            metric: str = "MAP@10", n_splits: int = 10) -> tuple[dict, list[dict]]:
    """conds: condition -> (z_lyrics, z_harmonic, vocal share per recording).

    Returns {condition: {metric: per-query value on held-out songs, averaged over splits}} and
    the parameters chosen in every split and fold."""
    params = grid(kind)
    scores = {c: {p: per_query(combine(zl, zh, v, p, kind == "calibrated"), labels) for p in params}
              for c, (zl, zh, v) in conds.items()}
    return select_cv(scores, params, labels, tune_on, metric, n_splits)


def select_cv(scores: dict, params: list[tuple], labels: np.ndarray, tune_on: list[str],
              metric: str = "MAP@10", n_splits: int = 10) -> tuple[dict, list[dict]]:
    """Pick one parameter set on half of the songs, score the other half. scores[cond][params] = per-query dict."""
    conds = list(scores)
    out = {c: {m: np.zeros(len(labels)) for m in METRICS} for c in conds}
    chosen = []
    for seed in range(n_splits):
        a, b = song_folds(labels, seed)
        for train, test in ((a, b), (b, a)):
            val = np.array([np.mean([scores[c][p][metric][train].mean() for c in tune_on]) for p in params])
            # many settings tie on a small set: take the tied one nearest to the centre of the ties
            ties = np.array([p for p, v in zip(params, val) if v >= val.max() - 1e-12])
            best = tuple(float(x) for x in ties[((ties - ties.mean(0)) ** 2).sum(1).argmin()])
            chosen.append({"split": seed, "params": list(best), "train_score": float(val.max())})
            for c in conds:
                for m in METRICS:
                    out[c][m][test] += scores[c][best][m][test] / n_splits
    return out, chosen
