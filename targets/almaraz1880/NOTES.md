# almaraz1880: José M. Almaraz, Mexican consul at Rio Grande City, Texas, to the Secretary of War, 2 June 1880

Status: already solved. The War Ministry deciphered the telegram, and the clear copy is in the same file. This folder adds the key and the copies.
Found by tox5tox5 (issue #4569, 27 December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11687 p. 34](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11687.pdf#page=34) | José M. Almaraz, consul | Rio Grande City, Texas, 1880-06-02 | 11687 p. 33 | 342 | 77 | 76 | 1 | 0 |

## The key

The units figure gives the letter within a row, the tens figure one of three rows. A dash is a cell that does not occur.

| tens \ units | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| **1, 3, 5** | - | a | b | c | d | e | f | g | h | i |
| **2, 4, 6** | - | - | l | - | m | n | - | o | p | q |
| **7, 8, 9** | - | r | s | t | u | - | - | y | z | - |

The letters run in the order of the alphabet. The units are those of [aguirre1880](../aguirre1880/NOTES.md) and [valle1880](../valle1880/NOTES.md); the tens figures of the rows are others. *z* rests on one sign (98); 78 and 88 do not occur.

## Test

341 of the 342 numbers agree; the last one of *concha* gives *o*. By the contributor, the values of the first half give 165 right, 0 wrong and 6 not covered in the second; the other way 156, 1 and 14.

The statistical test of the repository (`_validate.py`) passes: the reading scores -1.861 per letter, the best key fitted to the shuffled numbers -3.223.

## The answer

By the contributor, the letter went by post and came on 21 June 1880. The ministry thanked the consul on 23 June and asked for more news (11687 p. 35). *de* before *ringgold* is not in the cipher.

## Words with a slip

The word, and in brackets what the key gives:

- 11687 p. 34: *concha* (concho)

## What was checked

- The key was run over all 342 signs by script: 76 of 77 cipher words come out whole, 1 have a slip that the clear copy settles, 0 are not settled.
- The copies were not compared with the scans in the review: Memórica México refused our request (403). By the contributor, every number was compared with the image a second time by the same reader. No person has checked the images or the texts.
- Not searched: the printed literature, DECODE.

## Transcription doubts

- none: the contributor marked no sign as doubtful in this group.

## Remaining gaps

- none

## Escalation

- [x] siblings: the contributor went through the file; no other item in this key was found.
- [x] clear-pages: used.
- [x] known-keys: compared by script with 1757 key files of the repository; none fits.
- [x] print: not searched.
- [x] key-rebuild: the empty cells do not occur.
- [x] retry: the contributor looked at the slips again.

## Credit

tox5tox5, with Claude Opus 5.6 (issue #4569, CC BY 4.0): the telegram, the copies, the key and the Spanish readings. English texts and counts: the review (AI agent).
