# gonzalez1919_colima: General Pablo González, Tacubaya, to General Fernando Vizcaíno, Puebla, two telegrams in “Clave Colima”, 11 September 1919

Status: 18 of 20 cipher words. The key was recovered from the ciphertext alone; no decipherment is in the file.
Found by Bernardo Montalvo (0xmontalvo), who published the numbers without a reading; key and reading by Tarruck Wheeler (github.com/Tarrucks) (issue #5379, December 2026). Method: key recovered from ciphertext-only.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/102, tomo 1, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [102 tomo 1 p. 113](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_102_1.pdf#page=113) | Pablo González, to Fernando Vizcaíno | Tacubaya, 1919-09-11 | none found | 35 | 8 | 7 | 0 | 1 |
| [102 tomo 1 p. 114](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_102_1.pdf#page=114) | Pablo González, to Fernando Vizcaíno | Tacubaya, 1919-09-11 | none found | 59 | 12 | 11 | 0 | 1 |

Together: 94 numbers, 20 cipher words, 18 from the key, 0 more from the clear copies, 2 not settled.

## The key

| first figure | 1 | 3 | 5 | 0 | 9 | 7 | 4 | 6 | 8 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|
| **3, 9** | a | b | c | ch | d | e | f | g | h | i |
| **2, 7** | j | l | ll | m | n | ñ | o | p | qu | r |
| **0, 4** | s | t | u | v | x | y | z | con | en | es |
| **1, 6** | in | - | pro | re | - | tra | ia | - | ado | - |
| **5** | - | - | - | - | - | - | - | - | - | de |

38 numbers occur (key.tsv). The cells that do not occur (*b, ch, h, j, ll, m, ñ, x, y, es*) follow from the order of the alphabet only. *ia* and *ado* rest on the sense: *energía* twice, *capturado(s)* twice.

Evidence: From the numbers alone. The clear part of the second telegram, read by the contributor after the solution, says “fué capturado el llamado Coronel zapatista Lorenzo Gonzalez”: the name that the numbers had given.

## Test

By the contributor, a search over tables of this type gives -346.7 for the table (Spanish four-letter model); the next best table has -382.7, and the best of 30 shuffled copies of the numbers -386.5.

The statistical test of the repository (`docs/_validate.py`), which does not know the form of the table, cannot decide on 94 numbers (underdetermined: -2.504 per letter, the best key fitted to shuffled numbers -2.238).

## Remarks

The Durango, Sonora, Veracruz and Tabasco keys of 1919 are of the same type ([gonzalez1919_durango](../gonzalez1919_durango/NOTES.md)). The columns of *in, pro, re, tra* and *de* are those of “Clave undécima” ([novoa1918_undecima](../novoa1918_undecima/NOTES.md)) (contributor).

The telegrams pass on reports in clear: Guajardo caught men of Cepeda; Tejada chased cattle thieves near Hueyapan. Guajardo is the officer who had killed Emiliano Zapata on 10 April 1919. What the order meant for the prisoners is not said.

## Words with a slip

The word, and in brackets what the key gives:

- 102 tomo 1 p. 113: Not settled: *individuos* (11 99 32 00 92 99 05 04 41 = individuzs)
- 102 tomo 1 p. 114: Not settled: *fue* (94 95 97 = fce)

## What was checked

- The key was run over all the signs by script (decode.py --check): the counts are in the table.
- Compared with the public scans in the review by an AI agent: 102 tomo 1 p. 113 (the sheet); 102 tomo 1 p. 114 (the sheet). They agree.
- No person has checked the images or the texts.
- A short web search on 30 December 2026 found no print of these telegrams. The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.

## Transcription doubts

- `04` (102 tomo 1 p. 113, *individuzs*) - read: 04 (z); checked: image, decode. The first figure is weak; 24 would give *o*. The word stays a hole.
- `95` (102 tomo 1 p. 114, *fce*) - read: 95 (c); checked: image, decode. The figure is clear; 45 or 05 would give *u*. The word stays a hole.

## Remaining gaps

- 102 tomo 1 p. 113: 1 of 8 words not settled - blocker: no-key-material; no clear copy of the telegram was found in the file, so nothing settles the slips or the numbers without a value.
- 102 tomo 1 p. 114: 1 of 12 words not settled - blocker: no-key-material; no clear copy of the telegram was found in the file, so nothing settles the slips or the numbers without a value.

## Escalation

- [x] siblings: the contributor went through the files; the telegrams found in this key are those of the table.
- [x] clear-pages: none exists; the clear part of the second telegram names the colonel.
- [x] known-keys: The type of table was taken from the other Pablo González keys; the values are new.
- [x] print: a short web search only.
- [x] key-rebuild: the cells that do not occur stay empty.
- [x] retry: the contributor looked at the slips again.

## Credit

Bernardo Montalvo (0xmontalvo): found both telegrams and published their numbers without a reading (N1555 and N1556, Zenodo, https://doi.org/10.5281/zenodo.25734115, version 5). Tarruck Wheeler (github.com/Tarrucks), with Claude (Anthropic) (issue #5379): the key and the readings. Counts and checks: the review (AI agent).
