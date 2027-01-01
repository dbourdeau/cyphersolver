# ceballos1875: General José Ceballos, Guadalajara, to the Minister of War, 6 October 1875: a probable reading

Status: read (probable; floor for short texts). 5 of 7 cipher words (71.4%): 5 straight from the key; 2 holes.
Found by tox5tox5 (issue #5892, 1 January 2027). Method: key recovered from ciphertext-only.
Catalogue: none.

**Probable, not proved.** The key was made from this telegram alone: 52 numbers, 18 values, no clear text, no other telegram to test it on. The words are good Spanish and fit their clear frame, and 5 of the 7 come out without a slip.

[Reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11226 p. 227](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11226.pdf#page=227) | Gen. José Ceballos to the Minister of War | Guadalajara, 6 October 1875 | none | 52 | 7 | 5 | 0 | 2 | read (floor) |

Together: 52 signs, 7 cipher words, 5 from the key, 0 more from a clear text of the time, 2 holes (5 of 7, 71.4%).

## The key

One number for one letter, 2 to 27.

| letter | signs |
|---|---|
| a | 11 |
| b | 4 |
| c | 12 |
| d | 21 |
| e | 25 |
| f | 2 |
| g | 8 |
| i | 27 |
| l | 5 |
| m | 9 |
| n | 16 |
| o | 6 |
| q | 17 |
| r | 7 |
| s | 10 |
| t | 3 |
| u | 26 |
| z | 19 |

Evidence: The sentence only.

## Remarks

- Two slips: 76 for 7 6 in *numerosas*, and 9 3 75 for the end of *sumamente* and *débil*.
- Ceballos's keys of 1876 are others: [ceballos1876feb](../ceballos1876feb/NOTES.md), [ceballos1876](../ceballos1876/NOTES.md), [ceballos1876nov](../ceballos1876nov/NOTES.md).

## Words that the signs do not give exactly

The word, and in brackets what the key gives. "Hole" = no clear text of the time settles it.

- 11226 p. 227: *numerosas* (nume?sas) hole, *sumamente* (sumamt?) hole

## Test

The statistical test of the repository (docs/_validate.py, letters of the key alone): 50 signs, 18 kinds; verdict: too short. The text is too short for it.

## What was checked

- The key was run over all the signs by script (decode.py --check), and the reading was compared with its output (docs/_replay.py): the counts are in the table.
- The scan was not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts.
- The printed literature and DECODE were not searched for this telegram.

## Transcription doubts

- none settled by guess: the contributor's transcription is kept as posted. Where the signs do not give the word, the word is in the list above, as a hole or as settled by a clear text of the time.

## Remaining gaps

- the key: not sure or not read. Blocker: too-short; no second telegram and no clear text to test it on.

## Escalation

- [x] siblings: the contributor went through the file page by page; the telegram found in this key is that of the table.
- [x] clear-pages: none was found in the file.
- [x] known-keys: compared by script with the key files of the repository, in both directions: the best agrees in 4 of 16 numbers, which is chance.
- [x] print: not searched; the reading does not rest on it.
- [x] key-rebuild: the signs that do not occur stay out of the key file.
- [x] retry: the count was made again by script in the review, word by word.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5892, CC BY 4.0): the copies, the key, the readings and the translations. Counts and checks: the review (AI agent). Images: AHSEDENA, Memórica México (linked, not copied).
