# romano1880: General L. Romano, Tepic, to the War Ministry by way of General Tolentino, 29 June 1880

Status: already solved. General Tolentino's staff wrote the clear text on the pages after the telegram. This folder adds the key and the copies. Key alone: 88 of 94 cipher words; with the clear copies 94.
Found by tox5tox5 (issue #5572, December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [12067 pp. 174, 172](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12067.pdf#page=174) | L. Romano | Tepic, 1880-06-29 | pp. 176-177 | 402 | 94 | 88 | 6 | 0 |

Together: 402 numbers, 94 cipher words, 88 from the key, 6 more from the clear copies, 0 not settled.

## The key

| first figure | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1, 2, 4 | g | a | f | b, v | c | e | h | j | d |  |
| 3, 5, 6 | p | l | o | ll | m |  | q | rr | n | r |
| 7, 8, 9 | z | s | i, y | t | u |  |  |  |  |  |

Words: 100 *el*, 101 *de*, 102 *por*, 103 *para*, 104 *en*, 105 *con*, 112 *fuerza*, 126 *San Blas*, 140 *batallón*, 143 *artillería*. It is not the key that Romano used in 1884 (issue #4954).

Evidence: The clear copy of Tolentino's staff (12067 pp. 176-177).

## Test

The key rests on the clear copy; docs/_validate.py was run on the numbers (validation.tsv), result in profile.json.

The telegram went from Tepic to General Tolentino, who was to send it on. Montesinos' ten telegrams to Tolentino on the same affair are in [tolentino1879](../tolentino1879/NOTES.md), General González' five in [gonzalez1880b](../gonzalez1880b/NOTES.md).

## Words with a slip

The word, and in brackets what the key gives:

- 12067 pp. 174, 172: *hacienda* (hacijnda), *algunos* (algunol), *conducida* (cond?cida), *correo* (corrjo), *cerrar* (cerr?r), *último* (ustimo)

## What was checked

- The key was run over all the signs by script (decode.py --check): the counts are in the table.
- Compared with the scan in the review by an AI agent: 12067 pp. 174, 172: all numbers and the clear copy. The copy here is the agent's own.
- No person has checked the images or the texts.
- The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.

## Transcription doubts

- The review copied the sheet again from the scan. The contributor's list of numbers follows the clear words, so it is not a second copy of the sheet.

## Remaining gaps

- none

## Escalation

- [x] siblings: the contributor went through the file; no other telegram in this key was found.
- [x] clear-pages: used.
- [x] known-keys: compared by script with the letter keys of the repository, by the contributor; none fits.
- [x] print: not searched; the reading does not depend on it.
- [x] key-rebuild: the cells that do not occur stay empty.
- [x] retry: the slips were looked at again on the scans in the review.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5572, CC BY 4.0): the telegram, the copies, the key and the readings. Counts and checks: the review (AI agent).
