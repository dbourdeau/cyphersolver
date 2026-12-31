# gayon1878: Governor Antonio Gayón, Querétaro, to the War Ministry, 7 July 1878

Status: read. All 19 cipher words come straight from the key, which was found from the cipher alone. No clear copy is in the file; the answer of the minister fits.
Found by tox5tox5 (issue #5578, December 2026). Method: key recovered from ciphertext-only.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [9920 p. 64](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9920.pdf#page=64) | Antonio Gayón | Querétaro, 1878-07-07 | none; the answer on p. 63 fits | 127 | 19 | 19 | 0 | 0 |

Together: 127 numbers, 19 cipher words, 19 from the key, 0 more from the clear copies, 0 not settled.

## The key

| letters | numbers |
|---|---|
| a | 13, 18, 29 |
| e | 16, 63, 79 |
| i | 47, 73 |
| o | 10, 58, 69, 78 |
| u | 8 |
| b, c, d, g, h | 15, 12, 19, 35, 31 |
| l, m, n, p, q | 27, 28, 36, 85, 94 |
| r, rr, s, t, v | 81, 11, 72, 67, 7 |

Not seen: f, j, ll, ñ, x, y, z.

Evidence: All 127 numbers have one value each and give Spanish throughout. The minister's answer of 8 July (9920 p. 63) speaks of the person to be arrested and of General Olvera.

## Test

127 numbers, 25 different. docs/_validate.py was run on them (validation.tsv), result in profile.json.

The minister answered the next day: Gayón is to tell General Olvera that whoever the person may be, if there is ground to arrest him, he is to be sent to the capital with every security and guarantee. A note under it asks Mr. Vega to put it into cipher.

The cipher has *aprendera* for *aprehenderá* and *personage*. The end can be divided in other ways (*Escobedo recomienda*); the letters are the same.

## Words with a slip

The word, and in brackets what the key gives:

- none

## What was checked

- The key was run over all the signs by script (decode.py --check): the counts are in the table.
- Compared with the scan in the review by an AI agent: 9920 p. 64: all 127 numbers and the answer on p. 63.
- No person has checked the images or the texts.
- The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.

## Transcription doubts

- none: every number was compared with the scan in the review, and all agree.

## Remaining gaps

- none

## Escalation

- [x] siblings: the contributor went through the files page by page; no other telegram in this key was found.
- [x] clear-pages: no clear copy is in the file; the answer of the minister was used as a check.
- [x] known-keys: compared by the contributor with the published keys of 1877-82; none agrees in more than 20 %.
- [x] print: not searched; the reading does not depend on it.
- [x] key-rebuild: the cells that do not occur stay empty.
- [x] retry: the slips were looked at again on the scans in the review.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5578, CC BY 4.0): the telegram, the copies, the key and the readings. Counts and checks: the review (AI agent).
