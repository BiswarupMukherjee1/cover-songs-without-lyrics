#!/usr/bin/env bash
# One-time setup on Linux with an NVIDIA GPU. Everything is written inside this folder (about 17 GB
# after the full run). Needs ffmpeg, sox, git and python3 on the system.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p ext data
[ -x .tools/bin/uv ] || { python3 -m venv .tools && .tools/bin/pip install -q uv remotezip; }
source env.sh

# 1. Deezer's LIVI and Sony's CLEWS, at the commits used for the reported results
LIVI_COMMIT=fc9c19b3fcb466e12ee95c33f8e365728ce7c727
CLEWS_COMMIT=517de18676e08799b51c6597a0f2af61f7a70799
[ -d ext/livi ] || git clone -q https://github.com/deezer/LIVI-Lyrics-Informed-Version-Identification.git ext/livi
[ -d ext/clews ] || git clone -q https://github.com/sony/clews ext/clews
git -C ext/livi checkout -q $LIVI_COMMIT
git -C ext/clews checkout -q $CLEWS_COMMIT

# 2. Python 3.11 (required by LIVI). requirements.lock.txt lists the exact versions used.
[ -d .venv ] || { uv python install --no-bin 3.11 && uv venv -p 3.11 .venv; }
source env.sh
uv pip install -e ext/livi -r requirements.txt

# 3. LIVI checkpoint (Google Drive folder linked in the LIVI README, 122 MB)
CKPT=ext/livi/src/livi/apps/audio_encoder/checkpoints/livi.pth
if [ ! -f "$CKPT" ]; then
  mkdir -p "$(dirname "$CKPT")"
  gdown --folder "https://drive.google.com/drive/folders/1hqkj7E1L2Tj-DwIbGXyRDcSGI_REq5Kf" -O ext/livi_ckpt
  cp ext/livi_ckpt/livi.pth "$CKPT"
fi

# 4. CLEWS checkpoint trained on Discogs-VI: one member (2.2 GB) of an 8.7 GB zip on Zenodo
if [ ! -f ext/clews/logs/dvi-clews/checkpoint_best.ckpt ]; then
  .tools/bin/python - <<'PY'
from remotezip import RemoteZip
with RemoteZip("https://zenodo.org/records/15045900/files/clews.zip") as z:
    for m in ("dvi-clews/configuration.yaml", "dvi-clews/checkpoint_best.ckpt"):
        z.extract(m, "ext/clews/logs")
PY
fi

# 5. Covers80 (LabROSA, 164 MB)
if [ ! -d data/covers80 ]; then
  curl -fL http://labrosa.ee.columbia.edu/projects/coversongs/covers80/covers80.tgz -o data/covers80.tgz
  echo "95963c5b8f3c2d81c3f6d6535de72b95d9efe355802a821933b4f7fe02d0b8c4  data/covers80.tgz" | sha256sum -c
  mkdir -p data/covers80 && tar xzf data/covers80.tgz -C data/covers80
fi
echo "Setup done. Next: bash run_all.sh"
