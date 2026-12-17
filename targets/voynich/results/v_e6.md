# v_e6: independent check of e6 (same plant drawn twice, cell label against herbal text)

13 Dec 2026. `v_e6.py` (own parser, cleaning, edit distance, exact Poisson-binomial p; imports nothing from the
project), output `results/v_e6.json`. Checked against `e6_PREREG.md`, `e6_cells.py`, `results/e6.json`.

## Verdict

All claimed figures reproduce exactly. Reading Z stands under the pre-registered rule. No error found moves it.
The sample is thinner than the write-up says: 5 pairs, 4 distinct labels, and 7 of the 12 comments point at pages
where the plants have no label of their own.

## Confirmed

| rule | mapped | exact hits / expected | LD<=1 hits / expected | p (LD1) |
|---|---|---|---|---|
| primary (c-th `Lf` of run r) | 5 | 0 / 0.000 | 0 / 0.170 | 1.0 |
| secondary (c-th label of any L type) | 8 | 0 / 0.000 | 0 / 0.245 | 1.0 |
| row (all words of run r) | 11 | 0 / 0.532 | 2 / 2.221 | 0.954 (exact; e6 simulated 0.954) |

Primary cells: f19r `loralody` (f102v1, Petersen 240), f48r `daseky` (f89v2, 61), f90v2 and f90v1 `otear` (f100r, 117),
f96v `tolsasy` (f99r, 94b). `f89v` is not a page id (the file has f89v1 and f89v2 only).

## Errors and weak points, with effect on the headline

1. **Pre-registration miscounts the comments.** There are 13 "Same plant as" comments; 12 name a cell, not 11
   (the one without is f39r -> f95r2). e6.json does carry 12 pairs. Does not move the headline.
2. **Secondary rule, f48r -> f89v2[3,4]: the cell exists but is unread.** The fourth label of row 3 is locus 27
   `sada?`; the cleaner drops any word with `?`, leaving an empty list, which the script then treats like a missing
   cell (it shows as `[]` in e6.json, not `null`). It is not counted as mapped, so "8 mapped" is right; the pair should
   be listed as "cell unread", not "cell absent". Does not move the headline.
3. **Primary rule on the same cell depends on counting that unread locus.** `daseky` is the 4th `Lf` only because
   `sada?` holds position 3. Locus f89v2.26 is absent from the file (Petersen 59a has no 59b), so one label of that
   row may be missing; the cell could be off by one. Neighbours `sada?`/`chtchy` do not hit either (row rule: no
   hit for that row). Does not move the headline.
4. **f102r1 and f102r2 carry no plant labels in the cells named.** Seven of the 12 comments point there. In the
   file every row of f102r1 is one `Lc` (container) label followed by text; f102r2 rows 1-3 are container labels only
   (row 3: three words on one jar, two of them unread), and its two `Lf` labels (Petersen 212, 213) come after the
   last paragraph as a fourth run. So the secondary and row rules test the **jar** label (`ddardsh`, `kodaiig`,
   `loeekadag`) against the herbal page, not a plant label, for 5 (secondary) and 7 (row) of their pairs. The primary
   rule correctly drops all seven. Joining the trailing `Lf` run to row 3 would give f18v and f23r `koldarod`: no hit
   (primary 7 mapped, 0 exact, 0 LD1, expected 0.17). Does not move the headline; it does mean "secondary 8" and
   "row 11" add almost nothing about plant names.
5. **Pairs are not independent.** f90v1 and f90v2 point at the same cell (`otear`), f18v and f23r at the same cell.
   Five primary pairs are four labels. Does not move the headline; it halves the "second sample".
6. **The row rule's two LD1 hits are noise by construction.** Both come from f100r row 1, whose 13 words include
   `sar` and `char`; that row hits 97% of other herbal A pages at LD<=1. Correctly reported as at expectation.
7. **Null pool for f48r and f48v is 5 pages** (herbal, language B, hand 5). Rates there are in steps of 0.2.
   Does not move the headline.
8. **Row boundaries follow the file, not the page.** f100r's first run is headed in the file as "two rows of plants"
   (11 labels), f102v1's first run as "Top rows of labels" (plural). So `f100r[1,3]` is safe only if Stolfi's row 1 is
   the first physical row and the file lists it first, and `f102v1[2,2]` may be the second physical row, which is
   inside the first run (candidates `okeody`, `daiisaly`, `ypary`, `opchytcy`), not the run headed "Second row".
   Not resolvable from the file. The row rule covers f100r; for f102v1 none of the nine label words of either run is in f19r's
   text, exactly or at LD<=1 (checked). Does not move the headline.
9. **Comma handling.** The cleaner breaks a word at an uncertain space (`,`). Joining instead: primary 0 / 0.128 LD1,
   row 0 exact / 0.02, 0 LD1 / 0.65. Same reading.

## `f89v[1,4]`

- As f89v1 (row 1: `Lc okoraldy`, `Lf otoikhy, otchar, darshody`): no 4th `Lf`, so primary stays at 5; the 4th label
  of any type is `darshody`: no hit (secondary 9 mapped, 0 exact, 0 LD1, expected 0.245).
- As f89v2 (row 1: `Lc choeesy`, `Lf okam, darcheor, chokaro, sheol, chokam`): 4th `Lf` is `sheol`, not in f48v's
  text exactly or at LD<=1, although 3 of the 5 other herbal B hand-5 pages hit it at LD<=1 (primary 6 mapped,
  0 exact, 0 LD1, expected 0.77, p 1.0). 4th of any type is `chokaro`: no hit.

## Most defensible mapping from the file alone

Count objects by Petersen number where the file gives them (a cell = all loci sharing the c-th number of the row),
take `f89v` as either sheet: 6 cells (the five primary cells, with f99r[4,1] = `yteoldy` + `tolsasy`, plus the jar
label `ddardsh` for f102r1[3,1]). Result: 0 exact (expected 0.00), 0 LD<=1 (expected 0.23). With f89v2 and the f102r2
trailing labels joined under the primary rule: 8 mapped, 0 exact, 0 LD<=1 (expected 0.77).

Under every mapping tried (24 variants x 2 comma rules) exact hits are 0. Z holds. The test can only see plain
one-form naming (expected exact hits are 0.0, so 0 observed carries no information against anything else), as the
pre-registration says.
