# reyes1886: seven 1885 cipher/translation pairs (CEHM-Carso, Fondo DLI)

DLI.3.405.1, 417.1, 432.1, 458.1, 461.1, 464.1, 472.1, 27 Nov to 3 Dec 1885 (417.1: 28 Nov), Mexico City to Reyes,
each with a contemporary translation on the same record. These are glossed texts: the content was already written
out in 1885. What they give is key evidence. Scans: `https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/3/<n>/1/`
(rights reserved by CEHM; no image is in git; `images.sha256` pins the files read).

## Method
`CRITERION.md` (hashed in `CRITERION.sha256` before any group was transcribed or aligned), `align.py`, `result.txt`.

    python3 -I -B align.py ../key_frozen.tsv cipher_405.txt plain_405.txt cipher_472.txt plain_472.txt \
      cipher_432.txt plain_432.txt cipher_417.txt plain_417.txt cipher_461.txt plain_461.txt \
      cipher_464.txt plain_464.txt cipher_458.txt plain_458.txt

`key_frozen.tsv` (built from DLI.3.524.1 only) agrees with the translations on 918 of 943 sure occurrences (0.973).
200 keys with the letters permuted reach 0.450 at best.
This is a conditional agreement, not the accuracy of the key over these telegrams: an occurrence is "sure" only when at
least 4 of its 6 neighbours already agree with the translation (`CRITERION.md`), so stretches where the key or the
alignment fails are left out. The seven pieces have 1,103 groups in all.

Not blind: page images of cipher and translation were read by the same reader, who knew the context values of
`../NOTES.md`; one transcription pass, no second reader. `align.py` spells out Ud, qe, pa (decided after the
criterion was hashed, before the first run). The five short pieces were added after the first two had been measured
("as budget allows" in the criterion).

## Groups absent from the key (`key_siblings.tsv` holds the confirmed ones)
- Confirmed (two or more sure occurrences, one value): 20 p, 23 n, 24 m, 28 l, 29 q, 38 l, 40 g, 44 d, 75 y,
  85 f, 86 c, 88 b, 94 u, 98 s. Several of these values were already noted in `../NOTES.md` from DLI.3.416.1 and
  DLI.4.631.1 (23, 24, 28; issue #608: 38, 86, 98 as z).
- Conflict: 12 (ch twice, e once: in 461 "12" stands where "en" needs an e, one digit from 13); 41 (h, o);
  58 (s 12, z 1, a 1).
- Seen once: 27 j, 34 o, 39 q, 46 c, 51 v, 53 v, 66 l, 93 e. (`../NOTES.md` reports 27 = o in DLI.4.631.1.)
- 82: not met.

## The five context values of DLI.4.634.1
| group | context value | here |
|---|---|---|
| 12 | ch | conflict by the criterion (ch 2, e 1) |
| 20 | p | confirmed p |
| 40 | j | **g**, three times (infringio, digan, Garcia): the word of 634.1 is then "viage", the period spelling |
| 53 | v | v once (reservado, 432) |
| 82 | ch | not met |

No count, grade or review field of reyes1886 is changed here.
