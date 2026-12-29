# orellana1884: General Manuel Orellana Nogueras, León, to the Minister of War, three telegrams of January to March 1884

Status: already solved. The War Ministry deciphered the telegrams, and the clear copies are in the same file. This folder adds the key and the copies.
Found by tox5tox5 (issue #4954, 29 December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11820 pp. 3-4](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11820.pdf#page=3) | Gen. M. Orellana Nogueras | León, 1884-01-04 | 11820 p. 5 | 160 | 35 | 30 | 5 | 0 |
| [11820 pp. 14-16](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11820.pdf#page=14) | Gen. M. Orellana Nogueras | León, 1884-01-05 | 11820 p. 18, first part | 82 | 18 | 17 | 1 | 0 |
| [11820 p. 30](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11820.pdf#page=30) | Gen. M. Orellana Nogueras | León, 1884-03-03 | 11820 p. 31 | 76 | 20 | 17 | 3 | 0 |
| all | | | | 318 | 73 | 64 | 9 | 0 |

## The key

| tens \ units | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| **1, 2, 4** | y | - | r | t | s | v | u | - | - | z |
| **3, 5, 6** | p | - | j | - | l | n | m | o | - | q |
| **7, 8, 9** | h | b | a | d | c | ch | e | g | f | i |

Each letter has three numbers with the same units figure; the tens figures of a row go together. A dash is a number that does not occur.

*ch* has a sign of its own (75, 85, 95). It is not the key of [orellana1881](../orellana1881/NOTES.md).

The clerk's clear copy of the telegram of 5 January stops at *se mueva de*. The key gives the rest: ***morelia ni la infanteria***, 21 numbers without a slip. In the review the copy was seen on the scan (p. 18): these words are not on it.

## Words with a slip

The word, and in brackets what the key gives:

- 11820 pp. 3-4: *vigilancia* (vigilanaia), *san* (sn), *vaca* (vaga), *alguna* (acguna), *sobre* (sore)
- 11820 pp. 14-16: *no* (n?)
- 11820 p. 30: *Hoy* (hoi), *cubrira* (cubrara), *silao* (sijao)

## What was checked

- The key was run over all 318 numbers by script: 64 of 73 cipher words come out whole, 9 have a slip that the clear copies settle, 0 are not settled.
- Held out by telegram, with the values learned from the other two (words of the right length only): 142 right, 3 wrong, 9 not known (pp. 3-4); 78, 1, 3 (pp. 14-16); 69, 3, 4 (p. 30). The contributor has 146, 3, 11 for the first and the same for the others.
- The statistical test of the repository (`_validate.py`, run in the review on what the key gives, slips included) passes: the reading scores -2.361 per letter, the best key fitted to the shuffled numbers -3.244, the best of 200 random keys -5.529.
- 11820 pp. 3-4: Not compared with the scan in the review.
- 11820 pp. 14-16: Compared with the scan in the review by an AI agent: no difference in the numbers.
- 11820 p. 30: Not compared with the scan in the review.
- By the contributor, the numbers were compared with the images a second time by the same reader. No person has checked the images or the texts.
- Compared by script with the 1996 key files of the repository: none fits.
- Not searched: the printed literature, DECODE.

## Transcription doubts

- none marked. *cubrira* (p. 30) stands twice; the first has 92 for i.
- Not under this key: a telegram of 5 April 1885 in 11821 p. 94, 35 numbers, about the march of the 4th Regiment. The contributor could not read it. Seen in the review: the ink is pale, and the numbers agree as far as they can be made out.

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

tox5tox5, with Claude (issue #4954, CC BY 4.0): the telegrams, the copies, the key and the Spanish readings. English texts and counts: the review (AI agent).
