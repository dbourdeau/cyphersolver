# gomezportugal1870: Governor J. Gómez Portugal, Aguascalientes, to the Minister of War, four short telegrams, January 1870

Status: read in part. 4 telegrams: 3 read, 1 decoded, not read. 13 of 15 cipher words (86.7%): 10 straight from the key, 3 from a clear text of the time; 2 holes. Without the one decoded only: 12 of 13.

Published first: Mark Vladimir Prizmic put three telegrams of this folder (9873 p. 30, 9873 p. 33 and 9877 p. 89) on Zenodo on 29 December 2026 (*Twenty-two cipher telegrams of the Mexican War Ministry, 1868-1880*, nos. 7-9, https://doi.org/10.5281/zenodo.25750149). They came here on 1 January 2027; his paper was found on 2 January.
Found by tox5tox5 (issue #5896, 1 January 2027). Method: key recovered based on adjacent plaintext.
Catalogue: none.

During the revolt of San Luis and Zacatecas the governor gives up his town and withdraws to León. tox5tox5 found the telegrams and the key.

[Reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [9873 p. 30](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9873.pdf#page=30) | Governor J. Gómez Portugal to the Minister of War | Aguascalientes, 13 January 1870 | none | 30 | 6 | 5 | 0 | 1 | read |
| [9877 p. 89](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9877.pdf#page=89) | Governor J. Gómez Portugal to the Minister of War | Aguascalientes, 13 January 1870 | p. 90 | 31 | 5 | 2 | 3 | 0 | read |
| [9873 p. 33](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9873.pdf#page=33) | Governor J. Gómez Portugal to the Minister of War | Aguascalientes, 13 January 1870 | none | 6 | 2 | 1 | 0 | 1 | decoded, not read |
| [9873 p. 54](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9873.pdf#page=54) | Governor J. Gómez Portugal to the Minister of War | León, 27 January 1870 | none | 6 | 2 | 2 | 0 | 0 | read |

Together: 73 signs, 15 cipher words, 10 from the key, 3 more from a clear text of the time, 2 holes (13 of 15, 86.7%).

## The key

One number for one letter, 1 to 36.

| letter | signs |
|---|---|
| a | 6 |
| c | 5 |
| d | 9 |
| e | 4 |
| f | 22 |
| g | 21 |
| i | 3 |
| l | 14 |
| m | 8 |
| n | 18 |
| o | 2 |
| p | 7 |
| r | 16 |
| s | 11 |
| t | 15 |
| u | 1 |
| v | 28 |
| z | 36 |

Evidence: The clear copy of the second telegram. The minister's answers fit the first and the third: he has noted the movement that the governor "intends to make", and that his name was used.

## Remarks

- **q is open.** 14 is l in *salgo*, *Lagos*, *mil* and *mal*, and stands for q in *queda* and *quinientos*. Whether q had this number or was confused with another, we cannot say. Those two words come from the clear copy.
- g, p, r and z come from the sense of telegrams without a clear copy; p and z stand in one word each.
- The third telegram has two cipher words, and one of them (*orden*) lacks letters. Two words build no sentence: decoded, not read, although the answer supports *orden*.

## Words that the signs do not give exactly

The word, and in brackets what the key gives. "Hole" = no clear text of the time settles it.

- 9873 p. 30: *zacatecas* (zatecas) hole
- 9877 p. 89: *queda* (lueda), *evacuada* (evacuad), *quinientos* (luinientos)
- 9873 p. 33: *orden* (orn) hole

## Test

The statistical test of the repository (docs/_validate.py, letters of the key alone): 73 signs, 18 kinds; verdict: too short. The text is too short for it.

## What was checked

- The key was run over all the signs by script (decode.py --check), and the reading was compared with its output (docs/_replay.py): the counts are in the table.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts.
- The printed literature and DECODE were not searched for these telegrams.

## Transcription doubts

- none settled by guess: the contributor's transcription is kept as posted. Where the signs do not give the word, the word is in the list above, as a hole or as settled by a clear text of the time.

## Remaining gaps

- 9873 p. 33: 1 of 2 cipher words: not sure or not read. Blocker: illegible; garbled on the only copy known; no clear text of the time was found for them.

## Escalation

- [x] siblings: the contributor went through the files page by page; the telegrams found in this key are those of the table.
- [x] clear-pages: used.
- [x] known-keys: compared by script with the key files of the repository, in both directions: the best agrees in 4 of 11 numbers, which is chance.
- [x] print: not searched; the reading does not rest on it.
- [x] key-rebuild: the signs that do not occur stay out of the key file.
- [x] retry: the count was made again by script in the review, word by word.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5896, CC BY 4.0): the copies, the key, the readings and the translations. The War Ministry of the time: its clear text. Counts and checks: the review (AI agent). Images: AHSEDENA, Memórica México (linked, not copied).
