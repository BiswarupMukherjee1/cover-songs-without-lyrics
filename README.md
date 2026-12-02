# Finding cover songs when the lyrics are missing

Version identification means finding every recording of the same song: a live take, a cover by another artist, an acoustic or an instrumental version. [LIVI](https://github.com/deezer/LIVI-Lyrics-Informed-Version-Identification) (Affolter et al., 2026, [arXiv 2601.11262](https://arxiv.org/abs/2601.11262)) does this from lyrics: it maps audio to a lyrics embedding without transcribing it. Its authors state that it is restricted to music with enough vocals and suggest harmonic features as a complement.

This repository measures, on a public benchmark, what happens when the singing is missing, and whether a harmonic model can take over. No model is trained here. The work is in the test conditions, the combination rule, the controls and the statistics.

## Main findings

Covers80, 160 recordings, each one searches the other 159. MAP@10, with a 95% bootstrap interval over songs.

| Method (one vector per track and model) | original | one version without vocals | both without vocals | mixed catalogue |
|---|---|---|---|---|
| LIVI (lyrics) | 0.887 [0.832, 0.936] | 0.019 | 0.046 | 0.474 |
| CLEWS (learned, harmony/melody) | 0.888 [0.824, 0.945] | 0.809 | 0.797 | 0.852 |
| Chroma 2D-FTM (no training) | 0.470 | 0.399 | 0.400 | 0.437 |
| LIVI + CLEWS, routed by singing, calibrated | **0.951** | 0.804 | 0.797 | **0.876** |
| *CLEWS, best-pair matching (about 48 vectors per track)* | *0.947* | *0.865* | *0.860* | *0.906* |

![MAP@10 by condition](results/map10_by_condition.png)

1. **Without vocals, LIVI falls to chance level** (a random ranking scores about 0.018). The separation software is not the cause: when the *vocals* are kept and the accompaniment is removed, with the same processing, LIVI still scores 0.871.
2. **Lyrics and harmony fail on different songs.** On the originals, LIVI and CLEWS each miss 21 of the 160 searches at rank 1, but only 5 are missed by both ([error analysis](results/error_analysis.md)).
3. **Combining them helps when there is singing, and only then.** On the originals the calibrated routed fusion beats LIVI by +0.064 [+0.016, +0.117] and CLEWS (one vector) by +0.063 [+0.023, +0.108]. Without vocals it shows no measurable difference from CLEWS alone, as expected. The calibration step was added after the first run. The planned routed fusion without it scores 0.938 / 0.803 / 0.797 / 0.863 in the four columns above.
4. **Two single vectors match multi-vector CLEWS on the originals** (+0.004 [−0.015, +0.027]) with 7 kB per track instead of 195 kB. They do not match it on the mixed catalogue (−0.030 [−0.051, −0.010]) or when one version has no vocals (−0.060 [−0.097, −0.029]).
5. **A light vocal gate helps LIVI, a strict one hurts.** Keeping only the chunks with at least 2% vocal energy raises MAP@10. With the gate chosen on other songs, the gain is +0.037 [+0.007, +0.069]. The gate fixed in advance (15%) gave no gain (−0.003 [−0.060, +0.052]).
6. **An apparent weakness of LIVI was an artefact of the test.** See the next section.

![Gate sweep](results/gate_sweep.png)

### Key and tempo: check the tool before blaming the model

One recording of each song was shifted by 2 semitones or played 10% faster. With librosa's phase vocoder, LIVI lost up to 0.22 MAP@10. The same changes rendered with sox (time-domain overlap-add) cost it at most 0.01. I checked on 20 tracks that both tools apply the same shift and the same duration change. The loss therefore comes from the rendering, not from the key or the tempo. CLEWS is stable with both tools.

![Key and tempo by tool](results/key_tempo_by_tool.png)

### Natural recordings, no audio modified

Songs split into four groups of 20, by how much singing the less sung of the two recordings has:

| Method | least sung | 2nd | 3rd | most sung | Spearman rho (p) |
|---|---|---|---|---|---|
| LIVI | 0.747 | 0.887 | 0.950 | 0.963 | 0.32 (0.004) |
| CLEWS | 0.878 | 0.754 | 0.981 | 0.940 | 0.12 (0.305) |

LIVI depends on the amount of singing on real recordings too, not only on artificially separated ones. The correlation is moderate, and this analysis was not planned in advance.

## Method

**Data.** [Covers80](https://www.ee.columbia.edu/~dpwe/LabROSA/projects/coversongs/covers80/): 80 songs, 2 recordings each, 16 kHz mono mp3 at 32 kbps. The archive contains 164 mp3 files. Only the 160 in the official `list1.list` and `list2.list` are used.

**Conditions**

| Condition | Set-A recording | Set-B recording |
|---|---|---|
| original | as released | as released |
| one version without vocals | accompaniment (Demucs) | as released |
| both without vocals | accompaniment | accompaniment |
| vocals only | vocal stem | vocal stem |
| mixed catalogue | 50% of songs original, 25% one without vocals, 25% both without vocals; average of 10 random draws | |
| key / tempo | ±2 semitones or 10% faster, with librosa and with sox | as released |

**Models**
- *LIVI*: public code and checkpoint, non-overlapping 30 s chunks, averaged. My wrapper gives the same vectors as the release's own `inference()` (cosine 1.000 on 5 tracks, fed the same decoded audio because the release's torchcodec did not load in this environment). MaxSim over chunks is also reported. It scores every pair, without the paper's first-stage candidate filter.
- *CLEWS* ([Serrà et al., 2025](https://arxiv.org/abs/2502.16936)): official code and Discogs-VI checkpoint, 20 s windows every 5 s, averaged to one vector. The official best-pair distance (`bpwr-10`) is reported as a multi-vector reference.
- *Chroma 2D-FTM* ([Bertin-Mahieux & Ellis, 2012](https://www.ee.columbia.edu/~dpwe/pubs/BertE12-2DFTM.pdf)): energy of the 12 pitch classes per beat, then the magnitude of a 2D Fourier transform, which ignores key changes and time offsets. 900 values, no training.

**Fusion.** The scores of each search are standardised per model. *Fixed*: one weight for all pairs. *Routed*: the lyrics weight depends on how much singing both recordings have, measured as the share of energy in the Demucs vocal stem. *Calibrated*: routed, then divided by the expected spread of the blend, so that pairs scored by one model do not outrank blended pairs only because their scores are more spread out.

**Protocol**
- Fusion parameters are chosen **once for all conditions**, because a real system does not know which kind of recording it receives. They are tuned on the searches of half of the songs (original, one and both without vocals) and scored on the other half, then swapped, over 10 random splits. The mixed, vocals-only and key/tempo conditions are never used for tuning.
- Intervals come from 10,000 bootstrap resamples of **songs**, not of single searches, since the two recordings of a song are linked. They are not corrected for multiple comparisons.
- The planned comparisons were fixed before the first complete run. Those added afterwards (calibration, gate chosen by cross-validation, sox control, fusion against CLEWS alone, best-pair fusion) are marked `added later` in [the summary](results/summary.md) or stated here, and are exploratory.

## Cost per track

Measured on one RTX 4000 Ada (20 GB), audio loading included.

| Step | seconds | stored |
|---|---|---|
| LIVI | 0.58 | 3 kB (one vector), 27 kB (all chunks) |
| CLEWS | 0.23 | 4 kB (one vector), 195 kB (all windows) |
| Chroma 2D-FTM (CPU, 8 processes in parallel) | 1.68 | 3.6 kB |
| Demucs vocal split, needed by the gate and the router | about 10 | 4 bytes |

The Demucs figure is the median gap between finished files, so it includes mp3 writing and other load on the machine. **It is the bottleneck**: as built, the router costs more than both embeddings together. A light vocal detector would be needed at catalogue scale.

## Limits

- **Covers80 is small and old.** The intervals are wide, and 160 recordings say nothing about ranking against millions of distractors.
- **The absolute scores are not comparable with the LIVI paper** (MAP@10 0.979 without MaxSim, arXiv v2, Table 9). The paper matches 123 of the 160 recordings to Deezer's catalogue (catalogue-quality audio) and uses 92 of them as searches. This study uses all 160 files at 32 kbps.

For reference, version 2 of the paper reports CLEWS without MaxSim at 0.900 on its Covers80 subset (Table 9), close to the 0.888 measured here.

- **Possible training overlap.** LIVI and CLEWS were both trained on Discogs-VI data, which may contain Covers80 songs. I did not check. Differences between conditions are more reliable than absolute levels.
- **Separated stems are not real instrumental covers.** A real one often replaces the voice with a lead instrument, which helps a melody model. Here the sung melody disappears with the vocals.
- **The router has an easy job on the stems.** The same separator creates the vocal-free tracks and measures their singing, and 157 of the 160 measure under 5%. Real instrumentals with voice-like instruments will be harder.
- **Changed lyrics are not tested** (parodies, translations). Covers80 has no labels for them.
- **The LIVI release used here (commit `fc9c19b`) has no vocal detector.** Version 2 of the paper replaces the proprietary detector with an open classifier on Whisper encoder features, which flags instrumental and hallucination-prone chunks. I did not find it in that commit. The Demucs gate is a substitute, not a reproduction of it.

## Next steps

1. Route with the chunk classifier from version 2 of the paper, which runs on the Whisper features LIVI already computes, instead of Demucs. This would make routing almost free.
2. Repeat on SHS100K or Discogs-VI, where the LIVI paper's vocal filter removes real tracks (it keeps 61% of the matched SHS100K tracks).
3. Measure search time and accuracy with one vector per track against a large set of distractors.

## Reproduce

Linux, NVIDIA GPU, with `ffmpeg`, `sox`, `git` and `python3` installed.

```bash
bash setup.sh      # environment, LIVI and CLEWS code + checkpoints, Covers80 (about 11 GB, 17 GB after the full run)
bash run_all.sh    # about 1 h 30, resumes finished stems after an interruption
source env.sh && python -m pytest -q    # 12 tests on synthetic data, no GPU or dataset needed
```

`setup.sh` pins the LIVI and CLEWS commits. `requirements.lock.txt` lists the exact package versions used.

| File | Role |
|---|---|
| `src/vfvi/data.py`, `audio.py` | official Covers80 lists, audio file per condition |
| `src/vfvi/separate.py` | Demucs split and vocal energy share per 30 s chunk |
| `src/vfvi/augment.py` | key and tempo changes with librosa and sox |
| `src/vfvi/embed_livi.py`, `embed_clews.py`, `embed_chroma.py` | embeddings, one vector per window |
| `src/vfvi/retrieval.py` | pooling, MaxSim, metrics, bootstrap |
| `src/vfvi/fusion.py` | fixed, routed and calibrated fusion, cross-validation over songs |
| `src/vfvi/evaluate.py`, `analysis.py`, `plots.py` | tables, error analysis, figures |

Results: [summary.md](results/summary.md) (every method and condition), [error_analysis.md](results/error_analysis.md), and csv files for metrics, paired tests, gate sweep, cost and every single search.

## Licences

The code in this repository is under the MIT licence. LIVI (code and weights) is by Deezer Research under CC BY-NC-SA 4.0, and CLEWS is by Sony under MIT. Both are downloaded by `setup.sh` and not redistributed. No audio is included.
