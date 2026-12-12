# Controls for pesqueira1916 (CEED)

The language model uses four-letter Spanish sequences from Larra. The fitter received only integer sequences from the training portion. The reader could see the clear writing when transcribing the images and later when dividing the decipherment into words. The eight Carranza tests used the key from 5527. Each of those eight separately returned BZBK in a subsequent exhaustive search. Together they favored BZBK by 722.5 natural-log units over the runner-up.

| Family | Fit | Reserve | Row starts (00) | Best reserve-only fit | Margin over runner-up (nats) |
|---|---|---|---|---|---:|
| Pesqueira | 5759 | 5770 | CEED (unassigned) | CEE? (fourth row unobserved) | 0.0 |

| Reserve | Signs | Observed score | Shuffle mean | Best shuffle | Shuffles ≥ observed / 199 | Free-table exceedances / 199 | Planted four-row, correct / legible | Planted free-table, correct / legible |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 5770 | 78 | -2.456 | -3.559 | -3.181 | 0 | 38 | 78 / 78 | 7 / 78 |

Scores are mean natural log probabilities per sign. Each shuffle permutes observed signs inside its own cipher interval and keeps damage in place. With k exceedances the one-sided Monte Carlo value is (k + 1)/200, unadjusted across telegrams. The prespecified cutoff allowed at most one exceedance. Planted tests used disjoint passages from Jaime Balmes with the historical interval lengths and missing signs. Essay prose may be easier to recover than telegram prose. The English and Spanish interpretations were assessed separately from the scores.

The full-precision results for this folder are in [controls.json](controls.json). `verify_controls_1861.py` repeats them from the three Project Gutenberg texts in [sources.tsv](sources.tsv); the frozen fits are in [frozen/](frozen/) with their digests and file times ([freeze_times.tsv](freeze_times.tsv)).
