# montesinos1879: Ignacio Montesinos, military commander of Veracruz, to the War Ministry, three telegrams, August 1879

Status: already solved. The clear copies of the time are in the same file. This folder adds the key and the copies. Key alone: 85 of 109 cipher words; with the clear copies 109.
Found by tox5tox5 (issue #5574, December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11997 pp. 187-189](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11997.pdf#page=187) | Ignacio Montesinos | Veracruz, 1879-08-18 | pp. 190-191 | 287 | 52 | 38 | 14 | 0 |
| [11997 pp. 193-195](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11997.pdf#page=193) | Ignacio Montesinos | Veracruz, 1879-08-19 | pp. 196-197 | 280 | 44 | 37 | 7 | 0 |
| [11997 p. 198](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11997.pdf#page=198) | Ignacio Montesinos | Veracruz, 1879-08-28 | p. 200 | 82 | 13 | 10 | 3 | 0 |

Together: 649 numbers, 109 cipher words, 85 from the key, 24 more from the clear copies, 0 not settled.

## The key

| first figure | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| 7, 8, 9 | a | b | d | e | g | h | i | c | f |
| 1, 2, 3 | j | l | m | n | o | p | q | ll | ñ |
| 4, 5, 6 | r | s | u | v | y | z |  | t | x |

Not seen: 11, 13, 17, 18, 19, 59, 65, 69, 75, 76, 79, 86; they are filled from the pattern. 38 and 39 occur only as slips.

Evidence: The clear copies of the ministry (11997 pp. 190-191, 196-197, 200).

## Test

By the contributor 625 of the 649 numbers agree with the clear copies. docs/_validate.py was run on the numbers (validation.tsv), result in profile.json.

The cipher and the clear copy differ in places. In the first telegram the cipher names General *Peza*, the clear copy General *Terán*. In the second the cipher has *comprendidos*, the clear copy *comprometidos*. The words of the cipher are kept.

The revolt itself is in three telegrams of Mier y Terán of June 1879, in [mierteran1879b](../mierteran1879b/NOTES.md).

## Words with a slip

The word, and in brackets what the key gives:

- 11997 pp. 187-189: *Suprema* (suprma), *Corte* (crr?te), *pide* (piñe), *remitan* (remipan), *actuaciones* (actuacionis), *creo* (crio), *de* (di), *deber* (lleber), *manifestar* (manicestar), *fiscal* (fircal), *diligencias* (diligenceas), *grave* (irave), *el* (nl), *espediente* (espedienpe)
- 11997 pp. 193-195: *competencia* (conpetencia), *Galindo* (gamindo), *comprendidos* (comprendidpu), *estricta* (ertricta), *incomunicación* (incomsnicacion), *Enríquez* (enrriquez), *veintitres* (veititres)
- 11997 p. 198: *competencia* (compvtencia), *comandancia* (comandamcia), *informe* (inforue)

## What was checked

- The key was run over all the signs by script (decode.py --check): the counts are in the table.
- Compared with the scan in the review by an AI agent: 11997 pp. 187-189: all numbers and the clear copy.
- Compared with the scan in the review by an AI agent: 11997 pp. 193-195: all numbers and the clear copy.
- Compared with the scan in the review by an AI agent: 11997 p. 198: all numbers and the clear copy.
- No person has checked the images or the texts.
- The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.

## Transcription doubts

- The first sheet has a clear *y* inside *corte* (41 y 48 84).
- The third telegram is of 28 or 29 August; the figure is not clear.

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

tox5tox5, with Claude (Anthropic) (issue #5574, CC BY 4.0): the telegrams, the copies, the key and the readings. Counts and checks: the review (AI agent).
