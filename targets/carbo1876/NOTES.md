# carbo1876: General José G. Carbó, Cocula, to General Ceballos, 25 March 1876: a probable reading

Status: read in part. 5 of 8 cipher words (62.5%): 5 straight from the key; 3 holes.
Found by tox5tox5 (issue #5719, December 2026). Method: key recovered from ciphertext-only.
Catalogue: none.

**Probable, not proved.** The key was made from the text alone, and there is nothing to test it on: 54 signs, 17 values, no clear text, no second telegram. Three of the eight words have a slip.

[Reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [10831 p. 496](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10831.pdf#page=496) | Gen. José G. Carbó to Gen. José Ceballos | Cocula, 25 March 1876 | none | 54 | 8 | 5 | 0 | 3 | read in part |

Together: 54 signs, 8 cipher words, 5 from the key, 0 more from a clear text of the time, 3 holes (5 of 8, 62.5%).

## The key

| letter | signs |
|---|---|
| a | e |
| b | m |
| c | c, o |
| d | f |
| e | p |
| h | g |
| i | k |
| l | q |
| m | b |
| n | n |
| o | r |
| p | y |
| r | z |
| s | h |
| t | ñ |
| u | i |

Evidence: The sentence only: "En hacienda Carmen hay un depósito de armamento".

## Remarks

- *c* = c stands once, at the head of *Carmen*, where the key wants *o*; it may be a clear letter.
- Carbó's telegrams of 1879 to 1882 are in [neri1879](../neri1879/NOTES.md), that of 1883 in [carbo1883](../carbo1883/NOTES.md): other keys.

## Words that the signs do not give exactly

The word, and in brackets what the key gives. "Hole" = no clear text of the time settles it.

- 10831 p. 496: *un* (uc) hole, *armamento* (armameato) hole, *descubrirla* (descubrila) hole

## Test

The statistical test of the repository (docs/_validate.py, letters of the key alone): 54 signs, 17 kinds; verdict: too short. The text is too short for it.

## What was checked

- The key was run over all the signs by script (decode.py --check), and the reading was compared with its output (docs/_replay.py): the counts are in the table.
- The scan was not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts.
- The printed literature and DECODE were not searched for these telegrams.

## Transcription doubts

- none settled by guess: the sheets are clerks' copies and the contributor's transcription is kept as posted. Where the signs do not give the word, the word is in the list above, as a hole or as settled by a clear text of the time. No separate search for doubtful signs on the scans was made; "What was checked" says which sheets were compared.

## Remaining gaps

- the key: not sure or not read. Blocker: too-short; no second telegram and no clear text to test it on.
- 10831 p. 496: 3 of 8 cipher words: not sure or not read. Blocker: illegible; garbled on the only copy known; no clear text of the time was found for them.

## Escalation

- [x] siblings: the contributor went through the files page by page; the telegrams found in this key are those of the table.
- [x] clear-pages: none was found in the file.
- [x] known-keys: compared by script with the keys of the repository in both directions, by the contributor; the best agree in 3 of 16 signs, which is chance.
- [x] print: not searched; the reading does not rest on it.
- [x] key-rebuild: the signs that do not occur stay out of the key file.
- [x] retry: the count was made again by script in the review, word by word.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5719, CC BY 4.0): the copies, the key, the readings and the translations. Counts and checks: the review (AI agent). Images: AHSEDENA, Memórica México (linked, not copied).
