# aguilar1911: J. M. Aguilar, Monterrey, to Francisco I. Madero, 1 June 1911

Status: in progress. The telegram is decoded, not read. 0 of 7 cipher words exact; 7 holes.
Found by Tarruck Wheeler (issue #5461, December 2026). Method: key recovered from ciphertext-only.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py) · [page](../../docs/maderotelegrams1911.html)

## The telegram

Biblioteca Nacional de México (UNAM), Archivo Francisco I. Madero, Ms.M/T.1921 c.18. The scans are linked, not copied.

| sheet | sender | place, date | letters | cipher words | from the key | from a clear text | holes | class |
|---|---|---|---|---|---|---|---|---|
| [Ms.M/T.1921 c.18](https://catalogo.iib.unam.mx/F/-/?find_code=SYS&format=999&func=find-b&local_base=bndm&request=000077204) | J. M. Aguilar, to Francisco I. Madero | Monterrey, 1911-06-01 | 69 | 7 | 0 | 0 | 7 | decoded, not read |

## The key

Each letter is replaced by the one four places further on, in an alphabet of 26 letters: a b c d e f g h i j k l m n ñ o p q r s t u v x y z. To decipher, count back four, and go round at the start. Every cipher word has at least one slip or doubtful sign.

Evidence: By the contributor's report, every shift was tried on 128 alphabets (with and without k, v, w, ñ, ll, ch and rr), and this one fits best. The review ran the key over the signs and got the same words.

## Test

The telegram is too short for the statistical test of the repository.

## Remarks

The other telegrams of the same issue are in [madero1911](../madero1911/NOTES.md) and [mccarty1911](../mccarty1911/NOTES.md), because they use archive cards that those folders hold.

## Words with a slip

The word, and in brackets what the key gives:

- Ms.M/T.1921 c.18: **Gobernador** (gobernqador): the key gives gobernqador
- Ms.M/T.1921 c.18: **alcalde** (ñlcalde): doubtful sign e/a; the key gives ñlcalde
- Ms.M/T.1921 c.18: **manifestación** (manjfzstacjhn): doubtful signs n/? x/r g/? N/K o/q; the key gives manjfzstacjhn
- Ms.M/T.1921 c.18: **maderista** (maderista): doubtful signs M/H x/n
- Ms.M/T.1921 c.18: **diputados** (diputados): doubtful sign E/M
- Ms.M/T.1921 c.18: **corralistas** (chjjalastas): the key gives chjjalastas
- Ms.M/T.1921 c.18: **exaltados** (vxaltados): doubtful signs b/h E/M h/i; the key gives vxaltados

## What was checked

- The key was run over all the signs by script (decode.py --check): the counts are in the table.
- Ms.M/T.1921 c.18: compared with the library's large scan in the review by an AI agent; faint: it agrees as far as it can be made out.
- A short web search on 30 December 2026 found no print. The printed editions of Madero's letters of 1911 were not seen.
- No person has checked the images or the texts.

## Transcription doubts

- Ms.M/T.1921 c.18 alcalde: doubtful sign e/a; the key gives ñlcalde - read: as in the transcription, not counted; checked: image, decode
- Ms.M/T.1921 c.18 manifestación: doubtful signs n/? x/r g/? N/K o/q; the key gives manjfzstacjhn - read: as in the transcription, not counted; checked: image, decode
- Ms.M/T.1921 c.18 maderista: doubtful signs M/H x/n - read: as in the transcription, not counted; checked: image, decode
- Ms.M/T.1921 c.18 diputados: doubtful sign E/M - read: as in the transcription, not counted; checked: image, decode
- Ms.M/T.1921 c.18 exaltados: doubtful signs b/h E/M h/i; the key gives vxaltados - read: as in the transcription, not counted; checked: image, decode

## Remaining gaps

- Ms.M/T.1921 c.18: Gobernador, alcalde, manifestación, maderista, diputados, corralistas, exaltados - blocker: illegible

## Escalation

- [x] siblings: the other sheets of the issue are in other keys.
- [x] clear-pages: no clear copy found.
- [x] known-keys: not needed: a plain shift gives the words. The cards of the archive in this repository write two letters for one, which these sheets do not.
- [x] print: a short web search only; the printed letters of 1911 were not seen.
- [x] key-rebuild: the key is complete.
- [x] retry: the slips were checked against the scan where it could be opened.

## Credit

Tarruck Wheeler, with Claude (Anthropic) (issue #5461): the find, the copy, the key and the reading. Counts and checks: the review (AI agent).
