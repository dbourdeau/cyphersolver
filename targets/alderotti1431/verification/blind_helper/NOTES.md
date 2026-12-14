# Notes, blind reader B (11 Dec 2026)

Read only: the three images, GLYPHS.md and the crop tool. No other project file was opened. Nothing was decoded.

## Time and method
- About one hour of reading (system clock 16:38 to about 17:00, plus crop preparation).
- Two small helper scripts in this folder: `crop_up.py` (like crop.py but also enlarges) and `strip.py` (cuts a text line into pieces that follow the measured line centre, because the lines sag and rise across both letters); `lines.py` found the line centres from ink density.
- Letter 1 (3768 px wide): cipher lines cut in 7 pieces, each 0.165 of the width (about 620 px of source) enlarged to 1400 px, height about 100 px of source. About 12 extra close-ups (0.08 to 0.11 of the width, 1000 px) of doubtful signs.
- Letter 2 (4524 px wide): each line cut in 5 pieces of 0.21 width (about 950 px of source) enlarged to 1400 px, height about 170 px of source; signs here are larger, so this was enough. About 25 extra close-ups (0.10 to 0.12 width) of doubtful signs.
- Key page: header, alphabet in two halves, Nulle line, word list in two halves, and single-column close-ups.
- Clear Italian is a quick best effort only, from wider crops.

## Sign counts (cipher signs only, clear words in braces excluded)
- Letter 1 (R3769): 273 signs (L03 7, L04 46, L05 45, L06 44, L07 44, L08 48, L09 39). 14 marked unsure (`?`), 0 NEW, 0 illegible.
- Letter 2 (R3770): 820 signs, counting 7 `^cap?` marks above the line (813 without them). 20 marked unsure, 9 NEW, 2 illegible `[?]` (one under the ink blot in L02, one blotted sign in L10).

## Signs that were hard to tell apart (my conventions; please check these first)
1. **qstem / 4 / phi / ocross**, all loops on a stem. I used: qstem = loop with a plain stem; 4 = loop with a bar to the right (or crossing the stem) at the bottom of the loop, the closed medieval 4; phi = loop split by a vertical, or a stem showing above the loop; ocross = circle centred on the stem with a bar on both sides. A stroke joining from the previous sign can make a qstem look like a 4 or ocross.
2. **crossdots / Tdiv / hashdots / Hbar.** crossdots = one vertical crossed by a bar, with dots; Tdiv = vertical with the bar only on the right and dots on the right; hashdots = two verticals crossed by a bar, with dots; Hbar = two verticals, no dots. Sequences like "vertical, bar, dots, second vertical" (letter 1 L04 start, L06 start; letter 2 L06 "4 Tright hashdots") could be one sign (hashdots) or two (Tright + crossdots). On the key itself, R is a single vertical cross with four dots, which fits `crossdots` better than `hashdots`; H's second sign has only two dots, above the bar.
3. **box / pi / con.** All sit on a bar. pi = box with an overhanging top bar; box = small square sitting on a base bar that runs on to the right; con = rounded half-circle on a base bar. Several in letter 1 (L03 end, L06, L07) are between box and con, or between con and a small triangle (`con?`).
4. **9x vs 3 vs 2.** 9x = 9/g with a long stroke crossing its tail; 3 = flat-topped z/3 shape. At L01 of letter 2 "a 3? a 9x?" both may be the same sign.
5. **uparrow vs cap.** Most inverted Vs have a short stem inside (uparrow). A few look stemless; I kept uparrow unless clearly bare.
6. **star.** Letter 2 L13 and L22 have a dense star with doubled strokes (star written over X2?), marked `star?`.
7. **target vs targetstem.** Decided by whether a stem goes below; a descender from the next line can mimic a stem.
8. **^cap? marks** (letter 2 L13, L20): thin small inverted-V marks in the space above signs. They might be insertion marks or stray descenders from the line above.

## Signs not in GLYPHS.md (written as NEW)
- `NEW:p-crossed-stem(ꝑ)` (letter 2 L01): p with its stem crossed, the usual clear-script abbreviation for "per"; it stands between clear text and cipher.
- `NEW:nd-barred-d` (letter 2 L01): "n d" with a bar across the d, like the key's Rnd null but with no R.
- `NEW:ct` (letter 2 L03): a c joined to a cross, like a "ct" ligature.
- `NEW:double-box` (letter 2 L06): a rectangle divided by a vertical (□|□); maybe two box signs.
- `NEW:b` (letter 2 L07, L11): b/6 shape with a tall curling ascender, always followed by dumbbell.
- `NEW:r` (letter 2 L07): letter r shape, followed by Tright.
- `NEW:r-in-circle` (letter 2 L12): r inside a circle; closer to circm than to any other name.
- `NEW:triple-barred-cross` (letter 2 L23): vertical crossed by three bars; nearest is trident, without the fork.
- Two short clear words appear inside cipher in letter 2: {uoj} at L10 and {noj} at L12, each written with a long j.
- `galea` (written "Ghaleo") occurs in letter 1 L04 and L07 and letter 2 L01 (spelled "galea") and L14; `egli` in letter 2 L02, L03, L11, L14.
