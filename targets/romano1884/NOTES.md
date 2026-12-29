# romano1884: General Leopoldo Romano, Tepic, to the Minister of War, 17 November 1884

Status: already solved. The War Ministry deciphered the telegram, and the clear copy is in the same file. This folder adds the key and the copies.
Found by tox5tox5 (issue #4954, 29 December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11828 p. 184](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11828.pdf#page=184) | Gen. L. Romano | Tepic, 1884-11-17 | 11828 p. 185 | 76 | 14 | 11 | 3 | 0 |

## The key

| tens \ units | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| **1, 2, 3** | j | a | b | c | d | e | f | - | h | i |
| **4, 5, 9** | - | t | v | u | - | - | z | - | - | - |
| **6, 7, 8** | s | l | - | m | n | ñ | o | - | q | r |

Each letter has three numbers with the same units figure; the tens figures of a row go together. A dash is a number that does not occur.

The nearest key in the repository is [revueltas1881](../revueltas1881/NOTES.md), with 14 equal letters on 23 shared numbers. It is another key.

## Words with a slip

The word, and in brackets what the key gives:

- 11828 p. 184: *jesus* (jdsus), *sierra* (sie?a), *fuerzas* (fuerz?j)

## What was checked

- The key was run over all 76 numbers by script: 11 of 14 cipher words come out whole, 3 have a slip that the clear copy settles, 0 are not settled.
- Held out by halves (words of the right length only): 14 right, 1 wrong, 21 not known; the other way 18, 1, 16. The text is short, so this test is weak.
- The statistical test of the repository (`_validate.py`) says "too short": fewer than 80 letters. So the clear copy is the evidence for this key, not the numbers alone.
- 11828 p. 184: Compared with the scan in the review by an AI agent: no difference in the numbers.
- By the contributor, the numbers were compared with the images a second time by the same reader. No person has checked the images or the texts.
- Compared by script with the 1996 key files of the repository: none fits.
- Not searched: the printed literature, DECODE.

## Transcription doubts

- `98` in *sierra* - read: 98; checked: image; 89 would be r. The cipher has one r (*siera*).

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
