# mendez1882: Governor Juan N. Méndez, Puebla, to the Minister of War, 26 August 1882

Status: already solved. The War Ministry deciphered the telegram, and the clear copy is in the same file. This folder adds the key and the copies.
Found by tox5tox5 (issue #4986, 29 December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11852 p. 159](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11852.pdf#page=159) | Gov. J. N. Méndez | Puebla, 1882-08-26 | 11852 p. 160 | 81 | 14 | 13 | 1 | 0 |

## The key

| tens \ units | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| **1, 2, 3** | - | a | - | c | d | e | f | g | h | i |
| **4, 5, 6** | - | s | t | u | v | - | y | - | - | - |
| **7, 8, 9** | - | l | - | m | n | - | o | p | - | r |

Each letter has three numbers with the same units figure; the tens figures of a row go together. A dash is a number that does not occur.

The day before, Méndez had used another key, the one of [enriquez1879](../enriquez1879/NOTES.md), which he calls "Clave del Gral Cerda". The nearest key in the repository is [revueltas1881](../revueltas1881/NOTES.md), with half of 28 shared numbers equal.

## Words with a slip

The word, and in brackets what the key gives:

- 11852 p. 159: *prisioneros* (prisi?ncros)

## What was checked

- The key was run over all 81 numbers by script: 13 of 14 cipher words come out whole, 1 has a slip that the clear copy settles, 0 are not settled.
- Held out by halves (words of the right length only): 18 right, 0 wrong, 23 not known; the other way 24, 0, 16.
- The statistical test of the repository (`_validate.py`) says "too short": fewer than 80 letters. So the clear copy is the evidence for this key, not the numbers alone.
- 11852 p. 159: Compared with the scan in the review by an AI agent: no difference in the numbers.
- By the contributor, the numbers were compared with the images a second time by the same reader. No person has checked the images or the texts.
- Compared by script with the 1996 key files of the repository: none fits.
- Not searched: the printed literature, DECODE.

## Transcription doubts

- none marked by the contributor.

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

tox5tox5, with Claude (issue #4986, CC BY 4.0): the telegram, the copies, the key and the Spanish readings. English texts and counts: the review (AI agent).
