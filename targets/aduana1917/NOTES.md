# aduana1917: The customs house of Piedras Negras to President Carranza, 2 November 1917

Status: read. 9 of 9 cipher words exact; 0 holes.
Found by Tarruck Wheeler (issue #5471, December 2026). Method: key recovered from ciphertext-only.
Catalogue: 12990.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py) · [page](../../docs/aduana1917.html)

## The telegram

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/34, tomo I, on Memórica México, PDF p. 206 (stamped 168). The scans are linked, not copied.

| sheet | sender | place, date | numbers | cipher words | from the key | from a clear text | holes | class |
|---|---|---|---|---|---|---|---|---|
| [481.5/34 I p. 206](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_34_1.pdf#page=206) | The administrator of the customs house, to Venustiano Carranza | Ciudad Piedras Negras, 1917-11-02 | 55 | 9 | 9 | 0 | 0 | read |

## The key

A table of three rows and ten columns. The first figure of a number gives the column, the last figure the row: 1, 6 or 7 the first row, 2 or 4 the second, 3, 8 or 9 the third.

| | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 6 7 | s | i | g | n | c | | | | | e |
| 2 4 | | p | | | m | | a | r | l | ñ |
| 3 8 9 | x | t | | d | j | | | | o | |

27 different numbers, 17 cells. Figures 0 and 5 do not occur in last place.

Evidence: 27 different numbers stand for 17 letters without one conflict, and they fall into the three rows. By the contributor's report the same search on the shuffled numbers, eight times, scores far lower (-118.7 at best against -93.7).

## Test

The telegram is too short for the statistical test of the repository.

## Remarks

The division of the name is not certain: De German, Degerman and Germán are all possible. The letters are those of the key.

## Words with a slip

The word, and in brackets what the key gives:

- none

## What was checked

- The key was run over all the signs by script (decode.py --check): the counts are in the table.
- Compared with the public scan (PDF p. 206) in the review by an AI agent: all 55 numbers and the clear words. They agree; 06, the 34th number, is faint but legible.
- The contributor names two limits: the key rests on this telegram alone, and 14 of the 27 numbers occur once.
- A short web search on 30 December 2026 found no print. DECODE was not searched. The President's message of the same day was not found.
- No person has checked the images or the texts.

## Transcription doubts

- 34th number - read: 06; checked: image, decode; typed faintly.

## Remaining gaps

- none

## Escalation

- [x] siblings: by the contributor pp. 203-210 of the file hold no other telegram in this table.
- [x] clear-pages: none is a clear text of this telegram, by the contributor.
- [x] known-keys: none known to fit.
- [x] print: a short web search only.
- [x] key-rebuild: done from the text.
- [x] retry: not needed.

## Credit

Tarruck Wheeler, with Claude (Anthropic) (issue #5471): the key and the reading. Counts and checks: the review (AI agent). Bernardo Montalvo found the telegram and copied it first (Zenodo 10.5281/zenodo.25734115, no. N0052).
