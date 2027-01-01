# ortizmonasterio1879: José Ortiz Monasterio, Mazatlán, to the Minister of War, 12 August 1879

Status: already solved. 76 of 76 cipher words (100.0%): 48 straight from the key, 28 from a clear text of the time; 0 holes.
Found by tox5tox5 (issue #5688, December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

The War Ministry deciphered the telegram. This folder adds the key and the copy.

[Reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [10890 pp. 58-59](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10890.pdf#page=58) | José Ortiz Monasterio to the Minister of War | Mazatlán, 12 August 1879 | p. 60 | 369 | 76 | 48 | 28 | 0 | read |

Together: 369 signs, 76 cipher words, 48 from the key, 28 more from a clear text of the time, 0 holes (76 of 76, 100.0%).

## The key

| letter | signs |
|---|---|
| a | 12, 22, 32 |
| b | 14, 24, 34 |
| c | 16, 26, 36 |
| ch | 49, 79 |
| d | 13, 23, 33 |
| e | 11, 21, 31 |
| f | 15, 25 |
| g | 18, 28 |
| i | 19, 29, 39 |
| j | 52, 62, 82 |
| l | 54, 64, 84 |
| ll | 56 |
| m | 53, 63 |
| n | 51, 61, 81 |
| o | 58, 68, 88 |
| p | 57, 67, 87 |
| q | 59, 69, 89 |
| r | 42, 72, 92 |
| s | 44, 74, 94 |
| t | 46, 76, 96 |
| u | 43, 73, 93 |
| v | 41, 71 |
| y | 48 |
| z | 47, 77 |

Evidence: The clear copy of the time: 48 of the 76 cipher words come straight from the key.

## Remarks

- The copy on pp. 58-59 is badly garbled: 28 of the 76 words have a slip, and in four places there are numbers too many (contributor). **The key alone gives only 63% of the words**; the rest is taken from the clear copy. A second copy of the two pages from the scan is wanted.
- *z*, *y* and *ch* rest on one number each.

## Words that the signs do not give exactly

The word, and in brackets what the key gives. "Hole" = no clear text of the time settles it.

- 10890 pp. 58-59: *puerto* (puernto), *bordo* (bzrdo), *desembarcando* (debembarcando), *noche* (noie), *trasladar* (craslaedar), *familia* (?amilia), *la* (lj), *Creyendo* (cestoi), *de* (me), *mi* (?i), *deber* (deder), *supongo* (supogo), *miras* (maras), *si* (s), *las* (as), *fuera* (fura), *esta* (euta), *localidad* (lodalbdad), *pues* (nuech), *poder* (pop), *indicar* (oddicar), *quiere* (qnsiere), *acontecimiento* (acontecchbiento), *conservar* (connfservar), *responder* (rfsponder), *continuar* (continuaji), *yo* (ao), *eterna* (sterna); signs left over: 21 (e), 33 74 42 (dsr), 94 (s)

## Test

The statistical test of the repository (docs/_validate.py, letters of the key alone): 367 signs, 62 kinds; verdict: pass.

## What was checked

- The key was run over all the signs by script (decode.py --check), and the reading was compared with its output (docs/_replay.py): the counts are in the table.
- The scan was not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts.
- The printed literature and DECODE were not searched for these telegrams.

## Transcription doubts

- none settled by guess: the sheets are clerks' copies and the contributor's transcription is kept as posted. Where the signs do not give the word, the word is in the list above, as a hole or as settled by a clear text of the time. No separate search for doubtful signs on the scans was made; "What was checked" says which sheets were compared.

## Remaining gaps

- none

## Escalation

- [x] siblings: the contributor went through the files page by page; the telegrams found in this key are those of the table.
- [x] clear-pages: used.
- [x] known-keys: compared by script with the keys of the repository, by the contributor; the best agrees in 15 of 54 numbers, which is chance.
- [x] print: not searched; the reading does not rest on it.
- [x] key-rebuild: the signs that do not occur stay out of the key file.
- [x] retry: the count was made again by script in the review, word by word.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5688, CC BY 4.0): the copies, the key, the readings and the translations. Counts and checks: the review (AI agent). Images: AHSEDENA, Memórica México (linked, not copied).
