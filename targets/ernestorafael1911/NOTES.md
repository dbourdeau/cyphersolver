# ernestorafael1911: "Ernesto Rafael" and Francisco I. Madero, May 1911: two telegrams with each letter moved three places (26 letters)

Status: in progress. Both telegrams are decoded, not read. 1 of 18 cipher words exact; 17 holes.
Found by Tarruck Wheeler (issue #5461, December 2026). Method: key recovered from ciphertext-only.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py) · [page](../../docs/maderotelegrams1911.html)

## The telegrams

Biblioteca Nacional de México (UNAM), Archivo Francisco I. Madero, Ms.M/T.1388 c.13 and Ms.M/T.1843 c.17. The scans are linked, not copied.

| sheet | sender | place, date | letters | cipher words | from the key | from a clear text | holes | class |
|---|---|---|---|---|---|---|---|---|
| [Ms.M/T.1388 c.13](https://catalogo.iib.unam.mx/F/-/?find_code=SYS&format=999&func=find-b&local_base=bndm&request=000085199) | “Ernesto Rafael”, to Francisco I. Madero | Monterrey, 1911-05-24 | 83 | 11 | 1 | 0 | 10 | decoded, not read |
| [Ms.M/T.1843 c.17](https://catalogo.iib.unam.mx/F/-/?find_code=SYS&format=999&func=find-b&local_base=bndm&request=000074793) | Francisco I. Madero, to Ernesto Madero | Ciudad Juárez, 1911-05-30 | 49 | 7 | 0 | 0 | 7 | decoded, not read |

## The key

Each letter is replaced by the one three places further on, in an alphabet of 26 letters: a b c d e f g h i j k l ll m n ñ o p q r s t u x y z. To decipher, count back three, and go round at the start. In both telegrams s is written t where the shift gives x, 11 times out of 12 by the contributor's count. An x read as t by the typist would explain it. It counts as a slip each time.

Evidence: By the contributor's report, every shift was tried on 128 alphabets (with and without k, v, w, ñ, ll, ch and rr), and this one fits best. The review ran the key over the signs and got the same words.

## Test

The statistical test of the repository (docs/_validate.py) gives “underdetermined”: -4.668 per letter on 131 signs, 21 different.

## Remarks

The other telegrams of the same issue are in [madero1911](../madero1911/NOTES.md) and [mccarty1911](../mccarty1911/NOTES.md), because they use archive cards that those folders hold.

## Words with a slip

The word, and in brackets what the key gives:

- Ms.M/T.1388 c.13: **gobernador** (fobernador): the key gives fobernador
- Ms.M/T.1388 c.13: **legislatura** (legiqlatura): doubtful sign u/a; the key gives legiqlatura
- Ms.M/T.1388 c.13: **entregar** (entregar): doubtful sign u/a
- Ms.M/T.1388 c.13: **Carranza** (caxmanza): the key gives caxmanza
- Ms.M/T.1388 c.13: **Práxedis** (prage?iq): doubtful signs u/n h/b/k; the key gives prage?iq
- Ms.M/T.1388 c.13: **Peña** (pena): doubtful signs h/? p/y; the key gives pena
- Ms.M/T.1388 c.13: **Carlos** (carloq): doubtful sign r/n; the key gives carloq
- Ms.M/T.1388 c.13: **Viesca** (uieqca): doubtful signs z/a h/?; the key gives uieqca
- Ms.M/T.1388 c.13: **Lobatón** (lobaton): doubtful sign n/m
- Ms.M/T.1388 c.13: **reyista** (reyiqta): doubtful sign u/n; the key gives reyiqta
- Ms.M/T.1843 c.17: **licenciamiento** (licencixzbento): the key gives licencixzbento
- Ms.M/T.1843 c.17: **tropas** (tropxh): the key gives tropxh
- Ms.M/T.1843 c.17: **situar** (qitual): the key gives qitual
- Ms.M/T.1843 c.17: **unos** (unoq): the key gives unoq
- Ms.M/T.1843 c.17: **trescientos** (treqcientoq): the key gives treqcientoq
- Ms.M/T.1843 c.17: **mil** (zil): the key gives zil
- Ms.M/T.1843 c.17: **pesos** (peqoq): the key gives peqoq

## What was checked

- The key was run over all the signs by script (decode.py --check): the counts are in the table.
- Ms.M/T.1388 c.13: compared with the library's large scan in the review by an AI agent; faint: it agrees as far as it can be made out.
- Ms.M/T.1843 c.17: compared with the library's large scan in the review by an AI agent; it agrees.
- A short web search on 30 December 2026 found no print. The printed editions of Madero's letters of 1911 were not seen.
- No person has checked the images or the texts.

## Transcription doubts

- Ms.M/T.1388 c.13 legislatura: doubtful sign u/a; the key gives legiqlatura - read: as in the transcription, not counted; checked: image, decode
- Ms.M/T.1388 c.13 entregar: doubtful sign u/a - read: as in the transcription, not counted; checked: image, decode
- Ms.M/T.1388 c.13 Práxedis: doubtful signs u/n h/b/k; the key gives prage?iq - read: as in the transcription, not counted; checked: image, decode
- Ms.M/T.1388 c.13 Peña: doubtful signs h/? p/y; the key gives pena - read: as in the transcription, not counted; checked: image, decode
- Ms.M/T.1388 c.13 Carlos: doubtful sign r/n; the key gives carloq - read: as in the transcription, not counted; checked: image, decode
- Ms.M/T.1388 c.13 Viesca: doubtful signs z/a h/?; the key gives uieqca - read: as in the transcription, not counted; checked: image, decode
- Ms.M/T.1388 c.13 Lobatón: doubtful sign n/m - read: as in the transcription, not counted; checked: image, decode
- Ms.M/T.1388 c.13 reyista: doubtful sign u/n; the key gives reyiqta - read: as in the transcription, not counted; checked: image, decode

## Remaining gaps

- Ms.M/T.1388 c.13: gobernador, legislatura, entregar, Carranza, Práxedis, Peña, Carlos, Viesca, Lobatón, reyista - blocker: illegible
- Ms.M/T.1843 c.17: licenciamiento, tropas, situar, unos, trescientos, mil, pesos - blocker: needs-physical-access

## Escalation

- [x] siblings: the other sheets of the issue are in other keys.
- [x] clear-pages: no clear copy found.
- [x] known-keys: not needed: a plain shift gives the words. The cards of the archive in this repository write two letters for one, which these sheets do not.
- [x] print: a short web search only; the printed letters of 1911 were not seen.
- [x] key-rebuild: the key is complete.
- [x] retry: the slips were checked against the scan where it could be opened.

## Credit

Tarruck Wheeler, with Claude (Anthropic) (issue #5461): the find, the copy, the key and the reading. Counts and checks: the review (AI agent).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Francisco I. Madero to Ernesto Madero, México, D.F., 30 May 1911](https://www.ww1ciphers.com/m/15295). 100% of the words of his text stand without brackets. Our own key on our own transcription gives 0% letter for letter. State kept.
