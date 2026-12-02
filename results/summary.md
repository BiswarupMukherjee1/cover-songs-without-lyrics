# Results on Covers80 (160 recordings, each one searches all the others)

Written by `vfvi.evaluate`. Square brackets: 95% bootstrap interval over songs. Fusion rows: parameters chosen on other songs, once for all conditions.

## original

| Method | MAP@10 | HR@1 | MR1 | Covers80 score /80 |
|---|---|---|---|---|
| LIVI, mean of all chunks (public release) | 0.887 [0.832, 0.936] | 0.869 | 3.8 | 72 |
| LIVI, mean of sung chunks only (gate 0.15) | 0.884 [0.823, 0.938] | 0.869 | 5.4 | 69 |
| LIVI, MaxSim over chunks | 0.878 [0.826, 0.925] | 0.850 | 4.1 | 68 |
| Chroma 2D-FTM (no training) | 0.469 [0.373, 0.566] | 0.412 | 22.5 | 33 |
| CLEWS, mean of windows | 0.888 [0.824, 0.945] | 0.869 | 2.9 | 71 |
| CLEWS, best-pair matching (bpwr-10) | 0.947 [0.895, 0.985] | 0.938 | 2.3 | 76 |
| LIVI, sung chunks only, gate chosen on other songs | 0.924 [0.878, 0.963] | 0.904 | 2.7 |  |
| LIVI + chroma, fixed weight | 0.791 [0.722, 0.855] | 0.736 | 4.3 |  |
| LIVI + chroma, routed by singing | 0.896 [0.846, 0.940] | 0.869 | 2.8 |  |
| LIVI + CLEWS, fixed weight | 0.895 [0.835, 0.948] | 0.873 | 2.6 |  |
| LIVI + CLEWS, routed by singing | 0.938 [0.892, 0.973] | 0.919 | 1.7 |  |
| LIVI + chroma, routed, calibrated | 0.889 [0.838, 0.935] | 0.865 | 3.0 |  |
| LIVI + CLEWS, routed, calibrated | 0.951 [0.911, 0.981] | 0.934 | 1.7 |  |
| LIVI + CLEWS best-pair, routed, calibrated | 0.965 [0.926, 0.993] | 0.952 | 1.5 |  |

## one_instrumental

| Method | MAP@10 | HR@1 | MR1 | Covers80 score /80 |
|---|---|---|---|---|
| LIVI, mean of all chunks (public release) | 0.019 [0.006, 0.037] | 0.006 | 85.2 | 1 |
| LIVI, mean of sung chunks only (gate 0.15) | 0.019 [0.002, 0.049] | 0.013 | 96.8 | 2 |
| LIVI, MaxSim over chunks | 0.044 [0.020, 0.072] | 0.025 | 74.7 | 2 |
| Chroma 2D-FTM (no training) | 0.399 [0.306, 0.495] | 0.331 | 23.8 | 26 |
| CLEWS, mean of windows | 0.809 [0.730, 0.880] | 0.762 | 5.5 | 65 |
| CLEWS, best-pair matching (bpwr-10) | 0.865 [0.792, 0.929] | 0.844 | 4.2 | 69 |
| LIVI, sung chunks only, gate chosen on other songs | 0.018 [0.002, 0.047] | 0.012 | 97.5 |  |
| LIVI + chroma, fixed weight | 0.248 [0.178, 0.326] | 0.190 | 39.3 |  |
| LIVI + chroma, routed by singing | 0.402 [0.310, 0.497] | 0.328 | 24.9 |  |
| LIVI + CLEWS, fixed weight | 0.797 [0.717, 0.869] | 0.747 | 5.7 |  |
| LIVI + CLEWS, routed by singing | 0.803 [0.723, 0.875] | 0.758 | 5.6 |  |
| LIVI + chroma, routed, calibrated | 0.392 [0.301, 0.486] | 0.318 | 25.6 |  |
| LIVI + CLEWS, routed, calibrated | 0.804 [0.724, 0.877] | 0.761 | 5.9 |  |
| LIVI + CLEWS best-pair, routed, calibrated | 0.853 [0.779, 0.918] | 0.830 | 4.5 |  |

## both_instrumental

| Method | MAP@10 | HR@1 | MR1 | Covers80 score /80 |
|---|---|---|---|---|
| LIVI, mean of all chunks (public release) | 0.046 [0.023, 0.074] | 0.006 | 53.1 | 1 |
| LIVI, mean of sung chunks only (gate 0.15) | 0.020 [0.007, 0.035] | 0.000 | 68.3 | 1 |
| LIVI, MaxSim over chunks | 0.046 [0.023, 0.075] | 0.013 | 53.3 | 3 |
| Chroma 2D-FTM (no training) | 0.400 [0.305, 0.497] | 0.344 | 23.1 | 28 |
| CLEWS, mean of windows | 0.797 [0.717, 0.872] | 0.756 | 5.9 | 62 |
| CLEWS, best-pair matching (bpwr-10) | 0.860 [0.787, 0.924] | 0.831 | 4.0 | 70 |
| LIVI, sung chunks only, gate chosen on other songs | 0.019 [0.007, 0.034] | 0.000 | 68.4 |  |
| LIVI + chroma, fixed weight | 0.359 [0.271, 0.451] | 0.295 | 24.3 |  |
| LIVI + chroma, routed by singing | 0.398 [0.304, 0.495] | 0.343 | 22.9 |  |
| LIVI + CLEWS, fixed weight | 0.796 [0.714, 0.870] | 0.754 | 5.9 |  |
| LIVI + CLEWS, routed by singing | 0.797 [0.716, 0.872] | 0.756 | 5.9 |  |
| LIVI + chroma, routed, calibrated | 0.398 [0.303, 0.494] | 0.342 | 22.8 |  |
| LIVI + CLEWS, routed, calibrated | 0.797 [0.717, 0.872] | 0.756 | 5.9 |  |
| LIVI + CLEWS best-pair, routed, calibrated | 0.860 [0.787, 0.924] | 0.831 | 4.0 |  |

## vocals_only

| Method | MAP@10 | HR@1 | MR1 | Covers80 score /80 |
|---|---|---|---|---|
| LIVI, mean of all chunks (public release) | 0.871 [0.812, 0.925] | 0.856 | 5.3 | 71 |
| LIVI, MaxSim over chunks | 0.917 [0.874, 0.954] | 0.900 | 4.4 | 75 |
| Chroma 2D-FTM (no training) | 0.277 [0.201, 0.357] | 0.188 | 25.2 | 21 |
| CLEWS, mean of windows | 0.824 [0.747, 0.894] | 0.787 | 4.2 | 68 |
| CLEWS, best-pair matching (bpwr-10) | 0.886 [0.822, 0.941] | 0.863 | 3.9 | 70 |
| LIVI + chroma, fixed weight | 0.679 [0.599, 0.754] | 0.603 | 7.9 |  |
| LIVI + chroma, routed by singing | 0.831 [0.767, 0.887] | 0.791 | 4.9 |  |
| LIVI + CLEWS, fixed weight | 0.841 [0.768, 0.906] | 0.805 | 3.8 |  |
| LIVI + CLEWS, routed by singing | 0.905 [0.857, 0.945] | 0.871 | 2.1 |  |
| LIVI + chroma, routed, calibrated | 0.836 [0.773, 0.892] | 0.801 | 5.0 |  |
| LIVI + CLEWS, routed, calibrated | 0.919 [0.875, 0.957] | 0.889 | 2.1 |  |
| LIVI + CLEWS best-pair, routed, calibrated | 0.956 [0.920, 0.983] | 0.944 | 1.8 |  |

## pitch_up2

| Method | MAP@10 | HR@1 | MR1 | Covers80 score /80 |
|---|---|---|---|---|
| LIVI, mean of all chunks (public release) | 0.807 [0.745, 0.865] | 0.762 | 5.1 | 60 |
| LIVI, MaxSim over chunks | 0.794 [0.736, 0.849] | 0.756 | 6.6 | 53 |
| Chroma 2D-FTM (no training) | 0.436 [0.338, 0.535] | 0.388 | 24.6 | 32 |
| CLEWS, mean of windows | 0.882 [0.820, 0.936] | 0.844 | 2.6 | 71 |
| CLEWS, best-pair matching (bpwr-10) | 0.946 [0.898, 0.983] | 0.931 | 2.6 | 77 |
| LIVI + chroma, fixed weight | 0.734 [0.656, 0.806] | 0.677 | 5.8 |  |
| LIVI + chroma, routed by singing | 0.844 [0.783, 0.897] | 0.807 | 4.0 |  |
| LIVI + CLEWS, fixed weight | 0.892 [0.833, 0.943] | 0.857 | 2.4 |  |
| LIVI + CLEWS, routed by singing | 0.924 [0.876, 0.964] | 0.896 | 1.7 |  |
| LIVI + chroma, routed, calibrated | 0.833 [0.773, 0.888] | 0.794 | 4.2 |  |
| LIVI + CLEWS, routed, calibrated | 0.938 [0.896, 0.971] | 0.915 | 1.7 |  |
| LIVI + CLEWS best-pair, routed, calibrated | 0.963 [0.926, 0.990] | 0.951 | 1.7 |  |

## pitch_down2

| Method | MAP@10 | HR@1 | MR1 | Covers80 score /80 |
|---|---|---|---|---|
| LIVI, mean of all chunks (public release) | 0.664 [0.581, 0.742] | 0.631 | 11.0 | 45 |
| LIVI, MaxSim over chunks | 0.700 [0.631, 0.768] | 0.656 | 11.4 | 43 |
| Chroma 2D-FTM (no training) | 0.419 [0.322, 0.517] | 0.369 | 25.3 | 30 |
| CLEWS, mean of windows | 0.872 [0.806, 0.930] | 0.838 | 3.0 | 70 |
| CLEWS, best-pair matching (bpwr-10) | 0.939 [0.888, 0.979] | 0.925 | 2.5 | 77 |
| LIVI + chroma, fixed weight | 0.652 [0.567, 0.736] | 0.587 | 7.7 |  |
| LIVI + chroma, routed by singing | 0.737 [0.665, 0.804] | 0.682 | 6.7 |  |
| LIVI + CLEWS, fixed weight | 0.880 [0.816, 0.936] | 0.845 | 2.8 |  |
| LIVI + CLEWS, routed by singing | 0.905 [0.853, 0.949] | 0.872 | 1.9 |  |
| LIVI + chroma, routed, calibrated | 0.723 [0.651, 0.791] | 0.671 | 7.2 |  |
| LIVI + CLEWS, routed, calibrated | 0.915 [0.867, 0.956] | 0.884 | 2.0 |  |
| LIVI + CLEWS best-pair, routed, calibrated | 0.955 [0.916, 0.986] | 0.943 | 1.7 |  |

## tempo_110

| Method | MAP@10 | HR@1 | MR1 | Covers80 score /80 |
|---|---|---|---|---|
| LIVI, mean of all chunks (public release) | 0.729 [0.653, 0.801] | 0.681 | 9.1 | 54 |
| LIVI, MaxSim over chunks | 0.749 [0.679, 0.814] | 0.713 | 9.6 | 50 |
| Chroma 2D-FTM (no training) | 0.412 [0.317, 0.509] | 0.362 | 26.5 | 30 |
| CLEWS, mean of windows | 0.881 [0.815, 0.937] | 0.844 | 3.0 | 71 |
| CLEWS, best-pair matching (bpwr-10) | 0.943 [0.893, 0.982] | 0.938 | 2.6 | 76 |
| LIVI + chroma, fixed weight | 0.649 [0.562, 0.732] | 0.579 | 7.9 |  |
| LIVI + chroma, routed by singing | 0.750 [0.677, 0.819] | 0.701 | 6.8 |  |
| LIVI + CLEWS, fixed weight | 0.890 [0.826, 0.944] | 0.857 | 2.7 |  |
| LIVI + CLEWS, routed by singing | 0.917 [0.865, 0.958] | 0.891 | 1.9 |  |
| LIVI + chroma, routed, calibrated | 0.747 [0.674, 0.816] | 0.699 | 7.1 |  |
| LIVI + CLEWS, routed, calibrated | 0.931 [0.884, 0.969] | 0.914 | 2.0 |  |
| LIVI + CLEWS best-pair, routed, calibrated | 0.947 [0.901, 0.984] | 0.934 | 1.8 |  |

## pitch_up2_sox

| Method | MAP@10 | HR@1 | MR1 | Covers80 score /80 |
|---|---|---|---|---|
| LIVI, mean of all chunks (public release) | 0.878 [0.824, 0.926] | 0.850 | 3.7 | 70 |
| LIVI, MaxSim over chunks | 0.871 [0.817, 0.920] | 0.850 | 4.2 | 67 |
| Chroma 2D-FTM (no training) | 0.424 [0.330, 0.520] | 0.356 | 22.7 | 33 |
| CLEWS, mean of windows | 0.889 [0.828, 0.942] | 0.856 | 2.6 | 73 |
| CLEWS, best-pair matching (bpwr-10) | 0.954 [0.907, 0.988] | 0.944 | 2.5 | 77 |
| LIVI + chroma, fixed weight | 0.790 [0.723, 0.854] | 0.736 | 4.0 |  |
| LIVI + chroma, routed by singing | 0.901 [0.857, 0.940] | 0.871 | 2.5 |  |
| LIVI + CLEWS, fixed weight | 0.899 [0.841, 0.948] | 0.870 | 2.4 |  |
| LIVI + CLEWS, routed by singing | 0.937 [0.893, 0.972] | 0.915 | 1.6 |  |
| LIVI + chroma, routed, calibrated | 0.896 [0.851, 0.937] | 0.867 | 2.8 |  |
| LIVI + CLEWS, routed, calibrated | 0.947 [0.906, 0.977] | 0.927 | 1.6 |  |
| LIVI + CLEWS best-pair, routed, calibrated | 0.968 [0.930, 0.994] | 0.957 | 1.8 |  |

## pitch_down2_sox

| Method | MAP@10 | HR@1 | MR1 | Covers80 score /80 |
|---|---|---|---|---|
| LIVI, mean of all chunks (public release) | 0.889 [0.834, 0.936] | 0.869 | 3.7 | 71 |
| LIVI, MaxSim over chunks | 0.871 [0.818, 0.918] | 0.838 | 4.3 | 67 |
| Chroma 2D-FTM (no training) | 0.435 [0.338, 0.534] | 0.375 | 22.1 | 34 |
| CLEWS, mean of windows | 0.876 [0.811, 0.934] | 0.844 | 3.1 | 71 |
| CLEWS, best-pair matching (bpwr-10) | 0.945 [0.894, 0.983] | 0.931 | 2.2 | 77 |
| LIVI + chroma, fixed weight | 0.786 [0.717, 0.850] | 0.726 | 4.1 |  |
| LIVI + chroma, routed by singing | 0.889 [0.838, 0.934] | 0.856 | 2.7 |  |
| LIVI + CLEWS, fixed weight | 0.888 [0.826, 0.942] | 0.857 | 2.8 |  |
| LIVI + CLEWS, routed by singing | 0.934 [0.888, 0.971] | 0.910 | 1.8 |  |
| LIVI + chroma, routed, calibrated | 0.883 [0.831, 0.930] | 0.853 | 3.0 |  |
| LIVI + CLEWS, routed, calibrated | 0.948 [0.907, 0.979] | 0.929 | 1.8 |  |
| LIVI + CLEWS best-pair, routed, calibrated | 0.970 [0.933, 0.996] | 0.962 | 1.4 |  |

## tempo_110_sox

| Method | MAP@10 | HR@1 | MR1 | Covers80 score /80 |
|---|---|---|---|---|
| LIVI, mean of all chunks (public release) | 0.878 [0.820, 0.927] | 0.856 | 3.6 | 70 |
| LIVI, MaxSim over chunks | 0.859 [0.798, 0.912] | 0.838 | 3.8 | 66 |
| Chroma 2D-FTM (no training) | 0.389 [0.295, 0.485] | 0.338 | 23.8 | 30 |
| CLEWS, mean of windows | 0.885 [0.823, 0.940] | 0.850 | 3.0 | 72 |
| CLEWS, best-pair matching (bpwr-10) | 0.939 [0.888, 0.980] | 0.931 | 2.5 | 76 |
| LIVI + chroma, fixed weight | 0.747 [0.675, 0.815] | 0.679 | 3.8 |  |
| LIVI + chroma, routed by singing | 0.873 [0.821, 0.919] | 0.842 | 2.5 |  |
| LIVI + CLEWS, fixed weight | 0.898 [0.838, 0.949] | 0.871 | 2.7 |  |
| LIVI + CLEWS, routed by singing | 0.942 [0.899, 0.975] | 0.922 | 1.8 |  |
| LIVI + chroma, routed, calibrated | 0.869 [0.816, 0.917] | 0.840 | 2.8 |  |
| LIVI + CLEWS, routed, calibrated | 0.956 [0.919, 0.984] | 0.939 | 1.7 |  |
| LIVI + CLEWS best-pair, routed, calibrated | 0.969 [0.935, 0.993] | 0.959 | 1.6 |  |

## mixed_catalogue

| Method | MAP@10 | HR@1 | MR1 | Covers80 score /80 |
|---|---|---|---|---|
| LIVI, mean of all chunks (public release) | 0.474 [0.434, 0.515] | 0.446 | 27.4 |  |
| LIVI, mean of sung chunks only (gate 0.15) | 0.464 [0.422, 0.505] | 0.442 | 32.0 |  |
| LIVI, MaxSim over chunks | 0.471 [0.429, 0.514] | 0.434 | 27.1 |  |
| Chroma 2D-FTM (no training) | 0.437 [0.346, 0.529] | 0.379 | 22.7 |  |
| CLEWS, mean of windows | 0.852 [0.785, 0.912] | 0.820 | 4.2 |  |
| CLEWS, best-pair matching (bpwr-10) | 0.906 [0.851, 0.953] | 0.887 | 3.0 |  |
| LIVI, sung chunks only, gate chosen on other songs | 0.484 [0.447, 0.520] | 0.463 | 30.6 |  |
| LIVI + chroma, fixed weight | 0.589 [0.523, 0.655] | 0.536 | 14.6 |  |
| LIVI + chroma, routed by singing | 0.591 [0.525, 0.656] | 0.516 | 14.1 |  |
| LIVI + CLEWS, fixed weight | 0.856 [0.791, 0.914] | 0.824 | 3.9 |  |
| LIVI + CLEWS, routed by singing | 0.863 [0.804, 0.915] | 0.826 | 3.6 |  |
| LIVI + chroma, routed, calibrated | 0.625 [0.562, 0.687] | 0.570 | 14.0 |  |
| LIVI + CLEWS, routed, calibrated | 0.876 [0.823, 0.923] | 0.846 | 3.7 |  |
| LIVI + CLEWS best-pair, routed, calibrated | 0.909 [0.860, 0.951] | 0.885 | 2.6 |  |

## Paired differences in MAP@10

| Condition | A | B | A minus B | interval excludes 0 | planned |
|---|---|---|---|---|---|
| original | LIVI, mean of sung chunks only (gate 0.15) | LIVI, mean of all chunks (public release) | -0.003 [-0.060, +0.052] | no | yes |
| original | LIVI, MaxSim over chunks | LIVI, mean of all chunks (public release) | -0.009 [-0.051, +0.032] | no | yes |
| original | CLEWS, mean of windows | LIVI, mean of all chunks (public release) | +0.002 [-0.073, +0.077] | no | yes |
| original | Chroma 2D-FTM (no training) | LIVI, mean of all chunks (public release) | -0.417 [-0.526, -0.304] | yes | yes |
| original | LIVI + chroma, fixed weight | LIVI, mean of all chunks (public release) | -0.096 [-0.165, -0.028] | yes | yes |
| original | LIVI + chroma, routed by singing | LIVI + chroma, fixed weight | +0.105 [+0.057, +0.157] | yes | yes |
| original | LIVI + CLEWS, fixed weight | LIVI, mean of all chunks (public release) | +0.009 [-0.063, +0.081] | no | yes |
| original | LIVI + CLEWS, fixed weight | CLEWS, mean of windows | +0.007 [+0.002, +0.014] | yes | yes |
| original | LIVI + CLEWS, routed by singing | LIVI + CLEWS, fixed weight | +0.042 [+0.014, +0.075] | yes | yes |
| original | LIVI, sung chunks only, gate chosen on other songs | LIVI, mean of all chunks (public release) | +0.037 [+0.007, +0.069] | yes | added later |
| original | CLEWS, best-pair matching (bpwr-10) | CLEWS, mean of windows | +0.059 [+0.023, +0.101] | yes | added later |
| original | LIVI + CLEWS, routed by singing | LIVI, mean of all chunks (public release) | +0.051 [-0.003, +0.107] | no | added later |
| original | LIVI + CLEWS, routed by singing | CLEWS, mean of windows | +0.049 [+0.016, +0.088] | yes | added later |
| original | LIVI + CLEWS, routed, calibrated | LIVI + CLEWS, routed by singing | +0.013 [+0.004, +0.024] | yes | added later |
| original | LIVI + CLEWS, routed, calibrated | LIVI, mean of all chunks (public release) | +0.064 [+0.016, +0.117] | yes | added later |
| original | LIVI + CLEWS, routed, calibrated | CLEWS, mean of windows | +0.063 [+0.023, +0.108] | yes | added later |
| original | LIVI + CLEWS, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | +0.004 [-0.015, +0.027] | no | added later |
| original | LIVI + CLEWS best-pair, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | +0.018 [+0.002, +0.039] | yes | added later |
| one_instrumental | LIVI, mean of sung chunks only (gate 0.15) | LIVI, mean of all chunks (public release) | -0.000 [-0.026, +0.030] | no | yes |
| one_instrumental | LIVI, MaxSim over chunks | LIVI, mean of all chunks (public release) | +0.025 [-0.000, +0.052] | no | yes |
| one_instrumental | CLEWS, mean of windows | LIVI, mean of all chunks (public release) | +0.790 [+0.711, +0.862] | yes | yes |
| one_instrumental | Chroma 2D-FTM (no training) | LIVI, mean of all chunks (public release) | +0.380 [+0.284, +0.478] | yes | yes |
| one_instrumental | LIVI + chroma, fixed weight | LIVI, mean of all chunks (public release) | +0.229 [+0.157, +0.306] | yes | yes |
| one_instrumental | LIVI + chroma, routed by singing | LIVI + chroma, fixed weight | +0.154 [+0.105, +0.206] | yes | yes |
| one_instrumental | LIVI + CLEWS, fixed weight | LIVI, mean of all chunks (public release) | +0.777 [+0.698, +0.851] | yes | yes |
| one_instrumental | LIVI + CLEWS, fixed weight | CLEWS, mean of windows | -0.012 [-0.026, -0.003] | yes | yes |
| one_instrumental | LIVI + CLEWS, routed by singing | LIVI + CLEWS, fixed weight | +0.006 [-0.026, +0.032] | no | yes |
| one_instrumental | LIVI, sung chunks only, gate chosen on other songs | LIVI, mean of all chunks (public release) | -0.001 [-0.027, +0.029] | no | added later |
| one_instrumental | CLEWS, best-pair matching (bpwr-10) | CLEWS, mean of windows | +0.056 [+0.027, +0.088] | yes | added later |
| one_instrumental | LIVI + CLEWS, routed by singing | LIVI, mean of all chunks (public release) | +0.784 [+0.705, +0.856] | yes | added later |
| one_instrumental | LIVI + CLEWS, routed by singing | CLEWS, mean of windows | -0.006 [-0.036, +0.016] | no | added later |
| one_instrumental | LIVI + CLEWS, routed, calibrated | LIVI + CLEWS, routed by singing | +0.001 [-0.006, +0.009] | no | added later |
| one_instrumental | LIVI + CLEWS, routed, calibrated | LIVI, mean of all chunks (public release) | +0.785 [+0.706, +0.858] | yes | added later |
| one_instrumental | LIVI + CLEWS, routed, calibrated | CLEWS, mean of windows | -0.005 [-0.034, +0.015] | no | added later |
| one_instrumental | LIVI + CLEWS, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | -0.060 [-0.097, -0.029] | yes | added later |
| one_instrumental | LIVI + CLEWS best-pair, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | -0.012 [-0.036, +0.003] | no | added later |
| both_instrumental | LIVI, mean of sung chunks only (gate 0.15) | LIVI, mean of all chunks (public release) | -0.026 [-0.056, -0.001] | yes | yes |
| both_instrumental | LIVI, MaxSim over chunks | LIVI, mean of all chunks (public release) | +0.000 [-0.022, +0.023] | no | yes |
| both_instrumental | CLEWS, mean of windows | LIVI, mean of all chunks (public release) | +0.751 [+0.667, +0.829] | yes | yes |
| both_instrumental | Chroma 2D-FTM (no training) | LIVI, mean of all chunks (public release) | +0.353 [+0.257, +0.451] | yes | yes |
| both_instrumental | LIVI + chroma, fixed weight | LIVI, mean of all chunks (public release) | +0.313 [+0.225, +0.404] | yes | yes |
| both_instrumental | LIVI + chroma, routed by singing | LIVI + chroma, fixed weight | +0.039 [+0.006, +0.076] | yes | yes |
| both_instrumental | LIVI + CLEWS, fixed weight | LIVI, mean of all chunks (public release) | +0.749 [+0.665, +0.827] | yes | yes |
| both_instrumental | LIVI + CLEWS, fixed weight | CLEWS, mean of windows | -0.002 [-0.007, +0.002] | no | yes |
| both_instrumental | LIVI + CLEWS, routed by singing | LIVI + CLEWS, fixed weight | +0.001 [-0.002, +0.006] | no | yes |
| both_instrumental | LIVI, sung chunks only, gate chosen on other songs | LIVI, mean of all chunks (public release) | -0.027 [-0.057, -0.002] | yes | added later |
| both_instrumental | CLEWS, best-pair matching (bpwr-10) | CLEWS, mean of windows | +0.062 [+0.023, +0.108] | yes | added later |
| both_instrumental | LIVI + CLEWS, routed by singing | LIVI, mean of all chunks (public release) | +0.751 [+0.667, +0.829] | yes | added later |
| both_instrumental | LIVI + CLEWS, routed by singing | CLEWS, mean of windows | -0.000 [-0.001, +0.001] | no | added later |
| both_instrumental | LIVI + CLEWS, routed, calibrated | LIVI + CLEWS, routed by singing | +0.000 [-0.001, +0.001] | no | added later |
| both_instrumental | LIVI + CLEWS, routed, calibrated | LIVI, mean of all chunks (public release) | +0.751 [+0.667, +0.829] | yes | added later |
| both_instrumental | LIVI + CLEWS, routed, calibrated | CLEWS, mean of windows | -0.000 [-0.000, -0.000] | yes | added later |
| both_instrumental | LIVI + CLEWS, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | -0.062 [-0.108, -0.023] | yes | added later |
| both_instrumental | LIVI + CLEWS best-pair, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | -0.000 [-0.001, +0.000] | no | added later |
| vocals_only | LIVI, MaxSim over chunks | LIVI, mean of all chunks (public release) | +0.045 [+0.007, +0.091] | yes | yes |
| vocals_only | CLEWS, mean of windows | LIVI, mean of all chunks (public release) | -0.047 [-0.137, +0.041] | no | yes |
| vocals_only | Chroma 2D-FTM (no training) | LIVI, mean of all chunks (public release) | -0.594 [-0.678, -0.511] | yes | yes |
| vocals_only | LIVI + chroma, fixed weight | LIVI, mean of all chunks (public release) | -0.192 [-0.257, -0.132] | yes | yes |
| vocals_only | LIVI + chroma, routed by singing | LIVI + chroma, fixed weight | +0.152 [+0.109, +0.198] | yes | yes |
| vocals_only | LIVI + CLEWS, fixed weight | LIVI, mean of all chunks (public release) | -0.031 [-0.116, +0.052] | no | yes |
| vocals_only | LIVI + CLEWS, fixed weight | CLEWS, mean of windows | +0.017 [+0.008, +0.027] | yes | yes |
| vocals_only | LIVI + CLEWS, routed by singing | LIVI + CLEWS, fixed weight | +0.064 [+0.020, +0.111] | yes | yes |
| vocals_only | CLEWS, best-pair matching (bpwr-10) | CLEWS, mean of windows | +0.062 [+0.026, +0.108] | yes | added later |
| vocals_only | LIVI + CLEWS, routed by singing | LIVI, mean of all chunks (public release) | +0.034 [-0.017, +0.086] | no | added later |
| vocals_only | LIVI + CLEWS, routed by singing | CLEWS, mean of windows | +0.081 [+0.031, +0.135] | yes | added later |
| vocals_only | LIVI + CLEWS, routed, calibrated | LIVI + CLEWS, routed by singing | +0.015 [-0.003, +0.034] | no | added later |
| vocals_only | LIVI + CLEWS, routed, calibrated | LIVI, mean of all chunks (public release) | +0.048 [+0.009, +0.091] | yes | added later |
| vocals_only | LIVI + CLEWS, routed, calibrated | CLEWS, mean of windows | +0.096 [+0.032, +0.165] | yes | added later |
| vocals_only | LIVI + CLEWS, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | +0.033 [-0.016, +0.089] | no | added later |
| vocals_only | LIVI + CLEWS best-pair, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | +0.069 [+0.021, +0.125] | yes | added later |
| pitch_up2 | LIVI, MaxSim over chunks | LIVI, mean of all chunks (public release) | -0.013 [-0.056, +0.028] | no | yes |
| pitch_up2 | CLEWS, mean of windows | LIVI, mean of all chunks (public release) | +0.075 [-0.007, +0.155] | no | yes |
| pitch_up2 | Chroma 2D-FTM (no training) | LIVI, mean of all chunks (public release) | -0.371 [-0.490, -0.250] | yes | yes |
| pitch_up2 | LIVI + chroma, fixed weight | LIVI, mean of all chunks (public release) | -0.074 [-0.153, +0.005] | no | yes |
| pitch_up2 | LIVI + chroma, routed by singing | LIVI + chroma, fixed weight | +0.110 [+0.067, +0.157] | yes | yes |
| pitch_up2 | LIVI + CLEWS, fixed weight | LIVI, mean of all chunks (public release) | +0.085 [+0.006, +0.163] | yes | yes |
| pitch_up2 | LIVI + CLEWS, fixed weight | CLEWS, mean of windows | +0.010 [+0.002, +0.019] | yes | yes |
| pitch_up2 | LIVI + CLEWS, routed by singing | LIVI + CLEWS, fixed weight | +0.032 [+0.005, +0.061] | yes | yes |
| pitch_up2 | CLEWS, best-pair matching (bpwr-10) | CLEWS, mean of windows | +0.064 [+0.030, +0.104] | yes | added later |
| pitch_up2 | LIVI + CLEWS, routed by singing | LIVI, mean of all chunks (public release) | +0.117 [+0.054, +0.180] | yes | added later |
| pitch_up2 | LIVI + CLEWS, routed by singing | CLEWS, mean of windows | +0.042 [+0.010, +0.078] | yes | added later |
| pitch_up2 | LIVI + CLEWS, routed, calibrated | LIVI + CLEWS, routed by singing | +0.014 [+0.003, +0.026] | yes | added later |
| pitch_up2 | LIVI + CLEWS, routed, calibrated | LIVI, mean of all chunks (public release) | +0.130 [+0.070, +0.192] | yes | added later |
| pitch_up2 | LIVI + CLEWS, routed, calibrated | CLEWS, mean of windows | +0.056 [+0.017, +0.098] | yes | added later |
| pitch_up2 | LIVI + CLEWS, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | -0.008 [-0.033, +0.015] | no | added later |
| pitch_up2 | LIVI + CLEWS best-pair, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | +0.017 [-0.000, +0.037] | no | added later |
| pitch_down2 | LIVI, MaxSim over chunks | LIVI, mean of all chunks (public release) | +0.037 [-0.015, +0.090] | no | yes |
| pitch_down2 | CLEWS, mean of windows | LIVI, mean of all chunks (public release) | +0.208 [+0.108, +0.308] | yes | yes |
| pitch_down2 | Chroma 2D-FTM (no training) | LIVI, mean of all chunks (public release) | -0.245 [-0.370, -0.117] | yes | yes |
| pitch_down2 | LIVI + chroma, fixed weight | LIVI, mean of all chunks (public release) | -0.011 [-0.103, +0.082] | no | yes |
| pitch_down2 | LIVI + chroma, routed by singing | LIVI + chroma, fixed weight | +0.085 [+0.037, +0.135] | yes | yes |
| pitch_down2 | LIVI + CLEWS, fixed weight | LIVI, mean of all chunks (public release) | +0.216 [+0.119, +0.313] | yes | yes |
| pitch_down2 | LIVI + CLEWS, fixed weight | CLEWS, mean of windows | +0.008 [+0.003, +0.014] | yes | yes |
| pitch_down2 | LIVI + CLEWS, routed by singing | LIVI + CLEWS, fixed weight | +0.026 [-0.005, +0.058] | no | yes |
| pitch_down2 | CLEWS, best-pair matching (bpwr-10) | CLEWS, mean of windows | +0.068 [+0.029, +0.112] | yes | added later |
| pitch_down2 | LIVI + CLEWS, routed by singing | LIVI, mean of all chunks (public release) | +0.242 [+0.161, +0.326] | yes | added later |
| pitch_down2 | LIVI + CLEWS, routed by singing | CLEWS, mean of windows | +0.034 [+0.000, +0.071] | yes | added later |
| pitch_down2 | LIVI + CLEWS, routed, calibrated | LIVI + CLEWS, routed by singing | +0.010 [-0.001, +0.023] | no | added later |
| pitch_down2 | LIVI + CLEWS, routed, calibrated | LIVI, mean of all chunks (public release) | +0.252 [+0.176, +0.331] | yes | added later |
| pitch_down2 | LIVI + CLEWS, routed, calibrated | CLEWS, mean of windows | +0.044 [+0.003, +0.089] | yes | added later |
| pitch_down2 | LIVI + CLEWS, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | -0.024 [-0.057, +0.007] | no | added later |
| pitch_down2 | LIVI + CLEWS best-pair, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | +0.016 [-0.005, +0.040] | no | added later |
| tempo_110 | LIVI, MaxSim over chunks | LIVI, mean of all chunks (public release) | +0.020 [-0.032, +0.074] | no | yes |
| tempo_110 | CLEWS, mean of windows | LIVI, mean of all chunks (public release) | +0.151 [+0.057, +0.245] | yes | yes |
| tempo_110 | Chroma 2D-FTM (no training) | LIVI, mean of all chunks (public release) | -0.318 [-0.431, -0.203] | yes | yes |
| tempo_110 | LIVI + chroma, fixed weight | LIVI, mean of all chunks (public release) | -0.081 [-0.162, -0.001] | yes | yes |
| tempo_110 | LIVI + chroma, routed by singing | LIVI + chroma, fixed weight | +0.102 [+0.062, +0.145] | yes | yes |
| tempo_110 | LIVI + CLEWS, fixed weight | LIVI, mean of all chunks (public release) | +0.160 [+0.067, +0.254] | yes | yes |
| tempo_110 | LIVI + CLEWS, fixed weight | CLEWS, mean of windows | +0.009 [+0.003, +0.017] | yes | yes |
| tempo_110 | LIVI + CLEWS, routed by singing | LIVI + CLEWS, fixed weight | +0.027 [-0.003, +0.061] | no | yes |
| tempo_110 | CLEWS, best-pair matching (bpwr-10) | CLEWS, mean of windows | +0.063 [+0.028, +0.102] | yes | added later |
| tempo_110 | LIVI + CLEWS, routed by singing | LIVI, mean of all chunks (public release) | +0.187 [+0.113, +0.263] | yes | added later |
| tempo_110 | LIVI + CLEWS, routed by singing | CLEWS, mean of windows | +0.036 [+0.003, +0.073] | yes | added later |
| tempo_110 | LIVI + CLEWS, routed, calibrated | LIVI + CLEWS, routed by singing | +0.014 [-0.000, +0.030] | no | added later |
| tempo_110 | LIVI + CLEWS, routed, calibrated | LIVI, mean of all chunks (public release) | +0.201 [+0.133, +0.272] | yes | added later |
| tempo_110 | LIVI + CLEWS, routed, calibrated | CLEWS, mean of windows | +0.050 [+0.008, +0.097] | yes | added later |
| tempo_110 | LIVI + CLEWS, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | -0.013 [-0.037, +0.013] | no | added later |
| tempo_110 | LIVI + CLEWS best-pair, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | +0.004 [-0.018, +0.027] | no | added later |
| pitch_up2_sox | LIVI, MaxSim over chunks | LIVI, mean of all chunks (public release) | -0.008 [-0.043, +0.027] | no | yes |
| pitch_up2_sox | CLEWS, mean of windows | LIVI, mean of all chunks (public release) | +0.011 [-0.062, +0.083] | no | yes |
| pitch_up2_sox | Chroma 2D-FTM (no training) | LIVI, mean of all chunks (public release) | -0.455 [-0.563, -0.344] | yes | yes |
| pitch_up2_sox | LIVI + chroma, fixed weight | LIVI, mean of all chunks (public release) | -0.088 [-0.155, -0.021] | yes | yes |
| pitch_up2_sox | LIVI + chroma, routed by singing | LIVI + chroma, fixed weight | +0.110 [+0.064, +0.160] | yes | yes |
| pitch_up2_sox | LIVI + CLEWS, fixed weight | LIVI, mean of all chunks (public release) | +0.021 [-0.050, +0.090] | no | yes |
| pitch_up2_sox | LIVI + CLEWS, fixed weight | CLEWS, mean of windows | +0.010 [+0.003, +0.018] | yes | yes |
| pitch_up2_sox | LIVI + CLEWS, routed by singing | LIVI + CLEWS, fixed weight | +0.038 [+0.012, +0.067] | yes | yes |
| pitch_up2_sox | CLEWS, best-pair matching (bpwr-10) | CLEWS, mean of windows | +0.064 [+0.030, +0.104] | yes | added later |
| pitch_up2_sox | LIVI + CLEWS, routed by singing | LIVI, mean of all chunks (public release) | +0.058 [+0.006, +0.113] | yes | added later |
| pitch_up2_sox | LIVI + CLEWS, routed by singing | CLEWS, mean of windows | +0.048 [+0.017, +0.082] | yes | added later |
| pitch_up2_sox | LIVI + CLEWS, routed, calibrated | LIVI + CLEWS, routed by singing | +0.010 [-0.000, +0.023] | no | added later |
| pitch_up2_sox | LIVI + CLEWS, routed, calibrated | LIVI, mean of all chunks (public release) | +0.068 [+0.021, +0.119] | yes | added later |
| pitch_up2_sox | LIVI + CLEWS, routed, calibrated | CLEWS, mean of windows | +0.058 [+0.019, +0.100] | yes | added later |
| pitch_up2_sox | LIVI + CLEWS, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | -0.007 [-0.030, +0.022] | no | added later |
| pitch_up2_sox | LIVI + CLEWS best-pair, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | +0.014 [+0.001, +0.033] | yes | added later |
| pitch_down2_sox | LIVI, MaxSim over chunks | LIVI, mean of all chunks (public release) | -0.018 [-0.059, +0.019] | no | yes |
| pitch_down2_sox | CLEWS, mean of windows | LIVI, mean of all chunks (public release) | -0.013 [-0.091, +0.065] | no | yes |
| pitch_down2_sox | Chroma 2D-FTM (no training) | LIVI, mean of all chunks (public release) | -0.453 [-0.560, -0.343] | yes | yes |
| pitch_down2_sox | LIVI + chroma, fixed weight | LIVI, mean of all chunks (public release) | -0.103 [-0.164, -0.042] | yes | yes |
| pitch_down2_sox | LIVI + chroma, routed by singing | LIVI + chroma, fixed weight | +0.102 [+0.060, +0.148] | yes | yes |
| pitch_down2_sox | LIVI + CLEWS, fixed weight | LIVI, mean of all chunks (public release) | -0.000 [-0.075, +0.074] | no | yes |
| pitch_down2_sox | LIVI + CLEWS, fixed weight | CLEWS, mean of windows | +0.012 [+0.004, +0.023] | yes | yes |
| pitch_down2_sox | LIVI + CLEWS, routed by singing | LIVI + CLEWS, fixed weight | +0.046 [+0.015, +0.080] | yes | yes |
| pitch_down2_sox | CLEWS, best-pair matching (bpwr-10) | CLEWS, mean of windows | +0.069 [+0.031, +0.112] | yes | added later |
| pitch_down2_sox | LIVI + CLEWS, routed by singing | LIVI, mean of all chunks (public release) | +0.045 [-0.009, +0.102] | no | added later |
| pitch_down2_sox | LIVI + CLEWS, routed by singing | CLEWS, mean of windows | +0.058 [+0.022, +0.099] | yes | added later |
| pitch_down2_sox | LIVI + CLEWS, routed, calibrated | LIVI + CLEWS, routed by singing | +0.014 [+0.003, +0.026] | yes | added later |
| pitch_down2_sox | LIVI + CLEWS, routed, calibrated | LIVI, mean of all chunks (public release) | +0.059 [+0.011, +0.110] | yes | added later |
| pitch_down2_sox | LIVI + CLEWS, routed, calibrated | CLEWS, mean of windows | +0.072 [+0.029, +0.119] | yes | added later |
| pitch_down2_sox | LIVI + CLEWS, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | +0.003 [-0.022, +0.031] | no | added later |
| pitch_down2_sox | LIVI + CLEWS best-pair, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | +0.026 [+0.006, +0.052] | yes | added later |
| tempo_110_sox | LIVI, MaxSim over chunks | LIVI, mean of all chunks (public release) | -0.019 [-0.063, +0.021] | no | yes |
| tempo_110_sox | CLEWS, mean of windows | LIVI, mean of all chunks (public release) | +0.008 [-0.065, +0.081] | no | yes |
| tempo_110_sox | Chroma 2D-FTM (no training) | LIVI, mean of all chunks (public release) | -0.488 [-0.587, -0.386] | yes | yes |
| tempo_110_sox | LIVI + chroma, fixed weight | LIVI, mean of all chunks (public release) | -0.130 [-0.189, -0.071] | yes | yes |
| tempo_110_sox | LIVI + chroma, routed by singing | LIVI + chroma, fixed weight | +0.126 [+0.080, +0.174] | yes | yes |
| tempo_110_sox | LIVI + CLEWS, fixed weight | LIVI, mean of all chunks (public release) | +0.020 [-0.047, +0.090] | no | yes |
| tempo_110_sox | LIVI + CLEWS, fixed weight | CLEWS, mean of windows | +0.013 [+0.004, +0.022] | yes | yes |
| tempo_110_sox | LIVI + CLEWS, routed by singing | LIVI + CLEWS, fixed weight | +0.044 [+0.017, +0.074] | yes | yes |
| tempo_110_sox | CLEWS, best-pair matching (bpwr-10) | CLEWS, mean of windows | +0.054 [+0.025, +0.086] | yes | added later |
| tempo_110_sox | LIVI + CLEWS, routed by singing | LIVI, mean of all chunks (public release) | +0.064 [+0.013, +0.119] | yes | added later |
| tempo_110_sox | LIVI + CLEWS, routed by singing | CLEWS, mean of windows | +0.057 [+0.024, +0.093] | yes | added later |
| tempo_110_sox | LIVI + CLEWS, routed, calibrated | LIVI + CLEWS, routed by singing | +0.014 [+0.005, +0.025] | yes | added later |
| tempo_110_sox | LIVI + CLEWS, routed, calibrated | LIVI, mean of all chunks (public release) | +0.078 [+0.030, +0.132] | yes | added later |
| tempo_110_sox | LIVI + CLEWS, routed, calibrated | CLEWS, mean of windows | +0.071 [+0.034, +0.113] | yes | added later |
| tempo_110_sox | LIVI + CLEWS, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | +0.017 [-0.005, +0.044] | no | added later |
| tempo_110_sox | LIVI + CLEWS best-pair, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | +0.030 [+0.007, +0.058] | yes | added later |
| mixed_catalogue | LIVI, mean of sung chunks only (gate 0.15) | LIVI, mean of all chunks (public release) | -0.010 [-0.042, +0.022] | no | yes |
| mixed_catalogue | LIVI, MaxSim over chunks | LIVI, mean of all chunks (public release) | -0.003 [-0.027, +0.021] | no | yes |
| mixed_catalogue | CLEWS, mean of windows | LIVI, mean of all chunks (public release) | +0.377 [+0.304, +0.448] | yes | yes |
| mixed_catalogue | Chroma 2D-FTM (no training) | LIVI, mean of all chunks (public release) | -0.037 [-0.135, +0.062] | no | yes |
| mixed_catalogue | LIVI + chroma, fixed weight | LIVI, mean of all chunks (public release) | +0.115 [+0.051, +0.179] | yes | yes |
| mixed_catalogue | LIVI + chroma, routed by singing | LIVI + chroma, fixed weight | +0.002 [-0.025, +0.029] | no | yes |
| mixed_catalogue | LIVI + CLEWS, fixed weight | LIVI, mean of all chunks (public release) | +0.381 [+0.309, +0.451] | yes | yes |
| mixed_catalogue | LIVI + CLEWS, fixed weight | CLEWS, mean of windows | +0.004 [-0.001, +0.009] | no | yes |
| mixed_catalogue | LIVI + CLEWS, routed by singing | LIVI + CLEWS, fixed weight | +0.007 [-0.009, +0.024] | no | yes |
| mixed_catalogue | LIVI, sung chunks only, gate chosen on other songs | LIVI, mean of all chunks (public release) | +0.009 [-0.011, +0.032] | no | added later |
| mixed_catalogue | CLEWS, best-pair matching (bpwr-10) | CLEWS, mean of windows | +0.055 [+0.028, +0.085] | yes | added later |
| mixed_catalogue | LIVI + CLEWS, routed by singing | LIVI, mean of all chunks (public release) | +0.388 [+0.323, +0.451] | yes | added later |
| mixed_catalogue | LIVI + CLEWS, routed by singing | CLEWS, mean of windows | +0.011 [-0.006, +0.030] | no | added later |
| mixed_catalogue | LIVI + CLEWS, routed, calibrated | LIVI + CLEWS, routed by singing | +0.013 [+0.005, +0.023] | yes | added later |
| mixed_catalogue | LIVI + CLEWS, routed, calibrated | LIVI, mean of all chunks (public release) | +0.402 [+0.342, +0.460] | yes | added later |
| mixed_catalogue | LIVI + CLEWS, routed, calibrated | CLEWS, mean of windows | +0.024 [+0.003, +0.049] | yes | added later |
| mixed_catalogue | LIVI + CLEWS, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | -0.030 [-0.051, -0.010] | yes | added later |
| mixed_catalogue | LIVI + CLEWS best-pair, routed, calibrated | CLEWS, best-pair matching (bpwr-10) | +0.003 [-0.007, +0.014] | no | added later |

## Vocal gate sweep

| condition         |   gate |   MAP@10 |   HR@1 |   diff_vs_all |     lo |     hi |   chunks_kept |   tracks_without_sung_chunk |
|:------------------|-------:|---------:|-------:|--------------:|-------:|-------:|--------------:|----------------------------:|
| original          |   0    |    0.887 |  0.869 |         0     |  0     |  0     |         1     |                           0 |
| original          |   0.02 |    0.929 |  0.912 |         0.043 |  0.015 |  0.074 |         0.862 |                           0 |
| original          |   0.05 |    0.922 |  0.9   |         0.035 | -0.001 |  0.072 |         0.826 |                           0 |
| original          |   0.1  |    0.911 |  0.888 |         0.024 | -0.024 |  0.07  |         0.748 |                           2 |
| original          |   0.15 |    0.884 |  0.869 |        -0.003 | -0.06  |  0.052 |         0.684 |                           3 |
| original          |   0.2  |    0.836 |  0.819 |        -0.051 | -0.12  |  0.014 |         0.602 |                           8 |
| original          |   0.3  |    0.712 |  0.694 |        -0.175 | -0.261 | -0.092 |         0.451 |                          27 |
| one_instrumental  |   0    |    0.019 |  0.006 |         0     |  0     |  0     |         1     |                           0 |
| one_instrumental  |   0.02 |    0.018 |  0.012 |        -0.002 | -0.027 |  0.029 |         0.514 |                          56 |
| one_instrumental  |   0.05 |    0.018 |  0.012 |        -0.001 | -0.027 |  0.029 |         0.481 |                          65 |
| one_instrumental  |   0.1  |    0.018 |  0.012 |        -0.001 | -0.027 |  0.03  |         0.429 |                          77 |
| one_instrumental  |   0.15 |    0.019 |  0.012 |        -0     | -0.026 |  0.03  |         0.393 |                          79 |
| one_instrumental  |   0.2  |    0.02  |  0.012 |         0.001 | -0.025 |  0.032 |         0.344 |                          82 |
| one_instrumental  |   0.3  |    0.022 |  0.012 |         0.003 | -0.024 |  0.034 |         0.273 |                          92 |
| both_instrumental |   0    |    0.046 |  0.006 |         0     |  0     |  0     |         1     |                           0 |
| both_instrumental |   0.02 |    0.019 |  0     |        -0.027 | -0.057 | -0.002 |         0.154 |                         115 |
| both_instrumental |   0.05 |    0.02  |  0     |        -0.027 | -0.056 | -0.001 |         0.123 |                         127 |
| both_instrumental |   0.1  |    0.02  |  0     |        -0.026 | -0.056 | -0.001 |         0.114 |                         149 |
| both_instrumental |   0.15 |    0.02  |  0     |        -0.026 | -0.056 | -0.001 |         0.113 |                         154 |
| both_instrumental |   0.2  |    0.02  |  0     |        -0.026 | -0.056 | -0.001 |         0.113 |                         156 |
| both_instrumental |   0.3  |    0.02  |  0     |        -0.026 | -0.056 | -0.001 |         0.113 |                         157 |

## Cost

| model   |   sec_per_track |   dim |   vectors_per_track |   kB_one_vector |   kB_all_vectors |
|:--------|----------------:|------:|--------------------:|----------------:|-----------------:|
| chroma  |           1.677 |   900 |               1     |           3.6   |            3.6   |
| clews   |           0.229 |  1024 |              47.581 |           4.096 |          194.893 |
| livi    |           0.576 |   768 |               8.85  |           3.072 |           27.187 |
