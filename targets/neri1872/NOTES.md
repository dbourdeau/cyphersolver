# neri1872: Neri, Guadalupe, to the Minister of War, 19 January 1872

Status: already solved. 33 of 34 cipher words (97.1%): 29 straight from the key, 4 from a clear text of the time; 1 hole.
Found by tox5tox5 (issue #5685, December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

The War Ministry deciphered the telegram. This folder adds the key and the copy.

[Reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [10844 p. 44](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=44) | Neri to the Minister of War | Guadalupe, 19 January 1872 | p. 45, and above the numbers | 172 | 34 | 29 | 4 | 1 | read |

Together: 172 signs, 34 cipher words, 29 from the key, 4 more from a clear text of the time, 1 holes (33 of 34, 97.1%).

## The key

| letter | signs |
|---|---|
| a | 20 |
| b | 24 |
| c | 29 |
| d | 26 |
| e | 14 |
| f | 18 |
| g | 12 |
| h | 11 |
| i | 32 |
| l | 44 |
| m | 58 |
| n | 50 |
| o | 61 |
| p | 65, 67 |
| r | 86 |
| s | 84 |
| t | 81 |
| u | 70 |
| v | 49 |
| y | 72, 79 |
| z | 90 |

Evidence: The letters above the numbers and the clear copy.

## Remarks

- In *este* only *es* stands on the sheet: the one hole.
- 49, 65, 72, 79 and 90 rest on one number each; 65 may be a slip for 67.
- The later keys of Neri are in [neri1871](../neri1871/NOTES.md) and [neri1879](../neri1879/NOTES.md). They are not this one.
- Which Neri it is the contributor does not say; the sheet has the surname only in the table of the telegrams posted with the issue.

## Words that the signs do not give exactly

The word, and in brackets what the key gives. "Hole" = no clear text of the time settles it.

- 10844 p. 44: *batirlos* (batirlo), *seguridad* (segnridad), *ó* (u), *este* (es) hole, *telégrafo* (tellgrafo)

## Test

The statistical test of the repository (docs/_validate.py, letters of the key alone): 172 signs, 23 kinds; verdict: pass.

## What was checked

- The key was run over all the signs by script (decode.py --check), and the reading was compared with its output (docs/_replay.py): the counts are in the table.
- 10844 p. 44: compared with the public scan in the review by an AI agent (the sheet): https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10844.pdf#page=44
- No person has checked the images or the texts.
- The printed literature and DECODE were not searched for these telegrams.

## Transcription doubts

- none settled by guess: the sheets are clerks' copies and the contributor's transcription is kept as posted. Where the signs do not give the word, the word is in the list above, as a hole or as settled by a clear text of the time. No separate search for doubtful signs on the scans was made; "What was checked" says which sheets were compared.

## Remaining gaps

- none

## Escalation

- [x] siblings: the contributor went through the files page by page; the telegrams found in this key are those of the table.
- [x] clear-pages: used.
- [x] known-keys: compared by script with the keys of the repository, by the contributor; the best agrees in 6 of 19 numbers, which is chance.
- [x] print: not searched; the reading does not rest on it.
- [x] key-rebuild: the signs that do not occur stay out of the key file.
- [x] retry: the count was made again by script in the review, word by word.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5685, CC BY 4.0): the copies, the key, the readings and the translations. Counts and checks: the review (AI agent). Images: AHSEDENA, Memórica México (linked, not copied).
