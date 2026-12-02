"""LIVI embeddings, one unit vector per 30 s chunk, for every audio source.

Chunks follow the public release: non-overlapping 30 s, last one zero-padded, no vocal filter.
Keeping the chunk vectors (not only their mean) lets evaluate.py compare pooling, vocal gating
and MaxSim reranking without running the network again.
Run from anywhere; --livi-root is the cloned LIVI repository.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import librosa
import numpy as np
import torch

from .audio import SOURCES, SR, source_paths

CHUNK = 30 * SR


def chunk_waveform(wav: np.ndarray) -> list[np.ndarray]:
    out = []
    for s in range(0, len(wav), CHUNK):
        c = wav[s:s + CHUNK]
        out.append(np.pad(c, (0, CHUNK - len(c))).astype(np.float32))
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--livi-root", type=Path, default=Path("ext/livi"))
    ap.add_argument("--out-dir", type=Path, default=Path("results/emb"))
    ap.add_argument("--sources", nargs="+", default=SOURCES)
    ap.add_argument("--check", type=int, default=5, help="compare N tracks with the release's own inference()")
    args = ap.parse_args()

    from livi.apps.audio_encoder.infer.session import Session
    from livi.core.data.preprocessing.whisper_feature_extractor import extract_mel

    app = args.livi_root / "src/livi/apps/audio_encoder"
    sess = Session(str(app / "checkpoints/livi.pth"), str(app / "config/infer.yaml"))

    def embed(path: str) -> np.ndarray:
        wav, _ = librosa.load(path, sr=SR, mono=True)
        mel = extract_mel(chunk_waveform(wav), sess.feature_extractor).to(dtype=torch.float32, device=sess.device)
        with torch.no_grad():
            return sess.model(sess.whisper(mel)).float().cpu().numpy()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    for source in args.sources:
        paths = source_paths(source)
        embed(next(iter(paths.values())))  # warm-up, not timed
        embs, secs = {}, []
        for tid, p in paths.items():
            t0 = time.perf_counter()
            embs[tid] = embed(p)
            secs.append(time.perf_counter() - t0)
        info = {"model": "livi", "source": source, "tracks": len(embs), "dim": int(embs[tid].shape[1]),
                "vectors_per_track_mean": float(np.mean([len(e) for e in embs.values()])),
                "sec_per_track_mean": float(np.mean(secs))}
        if source == "mix" and args.check:
            # The release decodes with torchcodec, whose pinned version does not load with the torch version
            # it installs. Same decoded waveform for both sides: checks everything except the mp3 decoder.
            from livi.apps.audio_encoder.infer import session as livi_session
            livi_session.load_audio = lambda p, target_sample_rate: torch.from_numpy(
                librosa.load(p, sr=target_sample_rate, mono=True)[0])[None]
            cos = []
            for tid in list(paths)[:args.check]:
                ref = sess.inference(paths[tid]).float().cpu().numpy().ravel()
                mine = embs[tid].mean(0)
                cos.append(float(ref @ mine / np.linalg.norm(ref) / np.linalg.norm(mine)))
            info["cosine_with_release_inference"] = cos
        np.savez(args.out_dir / f"livi_{source}.npz", **embs)
        (args.out_dir / f"livi_{source}.json").write_text(json.dumps(info, indent=2))
        print(f"[livi] {info}", flush=True)


if __name__ == "__main__":
    main()
