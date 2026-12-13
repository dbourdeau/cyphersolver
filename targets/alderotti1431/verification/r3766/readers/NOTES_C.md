# NOTES, blind_C8, transcription of R3766/img23025.jpg (Dieci di Balia, Responsive 8 no. 127, 1430)
Start: 2026-12-11 22:12:56   End: 2026-12-11 22:31 (local clock)

Files opened (only these):
- DECODE image img23025.jpg of record R3766 (the letter)
- DECODE image img31123.jpg of record R5694 (key page; one reduced overview viewed for sign shapes only.
  The page prints letters beside the signs; I did not use them for naming and did not decode anything.)
- GLYPHS.md (sign names)
Nothing else in the project was opened or searched. Scripts and crops are in this folder (crop.py, lines.py, zl.py, prof.py,
count.py; pieces/ and zoom/ hold local crops of the licensed image, keep local).

Method:
- Row-darkness profile at x 250-1000, 1600-2300, 2900-3600 gave 35 written lines (the top peak at y~76 is the page edge;
  folio number "115" not counted). Lines slope up to the right by ~20-40 px; centres interpolated per piece.
- Each line cut into 6 overlapping pieces (650-850 px wide, ~165 px band), enlarged to 1400 px wide (~2.15x), three pieces
  stacked per image. About 75 doubtful signs re-cut at 3-4.5x (zoom/). Overlaps resolved by x position of each sign.
- Clear script read only roughly (best effort, ellipses where unread). The modern pencil archive number "127" at the end of
  L35 (right margin) is not transcribed.

Sign counts per line (sign tokens outside braces; ^marks not counted):
L01 1 (galea) | L03 8 | L05 36 | L06 38 | L07 6 | L08 28 | L12 1 (Rnd) | L13 35 | L14 35 | L15 38 | L16 37 | L17 38 |
L18 37 | L19 33 | L20 34 | L21 38 | L22 38 | L23 35 | L24 36 | L25 40 | L26 38 | L27 37 | L28 40 | L29 10 | L35 18
Total 735 tokens on 25 lines (main cipher block L05-L08 and L13-L29, short passages on L03 and L35). Doubtful (?) 14; illegible 0.
Lines with no signs: L02, L04, L09-L11, L30-L34.

NEW signs:
- NEW:barq   a small circle on a vertical stem with a long horizontal bar running through/along the TOP of the circle (-o- on a stem).
             Distinct from ocross (circle above a cross bar on the stem) and from qstem (no bar). 10 times.
- NEW:oalpha a small circle joined by a horizontal stroke to an alpha (fish) loop, written as one connected sign (L16 x~820). 1 time.
- NEW:dumbbellcross two small circles joined by a line (dumbbell) crossed by a vertical stroke that ends in a loop below the line (L28 x~1130, L35 x~2400). 2 times.
- NEW:dot    an isolated small dot on or just below the line between signs (L17, L22, L25 x2, L35). May be punctuation or stray ink. 5 times.
- NEW:comma  a short descending stroke below the baseline just after a sign (after tri L20 x~1460; after 3 L20 x~2640; after qstem L23 x~1530). 3 times.
- NEW:ct     two joined letters like script "c t" at the very end of L21 after "4 a" (may be clear letters). 1 time.

Naming conventions and hardest decisions:
1. Loop-on-stem signs: qstem = closed loop with the stem hanging from its bottom (including 9/q-shaped ones with stem at right);
   phi = loop split by the stem into two lobes, stem crossing the loop; 4 = open angle with a cross bar running right past the stem;
   ocross was never seen; the bar-topped variant is NEW:barq. L16 x~1450 q-shape with no bar extension = qstem; L20 x~2560 "4?"
   has a collapsed loop (doubtful).
2. Dotted crosses: crossdots = ONE vertical and one horizontal with dots in the angles; hashdots = TWO verticals crossed by one
   horizontal, with dots (L13, L20, L27, L29; L22 doubtful, fused with a 4). Several crossdots in L26 have a short tick at upper
   left that could be read as a second vertical; I kept them crossdots? (3 doubtful).
3. Triangle-on-line vs loop-on-line: tri = pointed apex with straight sides on a base line extending right; con = rounded top,
   often curling back like a lying "a". Most uncertain: L21 x~3480 blunt dome (tri?), L16 x~2480 and L14 x~260 (con).
4. target vs targetstem: targetstem only where an ink stem is joined to the outer circle. L18 x~2760 has a faint pale vertical
   (probably ruling/offset) and L19 x~3100 has a stub that belongs to the next line, so both are target.
5. X-like signs: X2 = two parallel strokes crossed by one (L08, L14 x2, L19, L22); star = three strokes crossing (vertical +
   horizontal + diagonal, or vertical + two diagonals). uparrow = caret with an inner stem from the apex down; A = caret with a
   short inner cross stroke not reaching below the line (L05, L23).
6. pi vs box: pi = top bar overhanging both legs (bottom usually closed); box = plain small square, no overhang, base often
   continued to the right (L06, L28 x2, L29).
7. L03 "L egli etah?": after "L", the word egli is written "egh" and its last letter carries a top bar and long tail (etah?).
   L20 begins with "egh" + long tail running into circm (egli?).
8. L08 x~2080 "tildeo": the wave-to-circle sign has a small omega/u under the left end of its arc; kept as one sign.
9. L23 x~1300 and L24 x~1990 stacked double loop: named 8open (could be amp).
10. circm (L13, L20, L23) each has a long stroke above running right; treated as part of the sign, not a separate mark.
