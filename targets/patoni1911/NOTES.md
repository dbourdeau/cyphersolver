# patoni1911: Francisco I. Madero, Ciudad Juárez, to his brother Emilio, Durango, 2 June 1911

Status: in progress. The telegram is decoded, not read. 1 of 2 cipher words exact; 1 hole.
Found by Tarruck Wheeler (issue #5461, December 2026). Method: key recovered from ciphertext-only.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py) · [page](../../docs/maderotelegrams1911.html)

## The telegram

Biblioteca Nacional de México (UNAM), Archivo Francisco I. Madero, Ms.M/T.1995 c.18. The scans are linked, not copied.

| sheet | sender | place, date | letters | cipher words | from the key | from a clear text | holes | class |
|---|---|---|---|---|---|---|---|---|
| [Ms.M/T.1995 c.18](https://catalogo.iib.unam.mx/F/-/?find_code=SYS&format=999&func=find-b&local_base=bndm&request=000077394) | Francisco I. Madero, to his brother Emilio Madero | Ciudad Juárez, 1911-06-02 | 16 | 2 | 1 | 0 | 1 | decoded, not read |

## The key

Four shifts in turn. To decipher, count forward 2, 3, 1, 4 and over again, on 27 letters: a b c d e f g h i j k l m n ñ o p q r s t u v w x y z. The count starts again at the second word. In key.tsv and in the transcription the figure after a letter is its place in the round (1 to 4). Patoni would be ñxsllf in this key. The sheet has nxskef.

Evidence: By the contributor's report, of 20 million phrases of ten letters only gobernador fits a repeating key of four figures here; none of 200 random strings gives four small shifts in one direction. The second word does not fit the key without changes.

## Test

The telegram is too short for the statistical test of the repository.

## Remarks

The other telegrams of the same issue are in [madero1911](../madero1911/NOTES.md) and [mccarty1911](../mccarty1911/NOTES.md), because they use archive cards that those folders hold.

## Words with a slip

The word, and in brackets what the key gives:

- Ms.M/T.1995 c.18: **Patoni** (oatñgi): the key gives oatñgi

## What was checked

- The key was run over all the signs by script (decode.py --check): the counts are in the table.
- Ms.M/T.1995 c.18: compared with the library's large scan in the review by an AI agent; it agrees.
- A short web search on 30 December 2026 found no print. The printed editions of Madero's letters of 1911 were not seen.
- No person has checked the images or the texts.

## Transcription doubts

- none: typed and legible, apart from the slips, which are on the sheet

## Remaining gaps

- Ms.M/T.1995 c.18: Patoni - blocker: needs-physical-access

## Escalation

- [x] siblings: the other sheets of the issue are in other keys.
- [x] clear-pages: no clear copy found.
- [x] known-keys: not needed: a plain shift gives the words. The cards of the archive in this repository write two letters for one, which these sheets do not.
- [x] print: a short web search only; the printed letters of 1911 were not seen.
- [x] key-rebuild: the key is complete.
- [x] retry: the slips were checked against the scan where it could be opened.

## Credit

Tarruck Wheeler, with Claude (Anthropic) (issue #5461): the find, the copy, the key and the reading. Counts and checks: the review (AI agent). Keys of this kind in Madero's letters of 1910 were found by Roberto R. Narváez; minimumnz read family letters with one ([madero1910](../madero1910/NOTES.md)). The figures 2, 3, 1, 4 are new.
