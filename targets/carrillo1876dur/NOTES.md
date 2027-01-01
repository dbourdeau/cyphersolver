# carrillo1876dur: General Francisco Carrillo, Durango, to the Minister of War, three telegrams, June and August 1876

Status: read in part. 3 telegrams: 2 read, 1 read in part. 44 of 51 cipher words (86.3%): 36 straight from the key, 8 from a clear text of the time; 7 holes.
Found by tox5tox5 (issue #5694, December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

The hunt notes of this repository list the pages (research/hunt_2026-12-23/mexico/held.json, 23 December 2026). tox5tox5 worked out the key from the telegram of 22 August and its clear copy and read the two of June with it.

[Reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11640 pp. 80-81](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11640.pdf#page=80) | Gen. Francisco Carrillo to the Minister of War | Durango, 6 June 1876 | none | 191 | 28 | 21 | 0 | 7 | read in part |
| [11640 pp. 82-83](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11640.pdf#page=82) | Gen. Francisco Carrillo to the Minister of War | Durango, 10 June 1876 | none | 48 | 6 | 6 | 0 | 0 | read |
| [11640 pp. 138-139](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11640.pdf#page=138) | Gen. Francisco Carrillo to the Minister of War | Durango, 22 August 1876 | p. 140 | 128 | 17 | 9 | 8 | 0 | read |

Together: 367 signs, 51 cipher words, 36 from the key, 8 more from a clear text of the time, 7 holes (44 of 51, 86.3%).

## The key

| letter | signs |
|---|---|
| a | 20 |
| b | 10 |
| c | 14 |
| d | 25 |
| e | 80 |
| f | 55 |
| g | 50 |
| h | 11 |
| i | 13 |
| l | 30 |
| m | 60 |
| n | 90 |
| o | 95 |
| p | 16 |
| q | 35 |
| r | 45 |
| s | 85 |
| t | 18 |
| u | 40 |
| v | 65 |
| y | 17 |
| z | 75 |

Evidence: The clear copy of the telegram of 22 August. The key then gives 21 of 28 and 6 of 6 words of the two telegrams of June.

## Remarks

- *b*, *h*, *q* and *y* are not in the telegram of August; they come from those of June. *q* rests on one number.
- The hunt notes say that 11640 p. 79 has the clear text for part of the telegrams of June; the contributor says that there is none. The page was not looked at again. If it has one, the seven holes may close.
- In the telegram of August the clear copy gives eight of the 17 words.

## Words that the signs do not give exactly

The word, and in brackets what the key gives. "Hole" = no clear text of the time settles it.

- 11640 pp. 80-81: *estén* (este?) hole, *complicados* (compl?cados) hole, *Chihuahua* (chicuahua) hole, *artillería* (artileria) hole, *considerables* (considerablls) hole, *guerra* (gue?ra) hole, *Porfirio* (podfirio) hole
- 11640 pp. 138-139: *está* (ssta), *organizada* (oreanizada), *sostendrán* (sostendragu), *ninguna* (nanguea), *situación* (situation), *indisciplinados* (indisciplind), *sin* (in), *instrucción* (srtruccion); signs left over: 80 (e)

## Test

The statistical test of the repository (docs/_validate.py, letters of the key alone): 364 signs, 22 kinds; verdict: pass.

## What was checked

- The key was run over all the signs by script (decode.py --check), and the reading was compared with its output (docs/_replay.py): the counts are in the table.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts.
- The printed literature and DECODE were not searched for these telegrams.

## Transcription doubts

- none settled by guess: the sheets are clerks' copies and the contributor's transcription is kept as posted. Where the signs do not give the word, the word is in the list above, as a hole or as settled by a clear text of the time. No separate search for doubtful signs on the scans was made; "What was checked" says which sheets were compared.

## Remaining gaps

- 11640 pp. 80-81: 7 of 28 cipher words: not sure or not read. Blocker: illegible; garbled on the only copy known; no clear text of the time was found for them.

## Escalation

- [x] siblings: the contributor went through the files page by page; the telegrams found in this key are those of the table.
- [x] clear-pages: used.
- [x] known-keys: compared by script with the keys of the repository, by the contributor; the best agrees in 3 of 22 numbers, which is chance.
- [x] print: not searched; the reading does not rest on it.
- [x] key-rebuild: the signs that do not occur stay out of the key file.
- [x] retry: the count was made again by script in the review, word by word.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5694, CC BY 4.0): the copies, the key, the readings and the translations. Daniel Bourdeau (hunt notes of this repository, 23 December 2026): the list of pages. Counts and checks: the review (AI agent). Images: AHSEDENA, Memórica México (linked, not copied).
