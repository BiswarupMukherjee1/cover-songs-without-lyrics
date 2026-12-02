"""CLEWS embeddings (Serra et al., ICML 2025), a learned harmonic/melodic model working on a
constant-Q spectrogram. One 1024-d vector per 20 s window, one window every 5 s (the settings of
the official test script). Needs the sony/clews repository and its Discogs-VI checkpoint.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import librosa
import numpy as np
import torch

from .audio import SOURCES, SR, source_paths


def load_clews(root: Path, device: str):
    sys.path.insert(0, str(root.resolve()))
    from models.clews import Model
    from omegaconf import OmegaConf
    conf = OmegaConf.load(root / "logs/dvi-clews/configuration.yaml")
    model = Model(conf.model, sr=conf.data.samplerate)
    # weights_only=False: the checkpoint also stores the config and optimiser as Python objects
    state = torch.load(root / "logs/dvi-clews/checkpoint_best.ckpt", map_location="cpu", weights_only=False)["model"]
    state = {k.removeprefix("_forward_module."): v for k, v in state.items()}
    model.load_state_dict(state, strict=True)
    assert conf.data.samplerate == SR
    return model.to(device).eval()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--clews-root", type=Path, default=Path("ext/clews"))
    ap.add_argument("--out-dir", type=Path, default=Path("results/emb"))
    ap.add_argument("--sources", nargs="+", default=SOURCES)
    ap.add_argument("--hop", type=float, default=5.0)
    args = ap.parse_args()
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    model = load_clews(args.clews_root, dev)

    def embed(path: str) -> np.ndarray:
        wav, _ = librosa.load(path, sr=SR, mono=True)
        with torch.inference_mode():
            z = model(torch.from_numpy(wav).to(dev)[None], shingle_hop=args.hop, shingle_len=None)
        return z.squeeze(0).float().cpu().numpy()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    for source in args.sources:
        paths = source_paths(source)
        embed(next(iter(paths.values())))
        embs, secs = {}, []
        for tid, p in paths.items():
            t0 = time.perf_counter()
            embs[tid] = embed(p)
            secs.append(time.perf_counter() - t0)
        info = {"model": "clews", "source": source, "tracks": len(embs), "dim": int(embs[tid].shape[1]),
                "vectors_per_track_mean": float(np.mean([len(e) for e in embs.values()])),
                "sec_per_track_mean": float(np.mean(secs))}
        np.savez(args.out_dir / f"clews_{source}.npz", **embs)
        (args.out_dir / f"clews_{source}.json").write_text(json.dumps(info, indent=2))
        print(f"[clews] {info}", flush=True)


if __name__ == "__main__":
    main()
