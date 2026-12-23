# Reader E notes on WVO 53 (f. 266r-v): blind copy, 22 Dec 2026

Copy: `copy_53.txt` in this folder. Exemplar crops: `glyph_<name>.jpg`. Line strips: `R01a-c.jpg` to `R10a-c.jpg` and `V01a-c.jpg` to `V03a-c.jpg`. Comparison montages: `m_*.jpg`. Helper scripts: `mont.py` (labelled montage of crops) and `gaps.py` (ink-gap profile per line).
This was a blind reading. I opened no other reader's copy, key, notes or package. Nothing was deciphered.

## Counts
- Lines: 10 on f. 266r (R01-R10), 3 on f. 266v (V01-V03).
- Signs: 364 (282 recto, 82 verso). Points, gaps and the flourish are not counted. Per line: R01 24, R02 25, R03 28, R04 27, R05 33, R06 34, R07 28, R08 28, R09 27, R10 28, V01 34, V02 32, V03 16.
- Distinct shapes: 24 names. That is 22 secure shapes plus two that occur only once and may be variants: `7c` (R05) and `y` (R10).
- Frequencies, first reading: 1 60, 5 40, 7 34, x 31, v 29, om 19, 2 18, 3 16, xb 15, 0 13, 4 12, tri 12, sig 10, zb 9, lam 9, fem 8, lamS 7, eps 7, 8 5, wed 4, pi 2, 9 2, 7c 1, y 1.
- Doubtful signs: 12 (listed below). No sign is wholly illegible.

## Where the cipher ends
The cipher starts on f. 266r directly below the German text (first sign 5, R01). It runs through R10 and continues at the top of f. 266v. It ends on V03 with "... x 5 5 1 5 .". A large pen flourish follows, then the plain German resumes on the same line: [Wurde sich aber etwas / gewiss oder anders zutragen ...]. My reading of the German is approximate.

## Shape decisions to compare with the other reader
1. **Lambda and wedge.** I see three forms. I named them separately; the reconciler can merge them.
   - `lam`: tall, with an ascender above the x-height and usually a hooked top. Found in R03 (two), R04 (three), R06 (two), R09 and V02.
   - `lamS`: at x-height, with no ascender. The long stroke runs down to the right, and the left leg branches off below the apex. Found in R02 (two), R06, R07 (three) and R08. This may be a short lambda or a slanted wedge; it is the main shape question.
   - `wed`: a symmetric round-topped arch, with the legs meeting at the apex. Found in R04 (two) and V02 (two).
2. **x and barred x.** `xb` always has a clear, thick horizontal bar. Plain `x` has none.
   - R03, "om x lam": a thin hairline crosses the x diagonally. I copied it as plain `x`, because the hairline is not a bar.
   - R07, "1 x? 5": the x has a small blob or tick at its upper right. Not a bar.
   - V02, "tri x 7": a dot stands high above the x, between lines V01 and V02. I copied the x as plain and did not count the dot. It could be a stray point.
3. **Z.** Every Z, all 9 of them, has an oblique stroke crossing its lower part. In several it is a thin hairline that runs well past the letter (R01 first Z, R03, R08). No Z without the stroke was found, so I use the single name `zb`. Thin diagonal hairlines also occur elsewhere (the R03 x; near the R04 7s). Some may be pen slips or show-through rather than parts of signs.
4. **Omega.** All 19 omegas have the long top bar (`om`). I found no unbarred omega and no omega with a bar through its middle.
5. **Sigma or 6.** All loop-plus-top-stroke signs are copied as `sig`. The second sign of each doubled pair (R06 "sig sig" and R08 "sig sig") has a smaller loop under a long arched stroke that starts further left. Each is marked `sig/6?`. The R05 "om sig 1" form leans like a 6, but I judged it the same shape.
6. **7 with a cross-tick (`7c`).** R05 "xb . 7c/7? 7 1 v": the first 7 has a short, thick tick across its diagonal. It occurs once. It may be a distinct sign or a pen habit.
7. **y-shape.** R10 "fem y/x? 4 om": two short arms meet in a V, with one stem curling down-left. It lacks the crossing tails of the cursive x.
8. **Triangle with a mark.** R08 "2 tri lamS/lam? fem": a small hook stands above the junction of the triangle and the next sign. It is probably the hooked top of a `lam` whose stem is short, hence `lamS/lam?`. The triangle itself is plain.
9. **2 forms.** Several 2s start with a curl (V01 first sign, R03, R06). V01 "x sig 2? 1 v" is a heavy form that looks like an R, with a hairline curl on top. I read it as 2, marked doubtful.

## Other doubtful signs
- R09, "3 7 3 v? v 3": the first v sits under a brown blot. A v-shaped dark stroke shows through it.
- V02, "2 1/7? eps": a 1 with a top flag. A German ascender from the line below runs into it.
- V03, "0 1 7/zb? 7/zb? x": both signs have flat tops and diagonals, but their lower parts are overlapped by loops of the German text below. I cannot see whether a base bar (Z) is there.

## Points and gaps
- The points sit mostly at mid- or low height between signs. R06 ends "1 5 ." with the dot low and well to the right; it may be a stray mark. On V01, the first 5 of "5 5" has a dot on its top stroke; I did not count it as a point.
- "/" marks only gaps clearly wider than their neighbours, judged by eye and checked against an ink-gap profile (`gaps.py`): R01 after "om 3"; R03 before pi; R06 after "lam lam 1" and after "zb 7 7"; R07 after "7 5" and after "lamS 4 om"; R09 around the flourish; V02 before "7 7 1 v"; V03 after "9 7 v 0 3 5 0". Spacing is irregular, so the gaps are only weak evidence of word breaks.
- R09 has a pen flourish (an S-curve with a loop) after "v 3" in mid-line. I copied it as [~]; it is not a sign. Its tail sweeps down toward R10.
