# carbo1883: General José G. Carbó, Mazatlán, to the Minister of War, 31 July 1883

Status: already solved. 7 of 7 cipher words (100.0%): 4 straight from the key, 3 from a clear text of the time; 0 holes.
Found by tox5tox5 (issue #5688, December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

The War Ministry deciphered the telegram. This folder adds a part of the key and the copy.

[Reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [10893 pp. 59-60](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10893.pdf#page=59) | Gen. José G. Carbó to the Minister of War | Mazatlán, 31 July 1883 | pp. 61-62 | 40 | 7 | 4 | 3 | 0 | read |

Together: 40 signs, 7 cipher words, 4 from the key, 3 more from a clear text of the time, 0 holes (7 of 7, 100.0%).

## The key

| letter | signs |
|---|---|
| a | 14, 34, 84 |
| b | 87 |
| c | 11 |
| d | 15, 35, 85 |
| e | 19, 39, 89 |
| i | 18, 88 |
| l | 47, 77 |
| m | 45 |
| n | 29, 49, 79 |
| o | 22, 42, 72 |
| p | 26 |
| r | 54, 64 |
| s | 51 |
| t | 55, 65 |

Evidence: The clear copy of the time: four of the seven cipher words come straight from the key.

## Remarks

- Only 40 numbers: *b*, *l*, *m*, *p* and *s* rest on one number each, and the tens digit 9 is put in the third row only because it is left over.
- The letter table of 1879 to 1882 is another key: [neri1879](../neri1879/NOTES.md).

## Words that the signs do not give exactly

The word, and in brackets what the key gives. "Hole" = no clear text of the time settles it.

- 10893 pp. 59-60: *contrabando* (contrabald?), *la* (l), *Presidente* (p?esinte)

## Test

The statistical test of the repository (docs/_validate.py, letters of the key alone): 38 signs, 28 kinds; verdict: too short. The text is too short for it.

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
- [x] known-keys: compared by script with the keys of the repository, by the contributor; the best agrees in 10 of 27 numbers, which is chance.
- [x] print: not searched; the reading does not rest on it.
- [x] key-rebuild: the signs that do not occur stay out of the key file.
- [x] retry: the count was made again by script in the review, word by word.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5688, CC BY 4.0): the copies, the key, the readings and the translations. Counts and checks: the review (AI agent). Images: AHSEDENA, Memórica México (linked, not copied).
