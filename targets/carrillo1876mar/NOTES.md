# carrillo1876mar: General Marcos Carrillo, Veracruz, and the Minister of War, March to July 1876, "Clave del Presidente"

Status: already solved. 5 telegrams: 5 read. 55 of 55 cipher words (100.0%): 53 straight from the key, 2 from a clear text of the time; 0 holes.
Found by tox5tox5 (issues #5688 and #5694, December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

The hunt notes of this repository list three of the pages with their clear texts (research/hunt_2026-12-23/mexico/held.json, 23 December 2026: files 11637 and 11635). tox5tox5 worked out the key and adds the two telegrams of March.

[Reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11627 p. 170](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11627.pdf#page=170) | Gen. Marcos Carrillo to the Minister of War | Veracruz, 30 March 1876 | above the cipher, and below | 49 | 11 | 10 | 1 | 0 | read |
| [11627 p. 176](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11627.pdf#page=176) | Gen. Marcos Carrillo to the Minister of War | Veracruz, 30 March 1876 | above the cipher | 22 | 4 | 4 | 0 | 0 | read |
| [11637 p. 9](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11637.pdf#page=9) | the Minister of War, I. Mejía to Gen. Marcos Carrillo | Mexico City, 30 June 1876 | the same page | 69 | 15 | 14 | 1 | 0 | read |
| [11635 p. 55](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11635.pdf#page=55) | Gen. Marcos Carrillo to the Minister of War | Veracruz, 4 July 1876 | none | 67 | 15 | 15 | 0 | 0 | read |
| [11637 p. 87](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11637.pdf#page=87) | the Minister of War, I. Mejía to Gen. Marcos Carrillo | Mexico City, 9 July 1876 | the same page | 57 | 10 | 10 | 0 | 0 | read |

Together: 264 signs, 55 cipher words, 53 from the key, 2 more from a clear text of the time, 0 holes (55 of 55, 100.0%).

## The key

| letter | signs |
|---|---|
| a | c |
| b | i |
| c | a |
| d | n |
| e | t |
| f | ll |
| g | m |
| h | 1 |
| i | b |
| l | r |
| m | f |
| n | d |
| o | 6 |
| p | 7 |
| q | 8 |
| r | g |
| s | p |
| t | 9, q |
| u | k |
| v | h |
| y | 10 |
| z | x |

Evidence: The clear texts of four telegrams. The fifth, of 4 July, has none and comes out of the key without a hole (15 of 15 words).

## Remarks

- The ministry writes *q* for the sign *9* in its telegrams.
- 1 = h stands once.
- **Not counted here:** a telegram of Carrillo of 24 July 1876 (11637 p. 30, repeated pp. 51-52) has sixteen numbers in another key: 71 94 48 27 29 34 62 96 33 29 59 96 59 95 29 33. The contributor reads *mándame ... Tlacotalpan* style words from the pattern alone (71, 62 = m; 94, 29 = a; 48, 33 = n; 27 = d; 34 = r; 96 = i; 59 = t; 95 = l). Sixteen signs are too few to test it, so it is a probable reading only; the hunt notes have it as "NOT READ".

## Words that the signs do not give exactly

The word, and in brackets what the key gives. "Hole" = no clear text of the time settles it.

- 11627 p. 170: *hombres* (homares)
- 11637 p. 9: *viene* (uiene)

## Test

The statistical test of the repository (docs/_validate.py, letters of the key alone): 264 signs, 23 kinds; verdict: pass.

## What was checked

- The key was run over all the signs by script (decode.py --check), and the reading was compared with its output (docs/_replay.py): the counts are in the table.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts.
- The printed literature and DECODE were not searched for these telegrams.

## Transcription doubts

- none settled by guess: the sheets are clerks' copies and the contributor's transcription is kept as posted. Where the signs do not give the word, the word is in the list above, as a hole or as settled by a clear text of the time. No separate search for doubtful signs on the scans was made; "What was checked" says which sheets were compared.

## Remaining gaps

- none

## Escalation

- [x] siblings: the contributor went through the files page by page; the telegrams found in this key are those of the table.
- [x] clear-pages: used.
- [x] known-keys: compared by script with the keys of the repository, by the contributor; the best agree in 5 of 11 signs, which is chance.
- [x] print: not searched; the reading does not rest on it.
- [x] key-rebuild: the signs that do not occur stay out of the key file.
- [x] retry: the count was made again by script in the review, word by word.

## Credit

tox5tox5, with Claude (Anthropic) (issues #5688 and #5694, CC BY 4.0): the copies, the key, the readings and the translations. Daniel Bourdeau (hunt notes of this repository, 23 December 2026): the list of pages. Counts and checks: the review (AI agent). Images: AHSEDENA, Memórica México (linked, not copied).
