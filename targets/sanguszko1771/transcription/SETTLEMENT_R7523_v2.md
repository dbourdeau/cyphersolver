# R7523: image re-check of the hole words and settlement v2 (19 Dec 2026)

Reader: the main agent of the 19 Dec 2026 session (an AI agent), on the full-resolution DECODE image of folio 153
(file `IMG_R7523_I33986_P1.jpg`, 2541 x 3315 px, fetched from de-crypt.org the same day; not shipped). Crops at 2x to 7x,
some with the black ink of the decipherment of the time masked out so that only the grey cipher ink shows. This reader
knew the period decipherment and the v1 reading, so the changes below are not blind; where a blind note by transcriber
B (`n2_classes_B.tsv`, made before any key) supports a change, it is said. Token indices are those of
`transcription_R7523_B.txt` (every token, carets and `?` included), as in `scripts/make_settled_v2.py`.

## New sign classes

- **[n2P], printed-4 form = g.** A large 4 whose diagonal meets the cross-bar without closing a small triangle at the
  top, with a long stem that runs below the line (the closed 4, i, sits on the line). B's blind shape notes call four
  4-shapes "printed-4 form" and no others: C07 1, C07 19, C10 30, C11 23. These are the g of *granicy*, *Gdańsk*,
  *gdzie* and *mogę*. The fifth g, in *Zamoyskiego* (C08 23), was transcribed by B as the Ш-sign (l); on the image it
  is the same big open 4 with a long dark stem below the line (compared side by side with C07 1 and C11 23), and is
  settled {[n2P]/[n19]}. The key (v2) aligns the class with g 5 times out of 5.
- **[n2K], long diagonal with a hooked cross-stroke = a.** B left both 4-shapes of this form unclassed ("faint
  diagonal with crossing stroke", C01 43; "long diagonal with short hooked cross-stroke; no clear top", C03 37). They
  are neither the closed nor the open 4: a long stroke from upper right to lower left, knotted in the middle, with a
  caret over the second. Both stand where the decipherment has a (*sta-*, *zas*). Two occurrences.
- **[n26], wide box with an inner stroke = ż.** In *że* (C03 7 and C11 36) the sign is the wide empty rectangle of z
  with a diagonal or hooked stroke inside, not the square divided box of s (日) that B wrote. B gave [n26] as its second
  choice in C11. Two occurrences, both in *że*.

## Single tokens settled

| line, token | v1 | v2 | what the image shows |
|---|---|---|---|
| C01 2 | {[n2L]/L} | [n20] | the h-shape of y, as C08 2 (*wyraźnie*) and C12 29 |
| C02 29 | {I/F} | [n8] | zeta: faint upper stroke under the black y of the decipherment, dark descender below the line |
| C03 16 | s | (deleted) | the hook with an end dot is the right half of the delta-loop h at token 15 (compare the h of *cudzych*, C01) |
| C03 32 | Q | {[n1]/Q} | a tall narrow slanted loop with a small head, as the w two signs before it; no round bowl or curled tail of the 9 |
| C07 8 | 3 | {[n8]/3} | zeta: one diagonal upstroke, one hump, long descender; not a two-bowl 3 (*granicy*, not *granico*) |
| C09 26 | {O/[n24]} | {[n6]/O} | an oval split by a dark retouched vertical: the outline of the infinity sign (d), as the retouched d of *wyiazd* (C01 6) |
| C12 29 | L | [n20] | the h-shape of y (*y części*) |
| C13 8 | [n2] | [n2C] | a closed 4 (i) under the grey smear (*przybycie*) |

## Reading corrections (no change to the signs)

- C05: the cipher has *czynic et cela*, not *czynic c'est cela*: the letters are m a i a c z y n i c e t c e l a. The
  sign [n23] after *cela* (B: a short raised stroke with a dot above) stands where no letter is wanted and is taken as
  punctuation.
- C10: the zeta before *gdzie* is the word *y* (and); the decipherment of the time has "i gdz ie".
- C07: [n22] after *wro* is a colon, the writer's abbreviation mark; the clear text at the foot of the page has the
  same "do Wro: albo Krolewca". [n22] in C04 (after *trzeba*) and C13 (after *odmieni*) is also punctuation.
- C05: *suiwant* and *wieux* are the cipher's own spelling (w for French v), as *wous* in C09. The decipherment of the
  time has "aieux" here; the cipher's first sign is the tall loop (w), so the cipher reads *vieux*.

## Looked at and left as they were

- C01 33, ß (ł in *ułożyć*?): one occurrence; the decipherment of the time writes a T-like letter over it. No value.
- C03 2-4: the blot covers the cipher and the decipherment alike (*bardziej*).
- C11 22: a clear 5 (a) where *mogę* needs o: the writer's own slip. C11 24, T (ę?): one occurrence.
- C12 33-36 (*części*): after the divided box a closed 4 retouched in dark ink, then the Z/7 sign [n27] (one
  occurrence), then a closed 4.
- C05 33, the centred-stem 9 (x): one occurrence.
- C13 after *odmieni*: a dot, then the ß-like sign with a z-stroke over it (B's last cipher sign, {[n15]/Z}), then the
  clear text "ieżeli by mi przyszło". The decipherer of the time wrote nothing over it, and its ink is not clearly
  told from the clear text's; whether it is a cipher sign is not settled. It is counted as one unread word.
