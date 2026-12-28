# valle1880: Colonel Adolfo F. Valle, Chihuahua, to the Minister of War, May to October 1880

Status: already solved. The War Ministry deciphered four of the five texts, and the clear copies are in the same files. For the letter of 13 September 1880 no clear copy was found; the key reads it whole. This folder adds the key and the copies.
Found by tox5tox5 (issue #4553, 27 December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11666 pp. 193-194](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11666.pdf#page=193) | Col. A. F. Valle | Chihuahua, 1880-05-20 | 11666 p. 195 | 77 | 11 | 9 | 2 | 0 |
| [11666 pp. 229-230](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11666.pdf#page=229) | Col. A. F. Valle | Chihuahua, 1880-06-03 | 11666 pp. 231-232 | 80 | 10 | 7 | 3 | 0 |
| [11666 pp. 239-240](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11666.pdf#page=239) | Col. A. F. Valle | Chihuahua, 1880-06-15 | 11666 pp. 241-242 | 121 | 14 | 10 | 4 | 0 |
| [11667 p. 182](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11667.pdf#page=182) | Col. A. F. Valle | Chihuahua, 1880-09-13 | none found | 87 | 10 | 10 | 0 | 0 |
| [11668 pp. 28-29](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11668.pdf#page=28) | Col. A. F. Valle | Chihuahua, 1880-10-18 | 11667 pp. 161-162 | 220 | 28 | 22 | 6 | 0 |
| all | | | | 585 | 73 | 58 | 15 | 0 |

## The key

The units figure gives the letter within a row, the tens figure one of three rows. A dash is a cell that does not occur.

| tens \ units | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| **7, 8, 9** | - | a | b | c | d | e | f | g | h | i |
| **4, 5, 6** | - | - | l | ll | m | n | ñ | o | p | q |
| **1, 2, 3** | - | r | s | t | u | v | x | - | z | - |

The letters run in the order of the alphabet. The contributor gives it as key C of the issue. The best agreement with a key of the repository is about one half ([luque1911](../luque1911/NOTES.md), [noriega1908](../noriega1908/NOTES.md)), because those tables have the same order of the letters; the rows of the tens are others.

## Test

The letter of 13 September 1880 has no clear copy. The table made from the other four gives all its 10 cipher words without a slip, and 84 of its 87 numbers occur in the others too. That is the best test of the key. By cell, the contributor has: the letter of October on the telegrams of May and June 250 right, 7 wrong, 21 not covered; the other way 203, 6 and 11. The review, from the words read whole, has 237, 10 and 31, and 201, 6 and 13.

The statistical test of the repository (`_validate.py`) passes: the reading scores -2.222 per letter, the best key fitted to the shuffled numbers -3.701.

## Where the cipher and the clear copies differ

By the contributor: on 15 June the copy has *descontentos de aquí*, the cipher no *de*. The letter of 18 October repeats a telegram of 30 September, and the ministry's copy of that telegram has 40 leagues for 60, *indigna* for *estraña*, *ha sido* for *ha sitado*, *tratando* for *protestando*, and lacks *y su horda*; where these words are in cipher the numbers give them whole.

## Words with a slip

The word, and in brackets what the key gives:

- 11666 pp. 193-194: *hombres* (hombrel), *lugar* (luggr)
- 11666 pp. 229-230: *orden* (ordeo), *publico* (public?), *noticias* (nocic?as)
- 11666 pp. 239-240: *descontentos* (fesconsentns), *revolucionarias* (revolucionarqas), *juez* (?uez), *telegrafista* (telegrañists)
- 11668 pp. 28-29: *americanos* (ameracanos), *linea* (lanea), *internaron* (anternaron), *paso* (pase), *terrazas* (terrazab), *reunion* (reunaon)

## What was checked

- The key was run over all 585 signs by script: 58 of 73 cipher words come out whole, 15 have a slip that the clear copies settle, 0 are not settled.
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

tox5tox5, with Claude Opus 5.6 (issue #4553, CC BY 4.0): the telegrams, the copies, the key and the Spanish readings. English texts and counts: the review (AI agent).
