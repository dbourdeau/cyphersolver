# santibanez1880: General Manuel Santibáñez, San Carlos Yautepec, to the War Ministry, 30 July 1880

Status: already solved. The clear copy of the time is in the same file. This folder adds the key and the copies. Key alone: 37 of 45 cipher words; with the clear copies 45.
Found by tox5tox5 (issue #5574, December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [12032 pp. 139-140](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12032.pdf#page=139) | Manuel Santibáñez | San Carlos Yautepec, 1880-07-30 | p. 141 | 204 | 45 | 37 | 8 | 0 |

Together: 204 numbers, 45 cipher words, 37 from the key, 8 more from the clear copies, 0 not settled.

## The key

| first figure | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| 1, 4 | a | b | c | d | e | f | g |  | i |
| 2, 5, 8 |  | l |  | m | n |  | o | p | q |
| 3, 6 | r | s | t | u | v |  | y | z |  |

The columns are those of `aguirre1880` (issue #4553); only the first figures are dealt out in another way. First figures 7 and 9 do not occur in the telegram; the contributor gives them to rows 1 and 3 by the pattern, and they are left out of key.tsv.

Evidence: The clear copy of the ministry (12032 p. 141).

## Test

By the contributor 198 of the 204 numbers agree with the clear copy. docs/_validate.py was run on the numbers (validation.tsv), result in profile.json.

The words *para encontrar á usted* stand only in the cipher; the clear copy leaves them out.

## Words with a slip

The word, and in brackets what the key gives:

- 12032 pp. 139-140: *encontrar* (encontrr), *usted* (dsted), *presentarse* (presentaase), *Ahora* (aoer), *a* (at), *doscientos* (dosienvos), *doscientas* (dosientas), *en* (cn)

## What was checked

- The key was run over all the signs by script (decode.py --check): the counts are in the table.
- Compared with the scan in the review by an AI agent: 12032 pp. 139-140: all numbers and the clear copy.
- No person has checked the images or the texts.
- The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.

## Transcription doubts

- none: every number was compared with the scan in the review, and all agree.

## Remaining gaps

- none

## Escalation

- [x] siblings: the contributor went through the files page by page; no other telegram in this key was found.
- [x] clear-pages: used.
- [x] known-keys: the columns are those of aguirre1880; no other table fits, by the contributor.
- [x] print: not searched; the reading does not depend on it.
- [x] key-rebuild: the cells that do not occur stay empty.
- [x] retry: the slips were looked at again on the scans in the review.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5574, CC BY 4.0): the telegram, the copies, the key and the readings. Counts and checks: the review (AI agent).
