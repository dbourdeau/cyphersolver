# herrera1871: Governor Francisco Hernández y Hernández, Veracruz, to the Minister of War, 19 December 1871, "Clave diputado Herrera"

Status: already solved. 14 of 14 cipher words (100.0%): 13 straight from the key, 1 from a clear text of the time; 0 holes.
Found by tox5tox5 (issue #5904, 1 January 2027). Method: key recovered based on adjacent plaintext.
Catalogue: none.

The Ministry had the clear text. This folder adds the key, which the telegram itself calls "Clave diputado Herrera", and the copy.

[Reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [9846 p. 156](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9846.pdf#page=156) | Governor Francisco Hernández y Hernández to the Minister of War | Veracruz, 19 December 1871 | p. 268 | 58 | 14 | 13 | 1 | 0 | read |

Together: 58 signs, 14 cipher words, 13 from the key, 1 more from a clear text of the time, 0 holes (14 of 14, 100.0%).

## The key

Every letter but i is replaced by its neighbour in the Spanish alphabet: a, c, d, e and q to y by the next one, j to p by the one before; i becomes a.

| letter | signs |
|---|---|
| a | b |
| c | d |
| d | e |
| e | f |
| i | a |
| j | i |
| l | j |
| m | l |
| n | m |
| o | ñ |
| p | o |
| q | r |
| r | s |
| s | t |
| t | u |
| u | v |
| y | z |

Evidence: The clear note on p. 268: the same sentence word for word. It is undated and lies far from the telegram.

## Remarks

- b, f, g, h, ñ, v, x and z do not occur. We leave them open and do not fill them in from the pattern.
- c, j, p, q and y stand once each.
- *indudable* lacks the letter for b: the word comes from the clear note.
- Who the deputy Herrera was is not known (contributor).
- The minister's answer of the same day, in clear: if there is proof of the guilt of the person, he must be proceeded against.
- The telegram accuses José María Mata by name. That is the governor's claim, not a finding.

## Words that the signs do not give exactly

The word, and in brackets what the key gives. "Hole" = no clear text of the time settles it.

- 9846 p. 156: *indudable* (indudale)

## Test

The statistical test of the repository (docs/_validate.py, letters of the key alone): 58 signs, 17 kinds; verdict: too short. The text is too short for it.

## What was checked

- The key was run over all the signs by script (decode.py --check), and the reading was compared with its output (docs/_replay.py): the counts are in the table.
- The scan was not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts.
- The printed literature and DECODE were not searched for this telegram.

## Transcription doubts

- none settled by guess: the contributor's transcription is kept as posted. Where the signs do not give the word, the word is in the list above, as a hole or as settled by a clear text of the time.

## Remaining gaps

- none

## Escalation

- [x] siblings: the contributor went through the file page by page; the telegram found in this key is that of the table.
- [x] clear-pages: used.
- [x] known-keys: compared by script with the key files of the repository, in both directions: the best, 10 of 17 letters, are one-step shifts in newspaper notices, which is another key.
- [x] print: not searched; the reading does not rest on it.
- [x] key-rebuild: the signs that do not occur stay out of the key file.
- [x] retry: the count was made again by script in the review, word by word.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5904, CC BY 4.0): the copies, the key, the readings and the translations. The War Ministry of the time: its clear text. Counts and checks: the review (AI agent). Images: AHSEDENA, Memórica México (linked, not copied).
