# The criterion in English

Translation of `frozen/CRITERE.md`, made after the measurement. The French file is the one that was hashed.

Written before any decoding of the new pages and before any comparison of the two copies (30 December 2026).

- **Question.** Does the published 25-letter key (`targets/escobedo1869div3/key.tsv`, PR #4714), taken from other letters, give Spanish on the new pages? The key is used as it stands: no value added or changed.
- **Text measured.** Mechanical consensus of the frozen copies A and B: a number is kept when both copies have it after alignment, otherwise it is "#", a letter not covered. No arbitration before the measurement. The second photographs (vol. 3 pp. 327-328) count for the agreement of the copies but not for the measurement.
- **Coherent letters.** In each cipher passage, the share of decoded letters covered by the best division into words of the repository's Spanish lexicon (words of at least 4 letters, frequency at least 3, ñ = n) and of the closed list COURTS in `scripts/lib.py`. Denominator: all numbers of the measured text, "#" included.
- **Controls.** 200 keys made by permuting the 25 letters of the key (seed 20261230), same texts, same measure.
- **Threshold.** Pass if the share is at least 0.85 and at least 0.30 above the best control. A verdict for the whole, then page by page. One measurement; no threshold, lexicon or script changed afterwards. A page that fails is reported as failing even if it can be read.
- **Calibration** (`scripts/calage.py`), on the seven published letters only: 0.925 against 0.478 for the best of 200 permutations. Eighteen settings were tried and the one with the highest coverage was kept. The list COURTS was written by an agent who knew the published letters.
- **Limits known beforehand.** Short words raise the controls; proper names and old spellings missing from the lexicon lower the share; pages under 60 numbers prove little. The two copyists are agents of the same model.
