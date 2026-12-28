# aguirre1880: Gabriel Aguirre, Chihuahua, to the Minister of War, 30 March 1880

Status: already solved. The War Ministry deciphered the telegram, and the clear copy is in the same file. This folder adds the key and the copies.
Found by tox5tox5 (issue #4553, 27 December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11666 pp. 77-78](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11666.pdf#page=77) | Gabriel Aguirre | Chihuahua, 1880-03-30 | 11666 p. 79 | 201 | 34 | 15 | 17 | 2 |

## The key

The units figure gives the letter within a row, the tens figure one of three rows. A dash is a cell that does not occur.

| tens \ units | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| **1, 3, 4** | - | a | b | c | d | e | f | g | - | i |
| **2, 5, 8** | - | - | l | - | m | n | - | o | p | q |
| **7, 9** | - | r | s | t | u | v | - | y | z | - |

The letters run in the order of the alphabet. Keys of the same design are in [valle1880](../valle1880/NOTES.md) and [almaraz1880](../almaraz1880/NOTES.md), with other tens figures for the rows. The contributor gives it as key B of the issue.

## Test

The telegram is badly garbled: about one number in six is wrong or has no value. By the contributor, the first half gives 67 right, 22 wrong and 11 not covered in the second; the other way 67, 14 and 20. So the text rests on the clear copy (11666 p. 79) more than on the key: only 15 of the 34 cipher words come out whole.

The statistical test of the repository (`_validate.py`) **fails**: what the numbers give scores -2.824 per letter, and a key fitted to the shuffled numbers reaches -2.776. The test scores the numbers as they stand, slips included. So the numbers alone do not prove this key; the clear copy does.

## Where the cipher and the clear copy differ

By the contributor, the copy has *urge respuesta* once. The cipher has *urge resolucion* twice, both times with a slip, so *resolucion* is counted as not settled. *yo no lo*, *suceda* and *haya* rest on the copy, not on the numbers.

## Words with a slip

The word, and in brackets what the key gives:

- 11666 pp. 77-78: *esta* (esva), *plaza* (dbaza), *piquete* (piquere), *del* (dab), *veintinueve* (veiotinueve), *sustituyendolo* (sustituyenndoll), *partidarios* (part?darios), *conspiran* (covspiran), *yo* (lo?al), *no* (npp), *lo* (?y), *dudo* (duda), *Poblacion* (pobl?c?ion), *teme* (t?me), *suceda* (sa?ueo), *haya* (desera), *Urge* (urde)
- 11666 pp. 77-78, not settled: *resolucion* (res?lucias), *resolucion* (res??ucion)

## What was checked

- The key was run over all 201 signs by script: 15 of 34 cipher words come out whole, 17 have a slip that the clear copy settles, 2 are not settled.
- The copies were not compared with the scans in the review: Memórica México refused our request (403). By the contributor, every number was compared with the image a second time by the same reader. No person has checked the images or the texts.
- Not searched: the printed literature, DECODE.

## Transcription doubts

- none: the contributor marked no sign as doubtful in this group.

## Remaining gaps

- *resolucion*, twice (11666 p. 78) - blocker: no-key-material; both times with wrong numbers, and the copy has *respuesta*

## Escalation

- [x] siblings: the contributor went through the file; no other item in this key was found.
- [x] clear-pages: used.
- [x] known-keys: compared by script with 1757 key files of the repository; none fits.
- [x] print: not searched.
- [x] key-rebuild: the empty cells do not occur.
- [x] retry: the contributor looked at the slips again.

## Credit

tox5tox5, with Claude Opus 5.6 (issue #4553, CC BY 4.0): the telegram, the copies, the key and the Spanish readings. English texts and counts: the review (AI agent).
