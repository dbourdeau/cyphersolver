# Shape-class judgement 2 (`{r}` vs `{T}`, `{L}` vs `{l}`), 26 Dec 2026

I judged from shapes only and deciphered nothing. Files read: `BRIEF_CL.md`, `class_occurrences.tsv`, `frozen/merged.tsv`, `frozen/ADJ_classes.md`, `regions.tsv`, `crop.py`, and the native TIFFs M254-006-1052 and -1054. I opened nothing else in the task folder.

## Verdicts
| Question | Verdict | Confidence |
|---|---|---|
| 1. `{r}` (8) vs `{T}` (93) | **Separate sign** | moderate |
| 2. `{L}` (2) vs `{l}` (58) | **Separate sign** | high |

### Q1, `{r}` vs `{T}`
- **The head is built differently.** In every `{r}` the stem's top bends to the right into a flag that tapers or rises and ends in a knob or point. Nothing sticks out on the left: the left edge of the stem runs straight into the top-left corner. In every `{T}` a flat, blunt-ended bar sits across the top of the stem. The bar always reaches past the stem's left edge, if only by 1-2 px in the shortest cases (R09 l2 p5, R15 l2 p4, R20 l2 p5).
- **No faint cap on the left of `{r}`.** I measured the darkest raw grey 2-9 px left of the stem edge in the cap rows (0 = paper, 1 = full stroke). In 7 of the 8 `{r}` it is 0.00-0.17. In R12 l8 p14 it is 0.40, and at 12x (`crops/z_r_R12l8p14_head.png`) that ink is the stem's own thickened top, not a bar.
- **Against a merge:** none of the 25 `{T}` has a tapered flag, and none lacks a left overhang.
- **What argues for a merge.** The `{T}` cap is not limited to "two-sided, then left-heavy, then left-only", as `ADJ_classes.md` describes it. I found clearly right-heavy `{T}`: R09 l7 p1, R09 l4 p1, R05 l3 p3, R09 l2 p5. In the automatic edge measure, 5 of 25 `{T}` fall inside the `{r}` range for left extent (cap-left 0-1.7 px with faint-left 0.12-0.33). The separation therefore rests on reading the bar against the flag at 6-12x, not on a numeric gap.
- **The closest pair:** `{T}` R09 l2 p5 and `{r}` R12 l8 p14, side by side at the same scale in `grid_closest_pairs.png`.
- **Limits.** I checked 25 of the 93 `{T}`. A right-only `{T}` among the other 68 is not ruled out. If an independent look at `grid_closest_pairs.png` reads the shapes as one continuum, merging affects only 8 places.
- **Features that do not separate the classes:**
  - stem height against the line: median offset -0.2 px for `{r}`, -0.5 for `{T}`;
  - stem width: medians 10.2 and 12.0 px;
  - slant: median -0.1 for both;
  - ink darkness: ranges 162-234 and 154-236;
  - R23 l3 p12 is a small raised `{r}` (25 px tall), but the other seven are full line height.

### Q2, `{L}` vs `{l}`
- **What `{L}` looks like.** Both cases (R26 l1 p1 and l2 p1, each opening its line) are a stem with a straight horizontal foot to the right. The foot meets the stem at a sharp corner and extends 13.8 and 17.6 px. Both also have a top serif: on both sides in l1 (3.9 and 4.2 px), mainly to the right in l2 (5.3 px). The l1 stroke is heavy (stem width 14-18 px).
- **What `{l}` looks like (20 measured).** It is a plain tall stroke, a bowed `(`, a looped top, or a stroke with a small rounded foot hook. Foot extent is 0-11 px, with one exception: the 13.9 px of R05 l1 p5 is the curve of a bowed stroke, not a bar. Top serifs are at most 2.5 px on either side in 17 of the 20. In the three exceptions, R12 l5 p3 (13.1 px) and R12 l8 p16 (5.1 px) look like ink from a touching neighbour, and R20 l1 p3 (4.6 px) was not checked.
- **Comparison.** No `{l}` has an angular foot bar with a top serif, and I saw no intermediate form. The two `{L}` match each other. Height does not separate the classes: `{L}` is 55-62 px, `{l}` 53-77 px.

## Measurements (native px; full rows in the TSVs)
| class | n | height | stem width | cap left of stem edge | cap right | faint ink left (0-1.5) |
|---|---|---|---|---|---|---|
| `{r}` | 8 | 25-58 (median 50.5) | 8-12 (10.2) | 0-2.6 (0.0) | 4.2-12.5 (8.4) | 0.00-0.40 (0.08) |
| `{T}` | 25 | 42-71 (52) | 7-16 (12) | 0-11.7 (5.9) | 0-15.6 (4.0) | 0.12-1.50 (1.0) |
| `{l}` | 20 | 53-77 (61) | 7-24 (10) | 0-1.8 (0.0) | 0-15.9 (5.0) | 0.0-0.53 |
| `{L}` | 2 | 55, 62 | 18, 11 | foot 13.8, 17.6 | top serif L/R 4.2/3.9, 3.3/5.3 | |

- `boxes.tsv`: hand-placed boxes for all 55 signs, each located on the ticked crops in `crops/`. The selection was checked on the tinted tiles in `montage_*_sel.png`.
- `measurements.tsv`: height, top and bottom against the line's median stem top and bottom, stem width, slant, cap angle and ink depth.
- `measurements_caps.tsv`: the cap from the stem edges, plus faint ink.
- `measurements_foot.tsv`: foot and top serif for `{l}` and `{L}`.

## Crops
- **Every `{r}`:** `tiles/r_*.png`; at the same scale in `grid_r_all.png`.
- **Both `{L}`:** `tiles/L_*.png`, `crops/R26_L.png`, and `grid_l_L.png` (the first two tiles).
- **25 `{T}`:** `tiles/T_*.png`; at the same scale in `grid_T_all.png`.
- **20 `{l}`:** `tiles/l_*.png` and `grid_l_L.png`.
- **Comparisons:**
  - `grid_r_vs_lowleftT.png`: the 8 `{r}` beside the 6 `{T}` with the smallest left cap;
  - `grid_closest_pairs.png`;
  - 12x heads in `crops/z_*`.
- **Code:** `code/` (`zc.py` ticked crops, `measure.py`, `measure2.py`, `foot.py`, `grid.py`, `montage.py`, `seg.py`, `findlines.py`).
