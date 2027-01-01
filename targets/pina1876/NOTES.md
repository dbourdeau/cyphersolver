# pina1876: Lieutenant Colonel Gabriel Piña, Cocula, two telegrams of 25 November 1876

Status: already solved. 2 telegrams: 2 read. 9 of 9 cipher words (100.0%): 7 straight from the key, 2 from a clear text of the time; 0 holes.
Found by tox5tox5 (issue #5701, December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

The first telegram was deciphered in 1876 on the sheet, the second in part. tox5tox5 took the key from the first.

[Reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [10830 p. 614](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10830.pdf#page=614) | Lt. Col. Gabriel Piña to the governor, L. Romano | Cocula, 25 November 1876 | on the sheet | 24 | 6 | 6 | 0 | 0 | read |
| [10830 p. 611](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10830.pdf#page=611) | Lt. Col. Gabriel Piña to the governor, L. Romano | Cocula, 25 November 1876 | partly, on the sheet | 22 | 3 | 1 | 2 | 0 | read |

Together: 46 signs, 9 cipher words, 7 from the key, 2 more from a clear text of the time, 0 holes (9 of 9, 100.0%).

## The key

| letter | signs |
|---|---|
| a | i |
| d | q |
| e | v |
| g | t |
| i | z |
| m | g |
| o | a |
| p | h |
| r | x |
| s | d |
| t | e |
| u | f |

| sign | word |
|---|---|
| 1 | caballería |
| 8 | enemigo |

Evidence: The decipherment of 1876 of the first telegram: every letter agrees.

## Remarks

- The second telegram does not keep to the key well: only one of its three cipher words comes straight from it, the other two from the decipherment on the sheet.
- Piña's telegrams of 7 to 10 November are in the key of [jalisco1876](../jalisco1876/NOTES.md).

## Words that the signs do not give exactly

The word, and in brackets what the key gives. "Hole" = no clear text of the time settles it.

- 10830 p. 611: *perseguir* (ptrstguir), *pronunciados* (proeuesiadrs)

## Test

The statistical test of the repository (docs/_validate.py, letters of the key alone): 46 signs, 14 kinds; verdict: too short. The text is too short for it.

## What was checked

- The key was run over all the signs by script (decode.py --check), and the reading was compared with its output (docs/_replay.py): the counts are in the table.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts.
- The printed literature and DECODE were not searched for these telegrams.

## Transcription doubts

- none settled by guess: the sheets are clerks' copies and the contributor's transcription is kept as posted. Where the signs do not give the word, the word is in the list above, as a hole or as settled by a clear text of the time. No separate search for doubtful signs on the scans was made; "What was checked" says which sheets were compared.

## Remaining gaps

- none

## Escalation

- [x] siblings: the contributor went through the files page by page; the telegrams found in this key are those of the table.
- [x] clear-pages: used.
- [x] known-keys: compared by script with the keys of the repository, by the contributor; the best agrees in 4 of 11 letters, which is chance.
- [x] print: not searched; the reading does not rest on it.
- [x] key-rebuild: the signs that do not occur stay out of the key file.
- [x] retry: the count was made again by script in the review, word by word.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5701, CC BY 4.0): the copies, the key, the readings and the translations. Counts and checks: the review (AI agent). Images: AHSEDENA, Memórica México (linked, not copied).
