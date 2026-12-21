# RESULT: alignment of numbers and period clear text, AD Isère 1 J 1300 (Grenoble, 30 October 1706)

**Class: partial key, not validated.** Level 1 of the corrected criterion reached; the initial criterion (level 0) not reached. Not a reading and not a decipherment: the sense of the letter is the period decipherer's.

English rendering of the local French `RESULTAT.md` (original hash in `PROVENANCE.md`). Figures are those of `sortie/mesure.json` (single official run, 2026-12-21, 11:46:03 to 11:47:15 UTC, exit code 0; `PREREG.md` as hashed in `PREREG.sha256`). `replay/` reproduces it exactly.

## Figures (one run)

- Held-out L13-L16: **59 numbers** (not the 61 that had been announced), of which 5 jokers; 54 non-joker.
- Coverage **C = 33/59 = 0.56** (non-joker numbers with a segment learned on L1-L12; the 5 jokers stay in the denominator).
- **M = 28/64 = 0.4375** correct letters among the letters predicted (per line: L13 14/21, L14 4/13, L15 5/11, L16 5/19).
- Controls: 200 shuffled lexicons: max 0.197, mean 0.087, 95th percentile 0.153. 50 shifted-line relearnings: max 0.183, mean 0.101. None of the 250 reaches M (0 of 250 >= M).

## Criterion

- Level 0, initial criterion set by the project owner (M >= 0.85, M >= best control + 0.30, C >= 0.40): **not reached** (M 0.44; margin +0.24; C 0.56).
- Level 1, corrected criterion (M >= 0.35, M >= best control + 0.15, C >= 0.40): **reached** (0.44; 0.197 + 0.15 = 0.347; 0.56).

**Corrected and declared, not fixed from the start.** The sub-test on L1-L12 (nine parameter settings, 4-fold cross-validation, `replay/subtest2.stdout.txt`) gave pooled M 0.28 to 0.37 and a margin over shuffled controls of +0.10 to +0.21; the setting used (alpha 0.2, beta 2) had the largest margin (+0.214; pooled M 0.359 on 74 of 156 numbers; best shuffled control 0.145). The initial 0.85 was therefore judged unreachable, the corrected thresholds were written just under the sub-test values, hashed, and the measurement was run once. The thresholds were chosen after the sub-test on the training lines, before any look at L13-L16 (only counts of numbers, jokers and letters per line were taken from the held-out lines beforehand). No freeze comment was posted to the project's registry before the run; the order rests on the local log and file times.

## What is learned

A modest real signal: segments learned on L1-L12 predict letters of lines never seen, well above chance. In the partial key (post hoc, L1-L16, not measured, `../key.tsv`) 117 numbers have a segment, 43 occur at least twice, and 13 are stable (one segment at each of at least two occurrences): 5 = par (3), 20 = de (2), 29 = la (5), 58 = le (3), 64 = et (4), 74 = pr (2), 211 = er (3), 233 = fair (2), 292 = en (2), 296 = quel (2), 375 = nt (2), 416 = es (2), 429 = uous (3). 74 numbers are fragile (one occurrence) and 30 are ambiguous. The repertoire looks like short segments of 1 to 4 letters.

## Limits

- The method infers the alignment: the sheet gives no stroke, dot or pairing, only pairs line by line. A learned segment is an alignment hypothesis, not a reading.
- The clear text is by the same hand as the numbers: it is not known whether it is a third party's decipherment or the writer's own draft, so the key describes the correspondence between these two writings, not necessarily the cipher's own table.
- M is optimistic by construction (the placement maximises the credit; a wrongly sized segment does not shift the following ones), the same way for the controls. It is not an accuracy of reading. Only 64 letters were predicted; per-line values run from 0.26 to 0.67.
- Tiny sizes: 12 training lines; 98 numbers in the lexicon, most seen once (fragile). Parameters chosen on the sub-test on L1-L12 only. Five held-out jokers are excluded from prediction.
- The key was inferred from the same lines it describes; none of its values was tested on held-out text.
- The numbers are the consensus of two blind model readers and have not been checked by a person against the images.
- Gap between announced and actual size: 59 numbers in L13-L16 rather than 61; two disagreements in L8 give two jokers.
