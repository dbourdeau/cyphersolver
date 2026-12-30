# villarreal1911: Monterrey to Francisco I. Madero, 27 and 28 May 1911: two telegrams with each letter moved three places (25 letters)

Status: read (rule for short texts). 27 of 31 cipher words exact; 4 holes.
Found by Tarruck Wheeler (issue #5461, December 2026). Method: key recovered from ciphertext-only.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py) · [page](../../docs/maderotelegrams1911.html)

## The telegrams

Biblioteca Nacional de México (UNAM), Archivo Francisco I. Madero, Ms.M/T.1604 c.15 and Ms.M/T.1736 c.16. The scans are linked, not copied.

| sheet | sender | place, date | letters | cipher words | from the key | from a clear text | holes | class |
|---|---|---|---|---|---|---|---|---|
| [Ms.M/T.1604 c.15](https://catalogo.iib.unam.mx/F/-/?find_code=SYS&format=999&func=find-b&local_base=bndm&request=000076052) | Evaristo, Salvador, Marcos and Domingo Madero, to Francisco I. Madero | Monterrey, 1911-05-27 | 106 | 17 | 15 | 0 | 2 | read |
| [Ms.M/T.1736 c.16](https://catalogo.iib.unam.mx/F/-/?find_code=SYS&format=999&func=find-b&local_base=bndm&request=000077170) | V. L. Villarreal, to Francisco I. Madero | Monterrey, 1911-05-28 | 62 | 14 | 12 | 0 | 2 | read |

## The key

Each letter is replaced by the one three places further on, in an alphabet of 25 letters: a b c d e f g h i j k l m n o p q r s t u v x y z. To decipher, count back three, and go round at the start.

Evidence: By the contributor's report, every shift was tried on 128 alphabets (with and without k, v, w, ñ, ll, ch and rr), and this one fits best. The review ran the key over the signs and got the same words.

## Test

The statistical test of the repository (docs/_validate.py) passes: -2.63 per letter on 168 signs.

## Remarks

The other telegrams of the same issue are in [madero1911](../madero1911/NOTES.md) and [mccarty1911](../mccarty1911/NOTES.md), because they use archive cards that those folders hold.

## Words with a slip

The word, and in brackets what the key gives:

- Ms.M/T.1604 c.15: **zona** (bona): the key gives bona
- Ms.M/T.1604 c.15: **acepte** (acepte): doubtful sign h/n
- Ms.M/T.1736 c.16: **González** (gonrxalez): the key gives gonrxalez
- Ms.M/T.1736 c.16: **creo** (qreo): the key gives qreo

## What was checked

- The key was run over all the signs by script (decode.py --check): the counts are in the table.
- Ms.M/T.1604 c.15: compared with the library's large scan in the review by an AI agent; it agrees.
- Ms.M/T.1736 c.16: compared with the library's large scan in the review by an AI agent; it agrees.
- A short web search on 30 December 2026 found no print. The printed editions of Madero's letters of 1911 were not seen.
- No person has checked the images or the texts.

## Transcription doubts

- Ms.M/T.1604 c.15 acepte: doubtful sign h/n - read: as in the transcription, not counted; checked: image, decode

## Remaining gaps

- Ms.M/T.1604 c.15: zona, acepte - blocker: needs-physical-access
- Ms.M/T.1736 c.16: González, creo - blocker: needs-physical-access

## Escalation

- [x] siblings: the other sheets of the issue are in other keys.
- [x] clear-pages: no clear copy found.
- [x] known-keys: not needed: a plain shift gives the words. The cards of the archive in this repository write two letters for one, which these sheets do not.
- [x] print: a short web search only; the printed letters of 1911 were not seen.
- [x] key-rebuild: the key is complete.
- [x] retry: the slips were checked against the scan where it could be opened.

## Credit

Tarruck Wheeler, with Claude (Anthropic) (issue #5461): the find, the copy, the key and the reading. Counts and checks: the review (AI agent).
