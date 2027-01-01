# martinez1876b: General Pedro Martínez, Buena Vista, to the Minister of War, 25 October 1876

Status: read in part. 30 of 41 cipher words (73.2%): 30 straight from the key; 11 holes.
Found by tox5tox5 (issue #5730, December 2026). Method: key recovered from ciphertext-only.
Catalogue: none.

**A partial key was first in the hunt notes of this repository** (research/hunt_2026-12-23/mexico3/held.json, 23 December 2026). tox5tox5 corrected six of its values (b = a, a = h, 8 = o, 5 = g, d = c, p = m), added others, and read the whole telegram.

[Reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11364 p. 189](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11364.pdf#page=189) | Gen. Pedro Martínez to the Minister of War | Buena Vista, 25 October 1876 | none | 188 | 41 | 30 | 0 | 11 | read in part |

Together: 188 signs, 41 cipher words, 30 from the key, 0 more from a clear text of the time, 11 holes (30 of 41, 73.2%).

## The key

| letter | signs |
|---|---|
| a | b |
| b | c |
| c | d |
| d | 2 |
| e | 3 |
| g | 5 |
| h | a |
| i | g |
| l | n |
| ll | ñ |
| m | p |
| n | o |
| o | 8 |
| p | j |
| q | s |
| r | t |
| s | h |
| t | i |
| u | u |
| v | v |
| y | y |
| z | z |

Evidence: The sentences, and the places named: Matehuala, Guadalcázar, Negritos, La Hincada.

## Remarks

- *a* and *o* are confused on the sheet in nine words (*ardenes*, *Motehuala*, *Negritas*); these are holes.
- *f* and *v* are one sign. *a* = h and *ñ* = ll stand once each.
- Martínez used another key in the same week: [martinez1876](../martinez1876/NOTES.md).

## Words that the signs do not give exactly

The word, and in brackets what the key gives. "Hole" = no clear text of the time settles it.

- 11364 p. 189: *órdenes* (ardenes) hole, *Matehuala* (motehuala) hole, *instrucciones* (instrucsiones) hole, *Guadalcázar* (guadolcazar) hole, *los* (las) hole, *Negritos* (negritas) hole, *avanzo* (abansa) hole, *Hincada* (incado) hole, *para* (pora) hole, *fuerzas* (vuersas) hole, *puntos* (puntas) hole; signs left over: y (y)

## Test

The statistical test of the repository (docs/_validate.py, letters of the key alone): 188 signs, 22 kinds; verdict: pass.

## What was checked

- The key was run over all the signs by script (decode.py --check), and the reading was compared with its output (docs/_replay.py): the counts are in the table.
- 11364 p. 189: compared with the public scan in the review by an AI agent (the sheet): https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11364.pdf#page=189
- No person has checked the images or the texts.
- The printed literature and DECODE were not searched for these telegrams.

## Transcription doubts

- none settled by guess: the sheets are clerks' copies and the contributor's transcription is kept as posted. Where the signs do not give the word, the word is in the list above, as a hole or as settled by a clear text of the time. No separate search for doubtful signs on the scans was made; "What was checked" says which sheets were compared.

## Remaining gaps

- 11364 p. 189: 11 of 41 cipher words: not sure or not read. Blocker: illegible; garbled on the only copy known; no clear text of the time was found for them.

## Escalation

- [x] siblings: the contributor went through the files page by page; the telegrams found in this key are those of the table.
- [x] clear-pages: none was found in the file.
- [x] known-keys: compared by script with the keys of the repository, by the contributor; the best agrees in 6 of 17 signs, which is chance.
- [x] print: not searched; the reading does not rest on it.
- [x] key-rebuild: the signs that do not occur stay out of the key file.
- [x] retry: the count was made again by script in the review, word by word.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5730, CC BY 4.0): the copies, the key, the readings and the translations. Daniel Bourdeau (hunt notes of this repository, 23 December 2026): a partial key. Counts and checks: the review (AI agent). Images: AHSEDENA, Memórica México (linked, not copied).
