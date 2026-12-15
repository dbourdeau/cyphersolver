# Controls for carranza1916-fapecft (BZBK)

The language model uses four-letter Spanish sequences from Larra. The fitter received only integer sequences from the training portion. The reader could see the clear writing when transcribing the images and later when dividing the decipherment into words. The eight Carranza tests used the key from 5527. Each of those eight separately returned BZBK in a subsequent exhaustive search. Together they favored BZBK by 722.5 natural-log units over the runner-up.

| Family | Fit | Reserve | Row starts (00) | Best reserve-only fit | Margin over runner-up (nats) |
|---|---|---|---|---|---:|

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

Scores are mean natural log probabilities per sign. Each shuffle permutes observed signs inside its own cipher interval and keeps damage in place. With k exceedances the one-sided Monte Carlo value is (k + 1)/200, unadjusted across telegrams. The prespecified cutoff allowed at most one exceedance. Planted tests used disjoint passages from Jaime Balmes with the historical interval lengths and missing signs. Essay prose may be easier to recover than telegram prose. The English and Spanish interpretations were assessed separately from the scores.

The full-precision results for this folder are in [controls.json](controls.json). `verify_controls_1861.py` repeats them from the three Project Gutenberg texts in [sources.tsv](sources.tsv); the frozen fits are in [frozen/](frozen/) with their digests and file times ([freeze_times.tsv](freeze_times.tsv)).

Seven known four-row tables were scored individually on the training signs. An independent exhaustive fit scored all 456,976 combinations of starts for 01–26, 27–52, 53–78 and 79–99/00. Where 00 occurs in training, the fit compares slot 100 and unassigned. The split is the interval boundary nearest 60% of the sign positions, or the nearest 60% cut inside a single interval. The character model was trained on Larra. No clear wording was supplied to the fitter. The transcriber could see clear Spanish on the same sheets.

On the reserve, each shuffle preserves run lengths, frequencies and uncertain positions. The test takes the better of the training-selected known and fitted settings on the real reserve and on each shuffle. An equal-or-higher shuffle counts as an exceedance. A separate passage from Balmes, encrypted with a random table and the same damage pattern, tests recovery on planted data. A second, retrospective fixed-key shuffle test is included for the separately collated excerpts. OCR screen scores refer to the OCR version. They provide no extra words for the subsequent edition.

Per telegram: [5525](telegrams/5525/CONTROLS.md), [5528](telegrams/5528/CONTROLS.md), [5646](telegrams/5646/CONTROLS.md), [5647](telegrams/5647/CONTROLS.md), [5648](telegrams/5648/CONTROLS.md), [5649](telegrams/5649/CONTROLS.md), [5650](telegrams/5650/CONTROLS.md), [5654](telegrams/5654/CONTROLS.md), [5655](telegrams/5655/CONTROLS.md), [5656](telegrams/5656/CONTROLS.md), [5657](telegrams/5657/CONTROLS.md), [5660](telegrams/5660/CONTROLS.md), [5662](telegrams/5662/CONTROLS.md), [5664](telegrams/5664/CONTROLS.md), [5751](telegrams/5751/CONTROLS.md), [5752](telegrams/5752/CONTROLS.md), [5764](telegrams/5764/CONTROLS.md), [5769](telegrams/5769/CONTROLS.md), [5780](telegrams/5780/CONTROLS.md), [5781](telegrams/5781/CONTROLS.md), [5892](telegrams/5892/CONTROLS.md), [5897](telegrams/5897/CONTROLS.md), [5898](telegrams/5898/CONTROLS.md), [5970](telegrams/5970/CONTROLS.md), [UNM 507 f.33](telegrams/unm507f33/CONTROLS.md), [UNM 507 f.80](telegrams/unm507f80/CONTROLS.md). `verify_controls.py` repeats them from the three Project Gutenberg texts in [corpora.tsv](corpora.tsv).

The BZBK reading here is a known-key reading; the controls record how the table was tested on each telegram before it was applied.
