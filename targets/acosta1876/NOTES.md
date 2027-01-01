# acosta1876: Daniel Acosta, Mascota, to General Ceballos, 13 March 1876

Status: already solved. 19 of 19 cipher words (100.0%): 10 straight from the key, 9 from a clear text of the time; 0 holes.
Found by tox5tox5 (issue #5719, December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

The hunt notes of this repository list the page with its clear text (research/hunt_2026-12-23/mexico/held.json, 23 December 2026). tox5tox5 worked out the key and copied the telegram.

[Reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [10831 p. 248](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10831.pdf#page=248) | Daniel Acosta to Gen. José Ceballos | Mascota, 13 March 1876 | below the cipher | 139 | 19 | 10 | 9 | 0 | read |

Together: 139 signs, 19 cipher words, 10 from the key, 9 more from a clear text of the time, 0 holes (19 of 19, 100.0%).

## The key

| letter | signs |
|---|---|
| a | a, w |
| b | b |
| c | c |
| d | d |
| e | ph |
| f | f |
| g | g |
| i | ñ |
| k | k |
| l | l |
| m | m |
| n | n |
| o | 9 |
| p | p |
| r | r |
| s | s |
| t | t |
| u | u, x |
| z | z |

Evidence: The clear text of the time under the cipher. Nine of the 19 words have a slip and are taken from it.

## Remarks

- *parque* after *urgente* is supplied by the clear text; the contributor puts it in brackets.

## Words that the signs do not give exactly

The word, and in brackets what the key gives. "Hole" = no clear text of the time settles it.

- 10831 p. 248: *urgente* (urgesitnk), *porque* (porgue), *mañana* (maiana), *fuerzas* (fuerzaums), *superiores* (mdperiorpps), *teniendo* (tpcniendo), *nosotros* (nosotrol), *poquísimo* (poguisimo), *parque* (pargue); signs left over: m b (mb)

## Test

The statistical test of the repository (docs/_validate.py, letters of the key alone): 139 signs, 21 kinds; verdict: underdetermined.

## What was checked

- The key was run over all the signs by script (decode.py --check), and the reading was compared with its output (docs/_replay.py): the counts are in the table.
- The scan was not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts.
- The printed literature and DECODE were not searched for these telegrams.

## Transcription doubts

- none settled by guess: the sheets are clerks' copies and the contributor's transcription is kept as posted. Where the signs do not give the word, the word is in the list above, as a hole or as settled by a clear text of the time. No separate search for doubtful signs on the scans was made; "What was checked" says which sheets were compared.

## Remaining gaps

- none

## Escalation

- [x] siblings: the contributor went through the files page by page; the telegrams found in this key are those of the table.
- [x] clear-pages: used.
- [x] known-keys: a change of the vowels only; no table of the repository is the same (contributor).
- [x] print: not searched; the reading does not rest on it.
- [x] key-rebuild: the signs that do not occur stay out of the key file.
- [x] retry: the count was made again by script in the review, word by word.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5719, CC BY 4.0): the copies, the key, the readings and the translations. Daniel Bourdeau (hunt notes of this repository, 23 December 2026): the list of pages. Counts and checks: the review (AI agent). Images: AHSEDENA, Memórica México (linked, not copied).
