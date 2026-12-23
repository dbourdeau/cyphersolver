# michelozzi1490: the cipher of Lorenzo de' Medici's letters to Niccolò Michelozzi in Rome, 1489-90

Status: no write-up. Key taken from the glosses of the time; already deciphered in the period.

## Documents
Florence, Biblioteca nazionale centrale, Ginori Conti 29.132 (Teca idr BNCF0003827727): cc. 2r (7 December 1489, lead 2212), 16r (25 December 1489, lead 11360), 25r (end of December 1489, lead 11361), 31r (11 January 1490, lead 11362), 39r (February 1490, lead 11364). The cipher runs carry an interlinear decipherment of the time. *Lettere* XVI (ed. Böninger, 2011) covers these months and probably prints them; the volume was not consulted. Nothing here is a new text.

## Key
`key.tsv`: 42 signs, from the glossed runs of cc. 25r, 31r and 39r. Letters with homophones (a, d, e, i, o, s ...), doubled letters (bb, cc, ff, ll, pp, ss) and a few words (che, per, di, io, il papa, il re). The bar with a dot below is c, the bar with a dot above is n: the two are easy to confuse.

## Test
Key frozen (`verification/key-frozen.tsv`, SHA-256 d982b4f3...), then the upper half of c. 2r, which had not been used, was transcribed by a second model reader without the key. Letters decoded against the gloss (difflib ratio): **0.849**; 2,000 permuted keys: mean 0.240, best 0.332 (z = 22.9). Bars set before: 0.70, above every control, z >= 4.

Limits: hashes are local. The gloss was read by the person who built the key (a model), before opening the transcription but with the cipher line in view. The planned test leaf, c. 41r, turned out to hold no cipher, and c. 2r replaced it by a hashed addendum written before any alignment. After the test one value was changed: 40 is the King, as cc. 2r and 16r gloss it, not "altre".

## Other uses
- `targets/dacolle1491`: the same signs, with some more; see that folder.
- `targets/michelozzi1483` (ASF MAP LI 269, 1483): tested on the repository transcription under a third frozen protocol. **Failed**: coverage 0.867, z = 0.94, 352 of 2,000 controls score higher. The glosses "castellani" and "acquisto" of no. 275 do fit this key in part (c = a, L = s, m = e, 11 = a; a = q, 0 = s), so a fresh transcription that separates the two dotted bars may be worth a try.

## Corrections to leads
- 11365 (c. 41r): the leaf is clear text, with no cipher; it repeats matter of c. 39r in clear. c. 41v was not checked for cipher.
- 11363 (c. 37r, 17 February 1490): glossed too, but in a different sign set. Not transcribed.

## Remaining gaps
- c. 37r, a second glossed cipher - blocker: not-attempted.
- Lower half of c. 2r, cc. 2v-3v, 16v-18r, 25v, 31v, 39v and Ginori Conti 29.136 - blocker: not-attempted.
- *Lettere* XVI not consulted - blocker: workable.
- The library's terms for its images were not found; no image is included.
