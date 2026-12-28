# trias1879: Governor Ángel Trías, Chihuahua, to the Minister of War, 20 January and 12 August 1879

Status: already solved. The War Ministry deciphered the telegrams, and the clear copies are in the same files. This folder adds the key and the copies.
Found by tox5tox5 (issue #4553, 27 December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11665 p. 49](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11665.pdf#page=49) | Gov. A. Trías | Chihuahua, 1879-01-20 | 11665 p. 51 | 190 | 39 | 29 | 9 | 1 |
| [11665 p. 82](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11665.pdf#page=82) | Gov. A. Trías | Chihuahua, 1879-08-12 | 11665 p. 83 | 54 | 9 | 6 | 3 | 0 |
| all | | | | 244 | 48 | 35 | 12 | 1 |

## The key

The units figure gives the letter within a row, the tens figure one of three rows. A dash is a cell that does not occur.

| tens \ units | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| **7, 8, 9** | d | e | f | - | c | - | i | g | a | - |
| **2, 4, 5** | m | n | ñ | p | ll | r | q | o | k | l |
| **1, 3, 6** | v | - | y | - | u | - | - | z | s | t |

*ñ* (52), *ll* (44), *v* (60) and *z* (67) rest on one sign each; the other numbers of these cells are filled in from the table. The contributor gives it as key A of the issue.

## Test

Telegram 1 on telegram 2 and the other way, by the contributor (by cell of the table): 44 right, 6 wrong, 4 not covered, and 136, 9 and 45. The review, number by number and from the words read whole, has 43, 4 and 7 one way.

The statistical test of the repository (`_validate.py`) passes: the reading scores -2.423 per letter, the best key fitted to the shuffled numbers -3.137.

## Where the cipher and the clear copy differ

In the telegram of January the copy has *a mis órdenes*. The numbers 47 19 27 21 76 78 18 give *otonias*. The contributor takes this as *colonias* (the military colonies), with *c* lost and 19 for 49. That is a proposal, and the word is counted as not settled.

## Words with a slip

The word, and in brackets what the key gives:

- 11665 p. 49: *agentes* (ag?ntes), *primero* (prirero), *de* (df), *doscientos* (dosciertos), *remington* (remington?), *cien* (ciee), *tiros* (trok), *franklin* (frankkin), *respondo* (resronindo)
- 11665 p. 49, not settled: *colonias* (otonias)
- 11665 p. 82: *una* (unk), *conspiracion* (conspiroacion), *ramificada* (ramaficcada)

## What was checked

- The key was run over all 244 signs by script: 35 of 48 cipher words come out whole, 12 have a slip that the clear copies settle, 1 is not settled.
- The copies were not compared with the scans in the review: Memórica México refused our request (403). By the contributor, every number was compared with the image a second time by the same reader. No person has checked the images or the texts.
- Not searched: the printed literature, DECODE.

## Transcription doubts

- none: the contributor marked no sign as doubtful in this group.

## Remaining gaps

- *colonias* (11665 p. 49, 47 19 27 21 76 78 18) - blocker: no-key-material; the numbers give *otonias*, the copy has *órdenes*

## Escalation

- [x] siblings: the contributor went through the file; no other item in this key was found.
- [x] clear-pages: used.
- [x] known-keys: compared by script with 1757 key files of the repository; none fits.
- [x] print: not searched.
- [x] key-rebuild: the empty cells do not occur.
- [x] retry: the contributor looked at the slips again.

## Credit

tox5tox5, with Claude Opus 5.6 (issue #4553, CC BY 4.0): the telegrams, the copies, the key and the Spanish readings. English texts and counts: the review (AI agent).
