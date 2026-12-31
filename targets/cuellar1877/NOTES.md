# cuellar1877: General R. Cuéllar, Matamoros, to the Minister of War, 3 November 1877

Status: already solved. The War Ministry deciphered the telegram, and the clear copy is in the same file. This folder adds the key and the copies.
Found by tox5tox5 (issue #4505, 27 December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11685 pp. 87-88](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11685.pdf#page=87) | Gen. R. Cuéllar | Matamoros, 1877-11-03 | 11685 p. 89 | 155 | 29 | 25 | 2 | 2 |

## The key

One number for one letter, more than one number for some letters, about in the order of the alphabet by tens:

- 20s: 21 c, 22 a, 23 d, 24 b, 25 g, 26 e, 27 h, 28 f
- 30s: 32 i, 34 j, 35 l, 36 m, 37 ll, 38 n
- 40s: 41 o, 42 q, 43 p, 44 s, 45 r, 46 u and v, 49 t
- outside these runs: 13 o, 16 v, 17 u, 39 a, 53 d, 59 a, 62 a, 77 e

16, 17, 25, 34, 37, 39, 53, 62 and 77 rest on one sign each. 25 is *g* by its place between *b* and *h* (*redugeron*); it could be a second *j*. The key is not that of [canales1878](../canales1878/NOTES.md), which General Canales used in the same town in the same weeks, nor that of [naranjo1877](../naranjo1877/NOTES.md).

## Test

Made by the contributor, not made again: the values of the first half give 71 numbers of the second half right, 5 wrong and 10 are not covered; the other way 63, 2 and 4.

The statistical test of the repository (`_validate.py`) passes: the reading scores -2.446 per letter, the best key fitted to the shuffled numbers -2.957.

## Where the cipher and the clear copy differ

By the contributor, the clerk of 1877 left gaps and wrote *arrojaron*; the cipher has *de las villas espresadas robaron*. So *villas* and *espresadas*, which have a slip, are not settled by the copy; the sense gives them. In *falta[n]* the *n* is supplied.

## Words with a slip

The word, and in brackets what the key gives:

- 11685 pp. 87-88: *autoridades* (autoridadfs), *archivo* (ar?hqvo)
- 11685 pp. 87-88, not settled: *villas* (uilcs), *espresadas* (essresadas)

## What was checked

- The key was run over all 155 signs by script: 25 of 29 cipher words come out whole, 2 have a slip that the clear copy settles, 2 are not settled.
- All 155 numbers compared with the scan (11685 pp. 87-88) in the review: no difference. The clear copy on p. 89 was not opened. No person has checked the images or the texts.
- Not searched: the printed literature, DECODE.

## Transcription doubts

- none: the contributor marked no sign as doubtful in this group.

## Remaining gaps

- *villas* (46 32 35 21 44) and *espresadas* (26 44 44 45 26 44 62 23 59 44) - blocker: no-key-material; slips in the numbers, and the clear copy has a gap here

- 9920 p. 24 (added 31 December 2026): 10 of 29 cipher words - blocker: no-key-material; wrong or unknown numbers and no clear copy

## Escalation

- [x] siblings: the contributor went through the file; no other item in this key was found.
- [x] clear-pages: used.
- [x] known-keys: compared by script with 1757 key files of the repository; none fits.
- [x] print: not searched.
- [x] key-rebuild: the empty cells do not occur.
- [x] retry: the contributor looked at the slips again.

## Credit

tox5tox5, with Claude Opus 5.6 (issue #4505, CC BY 4.0): the telegram, the copies, the key and the Spanish readings. English texts and counts: the review (AI agent).

## A telegram of 2 April 1878, decoded, not read (issue #5578)

Added on 31 December 2026 from issue #5578 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_9920.md) · [English](translation_9920.md) · [numbers](transcription_9920.txt) · [word by word](words_9920.tsv) · [check](decode_9920.py) · [new cells](key_9920.tsv)

Signed "Clave B Arriaga". Most of it comes from the key of November 1877, but there is no clear copy, and ten words have a wrong or unknown number.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [9920 p. 24](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9920.pdf#page=24) | R. Cuéllar | Matamoros, 1878-04-02 | none found | 157 | 29 | 19 | 0 | 10 |

Together: 157 numbers, 29 cipher words, 19 from the key, 0 more from the clear copies, 10 not settled.

Words with a slip (the word, and in brackets what the key gives):

- 9920 p. 24: *plaza* (pla?a), *Texas* (?f?as), *están* (est?n), *doscientos* (dosientos), *y* (?), *recibir* (dfrecibir), *órdenes* (orgenes), *completo* (compgeao), *Aguilar* (agsilar), *Escobedo* (cscobedo)

Checks:

- The key was run over all the signs by script (decode_9920.py --check): the counts are in the table.
- Compared with the scan in the review by an AI agent: 9920 p. 24: all 157 numbers.
- No person has checked the images or the texts.
- The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.
- The count of the folder (27 of 29) is that of the telegram of 1877; this one is not in it.

Credit: tox5tox5, with Claude (Anthropic) (issue #5578): the find, the copies and the readings.
