# Reader Z: Monterrey to Villahermosa, Madrid 10 April 1675 (BNE Mss/2414 f. 171r-v)

Blind shape transcription by reader Z (Claude Opus 5.5), 20 Dec 2026. No key, decode or other reader's file was opened.
Images: img/mss2414_v7_p174.jpg right page (f. 171r), img/mss2414_v7_p175.jpg left page (f. 171v).
Tools: no PIL/numpy on this machine, so crops were made with macOS `sips` (helper/crop.sh: crop + upscale 3-8x; no contrast stretch was possible). 4x was the useful limit; above that the JPEG is mush.

## Counts
Counting rule: a group = any token outside braces except punctuation (`.` `,` `.?` `,?`). The struck-out groups (`#struck(..)`) are counted in the token total but listed separately.

| | f. 171r (174 R) | f. 171v (175 L) |
|---|---|---|
| written lines | 27 | 30 |
| lines with cipher | 14 (12-25) | 20 (1-20) |
| cipher tokens | 242 (241 groups + 1 struck) | 320 (319 groups + 1 struck) |
| doubtful (`?`) | 20 (incl. the struck one) | 18 (incl. the struck one and 2 partial-at-gutter) |
| lost / partial at gutter | 0 | 13 tokens carrying `[lost]` |
| punctuation tokens | `,?` l.16, `.?` l.21, l.22, l.23, `.` l.25 | `,` l.4 |

Total over the letter: 560 groups + 2 struck, about 38 doubtful, 13 lost/partial.

## Where the cipher runs
- **Stretch 1** starts f. 171r line 12 after the clear words "Coyuntura en hazerles conocer", first a struck-out group, then `63 a 41 ...`; runs without a break through line 25 and ends with `... 66 3 te 183 .` (full stop). Clear text resumes line 26 "Estos dias me escriuio D. Pedro Coloma el papel / de que remito a V.E. copia, como tambien de lo que" (f. 171r ends there).
- f. 171v line 1 is clear "con este motiuo represente à S. Mg.d" and the cipher (**stretch 2**) starts on the same line: `31 75 M u?[lost]`. It runs through line 20, ending `... 51 132 #struck(4?)` at the gutter. Clear text resumes line 21 "Con que puede asistir la gran prouidencia y[..]" to line 30 "buena: que es la mayor nouedad que pu[..]" (end of page; the letter continues on a following leaf not supplied).
- Between f. 171r l.27 "de lo que" and f. 171v l.1 "con este motiuo" there is no gap in the clear text that I can see; the verso simply continues.

## Gutter loss (f. 171v)
The left page's right margin runs into the gutter of the binding. The text reaches the fold on almost every line. Tokens written `X[lost]` show the visible start X; `[lost]` alone = a stroke or nothing visible but the line clearly continues. Lines: 1 (`u?[lost]`), 2 (`[lost]`, a c/o-like start after 148), 4 (`21?[lost]`), 5 (`10[lost]`), 6 (`in[lost]`), 10 (`3[lost]`), 12 (`4[lost]`, second digit faint 8 or 5), 13 (`[lost]`, a stroke after 30), 14 (`[lost]`, a 6/b-like start after 23), 15 (`m[lost]`), 17 (`[lost]`, a small mark after 63; possibly nothing), 18 (`m[lost]`), 19 (`[lost]`, a 1-like stroke after 46). Lines 3, 7, 8, 9, 11, 16, 20 end at or just short of the fold and may or may not have lost a group; I could not tell. **A better image of f. 171v (opened flat, or the gutter side) would settle 13+ groups.** The clear lines 21-30 also lose 2-6 letters each at the fold.
f. 171r has no gutter loss (cipher stays well inside the right edge; the letters visible beyond the right edge, "en", "n", "da=", "do", "a", "ue", belong to the next leaf and are ignored).

## Sign conventions used / letter forms of this hand
- `p`: in this hand p looks like a g with a long straight descender (clear text "papel", "perder", "puede", "para", "passado" all show it). The cipher syllables with that letter are written `por` (f.171r l.23, l.24; f.171v l.6), `pem` (f.171r l.20), `po` (f.171v l.11), `pim` (f.171v l.16). A reader who prefers raw shape could write them gor/gem/go/gim; the g in "ninguna" is different (looped descender).
- `t` with looped stem: `ta`, `te`, `to`, `tu`, `ti` (looks like "8a", "8e" at a glance).
- `7` = a reversed-c hook (as in 17); `3` = has a middle cusp, sometimes flat-topped. The doubtful 67?/63?, 217?, 33? cases are exactly this distinction.
- `5` = short s-shape (55, 50, lone 5); syllables sa/se/si/su have a long s with descender.
- `#lambda`: a λ-like sign (an inverted v with a lengthened left stroke), f.171r l.13 between 33 and 3, f.171v l.19 between z and 17. Same sign both times.
- `z` plain: flat-top Z with no crossbar: f.171r l.13, 14, 19, 21, 23, 25; f.171v l.2, 4, 10, 17 (x2), 19. `~z` (crossbar through the diagonal): f.171r l.18 (clear), f.171v l.5 (clear), f.171v l.7 (`~z?`, compressed, bar likely). `za` f.171v l.13 = plain z + a.
- `+`: f.171r l.21, l.25; f.171v l.12 (drawn more like a т: short top).
- `N` capital: f.171r l.22, l.23. `M` capital: f.171v l.1.
- `#struck(96?)` f.171r l.12: a group crossed through by a horizontal stroke, probably 96 or 90 (first digit 9 or hooked 7). `#struck(4?)` f.171v l.20 after 132: a group crossed/blotted at the gutter, first digit 4, rest illegible.

## Every doubt
f. 171r (image 174 R)
- l.12 `#struck(96?)`: deleted group; 96 / 90 / 76.
- l.13 dots after `z`, after `3`, after `76` on the baseline: taken as specks, not transcribed. `33`: second digit has a dot under/inside it.
- l.14 `24?`: second digit crossed (4) but could be 21. `con` read as con (c with small loop, not e).
- l.15 `51?`: blotted, ink pooled; 51 most likely (81 possible). `67?`: 6 + reversed-c hook (7); 63 possible.
- l.16 `183?`: middle digit 8 or 2 (same shape as l.25 `183`, which is clearer). `68?`: second digit has a closed top loop (8) but open lower part (flat-top 3 possible). `i?`: short stroke with a dot directly above (i); could be 1 with a speck. `,?`: long descending tail after em, read as comma; could be the m's flourish.
- l.17 `18?`: first digit looks 4-like (48 possible). `25?`: first digit flat-topped (75 possible). `62?` (second last): 6 with weak ascender + e-like second sign; alternative reading `ce`. A small mark above it.
- l.18 `2?`: round-topped, read as digit 2 (not z, whose tops are flat in this hand). `68?`: 68/63. `cox?`: c-o-x; last letter could be z or r (coz / cor). `84`: second digit crossed (4); 81 less likely. `19?`: second digit has a closed top loop and a left tail; 13 / 12 possible. Same shape recurs f.171v l.2.
- l.19 `26?`: first digit 2 with a tail, 76 possible.
- l.20 `en?`: e-like looped first letter; a dot above makes `in` possible. `pem`: see p note.
- l.21 `si?` `.?`: s + i + dot at mid height before `on`; the s is short (51 possible, then the dot would be a full stop). Compare `si` later in the same line, which has a long s.
- l.22 `154`: last digit crossed (4) — 159 was my first glance but the crossbar is there. `.?` + `5?`: a dot after `a`, then a small s-shaped sign (5; 3 possible).
- l.23 `.?`: dot after `a` at mid-height (speck possible). `134`: middle digit small 3 (194 possible). `67?`: reversed-c, no middle cusp seen; 63 possible.
- l.24 `33?`: first digit has a flat top and a diagonal (73 possible).
f. 171v (image 175 L)
- l.1 `u?[lost]`: u or a, at the fold.
- l.2 `19?`: as f.171r l.18. `217?`: third digit reversed-c (7), 213 possible. `47`: 4 written as a cross, looks struck at first glance but is not.
- l.3 `am?`: tall looped first stroke + 4 minims; am / um / un. `in`, `om`, `tu`, `ti` clear.
- l.4 `,` after the second 17 (clear comma). `21?[lost]` at the fold.
- l.7 `~z?`: compressed z, crossbar probable.
- l.8 `e?`: single looped letter at x-height (e); a 2 is possible but digits are taller.
- l.12 `61?`: second sign a 1 with a hook/crossing; 64 / 67 possible. `+` drawn as т.
- l.14 `75?`: 75 / 76.
- l.15 `24?`: 2 + crossed stroke; 21 possible.
- l.16 `56?`: 55 / 56. `24?`: as l.15.
- l.17 `16?`: 16 / 18.
- l.18 `204?`: third digit a crossed 1 (4); 201 possible. `63`: the 3 is retouched in darker ink (written over another digit, perhaps 8); transcribed as finally written.
- l.19 `36?`: 36 / 35. `63?`: small second digit. `46?`: 46 / 45.
- l.20 `#struck(4?)`.
- l.23 clear text `disponen?`: the verb is unclear (looks like "raponen"; read as disponen).

## Translation correspondence (task 2, written after the cipher TSV and its sha256 were fixed)
File: helper/Z_0410_translation.tsv. f. 168r = image 171 R (21 lines); f. 168v = image 172 L (17 lines, gutter clips 2-6 letters on lines 5, 6, 8, 11, 13, 14, 15); f. 169r = image 172 R (10 lines) is a separate paper, a different text (a reply about "el papel de D. Pedro Coloma"), marked `[SEPARATE BLOCK ...]` in every row; it is not part of this letter.

The period translation is a continuous fair copy of the letter: it copies the clear passages too, and renders the two cipher stretches in place.
- f.168r l.1-2: heading "Md 10 de Abril de 1675" / "El Conde de Monterrey" (not in the cipher letter's date line form).
- f.168r l.3-12 "Amigo y Señor mio ... coyuntura en hazerles conocer" = clear text f.171r l.2-12.
- **Cipher stretch 1** (f.171r l.12 after "conocer" to l.25 "183 .") = translation **f.168r l.12 "lo auenturados que estan esos" through l.21 "negligencia que aqui ponen en todo"** (end of f.168r). So stretch 1 begins with "lo auenturados" and ends with "en todo" (the cipher's closing full stop).
- f.168v l.1 "Estos dias me escriuio Don Pedro Coloma el papel de" to l.3 "... represente à S. M." = clear text f.171r l.26-27 + f.171v l.1 "con este motiuo represente à S. Mg.d".
- **Cipher stretch 2** (f.171v l.1 from `31` to l.20 `132 #struck`) = translation **f.168v l.3 "mas para obedecer la" through l.17 "el mas positiuo remedio"**, where the translation stops.
- The clear text after the cipher, f.171v l.21-30 ("Con que puede asistir la gran prouidencia ... la mayor nouedad que pu[..]") is NOT in the translation.
- The translator struck two words: f.168v l.11 "cuida" (before "auiendo") and l.15 "embaxadores" (before "Alem[anes]").
- Gutter: the translation's own line ends are clipped on f.168v (e.g. "entrete[..]ner", "embi[..]", "desisti[..]", "Alem[..]"); the cipher's gutter losses on f.171v l.1-19 fall inside stretch 2, so the translation (f.168v l.3-17) is the outside witness for those lost groups.
