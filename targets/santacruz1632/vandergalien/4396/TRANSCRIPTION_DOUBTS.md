# D.75 (catalogue 4396): transcription doubts

State at the freeze of `transcription.txt` (round 1). Format: sign (where) - read; checked; evidence. Later rounds add
their verdicts at the end and never change the lines above.

How the transcription was made. One reader (Claude), from line strips of the PARES frames enlarged 3x, then a second
look at every doubtful sign at 5x to 8x. The reader had built key B and saw sense while transcribing, so this is not a
transcription blind to the key. No second independent transcription exists yet; the cross-provider check should make
one. PARES serves these frames about 1,100 px wide; a line of cipher is about 22 px high.

## Signs still doubtful at the freeze

- `?9` (p1.01, last sign) - read 9; checked: image at 5x; the sign has the short straight tail of the figure 9, but
  this hand's g (= n) differs from it only by a longer looped tail.
- `?sit` (p1.05 and its repetition p1.07; p1.12 last group but one) - read sit; checked: image at 5x and 6x; the
  group has s, one or two minims and t; sit and sut cannot be told apart by the minims at this size. p1.03 has a clear
  `sut` (three minims) for comparison.
- `?nul` (p2.04) - read nul; checked: image at 5x; first letter is this hand's n/v with a hook to the right, then u
  and a tall l. Could be vul or rul.
- `?e` (p3.02, last sign) - read e; checked: image at 3x; an e with a tail drawn out to the right at the line end. The
  sign `E` (= b) has its tail under the letter; here the tail leaves to the right like a line filler.
- `?16` (p3.04, first of two) - read 16; checked: image at 8x; the 6 is open at the top and has a dot under it; the
  second 16 of the line is plain.

## Signs settled on the second look

- `tay` (p1.02): t, a and y are distinct at 5x.
- `y` after ob (p1.03): a y whose first stroke is curled; the same form recurs for y = s.
- `lix` (p1.04, p2.01): l, a dotless i and x; the same group in both places.
- `h` (p1.05, p1.07): a plain h standing alone; not in key v1.
- `aim yo` (p1.12): first read "aim g o"; at 5x the letter after aim has the tail of y, so the group is yo.
- `y_` (p2.01): the y carries a separate stroke under it, as y_ in D.76.
- `ic` (p2.08, p3.12): dotless i and c; first read ec.
- `ab` (p2.10): first read with a small 4 above it; the 4 stands between the lines over `ex` of p2.11.
- `uit'` (p3.09): u, i, t and the stroke-between-points mark.
- `8bar` (p1.05, p1.06, p1.13, p2.01): a figure 8 crossed by a horizontal bar; a sign not in key v1.

## Marks written above signs

- `^h4`, `^TRI` (p1.06, p1.14, p2.02, p2.03 twice, p2.06, p2.14, p2.17, p2.20, p3.09): a null sign above a group; in
  the training letters this cancels the group.
- `^4` (p1.12 ip, p2.03 n4, p2.08 16, p2.11 ex): a small figure like a 4 with a bar, above a group. Same mark as over
  DEL in D.66 line 4, where the decipherment D.67 has "veen" for v, e, n: the group under the mark is read twice.
- `^PSI` (p1.08 ep, p1.10 e): a small trident. Not seen in the training letters; function unknown.
- `^"` (p2.14 over 2, p3.10 over he): two short strokes. Not seen in the training letters; function unknown.

## Copying errors of the clerk, kept as written

- p1.05 to p1.07: the run `set 8bar 92 xuf 43 DEL 47 e xel m 47 am 11 ob y 16 p 12 sit h ab 11 ob AE 17` is
  written twice (set at the end of p1.04, then p1.05; again from set in p1.06 to 17 in p1.07). The second copy
  begins after an h4 written above the 17 that ends the first.

## Signs new in this letter (not in key v1)

Numbers: 7, 13, 14, 19, 103, 113, 123, 130, 134, 142, 164, 190, 191, 192, 194', 205, 119'. Letter groups: h, c is
known; sut, tay, tay:, moy, som, sim, sam:, fan', Jug', fof, ost, sil, bol, Lux, Luc, lix, nul, fus, Lil_, tac, Lam,
Lin, Lin:, faz, may, uit', aim, pat, ic, nE, pE. Graphic: 8bar, PI (a square open at the bottom).

## Round 2 verdicts (added 2026-12-08, after the first decode; lines above are unchanged)

The round-1 state of this file is in commit 75b60cfb7. Every doubtful sign and every place where the first decode
broke was enlarged 6x (`work/ztok.py`); ROUNDS.md lists the 23 sign differences that followed.

- `?9` (p1.01): settled, 9. Closed loop, short straight tail.
- `?sit` (p1.05, p1.07, p1.12) and the group read `set` at p2.18: settled, sit. One minim; `sut` (p1.03, p2.20) has
  two joined minims.
- `?e` (p3.02): settled, e.
- `?nul` (p2.04): still doubtful. First letter n, v or r; the code has no value either way.
- `?16` (p3.04): still doubtful (16 or ib). The word it belongs to is emended and not counted.
- `?e` (p2.16): new doubt. Read TH in round 1; the bar does not leave the body as it does in TH. e gives gra-n-des.
- `?16 ?4` (p1.19): new doubt. Read as the code 164 in round 1. The 4 stands a little apart; read as two signs
  because the result is y a-b-ri-gu-e. The decree printed by Aldea Vaquero (PRIOR_ART.md) has "y abrigue al
  Monsieur", which was found afterwards. The two words are not counted.
- `?pox^h4` (p2.03): doubtful and cancelled; no effect on the text.
- `fer^CAR` (p2.17, p2.20): the mark is an open caret, not the null triangle. Its function is not attested; the
  text needs the word (d-el Imperio; y el de Aytona). The two words are not counted.
- `^PSI` (p1.08, p1.10): read as a second doubling mark (se se-r-vi-ra; campa-n-n-a). Galende Díaz 1994 describes
  two signs for doubling ("duplices") in a general cipher of Philip IV of the same family. Inferred; not counted.
- `S` (p2.17): a tall long s, new sign; l by the sense (de-l bien). Not counted.
- `nE`, `pE` (p2.08, p1.11): n or p, then e, then a large open C joined to them. One code each.
- `2^"` (p2.14): the figure 2 under two short strokes, in "de las .. casas": the number two. Inferred; not counted.

Not done: a second, independent transcription. The reader knew the key and the sense.

## Round 3 (added 2026-12-08, after D.80 was read)

- `Lil_` (p2.08) renamed `Al_`: the same underlined group as D.80 c9 `Al_:`; the first letter is like an A or a U, not
  a tall l and an i. No effect on the count.
- `uit'` (p3.09): D.80 c8 has the same group with a colon. Its middle letter has no dot in either hand, so uit, urt
  and ust are all possible names; the name uit is kept in both letters.
