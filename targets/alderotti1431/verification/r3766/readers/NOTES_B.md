NOTES - blind reader B8, R3766 (Dieci di Balia, Responsive 8 no. 127, 1430)
Start: Fri Dec 11 21:55 EST 2026.  End: Fri Dec 11 22:12:09 EST 2026.

Files opened (only these): letter image R3766/img23025.jpg; key page R5694/img31123.jpg (sign shapes only, columns of signs, no values looked up); GLYPHS.md. Nothing else in the project was opened. No decoding attempted.

Method: grey image; row darkness (pixels <120) per row, smoothed over 25 px, in six column bands; peaks matched band to band to get a sloping centre line for each written line (table in linetable.json). Each line cut into 3 (mostly clear lines) or 6 overlapping 720 px pieces, enlarged to 1400 px wide with an x ruler; doubtful signs zoomed 3-10x (pc/*_z*.png); a montage (mont_tri.png) was used to sort all triangle-on-line and loop-on-line signs. Overlap duplicates removed by ruler x position. Scripts: prep.py, lines*.py, cut.py, pieces.py, zoom.py, montage.py, count.py.

Layout: 35 written lines. L01-L04 clear; L05-L08 cipher with clear bits; L09-L12 clear (L12 ends in an Rnd group); L13-L28 cipher (L13 and L19 begin with a clear word like "ghaleo/ghalo"; L20 begins with a word like "egli"); L29 cipher then clear; L30-L35 clear, L35 ends with a short cipher run before the signature-like "ma..." flourish.

Sign counts per line (tokens outside braces): L03 8, L05 36, L06 40, L07 6, L08 28, L12 1, L13 34, L14 35, L15 38, L16 37, L17 37, L18 37, L19 32, L20 32, L21 38, L22 37, L23 34, L24 36, L25 38, L26 38, L27 37, L28 40, L29 10, L35 14.  Total 723 tokens on 24 lines carrying cipher; 12 marked doubtful (name?), none [?].
Commonest: Tright 85, qstem 70, 4 57, 3 45, odiv 43, u 42, pi 40, alpha 40, crossdots 29, targetstem 27, tri 24, Hslash 18.

NEW signs:
- NEW:ofo (L28 x~1160, L35 x~2450): small circle, then a vertical stem with a closed loop at its foot, then a small circle (o-f-o); it resembles the second sign in the first column of the key page.
- NEW:oalpha (L16 x~830-960): a small circle joined by a horizontal line to an alpha-shaped loop (could be odiv-like circle fused with alpha; kept as one sign because the stroke is continuous).
- NEW:Clt (L06 x~3610-3700): large open C enclosing a small less-than (<) mark.
- NEW:ct (L21 end, x~3820-3880): small c-loop joined to a crossed t (ordinary-letter-like "ct"); may be clear script.

Naming conventions and hardest decisions:
- qstem vs 4 vs ocross vs phi: qstem = round loop on a plain vertical stem; 4 = open angular loop with a horizontal bar running right (figure 4); ocross = loop on stem with a horizontal bar crossing the stem under or through the loop, bar extending both sides; phi = flattened oval crossed by the stem, stem projecting above or the oval wider than tall. Several 4/ocross cases are close (the bar sometimes extends only slightly left).
- target vs targetstem: targetstem only when a stem under the double circle is visible; target when no stem (L14, L18, L19 have stemless ones). Signs with a little tick inside the outer ring were still called target/targetstem.
- crossdots vs hashdots: crossdots = single vertical crossed by one bar with 3-4 dots in the angles; hashdots = two verticals (#-like) crossed by a bar with dots. L22 x~1420 and L26 x~3330 are smudged and marked ?.
- tri vs con: the triangle-on-baseline (key-page triangle with tail) = tri; a rounded loop on a long baseline = con (GLYPHS "loop above a short stroke"). Rounded vs pointed tops were judged from a montage; L21 x3610 and L28 x2050 are borderline.
- Hbar (H, two verticals) vs Hslash (three verticals on a bar); 7x vs 9x (7x has a flat top; 9x a closed loop top with a long crossing stroke).
- Tright counted for every vertical with a right-hand bar at mid height; Tdiv only when a division-sign dot pair is clearly beside it.
- 8open used for an 8 with no crossing stroke; 8x when a horizontal stroke crosses it.
