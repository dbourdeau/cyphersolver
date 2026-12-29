# andrade1880: J. Antonio Andrade, Puebla, to the Minister of War, 25 June 1880

Status: already solved. The War Ministry deciphered the telegram, and the clear copy is in the same file. This folder adds the key and the copies.
Found by tox5tox5 (issue #4954, 29 December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11772 pp. 55-56](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11772.pdf#page=55) | J. Antonio Andrade | Puebla, 1880-06-25 | 11772 p. 57 | 108 | 18 | 12 | 6 | 0 |

## The key

| tens \ units | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| **1, 4, 7** | - | a | - | c | d | e | f | g | - | i |
| **2, 5, 8** | - | - | l | - | m | n | - | o | p | - |
| **3, 6, 9** | - | r | s | t | u | - | - | - | z | - |

Each letter has three numbers with the same units figure; the tens figures of a row go together. A dash is a number that does not occur.

The nearest key in the repository is [aguirre1880](../aguirre1880/NOTES.md), which shares 28 numbers with this one; 19 of them have the same letter. It is another key.

## Words with a slip

The word, and in brackets what the key gives:

- 11772 pp. 55-56: *reconcentrar* (r?concentrar), *martinez* (uartinez), *por* (pot), *en* (e?), *infantes* (infant?s), *contar* (aontar)

## What was checked

- The key was run over all 108 numbers by script: 12 of 18 cipher words come out whole, 6 have a slip that the clear copy settles, 0 are not settled.
- Held out by halves, with the values learned from one half only: 40 right, 1 wrong, 13 not known; the other way 43, 1, 10. The contributor gives the same figures.
- The statistical test of the repository (`_validate.py`, run in the review on what the key gives, slips included) passes: the reading scores -2.054 per letter, the best key fitted to the shuffled numbers -2.427, the best of 200 random keys -4.238.
- 11772 pp. 55-56: Compared with the scan in the review by an AI agent: no difference in the numbers.
- By the contributor, the numbers were compared with the images a second time by the same reader. No person has checked the images or the texts.
- Compared by script with the 1996 key files of the repository: none fits.
- Not searched: the printed literature, DECODE.

## Transcription doubts

- none marked. The clear copy has *del Coronel* where the telegram has *El Coronel*.

## Remaining gaps

- none

## Escalation

- [x] siblings: the contributor went through the file; no other telegram in this key was found.
- [x] clear-pages: used.
- [x] known-keys: compared by script with 1996 key files; none fits.
- [x] print: not searched.
- [x] key-rebuild: the table is regular; the empty cells do not occur.
- [x] retry: the contributor looked at the slips again.

## Credit

tox5tox5, with Claude (issue #4954, CC BY 4.0): the telegram, the copies, the key and the Spanish readings. English texts and counts: the review (AI agent).
