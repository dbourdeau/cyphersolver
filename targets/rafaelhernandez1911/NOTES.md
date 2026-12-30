# rafaelhernandez1911: Francisco I. Madero, Ciudad Juárez, to Rafael L. Hernández, Minister of Justice, 28 May 1911

Status: read in part. 15 of 23 cipher words exact; 8 holes.
Found by Tarruck Wheeler (issue #5461, December 2026). Method: key recovered from ciphertext-only.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py) · [page](../../docs/maderotelegrams1911.html)

## The telegram

Biblioteca Nacional de México (UNAM), Archivo Francisco I. Madero, Ms.M/T.1709 c.16. The scans are linked, not copied.

| sheet | sender | place, date | letters | cipher words | from the key | from a clear text | holes | class |
|---|---|---|---|---|---|---|---|---|
| [Ms.M/T.1709 c.16](https://catalogo.iib.unam.mx/F/-/?find_code=SYS&format=999&func=find-b&local_base=bndm&request=000075762) | Francisco I. Madero, to Rafael L. Hernández | Ciudad Juárez, 1911-05-28 | 146 | 23 | 15 | 0 | 8 | read in part |

## The key

Each letter is replaced by the one four places further on, in an alphabet of 27 letters: a b c d e f g h i j k l ll m n ñ o p q r s t u v x y z. To decipher, count back four, and go round at the start. Seven times r is written ñ, that is, counted back by four and not forward. It counts as a slip each time.

Evidence: By the contributor's report, every shift was tried on 128 alphabets (with and without k, v, w, ñ, ll, ch and rr), and this one fits best. The review ran the key over the signs and got the same words.

## Test

The statistical test of the repository (docs/_validate.py) passes: -2.955 per letter on 146 signs.

## Remarks

The other telegrams of the same issue are in [madero1911](../madero1911/NOTES.md) and [mccarty1911](../mccarty1911/NOTES.md), because they use archive cards that those folders hold.

## Words with a slip

The word, and in brackets what the key gives:

- Ms.M/T.1709 c.16: **Galán** (gakan): the key gives gakan
- Ms.M/T.1709 c.16: **sobornar** (sobornal): the key gives sobornal
- Ms.M/T.1709 c.16: **importantes** (impoltantes): the key gives impoltantes
- Ms.M/T.1709 c.16: **arrestado** (allestado): the key gives allestado
- Ms.M/T.1709 c.16: **Monterrey** (montelley): the key gives montelley
- Ms.M/T.1709 c.16: **adversas** (advelsas): the key gives advelsas
- Ms.M/T.1709 c.16: **Garza** (grza): the key gives grza
- Ms.M/T.1709 c.16: **Galán** (gakan): the key gives gakan

## What was checked

- The key was run over all the signs by script (decode.py --check): the counts are in the table.
- Ms.M/T.1709 c.16: compared with the library's large scan in the review by an AI agent; it agrees.
- A short web search on 30 December 2026 found no print. The printed editions of Madero's letters of 1911 were not seen.
- No person has checked the images or the texts.

## Transcription doubts

- none: typed and legible, apart from the slips, which are on the sheet

## Remaining gaps

- Ms.M/T.1709 c.16: Galán, sobornar, importantes, arrestado, Monterrey, adversas, Garza, Galán - blocker: needs-physical-access

## Escalation

- [x] siblings: the other sheets of the issue are in other keys.
- [x] clear-pages: no clear copy found.
- [x] known-keys: not needed: a plain shift gives the words. The cards of the archive in this repository write two letters for one, which these sheets do not.
- [x] print: a short web search only; the printed letters of 1911 were not seen.
- [x] key-rebuild: the key is complete.
- [x] retry: the slips were checked against the scan where it could be opened.

## Credit

Tarruck Wheeler, with Claude (Anthropic) (issue #5461): the find, the copy, the key and the reading. Counts and checks: the review (AI agent).
