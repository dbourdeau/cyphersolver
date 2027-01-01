# revueltas1876feb: General Y. Revueltas, Zacatecas, to the Minister of War, three telegrams, February and April 1876

Status: already solved. 3 telegrams: 3 read. 40 of 40 cipher words (100.0%): 26 straight from the key, 14 from a clear text of the time; 0 holes.
Found by tox5tox5 (issues #5882 and #5892, 1 January 2027). Method: key recovered based on adjacent plaintext.
Catalogue: none.

The War Ministry deciphered the three telegrams. This folder adds the key and the copies. The first is a lead of the hunt notes of this repository (research/hunt_2026-12-23/mexico/held.json, 23 December 2026), which date it to March; the sheet has 19 February.

April 1876: [Reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py). February 1876: [reading](reading_5882.md) · [English](translation_5882.md) · [transcription](transcription_5882.txt) · [key](key_5882.tsv) · [word by word](words_5882.tsv) · [check](decode_5882.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11565 p. 22](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11565.pdf#page=22) | Gen. Y. Revueltas to the Minister of War | Zacatecas, 19 February 1876 | over the letters | 21 | 5 | 5 | 0 | 0 | read |
| [11288 p. 23](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11288.pdf#page=23) | Gen. Y. Revueltas to the Minister of War | Zacatecas, 3 April 1876 | over the letters | 71 | 19 | 9 | 10 | 0 | read |
| [11288 p. 38](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11288.pdf#page=38) | Gen. Y. Revueltas to the Minister of War | Zacatecas, 11 April 1876 | over the letters | 66 | 16 | 12 | 4 | 0 | read |

Together: 158 signs, 40 cipher words, 26 from the key, 14 more from a clear text of the time, 0 holes (40 of 40, 100.0%).

## The key

One letter for one letter. February and April 1876 share 11 cipher letters, and 9 of them have the same value.

**April 1876**

| letter | signs |
|---|---|
| a | m |
| b | i |
| c | d |
| d | g |
| e | n |
| f | o |
| i | h |
| j | p |
| l | u |
| m | b |
| n | e |
| o | f |
| p | j |
| r | v |
| s | l |
| t | ll |
| u | q |
| v | ñ |
| y | t |
| z | z |

**February 1876**

| letter | signs |
|---|---|
| a | m |
| c | d |
| d | g |
| e | n |
| f | b |
| g | l |
| h | a |
| l | u |
| n | e |
| o | f |
| r | v |
| u | q |

Evidence: The letters that the office wrote over the cipher in 1876.

## Remarks

- **One key or two?** Of the 11 cipher letters that February and April share, 9 have the same value. `e` is n in both; `f` is o in both; the two that differ may be slips or a changed table. So there are two key files: [key.tsv](key.tsv) for April and [key_5882.tsv](key_5882.tsv) for February. The February key has 12 letters only.
- In the April telegrams 21 of 35 cipher words come from the key; the other 14 have a slip and come from the letters of the office.
- [revueltas1876](../revueltas1876/NOTES.md) is another key of the same general.

## Words that the signs do not give exactly

The word, and in brackets what the key gives. "Hole" = no clear text of the time settles it.

- 11288 p. 23: *debo* (deeo), *quedar* (uuedar), *él* (et), *ponga* (ponsa), *cuartel* (suartel), *ó* (f), *se* (?n), *me* (an), *dé* (dl), *y* (u)
- 11288 p. 38: *soldados* (soldado), *que* (oszf), *estos* (esto), *en* (ue)

## Test

The statistical test of the repository (docs/_validate.py, letters of the key alone): 136 signs, 20 kinds; verdict: pass.

## What was checked

- The key was run over all the signs by script (decode.py --check), and the reading was compared with its output (docs/_replay.py): the counts are in the table.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts.
- The printed literature and DECODE were not searched for these telegrams.

## Transcription doubts

- none settled by guess: the contributor's transcription is kept as posted. Where the signs do not give the word, the word is in the list above, as a hole or as settled by a clear text of the time.

## Remaining gaps

- none

## Escalation

- [x] siblings: the contributor went through the files page by page; the telegrams found in this key are those of the table.
- [x] clear-pages: used.
- [x] known-keys: compared by script with the key files of the repository, in both directions: the best agrees in 4 of 12 letters, which is chance.
- [x] print: not searched; the reading does not rest on it.
- [x] key-rebuild: the signs that do not occur stay out of the key file.
- [x] retry: the count was made again by script in the review, word by word.

## Credit

tox5tox5, with Claude (Anthropic) (issues #5882 and #5892, CC BY 4.0): the copies, the key, the readings and the translations. Daniel Bourdeau (hunt notes of this repository, 23 December 2026): the pointer to the page. The War Ministry of the time: its clear text. Counts and checks: the review (AI agent). Images: AHSEDENA, Memórica México (linked, not copied).
