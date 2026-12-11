# Training, reserves and planted Spanish

Seven known four-row tables were scored individually on the training signs. An independent exhaustive fit scored all 456,976 combinations of starts for 01–26, 27–52, 53–78 and 79–99/00. Where 00 occurs in training, the fit compares slot 100 and unassigned. The split is the interval boundary nearest 60% of the sign positions, or the nearest 60% cut inside a single interval. The character model was trained on Larra. No clear wording was supplied to the fitter. The transcriber could see clear Spanish on the same sheets.

On the reserve, each shuffle preserves run lengths, frequencies and uncertain positions. The test takes the better of the training-selected known and fitted settings on the real reserve and on each shuffle. An equal-or-higher shuffle counts as an exceedance. A separate passage from Balmes, encrypted with a random table and the same damage pattern, tests recovery on planted data. A second, retrospective fixed-key shuffle test is included for the separately collated excerpts. OCR screen scores refer to the OCR version. They provide no extra words for the subsequent edition.

For each reserved sample, the table counts how many of 199 within-run shuffles matched or exceeded the observed score, allowing the same choice between the two training-selected settings in every comparison. For 34 telegrams no shuffle scored as high as the original order. For 2, one shuffle did. Each test had a matched planted Spanish control. These are per-telegram tests. The splits and fits have local hashes and no independently timestamped preregistration.

From the repository root, run the following commands. The first needs only Python 3. The second needs NumPy and the three unmodified files listed in [corpora.tsv](corpora.tsv). Each file is checked against its published SHA-256. To repeat the exhaustive fit for one telegram, add `--refit` and its identifier to the control command. This uses a C++17 compiler.

```sh
python3 targets/fapecft1916b/replay.py
python3 targets/fapecft1916b/verify_controls.py /path/to/gutenberg-files
python3 docs/_replay.py fapecft1916b --check
```
