<!-- By Andrew Sabo (lessoteric) with Claude, issue #4402, 27 December 2026, CC BY 4.0. Text as posted; paths in it are in the contributor's own repository. -->
# Servien's 1635 cipher (BnF fr. 3758, Louis XIII to Châtillon and Brézé, 30 June 1635): the table

Built 27 Dec 2026 by aligning every cipher passage of ff. 114r-117r (sign transcription in `CIPHER_PASSAGES.txt`)
with the deciphered text printed by Aubery in 1660 (`PRINTED_LETTER.md`). Values marked **sure** occur two or more times
with the same value, or once in a word that leaves no choice. **likely** = one occurrence, fits the print. **?** = doubtful.
"Lasry" = George Lasry's key of 9 Oct 2026 (`targets/louis1635/lasry/report/images/key_1.png` in the crowd repo).

The system is a small nomenclator: homophonic letters (symbols and two-digit numbers), about sixty codewords
(numbers, some marked with dots, a caret or a bar), and clear decoy words ("faire") dropped into the cipher.
Dots and bars matter (6"0 = de but 60 = o) and are the main source of my remaining doubt, because some are faint on the images.

## Letters

| Plain | Signs (my names; see CIPHER_PASSAGES.txt) | Confidence | vs Lasry |
|---|---|---|---|
| a | A^ (Lasry's a), 49, F, E | sure (A^, 49); likely (F, E) | 49 confirmed; F, E new |
| b | 12, 14, 67, L | sure (12, 14); likely (67, L) | 67, L new |
| c | s8_ (looped s with bar or cross; Lasry's c), E (once, "incommoditez"), 19 (once, "Picardie") | sure (s8_); ? (E, 19) | confirmed |
| d | ank (ankh/venus cross; Lasry's d), q (plain q-like), 56, G- (crossed G, once) | sure (ank, 56); likely (q); ? (G-) | 56, q new |
| e | 4, 54, 61, G, 9, 59 | sure (4, 54, 61, G); likely (9, 59) | 4, 54, 61 confirmed; G, 9, 59 new |
| f | fz (struck z; Lasry's f), 94; fz_ (with bar) = ff | sure | 94 new |
| g | q- (crossed q), 40, 55 | sure | 40, q- new; 55 confirmed |
| h | hb (Lasry's h) | sure | confirmed |
| i | # (Lasry's i), e@ (curled e), 37, 96, K, 34 (also y) | sure (#, e@, 37, 96); likely (K) | confirmed; K new. # also written three times for s (slips) |
| l | lk (Lasry's l), 15 | sure | confirmed |
| m | my (underlined y; Lasry's m), 45, 25, R.. (R with two dots), Jm (script J) | sure (my, 45); likely (25, R.., Jm) | new: 25, R.., Jm |
| n | th (crossed o; Lasry's n), 63, A (A-like), 93 | sure (th, 63); likely (A, 93) | new: A, 93 |
| o | ot (o with cross; Lasry's o), 43, 60 (no dots) | sure | 60 new |
| p | w (omega-like; Lasry's p), 91 | sure | confirmed |
| q | eps (epsilon; Lasry's q), e@ once in "cinquante" (?) | likely | confirmed |
| r | bet (beta; Lasry's r), 21, 33, C (c-like) | sure (bet, 21); likely (33, C) | 33, C new |
| s | s8 (looped s; Lasry's s), 70, 13, 19 | sure | 13, 19 new |
| t | lam (lambda; Lasry's t), 99 | sure | confirmed |
| u / v | Tu (T over loop; Lasry's u), 24, 41, ph (phi), Pu (P-like) | sure (Tu, 24, 41, ph); likely (Pu) | ph, Pu new |
| x | 52 | sure | new (Lasry had no x) |
| y | XX (double x; Lasry's y), 47, 34 | sure | confirmed |
| z | z3 (Lasry's z), 10 | sure | confirmed |

## Codewords

| Code | Meaning | Where | Confidence |
|---|---|---|---|
| 8" | au | aussi (twice), autres | sure |
| 13" | aux | f.116r | likely |
| 23 | attaque | f.114v | likely |
| 25 | m (letter) | "mois" f.115r | likely |
| 26 | le Pays-Bas | f.115v | likely |
| 28^ | la Flandre / Flandres | f.114v, f.115v | sure |
| 3"0 | armée | f.114v, f.115r | sure |
| _31 (barred) | (le) Mareschal de Chaulnes | f.115r | likely |
| 3"2 | bien | f.116r, f.117r | sure (= Lasry) |
| 35 | ce | f.116r | likely |
| 48" | car | f.117r | sure (= Lasry) |
| 50 | j'ay | f.115v | likely |
| 58, 58" | comme | f.115r (commencera), f.116r | sure |
| 6"0 | de | many | sure |
| 6"1 | des | many | sure (= Lasry) |
| 62 | du | f.115r (three times) | sure |
| 66 | dessein | f.115r | likely |
| 67" | diversion | f.116r | likely |
| 69 | entre | f.114v, f.115r, f.117r | sure (= Lasry) |
| 70' / 70" | en | f.115r, f.117r | sure (= Lasry) |
| 71 | encore | ff.114r, 114v, 115r, 117r | sure |
| 71 (dotted?) | ennemi | f.114r, f.117r | ? (clash with "encore"; a dot I cannot see, or a slip) |
| 72 | ennemi | f.114v, f.116r | sure |
| 74, 7'4 | et | many | sure (= Lasry) |
| 7"9 | grand | f.114r (twice), f.115v | sure |
| 83" | homme | f.114v | likely |
| 84" | avec | f.115r | likely |
| 86, 89" | je | f.116r | likely |
| 92 | il | f.116r, f.117r | sure (= Lasry) |
| 96 | la | many | sure (= Lasry's dotted 96) |
| 97, 98, 9"8, 99" | le | f.115r, f.115v, f.117r | sure for 98; likely for 97, 99" |
| 100 | les | many | sure (= Lasry) |
| 100 (once) | me | f.114v "Vous me pressez" | ? (probably a dotted variant) |
| _100 (barred) | le Roy d'Hongrie | f.115v | likely |
| 101 | les | f.114r, f.114v, f.115r, f.115v | sure |
| 102 | leur | f.114r | likely |
| 112 | mais | f.116r | likely |
| 119" | mon | f.117r | sure (= Lasry) |
| 125 | n'e(st) | f.116r | ? |
| 128 | nous | f.115r | likely |
| _128 (barred) | le Prince d'Orange | f.115r (twice), f.117r | sure (= Lasry) |
| 132 | nouvelle(s) | f.114v, f.116r | sure |
| 141 | par | f.114v (twice), f.116r | sure |
| 144" | pas | f.116r (twice) | sure |
| 147 | pays | f.114v | likely |
| 160 | point | f.116r | likely |
| 163 | pour | f.114v (twice), f.115r | sure |
| 167 | que | many | sure |
| 168 | qui (also qu' + il with lk) | many | sure |
| 169 | quel (169 167 = quelque) | f.114r (twice), f.115r | sure |
| 170" | qu'elle | f.115r | likely |
| 177 | saison | f.114r | likely |
| 178 | sans | f.114r | likely |
| 179" | se (in "seurement") | f.117r | likely |
| 180 | s'es(t) | f.115v | ? |
| 181 | secours | f.115v | likely |
| 198 | si | f.115v | likely |
| 199 | s'il (199 10 = s'ilz) | f.114r | likely |
| 201 | tant | f.114v | likely |
| 206 | temps | f.114r (twice) | sure |
| 212 | tout | f.114r | likely |
| 218, 2"18 | un | f.115r, f.115v | likely |
| 219 | une | f.114v, f.115r | sure |
| 2'2'0 | voiture | f.117r | sure (= Lasry) |
| 4r^ | le Palatinat | f.115v | ? |
| 4r? | le Rhin | f.115v | ? |
| faire (in clear) | null (decoy) | f.114r twice | sure |

## Where I differ from Lasry's key
- 100 = les, confirmed. 74 = et, confirmed. 70' = en, confirmed. 61" = des, confirmed. 69 = entre, confirmed.
- 92 = il, confirmed. 98 = le, confirmed. 220 = voiture, 48 = car, 32 = bien, 119 = mon, _128 = Prince d'Orange: confirmed.
- 96 plain also serves as the letter i (Lasry had this).
- New: about 45 codewords and 20 letter signs above. The x (52) and the second m, n and r signs were missing.
