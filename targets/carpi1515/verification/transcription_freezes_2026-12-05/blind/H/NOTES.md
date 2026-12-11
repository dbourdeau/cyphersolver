# Blind reader H, fol. 106v cipher block, notes

- Start 11:54 EST, end 12:08 EST, 5 Dec 2026 (from `date`).
- Files opened: the brief, SIGN_CHART_R3.md, SIGN_CHART_R3_v2_REVISION.md, the image 34-1-41_02_full.jpg. Nothing else.
- Method: crops of 340 px wide by 100 px tall, x4, with autocontrast (`zl.py`, `crop.py`, `crops/`), and zooms of x6 to x12 on
  doubtful signs. One whole-page view at x0.5 was made only to find the lines; nothing was transcribed from it.
- Output: `transcription.tsv`, 130 group rows covering lines 1 to 13 (757 tokens).
- Line positions: lines 9 to 13 sit a little lower than the y values in the brief at the left (line 9 is about 1405, line 11
  about 1590 at the left), and lines 11 to 13 rise about 30 px from left to right. The TSV y values are what I measured.

## Margin mark, line 2
A solid black lozenge (a diamond-shaped ink blot, about 30 px across) at x 570-600, y about 840, with a thin hairline
running left from it. It sits in the left margin level with line 2. Not transcribed.

## Later handwriting
I saw no later hand between the cipher lines. Things that are not cipher signs and that I ignored:
- line 2, above `d` in group 9 (x about 2330): an ink blot with a faint wavy hairline running right from it;
- line 2, group 6: an ink blot at the foot of `b` (x about 1505);
- between lines 3 and 4 at x about 1945: a thin vertical hairline. It looks like an over-long descender of the `3` in
  line 3 group 7, not added writing.
- The Latin "Ill.mus" initial below line 13 is not transcribed.

## New codes (one place each)
- X1: Delta (triangle) with a vertical stroke rising from its apex, about one and a half times the triangle's height.
  Line 4 group 10 (last sign, x about 2335); also line 11 group 8.
- X2: a short horizontal lead-in stroke joined to a hook that rises and turns back down to the left (like "->" run into
  a 7 or a reversed c with a bar through it). Line 5 group 1 (x about 805). It may be the chart's `E` (reversed 3 /
  epsilon); I kept one new code for every place so that they can be mapped together. 9 places.
- X3: Latin-like m with three legs and no long tail (not Y3, which has a long tail). Line 10 group 11 (x about 2420),
  also line 11 group 8. Both are followed by a dot.
- X4: m-shape whose last leg runs down below the line, crossed and joined to a closed loop on the right, ending in a
  heavy foot to the lower left (m and a looped z-like tail run together). Line 10 group 13 (x 2555); also line 12 group 8.
  Each time it is followed by the figures 2 5.
- X5: a circle whose stroke leaves its top and sweeps LEFT and down in a large arc well below the line (like an opening
  parenthesis joined to an o). Line 12 group 6 (x about 1580).

## Figures and punctuation outside line 13
The brief mentions figures only for line 13, but lines 10, 11 and 12 also have figure-like signs; I wrote them with the
figure codes: line 10 g10 `2 5 .`, g11 `d X3 .`, g13 `X4 2 5`; line 11 g8 `... X3 .`, g10 `2` (the 2 has a long trailing
hairline); line 12 g6 `... d 2 .`, g8 `X4 2 5`. The dots are small dots at mid or base height; I wrote them `.`.
Line 5 g10 begins with a short upright written `i`; line 12 g6 and g7 also have short uprights written `i` (one may be a
figure 1).

## Line 13 ending
`2 5 : / .` The colon is two dots left of the slash. There is a third small dot a little higher, above-left of the slash
top; I read it with the lower dot as part of the colon area and did not add a token. The final `.` is a dot right of the
slash at mid height (the whole end looks like `25:/.` or `25 ./.`).

## Recurring choices
1. Two circles joined at the top by a short stroke (the first circle's outline runs on into the second): written `o o`,
   not `s o` and not `OO`. The chart says the `s` flick must stand free; this stroke does not stand free, it joins the
   next circle. Very common (about 40 places). `s` is used only where a short flick stands free at the top right (line 1
   g1, g8; line 10 g8). If the other reader writes `s o` for these, the difference is this rule only.
2. SA versus CX1: a circle whose top stroke arches right and comes down to the line or below is `SA`; one whose hook stays
   high (above the middle of the circle) is `CX1`. Where the arch came down only to about the top of the next sign
   (often a `p` written a little low) I wrote `CX1?` (line 1 g8, line 2 g10, line 7 g3, g5, g10, line 9 g2, g8). They
   could be SA.
3. Uprights: an upright with one arm to the right (a nub or nothing to the left), often looking like a Latin r, is `Y2`.
   An F-like upright with two arms to the right (top and middle) is `Y1`; this is very common. A full cross with
   both arms about equal and plain top is `+` (line 2 g6, g8; line 3 g2; line 6 g10; line 12 g2, g7). I did not find a
   clearly hooked-top cross, so no `t` in the transcription.
4. K1 versus K2: a body with a stem and one crossbar, plain top = `K1`; a closed loop sitting on top of the crossbar = `K2`.
   The loop-on-bar form is clear in every K2 I wrote.
5. b versus 8: `b` has a clear neck (often long) between top loop and body; `8` only in line 5 g6, line 9 g8, line 12 g3
   where the two loops touch with no neck.
6. q/: a w or circle whose right side runs down as a descender crossed by one or two short slanting strokes (the "w with
   crossed tail"). 10 places. Line 2 g9 is different: an open cup on a stem (psi-like), also written q/.

## Doubtful signs (conf m or l)
- Line 2 g4: `s?` circle whose top stroke arches right and down into the following w (s, SA, or o with the w's lead-in).
- Line 2 g6: `a i ^.`: a short slanting stroke with a dot above, after the a; it may be the a's tail with a speck.
- Line 4 g8: `a ^.`: a small tick above the left of the a.
- Line 5 g8: `s?` a circle open at the top right with the right side rising (u-like); s or o.
- Line 7 g4: `q?` second circle of a tied pair has a very short stub below; q or o.
- Line 8 g7: `d?` round body with an OPEN top hook curling left, no neck; d or BO.
- Line 8 g12: `s?` third circle of a run has its right side rising above the top; s or o.
- Line 9 g5: a separate dot follows the Y2 at mid height (not transcribed).
- Line 10 g4: `s?` second circle of a tied pair with a small upward flick at top right.
- Line 12 g6: X5 and the following `i` (short upright) are unusual; conf l.
- Group splits: I split groups at clear gaps of about 15 px or more. Doubtful splits: line 2 g2/g3 (17 px), line 7 g1/g2/g3,
  line 8 g8/g9, line 10 g8 (a single `s` between two gaps of 16 and 24 px), line 11 g9/g10.

## Skipped
Nothing skipped. All 13 lines are covered from the first sign to the last.
