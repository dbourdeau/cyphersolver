# Controls for trevino1916 (RBHD)

The language model uses four-letter Spanish sequences from Larra. The fitter received only integer sequences from the training portion. The reader could see the clear writing when transcribing the images and later when dividing the decipherment into words. The eight Carranza tests used the key from 5527. Each of those eight separately returned BZBK in a subsequent exhaustive search. Together they favored BZBK by 722.5 natural-log units over the runner-up.

| Family | Fit | Reserve | Row starts (00) | Best reserve-only fit | Margin over runner-up (nats) |
|---|---|---|---|---|---:|
| Treviño | 5773 | 5775, 5776, 5778, 5779 | RBHD (unassigned) | RBHD | 45.8 |

| Reserve | Signs | Observed score | Shuffle mean | Best shuffle | Shuffles ≥ observed / 199 | Free-table exceedances / 199 | Planted four-row, correct / legible | Planted free-table, correct / legible |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 5775 | 40 | -2.320 | -3.305 | -2.810 | 0 | 2 | 40 / 40 | 19 / 40 |
| 5776 | 169 | -2.431 | -3.508 | -3.253 | 0 | 0 | 166 / 168 | 103 / 168 |
| 5778 | 95 | -2.059 | -3.505 | -3.188 | 0 | 0 | 95 / 95 | 51 / 95 |
| 5779 | 30 | -2.807 | -3.400 | -2.772 | 1 | 0 | 30 / 30 | 19 / 30 |

Scores are mean natural log probabilities per sign. Each shuffle permutes observed signs inside its own cipher interval and keeps damage in place. With k exceedances the one-sided Monte Carlo value is (k + 1)/200, unadjusted across telegrams. The prespecified cutoff allowed at most one exceedance. Planted tests used disjoint passages from Jaime Balmes with the historical interval lengths and missing signs. Essay prose may be easier to recover than telegram prose. The English and Spanish interpretations were assessed separately from the scores.

The full-precision results for this folder are in [controls.json](controls.json). `verify_controls_1861.py` repeats them from the three Project Gutenberg texts in [sources.tsv](sources.tsv); the frozen fits are in [frozen/](frozen/) with their digests and file times ([freeze_times.tsv](freeze_times.tsv)).
