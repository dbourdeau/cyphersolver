# Reader B notes: HHStA Chiffrenschlüssel Kt. 14, Fasc. 20, ff. 98 and 100 (blind second transcription)

Started 2026-12-11 22:07:12 UTC (`date -u`). Finished 2026-12-11 22:33:31 UTC (`date -u`).
Reader B only looked at the three images named in the brief and wrote nothing outside this folder. No decoding was done: the key was never applied to the letter.

(Reader B's crop and count scripts and the crops are not included here: they name local files and the crops are of licensed images.)

## 1. Proof the images were loaded
- Endorsement on the back of the key sheet (img6490), written vertically near the centre fold, two lines: **"Ziffra missa / e Spira"**. The first sign of line 2 is an e-like or &-like letter, so the line may also read "& Spira" or "ex Spira".
- Number at the lower right of the letter page (img6491): **100** (pencil, foliation).

## 2. Cropping method
- Script: `crop.py` (one crop per call), plus `letter_crops.py` and `letter_crops_B.py` for the per-line strips. All run with Python 3 and Pillow. Crops are in `crops/`.
- Overviews were downsampled (0.35 to 0.5x, at most 1800 px wide). Key columns were cropped at 1.0 to 1.5x, doubtful signs at 2 to 3x, and the notes at 1.2 to 3x.
- Letter: line centres were found from an ink row profile (numpy row sums, left and right halves). Each line was cut as three overlapping strips at 2x (x 780-1640, 1560-2420 and 2340-3200), and the right strips were offset for the slant (passage A +25/+65 px; passage B +5/+5 px). Doubtful groups were re-cut at 2.5 to 4x (files `z_*.png`).
- The key back side: the endorsement was cropped and rotated 90 degrees (`back_endorsement_rot*.png`).

## 3. Counts
- Key table: 20 columns (A B C D E F G H I L M N O P Q R S T V, plus an extra 20th column whose header looks like a cursive x or "&"). `key_B.tsv` has **57 rows** (one per sign, top to bottom in each column, including the number at the top of each column).
- Letter, passage A: **10 lines, 351 cipher tokens** (28 marked "?"), 11 groups of clear Latin.
- Letter, passage B: **13 lines, 456 cipher tokens** (17 marked "?"), 16 groups of clear Latin.
- Token counts exclude bracketed Latin and lone "." punctuation; "·50·" counts as one token. Counts are from `count.py`.

## 4. Glossary (one token per shape; the same token is used in the key and the letter)
| token | shape | seen in |
|---|---|---|
| 1-19, 50 | digits. A two-digit number is one token when the 1 stands close to the next digit. The 1 is often only a short tick ("'8" = 18). 5 is often s-shaped; 3 is often a z-like "ʒ" with a descender. | key header row of every column; letter throughout |
| a | Latin a | key B; letter A6, A8, A9, B5, B6, B7, B10, B11 |
| b | tall b, shaped like a 6 with a straight tall ascender | key C; letter A1, A2, A4, A5, A8, B11 |
| b++ | b with a small "++"/"tt" at its upper right | key C only |
| c | plain c | key D; letter |
| d | d | key A; letter |
| e | c-shape with a small inner hook (this hand's e) | key O; letter |
| f | long f with descender | key L; letter |
| g | g with a long tail looping left | key I; letter |
| h | h (ascender and arch, often with a hooked top) | key M; letter |
| j | dotted j with descender | key N; letter |
| k | cursive k with a looped top | key E; letter |
| K | angular K, straight strokes | key I; letter A9, B1?, B3, B4, B12, B13 |
| Ꝁ | K with a long horizontal base line | key A only |
| ꓘ | reversed K (vertical on the right, arms to the left; looks like a λ-like x) | key O; letter A5, A6, A9, B5 |
| l | l with a hooked top, bracket-like | key F; letter A1, A2, A9, B12 |
| m | m | key G; letter |
| n | n | key H; letter |
| o | small o / 0 | key P; letter |
| r | r-like: slanted vertical, top hook, short base | key V only |
| v | v with a hooked left arm (the letter's plain v) | key S; letter |
| ʋ | small v with a loop on the left arm | key S only |
| x | cursive x, often small and heavy in the letter (can look like r) | key Q; letter |
| χ | x with one long stroke descending to the lower left | letter A5, A6, B2, B3, B4, B5, B7, B10, B13 |
| y | y | key R; letter |
| ∞ | lying 8 / lemniscate, often heavy | letter A1, A4, A5, A7, A9, B3, B7, B9, B10, B12; also drawn under the third null in the key note |
| ⊢ | vertical with a short bar to the right at mid height | key I; letter |
| ⊣ | horizontal bar to the left of a vertical that rises above it; in the letter often like a 7 with a tick on top, sometimes almost a + | key O; letter (frequent); also the 4th null sign in the key note |
| ⊤ | T | key E; letter |
| ⊥ | inverted T | key A; letter |
| π | bar with two splayed legs | key E; letter |
| ⊸ | horizontal stroke ending in a small circle ("-o") | key E; letter (frequent) |
| ɑ | circle or a-loop with a long horizontal tail to the right ("o-") | key A; letter A2, A6, A8, B6, B12 |
| σ+ | circle with a bar to the right crossed by a vertical ("o+") | key V; letter (frequent) |
| α | alpha / fish: loop with a crossing tail rising right (∝) | key V; letter (frequent) |
| δ | 8 open at the top / ∂ with an ascender curving left | key I; letter |
| ϙ | loop on a straight stem (q-like, stem straight, unlike the curved tail of 9) | key O; letter A5?, A7?, A8, B2, B5, B6, B8, B9 |
| ϕ | single loop with a vertical stroke through it | letter A2, A3, A9, B1, B10, B11 (may be the same as 8|; kept apart) |
| 8| | 8 with a vertical stroke through it | key V; letter B5?, B8? |
| Ꝛ | large curly 2 / r-rotunda with a tail sweeping below the line | key T; letter A7?, A9?, A10, B1, B2, B3?, B5?, B7, B11, B13 |
| 2 | ordinary 2 (also used for 2s whose base runs on as a long flat stroke) | key D; letter |
| □ | small square | letter A1, A6 (not in the key table) |
| Δ | triangle, point up (filled in B1) | key extra column; letter A2, B1 |
| ∇ | triangle, point down | key extra column only |
| ∩ | small arch with a hooked left foot (n-like) | letter A4, B3, B7, B9; 1st null sign in the key note |
| ++ | two joined crosses ("tt" / "#") | letter A3, A5, A7, B3, B8, B11; 2nd null sign in the key note |
| ·50· | "50" written between two dots | letter B4 |
| . | point used as punctuation | letter A2, B8 |

Marks after a token: `¨` two dots above, `´` acute stroke, `˙` one dot, `°` small circle, and **`~`** (added by reader B) for a tilde, macron or wavy stroke above.

## 5. Latin notes under the key table (img6489), sign by sign
Line 1 (two physical lines):
"Duplices in quibus talis apex est . ut 4́ . id est duo dd . 13́ duo ff . & sic de caeteris oı̄s [= omnis] Ziffra / addito tali apice fit duplex ."
- The 4 carries a dot or short stroke above it. The 13 carries an acute stroke above, to the right. "dd" and "ff" are clear double letters; "ff" could also be long-s "ſſ".

Line 2:
"Nulla sive errantes ∩ . ++ . 8 . ⊣ . & quaecunq[ue] Ziffra duplex habent supra se punctum ut 3̈ . 6̈ . 19̈"
- The four signs listed are: an n-like arch (∩), a double cross (++), an 8 with a dot (a heavy ∞ is drawn just below this 8, possibly added later), and a 4-like sign that matches ⊣.
- The examples 3, 6 and 19 each have two dots above.

What I think the notes mean (reading the key only, not applied to anything):
1. "Doubles": any cipher with this apex (acute stroke) above it stands for its letter written twice. The notes' examples are 4́ = "two d's" and 13́ = "two f's"; I report the examples exactly as written. Every cipher becomes a double when the apex is added.
2. "Nulls, or wanderers": the signs ∩, ++, 8 (∞?) and ⊣ mean nothing. So does any cipher that has a double point (two dots) above it, for example 3̈, 6̈, 19̈.

## 6. Doubtful places (line, position counted among cipher tokens of that line, alternatives)
Key:
- K1 col A: the header letter is lost at the torn edge, and the 4th sign ⊥ may have a faint extra stroke to its left.
- K2 col C, row 2: is "b++" one sign, or b with a separate mark?
- K3 extra 20th column header: cursive x / "&" / "et"; doubtful.
- K4 col S, row 1: faint looped v (ʋ); alt v with an ink blot.
- K5 two ink blots in the empty lower parts of columns E and T (not signs).

Letter (positions count cipher tokens only, starting at 1):
- A1 pos 1: ∞ has a small "9r"/"qr" written just above its right half. It may be a correction or an insertion; I left it out of the token stream.
- A1 pos 25: x? alt r. Pos 39: π? at the edge.
- A2 pos 15: y? alt 4. Pos 18: 6°? (6 with a ring above, then 3); alt δ°. Pos 35: 8? alt δ, because an ascender from line A3 crosses it. Pos 38: δ? alt 6 or o; the "~" above it is probably the tail of g in A1.
- A3 pos 1-2: "9? 15?" are a g/9 with a long tail, then a tick plus a small u/s shape. Alternatives: 1/5, or ʋ. Pos 7: v~ has a curved stroke above. Pos 16: x? alt r. Last group [gnā] has a macron over the a; it is in clear script, probably an abbreviation.
- A4 pos 6: e? alt c. "simulantem" has an ink blot on its 6th to 7th letters.
- A5 pos 1: 6¨? alt δ¨ / o¨. Pos 8: ϙ? alt 9. Pos 30: 6¨? is covered by a large ink blot; two dots are visible above it. Pos 33: σ+¨ (o+ with two dots on the o).
- A6 pos 2: "0" plus a cross, read as σ+ (alt o then ⊣). Pos 37: x? alt r.
- A7 pos 3: a heavy m? (alt ∩) that runs straight into the long s of "successisset". The Latin may also read "suscessisset". Pos 12: Ꝛ? is a 2 with an extra hook or s on top; alt "2 5". Pos 19: ⊣? alt +. Pos 21: α? alt "a x" (a loop plus a crossing). Last token: ϙ? alt 9, at the page edge.
- A8 pos 1: 8~? has a tilde-like stroke above it, which might belong to line A7. Last token: ϙ? alt 9 / ϕ, cut by the edge.
- A9 pos 11: x? alt r. Pos 14: ⊣? alt +. Pos 35: δ? (bold) alt b. Pos 36: 2¨? alt ï. Pos 43: K? alt k. Pos 44: Ꝛ? alt 2. The "~" with a loop above "14" near the end is probably the descender of y in A8 (not marked).
- A10 pos 5: y~? The tilde may be the tail of g in A9.
- B1 pos 1: c? is a capital-size C, and "C ϕ m" could alternatively be a Latin word (Cum). Pos 5: 1¨ (an i with two dots). Pos 24 (o~) and 27 (14~): genuine strokes above, with nothing above them in line A10. Pos 28: x? alt r. Pos 34: δ? alt 6. Pos 36: K? alt k. Last token: 2? at the paper edge.
- B2 pos 29: ⊣? alt +. Last group: 9¨? has one or two dots above.
- B3 pos 3: 2~ has a tilde above. Pos 13: 17? looks like 1 followed by a 7/4-like sign with a top hook; alt 14, or "1 ⊣". Pos 22: Ꝛ? alt 2.
- B4 pos 24: 11~ has a wavy stroke above it, possibly from line B3. "·50·" is the digits 5 and 0 between dots; alt "5 o". Last token: e¨? alt c¨.
- B5 pos 2: 8|? is an 8 with a stroke through it above and below; alt 8 or g. Pos 17: Ꝛ? alt 2. Pos 29: 1? is a lone i/1 between 3° and j.
- B8 pos 22: 8|? alt 8 or δ, joined to the preceding 2.
- B10 last token: 1˙? (dotted i) at the paper edge.
- B11 pos 5-6: "1 12" alt "11 2" or "1/12". Pos 13: 8? alt g or 8|.
- B12: the group written "Smrtēm" under a long overline is in a thin, clear-looking script but does not read as a Latin word to me. Transcribed as [Smrtēm?]; alternatively these are cipher signs "5 m ⊢ e m" under an overline.
- B13 pos 2: 9~ is a g/9 with a heavy stroke above. Pos 32: 8? alt δ.
- Throughout: 9 versus ϙ (curved tail versus straight stem), x versus r (small heavy x), and 2 versus Ꝛ (flat base versus a tail sweeping down) are the commonest uncertain distinctions.

Latin read in clear script (as written): videtur nonnihil; Nam cum; vellet; gnā; habet simulantem; promisit ille quidem liberaliter sed; atque idem; nihil; successisset; quo quidā inspirati sunt; Sanc gloriam; gravi; futuris sumptibus; si ita est paratus ut si; Iamque opinione sua; quocunque loco si occasio; tulerit; Ad haec intellexi a nō mali; autoribus; vel; fortasse; crecent (probably "crescent"); retinere; atque Eius; quod cōtemnēdū non est; insignes.
