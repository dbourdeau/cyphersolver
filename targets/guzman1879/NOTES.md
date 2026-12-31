# guzman1879: Guzmán, San Luis Potosí, to the War Ministry, 19 April 1879

Status: already solved. The ministry's own decipherment stands on the sheet. This folder adds the key and the copies. Key alone: 2 of 4 cipher words; with the clear copies 4.
Found by tox5tox5 (issue #5578, December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [9925 p. 12](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9925.pdf#page=12) | Guzmán | San Luis Potosí, 1879-04-19 | p. 12, under the text | 21 | 4 | 2 | 2 | 0 |

Together: 21 numbers, 4 cipher words, 2 from the key, 2 more from the clear copies, 0 not settled.

## The key

13 g, 14 i, 19 e, 20 ll, 22 o, 23 l, 24 i, 26 p, 27 n, 28 r, 30 c, 32 o, 34 t, 42 o. Two numbers have a second value once: 19 also stands for the a of *policía*, 30 for the s of *ellos*; these are counted as slips.

The sheet names it the key of General Díez Gutiérrez, but it is not one of the two published keys of his (`diezgutierrez1878`, `diezgutierrez1878b`).

Evidence: The ministry's decipherment under the text (9925 p. 12).

## Test

Four words and 21 numbers: no test is possible.

The rest of the telegram is in clear: Guzmán has no key for the message of that day and asks for it by the next mail; he guesses what it says.

## Words with a slip

The word, and in brackets what the key gives:

- 9925 p. 12: *policía* (policie), *ellos* (elloc)

## What was checked

- The key was run over all the signs by script (decode.py --check): the counts are in the table.
- Compared with the scan in the review by an AI agent: 9925 p. 12: all 21 numbers and the decipherment on the sheet.
- No person has checked the images or the texts.
- The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.

## Transcription doubts

- none: every number was compared with the scan in the review, and all agree.

## Remaining gaps

- none

## Escalation

- [x] siblings: the contributor went through the files page by page; no other telegram in this key was found.
- [x] clear-pages: used.
- [x] known-keys: compared by script with the letter keys of the repository, by the contributor; none fits.
- [x] print: not searched; the reading does not depend on it.
- [x] key-rebuild: the cells that do not occur stay empty.
- [x] retry: the slips were looked at again on the scans in the review.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5578, CC BY 4.0): the telegram, the copies, the key and the readings. Counts and checks: the review (AI agent).
