# Controls for millan1916 (ZFLH)

The language model uses four-letter Spanish sequences from Larra. The fitter received only integer sequences from the training portion. The reader could see the clear writing when transcribing the images and later when dividing the decipherment into words. The eight Carranza tests used the key from 5527. Each of those eight separately returned BZBK in a subsequent exhaustive search. Together they favored BZBK by 722.5 natural-log units over the runner-up.

| Family | Fit | Reserve | Row starts (00) | Best reserve-only fit | Margin over runner-up (log-likelihood) |
|---|---|---|---|---|---:|
| Millán | 5758 ff.17–20 | 5758 ff.21–23 | ZFLH (C) | ZFLH | 48.5 |

| Reserve | Signs | Observed score | Shuffle mean | Best shuffle | Shuffles ≥ observed / 199 | Free-table exceedances / 199 | Planted four-row, correct / legible | Planted free-table, correct / legible |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 5758 ff.21–23 | 155 | -2.595 | -3.579 | -3.325 | 0 | 0 | 155 / 155 | 47 / 155 |

Scores are mean natural log probabilities per sign. Each shuffle permutes observed signs inside its own cipher interval and keeps damage in place. With k exceedances the one-sided Monte Carlo value is (k + 1)/200, unadjusted across telegrams. The prespecified cutoff allowed at most one exceedance. Planted tests used disjoint passages from Jaime Balmes with the historical interval lengths and missing signs. Essay prose may be easier to recover than telegram prose. The English and Spanish interpretations were assessed separately from the scores.

The full-precision results for this folder are in [controls.json](controls.json). `verify_controls_1861.py` repeats them from the three Project Gutenberg texts in [sources.tsv](sources.tsv); the sealed initial fits are in [frozen/](frozen/) with their digests and file times ([freeze_times.tsv](freeze_times.tsv)).

Seven known four-row tables were scored individually on the training signs. An independent exhaustive fit scored all 456,976 combinations of starts for 01–26, 27–52, 53–78 and 79–99/00. Where 00 occurs in training, the fit compares slot 100 and unassigned. The split is the interval boundary nearest 60% of the sign positions, or the nearest 60% cut inside a single interval. The character model was trained on Larra. No clear wording was supplied to the fitter. The transcriber could see clear Spanish on the same sheets.

On the reserve, each shuffle preserves run lengths, frequencies and uncertain positions. The test takes the better of the training-selected known and fitted settings on the real reserve and on each shuffle. An equal-or-higher shuffle counts as an exceedance. A separate passage from Balmes, encrypted with a random table and the same damage pattern, tests recovery on planted data. A second, retrospective fixed-key shuffle test is included for the separately collated excerpts. OCR screen scores refer to the OCR version. They provide no extra words for the subsequent edition.

Per telegram: [5762](telegrams/5762/CONTROLS.md), [5763](telegrams/5763/CONTROLS.md). `verify_controls.py` repeats them from the three Project Gutenberg texts in [corpora.tsv](corpora.tsv).
