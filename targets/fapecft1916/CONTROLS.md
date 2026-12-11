# Held-out and control results

The language model uses four-letter Spanish sequences from Larra. The fitter received only integer sequences from the training portion. The reader could see the clear writing when transcribing the images and later when dividing the decipherment into words. The eight Carranza tests used the key from 5527. Each of those eight separately returned BZBK in a subsequent exhaustive search. Together they favored BZBK by 722.5 natural-log units over the runner-up.

| Family | Fit | Reserve | Row starts (00) | Best reserve-only fit | Margin over runner-up (nats) |
|---|---|---|---|---|---:|
| Carranza | 5527 | all eight other telegrams | BZBK (F) | BZBK | 722.5 |
| Treviño | 5773 | 5775, 5776, 5778, 5779 | RBHD (unassigned) | RBHD | 45.8 |
| Pesqueira | 5759 | 5770 | CEED (unassigned) | CEE? (fourth row unobserved) | 0.0 |
| Pablo González via Pesqueira | 5755 | 5757 | JKGM (unassigned) | JKGM | 0.6 |
| Castro | 5651 f.1 | 5651 f.2 | UTLH (C) | UTLH | 2.6 |
| Millán | 5758 ff.17–20 | 5758 ff.21–23 | ZFLH (C) | ZFLH | 48.5 |
| Arnulfo González | 5772 f.9 | 5772 f.10 | QJSV (unassigned) | QJSV | 17.1 |

The Castro, Millán and Arnulfo González reserves are later pages of the same wire. For 5772 there is also the independent published key. The small reserve margins for Castro and Pablo González leave nearby alternatives. The Pesqueira fit had two fourth-row examples in training. Neither affected word counts as exact.

| Reserve | Signs | Observed score | Shuffle mean | Best shuffle | Shuffles ≥ observed / 199 | Free-table exceedances / 199 | Planted four-row, correct / legible | Planted free-table, correct / legible |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 5526 | 80 | -2.065 | -3.547 | -3.138 | 0 | 0 | 80 / 80 | 79 / 80 |
| 5658 | 71 | -2.226 | -3.579 | -3.106 | 0 | 0 | 70 / 70 | 65 / 70 |
| 5659 | 267 | -2.016 | -3.510 | -3.292 | 0 | 0 | 267 / 267 | 254 / 267 |
| 5753 | 103 | -2.164 | -3.494 | -3.174 | 0 | 0 | 103 / 103 | 98 / 103 |
| 5777 | 570 | -2.080 | -3.492 | -3.347 | 0 | 0 | 565 / 565 | 545 / 565 |
| 5894 | 97 | -2.318 | -3.452 | -3.101 | 0 | 0 | 95 / 95 | 91 / 95 |
| 5895 | 298 | -2.231 | -3.465 | -3.308 | 0 | 0 | 295 / 295 | 282 / 295 |
| 5896 | 318 | -2.121 | -3.544 | -3.344 | 0 | 0 | 318 / 318 | 301 / 318 |
| 5775 | 40 | -2.320 | -3.305 | -2.810 | 0 | 2 | 40 / 40 | 19 / 40 |
| 5776 | 169 | -2.431 | -3.508 | -3.253 | 0 | 0 | 166 / 168 | 103 / 168 |
| 5778 | 95 | -2.059 | -3.505 | -3.188 | 0 | 0 | 95 / 95 | 51 / 95 |
| 5779 | 30 | -2.807 | -3.400 | -2.772 | 1 | 0 | 30 / 30 | 19 / 30 |
| 5770 | 78 | -2.456 | -3.559 | -3.181 | 0 | 38 | 78 / 78 | 7 / 78 |
| 5757 | 69 | -2.765 | -3.559 | -3.098 | 0 | 97 | 67 / 69 | 12 / 69 |
| 5651 f.2 | 64 | -2.450 | -3.308 | -2.960 | 0 | 0 | 61 / 61 | 15 / 61 |
| 5758 ff.21–23 | 155 | -2.595 | -3.579 | -3.325 | 0 | 0 | 155 / 155 | 47 / 155 |
| 5772 f.10 | 89 | -2.178 | -3.405 | -3.026 | 0 | 151 | 89 / 89 | 4 / 89 |

Scores are mean natural log probabilities per sign. Each shuffle permutes observed signs inside its own cipher interval and keeps damage in place. With k exceedances the one-sided Monte Carlo value is (k + 1)/200, unadjusted across telegrams. The prespecified cutoff allowed at most one exceedance. Planted tests used disjoint passages from Jaime Balmes with the historical interval lengths and missing signs. Essay prose may be easier to recover than telegram prose. The English and Spanish interpretations were assessed separately from the scores.

The full-precision observations and control statistics are in [controls.json](controls.json). To repeat them, download the three Project Gutenberg text files in [sources.tsv](sources.tsv) to one directory and run `python3 verify_controls.py DIRECTORY` here. The script checks the source hashes, rebuilds the language model, and reuses the frozen historical and planted keys.
