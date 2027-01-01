# queretaro1876: Ferán [?] and Juan N. Leal, Querétaro, to the Minister of War, 31 October and 1 November 1876

Status: read in part. 2 telegrams: 1 read, 1 read in part. 27 of 39 cipher words (69.2%): 27 straight from the key; 12 holes.
Found by tox5tox5 (issue #5887, 1 January 2027). Method: key recovered from ciphertext-only.
Catalogue: none.

Found and read by tox5tox5. The cipher is the plainest of the year: the Spanish alphabet moved by twelve places.

[Reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11485 p. 6](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11485.pdf#page=6) | Ferán [?] to the Minister of War | Querétaro, 31 October 1876 | none | 64 | 15 | 9 | 0 | 6 | read in part |
| [11485 p. 9](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11485.pdf#page=9) | Juan N. Leal to the Minister of War | Querétaro, 1 November 1876 | none | 101 | 24 | 18 | 0 | 6 | read |

Together: 165 signs, 39 cipher words, 27 from the key, 0 more from a clear text of the time, 12 holes (27 of 39, 69.2%).

## The key

The Spanish alphabet of 25 letters (with ñ, without k and w) moved by 12 places: a = n, b = ñ, c = o. Two word numbers, 234 and 90.

| letter | signs |
|---|---|
| a | n |
| c | o |
| d | p |
| e | q |
| f | r |
| g | s |
| i | u |
| j | v |
| l | x |
| m | y |
| n | z |
| o | b |
| p | c |
| q | d |
| r | e |
| s | f |
| t | g |
| u | h |
| v | i |
| y | l |
| z | m |

Evidence: The key is one regular shift, so every letter supports every other; it fits both telegrams, by two senders.

## Remarks

- The two sheets were opened in the review (11485 pp. 6 and 9) and compared sign by sign. No. 7 of the issue (31 October) agrees, slips included. In no. 8 the contributor took the first sign as L; it looks like the capital Q of "Querétaro" on the same sheet, and then the first word is *en* without a slip.
- On 31 October the sheet leaves out letters in six of fifteen words. The sense is not in doubt, but there is no clear text, so they are holes.
- 234 and 90 are word numbers. *Governor* and *State* would fit: a guess of the contributor.
- *Guanajuato* has `p` for `h` twice on the sheet.
- The name of the first sender, Ferán, is not sure.

## Words that the signs do not give exactly

The word, and in brackets what the key gives. "Hole" = no clear text of the time settles it.

- 11485 p. 6: *momento* (moe) hole, *falta* (fale) hole, *amigo* (amgo) hole, *confianza* (confiaza) hole, *ayudarnos* (ayudarmos) hole, *maneras* (mfneras) hole
- 11485 p. 9: *[?]* (?) hole, *la* (fa) hole, *secundar* (secdndar) hole, *Guanajuato* (gdanajdato) hole, *declara* (dtclara) hole, *[?]* (?) hole

## Test

The statistical test of the repository (docs/_validate.py, letters of the key alone): 163 signs, 21 kinds; verdict: pass.

## What was checked

- The key was run over all the signs by script (decode.py --check), and the reading was compared with its output (docs/_replay.py): the counts are in the table.
- 11485 p. 6: compared with the public scan in the review by an AI agent (the sheet): https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11485.pdf#page=6
- 11485 p. 9: compared with the public scan in the review by an AI agent (the sheet): https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11485.pdf#page=9
- No person has checked the images or the texts.
- The printed literature and DECODE were not searched for these telegrams.

## Transcription doubts

- none settled by guess: the contributor's transcription is kept as posted (one sign changed after a look at the scan, see Remarks). Where the signs do not give the word, the word is in the list above, as a hole or as settled by a clear text of the time.

## Remaining gaps

- word numbers 234 and 90: not sure or not read. Blocker: open-codes; each stands once; no word list was found.
- 11485 p. 6: 6 of 15 cipher words: not sure or not read. Blocker: illegible; letters left out on the only copy known (scan compared); no clear text of the time was found.

## Escalation

- [x] siblings: the contributor went through the file page by page; the telegrams found in this key are those of the table.
- [x] clear-pages: none was found in the file.
- [x] known-keys: compared by script with the key files of the repository, in both directions: the best, 11 of 24 letters, are other shifted alphabets.
- [x] print: not searched; the reading does not rest on it.
- [x] key-rebuild: the signs that do not occur stay out of the key file.
- [x] retry: the count was made again by script in the review, word by word.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5887, CC BY 4.0): the copies, the key, the readings and the translations. Counts and checks: the review (AI agent). Images: AHSEDENA, Memórica México (linked, not copied).
