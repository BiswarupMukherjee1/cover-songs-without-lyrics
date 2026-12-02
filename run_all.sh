#!/usr/bin/env bash
# Full study on Covers80 (about 1 h 30 on an RTX 4000 Ada 20 GB, two thirds of it source separation).
# Finished Demucs stems and augmented files are reused when the script is restarted.
set -euo pipefail
cd "$(dirname "$0")"
source env.sh

python -m vfvi.data
# vocal / accompaniment split, then the same again on the accompaniment stems to measure leftover singing
python -m vfvi.separate --stems-dir data/stems --out data/vocal_stats.csv
python -m vfvi.separate --stems-dir data/stems_instr --from-stats data/vocal_stats.csv \
       --out data/vocal_stats_instrumental.csv
python -m vfvi.augment
python -m vfvi.embed_livi
python -m vfvi.embed_clews
python -m vfvi.embed_chroma
python -m vfvi.evaluate
python -m vfvi.analysis
python -m vfvi.plots
echo "Done: results/summary.md"
