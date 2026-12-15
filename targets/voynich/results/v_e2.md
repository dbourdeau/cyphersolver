# v_e2: independent check of e2 (similarity to the word directly above)

13 Dec 2026. `v_e2.py` was written from `e2_PREREG.md` and `data/ZL3b-n.txt` before `e2_vertical.py` was read; a
variant with the original's cleaning was added afterwards to reproduce its figures. Brute-force Levenshtein, 500
bootstrap resamples over pages (seed 1), 50 in-line shuffles, Latin as the only language control. Generator
controls not run. All figures are in `results/v_e2.json`. Rates are percentages with pair counts in brackets;
V is in percentage points.

**Verdict.** The original's arithmetic is right: with its cleaning my code reproduces every manuscript and Latin
figure to the last pair (k=1 p0 5.30% on 14,502 pairs; Latin 0.96% on 10,878). The pre-registered reading is
**V2** in both implementations. Two things in the original are not as the text or the table says: (1) the k=2 and
k=3 columns are restricted to pairs inside one paragraph, the distant column is not, so the "no decay over three
lines, then a drop" pattern is a paragraph-boundary effect and not a distance effect; (2) the same asymmetry sits
inside V itself, and removing it takes V from +0.32 to +0.10.

## 1. Primary figures (my reading of the pre-registration)

My choices where the text is silent: a dropped word keeps its place on the line (counts toward positions and
toward first/last), an `@nnn;` code counts as one glyph, words with an apostrophe are kept, the paragraph rule
applies to k=1 only, both lines of a pair must be free of `<->`, lines are counted physically.

207 pages, 4,130 P lines (616 with `<->`), 35,069 tokens (212 dropped), 740 paragraph starts.

| text | k=1 p0 | k=1 pR | k=1 pL | k=2 p0 | k=3 p0 | k=4..8 p0 | k=4..8 pR | V [95%] |
|---|---|---|---|---|---|---|---|---|
| Voynich all | 5.24 (14,594) | 4.71 (22,430) | 4.79 (20,368) | 4.85 (15,237) | 4.71 (14,456) | 4.18 (60,782) | 3.96 (93,663) | +0.32 [-0.14, +0.77] |
| Currier A | 4.76 (3,571) | 4.80 (4,830) | 4.58 (4,412) | 4.40 (3,249) | 4.45 (2,853) | 4.19 (10,093) | 3.66 (14,184) | -0.57 [-1.85, +0.77] |
| Currier B | 5.43 (10,854) | 4.70 (17,371) | 4.87 (15,745) | 5.01 (11,864) | 4.78 (11,515) | 4.17 (50,473) | 4.02 (79,224) | +0.57 [+0.05, +1.10] |
| Latin poured | 0.96 (10,878) | 1.06 (17,619) | 0.67 (16,705) | 0.95 (11,423) | 0.73 (10,913) | 0.58 (46,127) | 0.65 (74,052) | -0.03 [-0.25, +0.20] |

In-line shuffle of V (50 shuffles): all pages mean +0.00, sd 0.21, 2.5% -0.31, 97.5% +0.47, max +0.50;
Currier A mean -0.03, 97.5% +1.02; Currier B mean +0.01, sd 0.21, 97.5% +0.49, max +0.50.

**Reading: V2.** V for the manuscript is +0.32 with an interval that includes 0, and it is below the shuffle's
97.5th percentile (+0.47). Latin's interval includes 0, so the test is valid as far as this one control shows.
Currier B alone has an interval above 0 (+0.57 [+0.05, +1.10]) and sits above its own shuffle's 97.5% (+0.49, 50
shuffles); the pre-registration fixed its readings on the whole manuscript, so this is a subset result, and it
does not survive the paragraph correction in section 2 untested (see there).

Original for comparison: V +0.35 [-0.18, +0.85], A -0.53 [-1.87, +0.75], B +0.58 [+0.04, +1.11], Latin -0.03
[-0.24, +0.19], shuffle 97.5% +0.47. Same reading.

## 2. Departures of `e2_vertical.py` from the text, and ambiguities

Reproduction first. With the original's cleaning and its k=2,3 rule my code gives k=1/2/3 p0 = 5.30% (14,502),
5.25% (10,346), 5.45% (7,244), distant 4.20% (60,391), pR 4.73% (22,347), V +0.35 [-0.13, +0.82]; A 4.87% (3,529),
B 5.45% (10,803). These are the original's numbers and counts exactly. The deletion-neighbour index it uses for
Levenshtein <= 1 agrees with brute force.

Departures and undocumented choices in `e2_vertical.py`:

1. **k=2 and k=3 pairs are kept only when no paragraph starts between the two lines** (line 72-73). The
   pre-registration puts a paragraph rule on adjacent pairs only and says nothing for k=2, 3. The rule is
   reasonable, but `results/e2.md` does not say it, and **distant pairs (k=4..8) get no such rule**. The result
   is a table whose first three columns are within-paragraph and whose fourth is 72% cross-paragraph. Without the
   rule k=2, 3 give 4.85% and 4.71%, not 5.25% and 5.45%. See section 4.
2. **The same asymmetry is in V.** The adjacent term never crosses a paragraph start; the distant term mostly does
   (17,020 of 60,782 p0 pairs are within one paragraph). Within one paragraph the distant rates are p0 4.91%, pR
   4.48%, so the distant term (p0 - pR) is 0.43 instead of 0.22 and **V falls from +0.32 to +0.10 [-0.39, +0.58]**
   (+0.14 [-0.37, +0.62] with the original's cleaning). The pre-registered text does define distant pairs without
   a paragraph rule, so the original follows the text here; the text's own design leaves a paragraph effect inside
   V. For Currier B the same change gives V = +0.42 (point estimate from 5.43 - 4.70 - 5.01 + 4.70; interval not
   computed), so B's "interval above 0" should not be leaned on.
3. **Words with an apostrophe are dropped** (`OK = ^[A-Za-z]+$`): 83 usable tokens such as `qo'ky`, `c'y`. The text
   lists only `?` and `@nnn;`; e1's code has the same filter, so "cleaned as in e1" covers it, but the text does
   not. Effect on V: +0.32 against +0.35. Not material.
4. **An `@nnn;` code is counted at its written length** (5 or 6 characters) in the positions of the words after
   it, where the glyph is one character wide. A handful of lines; not material.
5. P lines with no words are skipped without leaving a hole in the line count. I found none that changes a count.
6. Not a departure, a limit of reporting: the shuffle was run for the whole manuscript only, so the Currier B
   figure in `e2.md` has no shuffle of its own. Mine: 97.5% +0.49 against V +0.57.
7. Not checked by running (generator controls were excluded from this task), from reading only: `adopt()` carries
   the `<->` flags to a generated page only when the line counts agree, otherwise no line of that page is
   excluded. The "same lines excluded" clause is then not met for those pages; `e2.json` records the count in
   `pages_with_interrupt_flags_carried`.

The five points asked about:

- **(i) Dropped words and positions.** The original keeps a dropped word in the line: it adds to the character
  count of later words and counts as a word for first/last. Same as my primary. The alternative (remove dropped
  words first) gives V +0.34 [-0.12, +0.80]. Not material. The text does not say which.
- **(ii) Paragraph rule.** k=1: line n must not carry `<%>`; implemented as written. k=2, 3: same-paragraph rule
  added without being stated (point 1). k=4..8: none (point 2). Dropping the rule at k=1 gives V +0.31. Applying it
  to distant pairs gives V +0.10. This is the one ambiguity that moves V materially.
- **(iii) First/last word.** Applied to both words, as the text says. On w only: V +0.43 [-0.01, +0.86]; on v only:
  +0.37 [-0.06, +0.78].
- **(iv) Windows.** Inclusive at both ends (|d| <= 3, 6 <= d <= 18), as written. Positions fall on half-integers,
  so the ends matter: exclusive windows give V +0.14 [-0.33, +0.63].
- **(v) `<->`.** Both lines of a pair must be free of it, and an excluded line still counts as a line (the line
  below it is not made adjacent to the line above it). As written. Closing the holes: V +0.30; keeping `<->`
  lines: +0.26 [-0.16, +0.66].

No reading of the text that I tried gives an interval excluding 0 for the whole manuscript.

## 3. Robustness (post hoc, none of this was pre-registered)

| variant | Voynich all | Currier A | Currier B | Latin |
|---|---|---|---|---|
| primary | +0.32 [-0.14, +0.77] | -0.57 [-1.85, +0.77] | +0.57 [+0.05, +1.10] | -0.03 [-0.25, +0.20] |
| (a) word index, same index vs +2..+5 | +0.05 [-0.46, +0.50] | -0.73 [-1.99, +0.39] | +0.27 [-0.32, +0.90] | -0.19 [-0.44, +0.05] |
| (b) directly above = \|d\| <= 2 | +0.22 [-0.32, +0.71] | -1.31 [-2.76, +0.16] | +0.62 [+0.02, +1.22] | -0.06 [-0.31, +0.24] |
| (b) directly above = \|d\| <= 5 | +0.22 [-0.18, +0.60] | -0.78 [-1.97, +0.41] | +0.51 [+0.04, +0.98] | -0.04 [-0.24, +0.15] |
| (c) first and last words kept | +0.30 [-0.09, +0.67] | -0.34 [-1.30, +0.72] | +0.50 [+0.06, +0.95] | -0.06 [-0.24, +0.14] |
| (d) exact match only | +0.17 [-0.05, +0.40] | +0.30 [-0.23, +0.90] | +0.11 [-0.15, +0.39] | -0.02 [-0.20, +0.17] |
| (d) distance exactly 1 only | +0.15 [-0.29, +0.59] | -0.88 [-2.05, +0.26] | +0.46 [-0.01, +0.97] | -0.01 [-0.17, +0.14] |
| (e) herbal pages ($I=H) left out | **+0.52 [+0.01, +1.04]** | | | -0.05 [-0.31, +0.19] |
| (e) only $I in S, B, T | +0.58 [-0.04, +1.16] | | | -0.10 [-0.36, +0.18] |
| (e) herbal pages only | -0.82 [-2.01, +0.35] | | | +0.06 [-0.47, +0.59] |

- Whole manuscript: only "herbal pages left out" gives an interval that excludes 0, upward (+0.52, lower bound
  +0.01; adjacent p0 5.36% on 11,515, pR 4.71%; distant 4.14%, 4.01%). The stricter S/B/T selection has a larger
  point estimate and an interval that includes 0 (-0.04). Herbal pages alone point the other way, interval
  including 0. These non-herbal subsets are mostly Currier B, so this is the Currier B result again and not a
  separate confirmation. All of them carry the paragraph asymmetry of section 2.
- Currier B: interval above 0 under (b) and (c); includes 0 under (a) word index, and under either half of (d).
- Nothing gives an interval below 0. Latin includes 0 everywhere.
- Word-index alignment (a), which needs no assumption about glyph width, gives the smallest V (+0.05).

## 4. The "no decay" claim

The original's 5.30%, 5.25%, 5.45% reproduce exactly (section 2), **only with k=2 and k=3 restricted to pairs
inside one paragraph**. Manuscript, all pages, my cleaning:

| lines apart | p0 | pR | pL | all offsets pooled |
|---|---|---|---|---|
| **pairs inside one paragraph** | | | | |
| 1 | 5.24 (14,594) | 4.71 (22,430) | 4.79 (20,368) | 4.69 (117,369) |
| 2 | 5.20 (10,432) | 4.79 (16,101) | 4.70 (14,118) | 4.55 (81,715) |
| 3 | 5.40 (7,291) | 4.55 (11,102) | 4.70 (9,700) | 4.57 (55,660) |
| 4..8 | 4.91 (17,020) | 4.48 (25,971) | 5.02 (22,613) | 4.76 (128,964) |
| **no paragraph rule at any distance** | | | | |
| 1 | 5.09 (16,241) | 4.57 (24,268) | | 4.50 (132,110) |
| 2 | 4.85 (15,237) | 4.42 (22,825) | 4.36 (22,020) | 4.21 (123,718) |
| 3 | 4.71 (14,456) | 4.25 (21,709) | 4.35 (20,935) | 4.13 (118,011) |
| 4..8 | 4.18 (60,782) | 3.96 (93,663) | 4.00 (88,942) | 3.89 (505,274) |

With the original's cleaning, inside one paragraph: pR 4.73%, 4.83%, 4.57% and pooled 4.70%, 4.57%, 4.60% for
k = 1, 2, 3; distant as the original computes it (crossing paragraphs) p0 4.20%, pR 3.98%, pooled 3.91%.

What holds:

- Inside a paragraph, similarity to nearby lines does not fall off over three lines, and this is general, not a
  property of the p0 window: pR and the pooled rate are flat too (pooled 4.69, 4.55, 4.57).
- It does not fall off at 4 to 8 lines either when the pair stays inside one paragraph (pooled 4.76%, p0 4.91%).
  The original's drop to 4.20% at distance is the paragraph boundary, not distance: its distant column crosses
  paragraphs and its k=2, 3 columns do not.
- Counted without a paragraph rule there is a steady decay at every window: p0 5.09, 4.85, 4.71, 4.18; pooled
  4.50, 4.21, 4.13, 3.89 (k=4 to 8 singly: 3.92, 3.90, 3.93, 3.94, 3.75).
- So the accurate statement is "words are more alike within a paragraph than across paragraphs, with no
  measurable line-distance decay inside a paragraph up to 8 lines". "No decay over three lines" as a contrast with
  "distant lines" is wrong as stated in the original.
- Latin for contrast does decay inside a paragraph: pooled 0.86, 0.67, 0.61, 0.53.
- p0 is above pR and above the pooled rate at every distance, inside a paragraph (5.24/5.20/5.40/4.91 against
  4.69/4.55/4.57/4.76 pooled). A same-position excess that does not depend on the line being adjacent is what the
  distant term of V was designed to remove; it is a position-in-line effect, not evidence of copying from above.
