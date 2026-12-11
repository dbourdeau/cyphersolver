# Hand 2 (charm hand), measured sign census: 85r lower block (c179) and 85v (c180)

Data: `work\census.csv` (397 signs). Sheet: `work\census_sheet.png` (rows l t s f Y d e o b). Test-sign classes: `work\census\test_classes.csv`.
Tools are in `work\census\`: spec.py, meas.py, stem.py, fsel.py, evalfix.py, classify.py and sheet.py.
The re-read is in `work\read3_c179_c180.txt`.

## Method
- Images: the masters DTL_8053086_179/180 at max resolution, blue channel.
  - c179 was deskewed here (`work\census\desk179.png`, a piecewise slope from 0.02 to 0.075).
  - c180 uses `work\r180\desk.png`.
- Boxes: every tall-stem sign (l t s f), every bowl-and-stem sign (e d o), the b sign and the Y-fork were boxed by hand on 10-px grid crops of each line.
  - The boxes are in `work\census\s179.txt` and `work\census\s180.txt`.
  - Flags: S = in a secure word; M = in a probable word; T = test sign in an unread or doubtful word.
  - Baseline and x-height were set by hand for each line. x-height is about 30 px on c179 and 38 px on c180. All measures are given in x-height units.
- Binarisation: ink is any pixel below 0.62 × the local background, followed by a 2×2 opening. Only components that touch the line's core band are kept.
- Box measures:
  - H: height above the baseline.
  - D: depth below it.
  - W: width.
  - top_span: ink width in the top quarter.
  - flagink: ink to the right of the stem top.
  - bar_len, bar_y: the crossbar, its length and height.
  - hole: whether there is a bowl.
  - foot_r, foot_l: ink run at the base, right or left of the stem.
- Stem-trace measures:
  - ST, SB: stem top and bottom.
  - slant, curv: slant and curvature.
  - flagR, flagL: flag right or left at the top.
  - barR, barL: bar right or left.
  - bowlL, bowlR: bowl left or right.
  - footR, footL: foot right or left.
- Training set: S+M signs, as follows.

  | Letter | S | M |
  |---|---|---|
  | e | 40 | 20 |
  | t | 31 | 7 |
  | d | 23 | 14 |
  | l | 18 | 8 |
  | o | 14 | 5 |
  | s | 10 | 8 |
  | f | 3 | 0 |
  | b | 0 | 3 |
  | Y | 0 | 2 |

  There are 191 test signs.

**Limits.** The script is cursive and the signs are joined, so a box often takes in a stroke of its neighbour. Several "secure" words are formulae read from sense, not sign by sign. f and Y have too few examples for a rule. The accuracies below are therefore lower bounds on what the measures could do with clean segmentation. They are also the honest figure for this data.

## Accuracy (leave-one-out)
Fixed 10-measure set: ST, top_span, flagR, bar_y, barR, footR, W, D, slant, curv. The bracketed figure is the majority-class rate.

| Group | Nearest centroid | Depth-3 tree | Majority |
|---|---|---|---|
| l / t / s | 0.63 (S only: 0.71) | 0.67 | 0.46 (S only: 0.53) |
| l / t / s / d | 0.60 | | 0.32 |
| e / d / o | 0.59 | 0.62 | 0.52 |
| e / d | 0.68 | 0.55 | 0.62 |
| l / d | 0.86 | | 0.59 |
| l / t | 0.67 | 0.69 | 0.59 |
| t / s | 0.80 | 0.82 | 0.68 |

Single-threshold rules, with the threshold refit in each LOO fold:

| Pair | Measure | Correct |
|---|---|---|
| l vs d | width W | 55/63 = **87%** |
| l vs t | width W | 52/64 = **81%** |
| t vs s | top_span | 43/56 = **77%** |
| o vs e | top_span | 58/79 = 73% |
| d vs l | foot | 43/63 = 68% |
| e vs d | H | 66/97 = 68% (majority 62%) |
| e vs d | footR | 60/97 = 62% |

## Rules (medians in x-height units)
1. **l is the narrow tall sign.** Its width W is about 0.73; t is about 1.05 and d about 1.33.
   - Rule: W < 0.9 → l.
   - It separates l from d at 87% and l from t at 81%.
   - Width is the best single measure in this hand.
2. **t has its crossbar low.** bar_y (the bar's height above the baseline) is about 0.67 for t. For l, any bar-like ink sits about 0.99 above the baseline, near the top.
   - The stem of t rarely rises much above x-height.
3. **s (long s) is tall, descends and has a wide flagged top.**
   - Medians for s: H 1.85, D 0.47, top_span 0.70.
   - t has top_span 0.37.
   - Rule: top_span ≥ 0.6 and (ST ≥ 1.7 or D ≥ 0.4) → s, otherwise t.
   - On secure signs this rule gets t/s right 39/41 times; under LOO, 77-82%.
   - Combined tall rule (l, then s, then t): 46/59 = 78% in sample on S signs.
4. **e and d: height does not separate them.**
   - e's height H has an IQR of 1.41-1.82; d's is 1.45-2.10.
   - e in this hand often reaches ascender height, so the earlier table's "e short, d tall" is wrong for hand 2.
   - What separates them on the sheet is the **top stroke**:
     - d has a straight stroke from the top left down into the bowl, shaped like λ.
     - e has an arched or curled stroke over the bowl.
   - The curvature measure did not capture this, because the boxes are contaminated. It is a visual rule, used by eye in the re-read.
   - footR helps a little (d 0.18, e 0.55): footR < 0.35 → d gives 44/63 = 70% in sample, but only 62% under LOO.
5. **o vs e:** o has the narrower top (top_span), 73% LOO.
6. **The ♀ sign** (a loop over a crossed stem) is an **o variant**. It is confirmed in anor/onor/lor on 85v (L13, L19, L20, L26), so it is not g.
7. **Z after o is r rotunda** ("mort", "lor", "anor"). n is the box-shaped sign.
8. **Y-fork = final s.** This is the rule from the 88r pass (almandes, les, pies, sauour, fons). It was kept here as its own class.
   - Only 2 M examples here: c180 L11 "les" and L20 "los".
   - Too few to measure a rule.
   - Problem cases:
     - c180 L01: the Y-fork is word-initial and measures as narrow as l ("sa" or "la").
     - 85r L01: the f of "fevres" is Y-shaped. f and the Y-fork are close in shape and context decides.
9. **x:** not boxed in this census (the "open crossed 8" form from the 87v pass was not tested here).

## Foot check (coordinator's 87v point)
In the recipe hand, d is a long stroke with a small foot. In hand 2 (charm hand) the foot does **not** mark d:
- footR median: l 0.45, d 0.18. l has the longer right foot.
- foot separates d from l at only 68% LOO. Width separates them at 87%.

So here a tall narrow stem is l and a wide stem with a straight entry into a bowl is d, whether or not it has a foot. The 87v rule belongs to the recipe hand and should not be carried over to hand 2.
