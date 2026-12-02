"""Tests that need no GPU, model checkpoint or dataset (synthetic audio and embeddings)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from vfvi import evaluate, fusion  # noqa: E402
from vfvi.data import read_lists  # noqa: E402
from vfvi.embed_chroma import beat_chroma, ftm2d  # noqa: E402
from vfvi.embed_livi import CHUNK, chunk_waveform  # noqa: E402
from vfvi.retrieval import bootstrap_ci, covers80_score, l2n, maxsim, per_query, pool  # noqa: E402
from vfvi.separate import vocal_fraction  # noqa: E402

SR = 16_000
PROGRESSIONS = [  # (chord root in semitones above A3, minor flag); no song is a rotation of another
    [(0, 0), (5, 0), (7, 0), (0, 0)], [(0, 1), (8, 0), (3, 0), (10, 0)],
    [(2, 1), (7, 0), (0, 0), (9, 1)], [(0, 0), (3, 0), (10, 0), (5, 0)],
    [(4, 1), (1, 1), (9, 0), (11, 0)], [(0, 1), (0, 1), (5, 1), (7, 0)],
]


def synth_song(prog, transpose=0, bpm=100, timbre="sine", bars=8, seed=0) -> np.ndarray:
    rng = np.random.default_rng(seed)
    beat = 60 / bpm
    out = []
    for _ in range(bars):
        for root, minor in prog:
            t = np.arange(int(SR * 4 * beat)) / SR
            notes = [root, root + (3 if minor else 4), root + 7]
            x = np.zeros_like(t)
            for n in notes:
                f = 220.0 * 2 ** ((n + transpose) / 12)
                if timbre == "sine":
                    x += np.sin(2 * np.pi * f * t)
                else:  # brighter instrument: richer harmonic series
                    x += sum(np.sin(2 * np.pi * f * h * t) / h ** 2 for h in (1, 2, 3, 4))
            env = np.minimum(1, 10 * (t % beat)) * np.exp(-2 * (t % beat))  # one hit per beat
            out.append(x * env)
    y = np.concatenate(out)
    return (0.2 * y / np.abs(y).max() + 0.005 * rng.standard_normal(len(y))).astype(np.float32)


def test_2dftm_is_key_invariant():
    rng = np.random.default_rng(0)
    bc = rng.random((12, 120))
    assert np.allclose(ftm2d(bc), ftm2d(np.roll(bc, 5, axis=0)), atol=1e-5)


def test_chroma_finds_transposed_retimed_covers():
    vecs, labels = [], []
    for i, p in enumerate(PROGRESSIONS):
        for y in (synth_song(p, 0, 100, "sine", seed=i), synth_song(p, 3, 118, "bright", seed=100 + i)):
            vecs.append(ftm2d(beat_chroma(y))[None])
            labels.append(i)
    x = pool(vecs, center=True)
    assert per_query(x @ x.T, np.array(labels))["HR@1"].mean() >= 0.75


def test_metrics_by_hand():
    labels = np.array([0, 0, 1, 1])
    sim = np.array([[1, .9, .1, .2], [.9, 1, .3, .1], [.1, .3, 1, .2], [.2, .1, .8, 1]], float)
    pq = per_query(sim, labels)
    # query 2: ranks 1 (0.3) then 3 (0.2) then 0 -> first correct at rank 2
    assert pq["HR@1"].tolist() == [1, 1, 0, 1]
    assert pq["MR1"].tolist() == [1, 1, 2, 1]
    assert np.isclose(pq["MAP@10"][2], 0.5)
    assert covers80_score(sim, labels, np.array(["A", "B", "A", "B"])) == 1  # query 2 picks the wrong B


def test_vocal_fraction():
    v = np.concatenate([np.zeros(SR * 30), np.ones(SR * 30)])
    a = np.ones(SR * 60)
    track, chunks = vocal_fraction(v, a)
    assert np.isclose(track, 1 / 3) and np.allclose(chunks, [0, 0.5])


def test_chunks_cover_the_whole_track_and_pad_the_last():
    c = chunk_waveform(np.ones(CHUNK * 2 + 10))
    assert [len(x) for x in c] == [CHUNK] * 3 and c[-1].sum() == 10


def test_gate_keeps_most_sung_chunk_when_none_passes():
    assert evaluate.gate_mask([0.0, 0.3, 0.4, 0.01], 4, 0.15).tolist() == [1, 2]
    assert evaluate.gate_mask([0.0, 0.01, 0.02], 3, 0.15).tolist() == [2]


def test_maxsim_matches_explicit_loop():
    rng = np.random.default_rng(0)
    w = [rng.normal(size=(n, 8)) for n in (3, 1, 5)]
    s = maxsim(w)
    for i in range(3):
        for j in range(3):
            assert np.isclose(s[i, j], (l2n(w[i]) @ l2n(w[j]).T).max(1).mean())


def test_bootstrap_resamples_songs_not_queries():
    """Duplicating every query must not shrink the interval."""
    v = np.random.default_rng(0).random(40)
    g = np.arange(40)
    assert np.allclose(bootstrap_ci(v, g), bootstrap_ci(np.tile(v, 5), np.tile(g, 5)))


def test_read_lists_ignores_files_outside_the_benchmark(tmp_path):
    d = tmp_path / "Song"
    d.mkdir()
    for f in ("a", "b", "extra"):
        (d / f"{f}.mp3").touch()
    (tmp_path / "list1.list").write_text("Song/b\n")
    (tmp_path / "list2.list").write_text("Song/a\n")
    df = read_lists(tmp_path)
    assert df.set.tolist() == ["A", "B"] and [Path(p).stem for p in df.path] == ["b", "a"]


def _toy_conditions():
    labels = np.repeat(np.arange(10), 2)
    rng = np.random.default_rng(1)
    noise = lambda: fusion.zrows(rng.normal(size=(20, 20)))  # noqa: E731
    good = lambda: fusion.zrows((labels[:, None] == labels[None]) * 3.0 + rng.normal(size=(20, 20)) * 0.3)  # noqa: E731
    return labels, {"sung": (good(), noise(), np.full(20, 0.4)), "instr": (noise(), good(), np.zeros(20))}


def test_routing_uses_one_parameter_set_for_all_conditions():
    labels, conds = _toy_conditions()
    res, chosen = fusion.cv_fuse(conds, labels, "routed", ["sung", "instr"], n_splits=3)
    assert len(chosen) == 6  # 3 splits x 2 folds, not per condition
    for c in conds:
        assert res[c]["HR@1"].mean() > 0.95


def test_cv_parameters_never_see_the_held_out_songs(monkeypatch):
    """Corrupting the scores of one fold must not change the parameters that are tested on that fold."""
    labels, conds = _toy_conditions()
    a, _ = fusion.song_folds(labels, 0)
    _, ref = fusion.cv_fuse(conds, labels, "fixed", ["sung"], n_splits=1)
    real = fusion.per_query

    def corrupted(sim, lab):
        out = {k: v.copy() for k, v in real(sim, lab).items()}
        out["MAP@10"][a] = np.random.default_rng(int(abs(sim).sum())).random(a.sum())
        return out
    monkeypatch.setattr(fusion, "per_query", corrupted)
    _, got = fusion.cv_fuse(conds, labels, "fixed", ["sung"], n_splits=1)
    assert got[1]["params"] == ref[1]["params"]  # trained on fold b, tested on fold a


def test_evaluate_end_to_end_with_fake_embeddings(tmp_path, monkeypatch):
    rng = np.random.default_rng(0)
    data, emb, out = tmp_path / "data", tmp_path / "emb", tmp_path / "out"
    data.mkdir()
    emb.mkdir()
    ids = [(f"s{i}__{k}", f"s{i}", k) for i in range(8) for k in "AB"]
    pd.DataFrame(ids, columns=["track_id", "version_id", "set"]).assign(path="").to_csv(data / "metadata.csv")
    for name, v in (("vocal_stats", 0.4), ("vocal_stats_instrumental", 0.01)):
        pd.DataFrame({"track_id": [i[0] for i in ids], "vocal_frac": v,
                      "chunk_vocal_frac": json.dumps([v, v, 0.0])}).to_csv(data / f"{name}.csv")
    song = {f"s{i}": rng.normal(size=32) for i in range(8)}
    for src in ("mix", "instrumental"):
        for model in ("livi", "chroma"):
            bad = model == "livi" and src == "instrumental"  # lyrics model knows nothing without vocals
            np.savez(emb / f"{model}_{src}.npz", **{
                t: rng.normal(size=(3, 32)) + (0 if bad else 5) * song[v] for t, v, _ in ids})
            (emb / f"{model}_{src}.json").write_text(json.dumps(
                {"model": model, "dim": 32, "vectors_per_track_mean": 3, "sec_per_track_mean": 0.1}))
    monkeypatch.setattr(sys, "argv", ["x", "--data-dir", str(data), "--emb-dir", str(emb), "--out-dir", str(out)])
    evaluate.main()
    r = pd.read_csv(out / "metrics.csv").set_index(["condition", "method"])["HR@1"]
    assert r["original", "livi"] == 1 and r["both_instrumental", "livi"] < 0.6
    assert r["both_instrumental", "chroma_routed"] == pytest.approx(1)
    assert (out / "summary.md").exists()
