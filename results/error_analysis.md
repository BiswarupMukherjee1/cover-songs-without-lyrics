# Error analysis, original recordings

## Do LIVI and CLEWS fail on the same searches?

First result correct, out of 160 searches (one averaged vector per track for both models).

| | CLEWS right | CLEWS wrong |
|---|---|---|
| LIVI right | 123 | 16 |
| LIVI wrong | 16 | 5 |

## MAP@10 by amount of natural singing

Songs split into quartiles (20 songs each) by the vocal energy share of the less sung of the two recordings. No audio was modified here.

| Method | least sung | 2nd | 3rd | most sung | Spearman rho | p |
|---|---|---|---|---|---|---|
| LIVI | 0.747 | 0.887 | 0.950 | 0.963 | 0.32 | 0.004 |
| CLEWS | 0.878 | 0.754 | 0.981 | 0.940 | 0.12 | 0.305 |
| CLEWS best-pair | 0.950 | 0.850 | 1.000 | 0.988 | 0.09 | 0.440 |
| LIVI + CLEWS routed, calibrated | 0.917 | 0.904 | 0.985 | 0.999 | 0.30 | 0.006 |
