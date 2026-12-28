# revueltas1881: General Revueltas, Veracruz, to the War Ministry, 29 November 1881

Status: already solved. The War Ministry deciphered the telegram, and its clear copy is in the same file. This folder adds the key and the copy.
Found by tox5tox5 (issue #4623, 28 December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/11700, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11700 p. 153, continued on p. 150](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11700.pdf#page=153) | Gen. Ignacio Revueltas | Veracruz, 1881-11-29 | 11700 p. 154 | 158 | 29 | 27 | 2 | 0 |

By the contributor, the answer of 1 December (p. 155) names the goal: when the *Independencia* arrives, the force is to leave for Yucatán.

## The key

The letters run through the alphabet with the units figure, and each letter has three tens figures. A dash is a cell that does not occur; * rests on one number.

| tens \ units | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| **1, 2, 3** | - | a | b | c | d | e | - | - | h | i |
| **4, 5, 6** | - | r | s | t | u | v | - | y* | - | - |
| **7, 8, 9** | - | - | l | - | m | n | - | o | p | q |

By the contributor, the table is related to the key of [aguirre1880](../aguirre1880/NOTES.md): the letters stand in the same order under the same units figures, but the tens figures of the rows differ. The keys are not the same.

## Test

By the contributor, the values learned by cell from one half give the other half: 68 right, 0 wrong, 11 not known, and 61, 0 and 18. Not repeated. The statistical test of the repository (`_validate.py`) passes: the reading scores -2.405 per letter, the best key fitted to the shuffled numbers -2.721.

## Words with a slip

The word, and in brackets what the numbers give:

- 11700 p. 153, continued on p. 150: *maquina* (maqina), *independencia* (independncia)

The cipher also has *corl*, *reparara* and *pondrá*, where the copy has *Coronel*, *reparando* and *podrá*.

## What was checked

- The keys were run over all 158 cipher groups by script: 27 of 29 cipher words come whole from the key, 2 have a slip that the clear copy settles, 0 are not settled.
- The copies were not compared with the scans in the review. By the contributor, every number was compared with the image a second time by the same reader. No person has checked the images or the texts.
- Not searched: the printed literature, DECODE.

## Transcription doubts

- none: the contributor marked no number as doubtful in this telegram.

## Remaining gaps

- none

## Escalation

- [x] siblings: the contributor went through the files; one more telegram is in the key of [diezgutierrez1878](../diezgutierrez1878/NOTES.md).
- [x] clear-pages: used, a clear copy of the ministry for each telegram.
- [x] known-keys: compared by script with the key files of the repository, by the contributor and again in the review; none fits.
- [x] print: not searched; the texts have clear copies of the time.
- [x] key-rebuild: regular tables; the empty cells do not occur.
- [x] retry: the contributor looked at the slips again.

## Credit

tox5tox5, with Claude Opus 5.6 (issue #4623, CC BY 4.0): the telegrams, the copies, the keys and the Spanish readings. English texts and counts: the review (AI agent).
