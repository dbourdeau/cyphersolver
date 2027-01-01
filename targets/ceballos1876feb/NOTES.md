# ceballos1876feb: the number key of General Ceballos, four telegrams, February to August 1876

Status: read in part. 4 telegrams: 1 read (1 of them by the floor for short texts, at most 2 holes), 1 read in part, 2 decoded, not read. 49 of 80 cipher words (61.2%): 49 straight from the key; 31 holes. Without the 2 decoded only: 27 of 31 (87.1%).
Found by tox5tox5 (issues #5692, #5719 and #5726, December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

**Key first in the hunt notes of this repository** (research/hunt_2026-12-23/mexico/held.json and mexico4/held.json, 23 December 2026), from the telegram of 9 February 1876, which was deciphered on the sheet. The notes also give the sense of that of 16 June. tox5tox5 adds the full copies, the readings, the English, more values and the counts.

[Reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11642 p. 180](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11642.pdf#page=180) | Gen. José Ceballos to the Minister of War | Guadalajara, 9 February 1876 | p. 179, and above the cipher | 53 | 15 | 14 | 0 | 1 | read (floor) |
| [10831 p. 1159](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10831.pdf#page=1159) | E. Cañedo to Gen. José Ceballos | Mexico City, 16 June 1876 | none | 42 | 16 | 13 | 0 | 3 | read in part |
| [11353 p. 545](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11353.pdf#page=545) | E. Cañedo to Gen. José Ceballos | Mexico City, 9 July 1876 | none | 64 | 16 | 7 | 0 | 9 | decoded, not read |
| [11353 p. 544](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11353.pdf#page=544) | President S. Lerdo de Tejada to Gen. José Ceballos | Mexico City, 8 August 1876 | none | 82 | 33 | 15 | 0 | 18 | decoded, not read |

Together: 241 signs, 80 cipher words, 49 from the key, 0 more from a clear text of the time, 31 holes (49 of 80, 61.2%).

## The key

| letter | signs |
|---|---|
| a | 53 |
| b | 60 |
| c | 70 |
| d | 81 |
| e | 54 |
| f | 64 |
| g | 80 |
| h | 52 |
| i | 65 |
| j | 82 |
| l | 10 |
| ll | 19 |
| m | 67 |
| n | 73 |
| o | 50 |
| p | 89 |
| r | 51 |
| s | 4 |
| t | 90 |
| u | 38 |
| v | 93 |
| z | 100 |

| sign | word |
|---|---|
| 102 | de |
| 46 | revolución |
| 5 | la |
| 7 | estado de sitio |
| 78 | Presidente |

Evidence: The letters and words written over the numbers in 1876 (11642 p. 180) and the list of its words on pp. 179 and 181.

## Remarks

- 93 (v), 64 (f) and 100 (z) come from the sentence, not from a clear text.
- 17 is a person ("ponerse de acuerdo con 17"), not known.
- The telegram of 8 August is signed "S. Lerdo de Tejada", in the clerk's copy: President Sebastián Lerdo de Tejada. Most of its word numbers have no value: 15 of 33 cipher words. It must not be quoted as a reading, and neither must that of 9 July (7 of 16).
- In the telegram of 16 June the words after *Todo* give *va bien*; the *á* that the contributor puts between them is not in the numbers.

## Words that the signs do not give exactly

The word, and in brackets what the key gives. "Hole" = no clear text of the time settles it.

- 11642 p. 180: *[?]* (?) hole
- 10831 p. 1159: *[?]* (?) hole, *[?]* (?) hole, *[?]* (?) hole
- 11353 p. 545: *[co]nvendría* (nvendria) hole, *[?]* (?) hole, *[?]* (?) hole, *[?]* (?) hole, *[?]* (?) hole, *manifestaciones* (manif?taciones) hole, *[?]* (?) hole, *favor* (?avor) hole, *[?]* (?) hole
- 11353 p. 544: *[?]* (?) hole, *[?]* (r) hole, *[?]* (?) hole, *[?]* (?) hole, *[?]* (le) hole, *[?]* (?) hole, *[?]* (s) hole, *[?]* (l) hole, *[?]* (?) hole, *[?]* (?) hole, *[?]* (?) hole, *[?]* (?) hole, *[?]* (?) hole, *[?]* (?) hole, *en* (on) hole, *[?]* (?) hole, *[?]* (?) hole, *[?]* (?) hole

## Test

The statistical test of the repository (docs/_validate.py, letters of the key alone): 216 signs, 27 kinds; verdict: pass.

## What was checked

- The key was run over all the signs by script (decode.py --check), and the reading was compared with its output (docs/_replay.py): the counts are in the table.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts.
- The printed literature and DECODE were not searched for these telegrams.

## Transcription doubts

- none settled by guess: the sheets are clerks' copies and the contributor's transcription is kept as posted. Where the signs do not give the word, the word is in the list above, as a hole or as settled by a clear text of the time. No separate search for doubtful signs on the scans was made; "What was checked" says which sheets were compared.

## Remaining gaps

- 10831 p. 1159: 3 of 16 cipher words: not sure or not read. Blocker: illegible; garbled on the only copy known; no clear text of the time was found for them.
- 11353 p. 545: 9 of 16 cipher words: not sure or not read. Blocker: open-codes; word numbers without a value.
- 11353 p. 544: 18 of 33 cipher words: not sure or not read. Blocker: open-codes; word numbers without a value.

## Escalation

- [x] siblings: the contributor went through the files page by page; the telegrams found in this key are those of the table.
- [x] clear-pages: used.
- [x] known-keys: not the reciprocal key of November 1876 nor any other of the repository (contributor, by script).
- [x] print: not searched; the reading does not rest on it.
- [x] key-rebuild: the signs that do not occur stay out of the key file.
- [x] retry: the count was made again by script in the review, word by word.

## Credit

tox5tox5, with Claude (Anthropic) (issues #5692, #5719 and #5726, CC BY 4.0): the copies, the readings and the translations. Daniel Bourdeau (hunt notes of this repository, 23 December 2026): the key. Counts and checks: the review (AI agent). Images: AHSEDENA, Memórica México (linked, not copied).
