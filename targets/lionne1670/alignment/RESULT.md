# RESULT: alignment of numbers and period clear text, AD Isère 1 J 865 (Hugues de Lionne, 21 February 1670)

**Class: partial key, not validated. Criterion: NOT REACHED (no level; inconclusive or negative).** Not a reading and not a decipherment: the sense of the passage is the period decipherer's.

English rendering of the local French `RESULTAT.md` (original hash in `PROVENANCE.md`). Figures are those of `sortie/mesure.json` (single official run, 2026-12-21, protocol `PREREG.md` sha256 399d8e48...; `replay/` reproduces it exactly).

## Measurement

- Training L1-L11; held out L12-L14: 41 numbers, 0 jokers; L15 excluded (no clear text). Feasibility declared before the run: feasible (32 of the 41 numbers already seen in training).
- Coverage **C = 32/41 = 0.78**. **M = 20/54 = 0.37** (per line: L12 4/13, L13 5/19, L14 11/22).
- Controls: 200 shuffled lexicons: max 0.260, mean 0.119, 95th percentile 0.189 (0 of 200 reach M). 50 shifted-line relearnings: **max 0.391, mean 0.247**; **1 of 50 reaches or beats M** (7 of 50 exceed 0.30).
- Level 0 (M >= 0.85, margin +0.30, C >= 0.40): not reached. Level 1 (M >= 0.35, M >= best control + 0.15 = 0.54, C >= 0.40): **not reached** (M passes 0.35 and C passes, the margin is negative: 0.37 - 0.39). Level 2 (M above all 250 controls): **not reached**, one shifted-line control does better.
- Sub-test on L1-L11 before the run (4-fold cross-validation, parameters not tuned): M 0.444 (92/207), C 0.75, shuffled controls max 0.181. The final M is below it and, above all, the shifted-line control is far higher than the sub-test suggested (it was not part of the sub-test).

## Analysis

- The shuffled-lexicon control is beaten, but the demanding control is not: a lexicon relearned on clear text shifted by one line predicts almost as well (mean 0.25). Probable explanation (hypothesis, not tested): with an optimistic M and very short segments, much of the score comes from letter frequencies (e, s, t, r, n, u), not from a correspondence specific to the line; one-letter segments are easily credited by chance on 54 letters.
- Repeated numbers are many (81 distinct numbers for 217 non-joker occurrences in L1-L14; 36 seen once, 45 at least twice; 26 x12, 378 x10, 62 x10, 384 x9, 404 x8, 5 x7), but their learned segments are unstable: 26 = s (9 of 12) or x; 62 = s or c; 378 = te or ur; 384 = de or a; 5 = a or f. That looks like a repertoire with very frequent numbers carrying single letters or several values (homophones, nulls, or an ambiguous alignment: not distinguishable here).
- Compared with the sibling folder `orleans1706` (statistical mechanism only; tables not mixed; different periods and ciphers): in both, the shuffled lexicon is beaten (0 of 200) and coverage exceeds 0.5, with a modest signal (M 0.37 here, 0.44 there). Difference: there the frequent numbers had stable segments of 2 to 4 letters (la, et, le, par) and the shifted-line control peaked at 0.18; here the frequent numbers are ambiguous and the control reaches 0.39. No conclusion about a common system.

## Partial key (post hoc, L1-L14, not measured): partial key, not validated

81 numbers, 45 seen at least twice, 10 "stable" (3 = air, 15 = i, 20 = x, 149 = ma, 171 = e, 183 = oy, 198 = ne, 274 = e, 457 = sa, 488 = tr, each 2 or 3 times). Do not read it as a cipher table.

## Limits

About 220 numbers, one letter; period clear text sometimes approximate ("païs", "ses", "&" expanded to "et" in the normalisation); no pairing of numbers with letters is given, only pairs by line; clear text by the same hand as the numbers; small held-out part (41 numbers, 54 predicted letters: M about +/- 0.07); M optimistic; the criterion was fixed before the run but from the thresholds of the sibling folder (not readjusted), and the sub-test lacked the shifted-line control. One draw of seeds for the 50 shifted controls. Procedure error: a temporary duplicate file made by mistake was deleted with `rm` (see `LOG.md`).
