# bonilla1879: Governor Bonilla, Puebla, to the Minister of War, 11 June and 15 November 1879

Status: already solved. The War Ministry deciphered both telegrams, and the clear text is in the same file. This folder adds the key and the copies.
Found by tox5tox5 (issue #4425, 27 December 2026). Method: key recovered based on adjacent plaintext.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/11850, on Memórica México. PDF pages.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11850 p. 90](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11850.pdf#page=90) | Gov. Bonilla | Puebla, 1879-06-11 | 11850 p. 90, on the page | 19 | 5 | 5 | 0 | 0 |
| [11850 p. 169](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11850.pdf#page=169) | Gov. Bonilla | Puebla, 1879-11-15 | 11850 p. 171 | 80 | 12 | 8 | 4 | 0 |
| all | | | | 99 | 17 | 13 | 4 | 0 |

In June the governor passes on a warning about men who could not be arrested in Morelos. In November he sends the State troops back towards Huejotzingo. Neither telegram was in the catalogue. The commander in the same town, General Enríquez, had another key: [enriquez1879](../enriquez1879/NOTES.md).

## The key

The units figure gives the letter within a row, the tens figure one of three rows. A dash is a cell without a letter.

| tens \ units | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| **2, 4, 9** | a | f | e | g | d | h | c | i | b | j |
| **3, 6, 8** | - | - | n | o | m | p | ll | q | l | r |
| **1, 5, 7** | s | - | x | z | - | - | u | - | t | - |

*j*, *p*, *ll* and *x* stand on one number each. The key fits none of the repository: the best agreement with 671 key files is 18 %.

## Test

Made again in the review by script. The 15 numbers known from the telegram of June stand for 21 of the 80 numbers of November, and 20 of them are right. That is a small test. The contributor has the same figures, 20 right, 1 wrong, 59 not covered. With both telegrams 96 of 99 numbers agree with the text.

The text is too short for the statistical test of the repository (`_validate.py`, validation.tsv): its verdict is "underdetermined", because a key fitted to the shuffled numbers scores as well. The evidence is the clear copies and the regular table.

## Words with a slip

The word, and in brackets what the numbers give:

- 11850 p. 169: *las* (fas), *estado* (eatado), *que* (qu), *caballos* (caballns)

The telegram of November has *volvieron* in clear, the copy *volvieran* (contributor).

## What was checked

- The key was run over all 99 numbers by script. The pages were not compared with the scans.
- The scans are linked, not copied. No person has checked the images or the texts.
- Not searched: the printed literature, DECODE.

## Transcription doubts

- none: the contributor marks no number as doubtful.

## Remaining gaps

- none: every cipher word is settled by the key or by the clear text of the time.

## Escalation

- [x] siblings: the contributor went through exp. 11850 and found two telegrams of Bonilla in this key.
- [x] clear-pages: both telegrams.
- [x] known-keys: compared with 671 key files of the repository; none fits.
- [x] print: not searched; the texts have clear copies of the time.
- [x] key-rebuild: a regular table; the empty cells do not occur.
- [x] retry: the contributor looked at the slips again.

## Credit

tox5tox5, with Claude Opus 5.6 (issue #4425, CC BY 4.0): the telegrams, the copies, the keys and the Spanish readings. English texts and counts: the review (AI agent).
