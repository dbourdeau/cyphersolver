# altamirano1873: J. Altamirano, Mexico City, to General Ramón Corona, Tepic, 21 April 1873: decoded, not read

Status: decoded, not read. 7 of 16 cipher words (43.8%): 7 straight from the key; 9 holes.
Found by tox5tox5 (issue #5894, 1 January 2027). Method: key recovered from ciphertext-only.
Catalogue: none.

Decoded, not read. Seven of the sixteen cipher words come out. Eight are word numbers without a value, and the ninth has a slip. The key comes from this one telegram and has no other test.

[Reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11076 p. 113](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11076.pdf#page=113) | J. Altamirano to Gen. Ramón Corona | Mexico City, 21 April 1873 | none | 50 | 16 | 7 | 0 | 9 | decoded, not read |

Together: 50 signs, 16 cipher words, 7 from the key, 0 more from a clear text of the time, 9 holes (7 of 16, 43.8%).

## The key

Two-digit numbers for letters (u has two: 14 and 18), and three-digit numbers for whole words.

| letter | signs |
|---|---|
| a | 3 |
| c | 71 |
| d | 89 |
| e | 9 |
| f | 88 |
| g | 87 |
| i | 12 |
| m | 82 |
| n | 81 |
| o | 15 |
| r | 97 |
| s | 95 |
| t | 94 |
| u | 14, 18 |
| z | 90 |

Evidence: The words *de acuerdo*, *jefe*, *sujeto*, *seguirá mandando*, each in a fitting clear frame. No clear text and no second telegram.

## Remarks

- 7 of 16 words (43.8%) is over the 40% for "read in part", but the words do not build the sentences, so it is a state lower.
- The contributor guesses from a clear telegram of three days earlier (11076 p. 51) that 100 is the President and 123 *político*. These are not in the key.
- 71 = c, 14 = u and 90 = z rest on one word each. In *fuerzas* the last number is r (97), a slip for 95.
- As far as we know this is another man than General Jesús Altamirano of [altamirano1876](../altamirano1876/NOTES.md).

## Words that the signs do not give exactly

The word, and in brackets what the key gives. "Hole" = no clear text of the time settles it.

- 11076 p. 113: *[?]* (?) hole, *[?]* (?) hole, *[?]* (?) hole, *[?]* (?) hole, *[?]* (?) hole, *[?]* (?) hole, *[?]* (?) hole, *fuerzas* (fuerzar) hole, *[?]* (?) hole

## Test

The statistical test of the repository (docs/_validate.py, letters of the key alone): 42 signs, 16 kinds; verdict: too short. The text is too short for it.

## What was checked

- The key was run over all the signs by script (decode.py --check), and the reading was compared with its output (docs/_replay.py): the counts are in the table.
- The scan was not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts.
- The printed literature and DECODE were not searched for this telegram.

## Transcription doubts

- none settled by guess: the contributor's transcription is kept as posted. Where the signs do not give the word, the word is in the list above, as a hole or as settled by a clear text of the time.

## Remaining gaps

- word numbers 100, 121, 123, 124, 125, 133, 136 and 149: not sure or not read. Blocker: open-codes; each stands once; no word list was found.

## Escalation

- [x] siblings: the contributor went through the file page by page; the telegram found in this key is that of the table.
- [x] clear-pages: none was found in the file.
- [x] known-keys: compared by script with the key files of the repository, in both directions: the best agrees in 3 of 16 numbers, which is chance.
- [x] print: not searched; the reading does not rest on it.
- [x] key-rebuild: the signs that do not occur stay out of the key file.
- [x] retry: the count was made again by script in the review, word by word.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5894, CC BY 4.0): the copies, the key, the readings and the translations. Counts and checks: the review (AI agent). Images: AHSEDENA, Memórica México (linked, not copied).
