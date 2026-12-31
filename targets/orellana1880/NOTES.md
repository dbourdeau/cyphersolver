# orellana1880: Miguel Orellana Nogueras, Actopan, to the Minister of War, 13 May 1880 (received 14 May)

Status: already solved. The clear copy of the time is in the same file. This folder adds the key and the copies. Key alone: 13 of 25 cipher words; with the clear copy 23.
Found by tox5tox5 (issue #5348, December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11879 pp. 30-31](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11879.pdf#page=30) | Miguel Orellana Nogueras | Actopan, 1880-05-14 | p. 32 | 160 | 25 | 13 | 10 | 2 |

Together: 160 numbers, 25 cipher words, 13 from the key, 10 more from the clear copies, 2 not settled.

## The key

| units \ tens | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| **1, 3, 4** | r | q | p | - | o | l | m | n | s |
| **2, 6, 9** | h | g | f | a | e | b | c | d | i |
| **5, 7, 8** | - | ? | - | t | y | u | v | x | ? |

Two cells are open: 95 and 98 stand where *s* is needed (perhaps *z*), and 25 stands once where *q* is needed. *g*, *y* and *x* rest on one number each (contributor).

Evidence: The clear copy of the time (11879 p. 32): 145 of the 160 numbers agree.

## Test

The statistical test of the repository (`docs/_validate.py`) **fails**: the reading by the key alone scores -2.818 per letter, no better than keys fitted to shuffled numbers (-2.671). The key rests on the clear copy.

## Remarks

The clear copy says more than the cipher: “preparativos revolucionarios; que es necesario y conveniente mandara federacion”. The cipher has *preparativos que sería conveniente mandara Federacion*. So *que* and *sería*, which have a number without a value and are not in the copy, stay open. An AI agent saw the copy in the review: it is as the contributor gives it.

## Words with a slip

The word, and in brackets what the key gives:

- 11879 pp. 30-31: *Huauchinango* (huachiningo), *baterias* (baayrias), *pueblos* (puebb?), *están* (estad), *haciendo* (hdcienno), *preparativos* (pheparativvs), *conveniente* (cenveniente), *mandara* (mtndara), *doscientos* (do?cientos), *mañana* (manana). Not settled: *que* (25 68 56 = ?ue), *seria* (95 59 14 96 42 = ?eria)

## What was checked

- The key was run over all the signs by script (decode.py --check): the counts are in the table.
- Compared with the public scans in the review by an AI agent: 11879 pp. 30-31 (first sheet (p. 30) and the clear copy (p. 32)). They agree.
- No person has checked the images or the texts.
- A short web search on 30 December 2026 found no print of these telegrams. The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.

## Transcription doubts

- none marked by the contributor.

## Remaining gaps

- 11879 pp. 30-31: 2 of 25 words not settled - blocker: no-key-material; the clear copy of the time has a blank here or does not settle them.

## Escalation

- [x] siblings: the contributor went through the files; the telegrams found in this key are those of the table.
- [x] clear-pages: used.
- [x] known-keys: By the contributor the key is not that of [orellana1881](../orellana1881/NOTES.md), nor his key of 1884, and no other table of the project reads the telegram.
- [x] print: a short web search only.
- [x] key-rebuild: the cells that do not occur stay empty.
- [x] retry: the contributor looked at the slips again.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5348): the telegrams, the copies, the key and the readings. Counts and checks: the review (AI agent).
