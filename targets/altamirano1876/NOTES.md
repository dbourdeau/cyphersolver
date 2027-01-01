# altamirano1876: General Jesús Altamirano, Puebla, to the Minister of War, three telegrams, 28 and 29 October 1876

Status: read in part, open avenues. 3 telegrams: 2 read, 1 read in part. 18 of 25 cipher words (72.0%): 17 straight from the key, 1 from a clear text of the time; 7 holes.
Found by tox5tox5 (issue #5888, 1 January 2027). Method: key recovered from ciphertext-only.
Catalogue: none.

Found and read by tox5tox5. Two deputies, Alcalde and Nicoli, pass through Puebla, and the general has them watched.

[Reading](reading.md) · [English](translation.md) · [transcription](transcription.txt) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11505 p. 123](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11505.pdf#page=123) | Gen. Jesús Altamirano to the Minister of War | Puebla, 28 October 1876 | three words | 55 | 12 | 8 | 1 | 3 | read |
| [11505 p. 130](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11505.pdf#page=130) | Gen. Jesús Altamirano to the Minister of War | Puebla, 29 October 1876 | none | 47 | 9 | 6 | 0 | 3 | read in part |
| [11505 p. 135](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11505.pdf#page=135) | Gen. Jesús Altamirano to the Minister of War | Puebla, 29 October 1876 | none | 17 | 4 | 3 | 0 | 1 | read |

Together: 119 signs, 25 cipher words, 17 from the key, 1 more from a clear text of the time, 7 holes (18 of 25, 72.0%).

## The key

One letter for one letter; *ll* is a sign of its own.

| letter | signs |
|---|---|
| a | h |
| c | u |
| d | t |
| e | f |
| f | e |
| g | r |
| h | a |
| i | ll |
| l | b |
| ll | i |
| n | j |
| o | q |
| p | m |
| q | o |
| r | g |
| s | ñ |
| t | d |
| u | c |
| v | v |
| y | y |

Evidence: From outside: under `p b u p b t f y j ll u q b ll` the office of 1876 wrote *[a]lcalde y Nicoli* (11505 p. 123), and a clear order of General Escobedo of 29 October announces the arrival of Manuel Aspe, whom the last telegram names (p. 129). The governor's telegram of the same day in another key ([romerovargas1876](../romerovargas1876/NOTES.md)) has the same Nicoli, Tepeaca and Alatorre.

## Remarks

- In the first telegram the sheet's `p` stands for `h` (= a): a slip of the copyist, as the office's letters show.
- `e` (f) and `a` (h) stand once each. No sign for b, ch, j, m, ñ, x or z occurs.
- This is another man and another key than J. Altamirano of 1873 ([altamirano1873](../altamirano1873/NOTES.md)), as far as we know.

## Words that the signs do not give exactly

The word, and in brackets what the key gives. "Hole" = no clear text of the time settles it.

- 11505 p. 123: *llegaron* (lleg?ron) hole, *diputados* (diput?dos) hole, *Alcalde* (?lc?lde), *á* (?) hole
- 11505 p. 130: *Tepeaca* (tepeava) hole, *Alatorre* (alatoooe) hole, *carácter* (caoacteo) hole
- 11505 p. 135: *seguir* (?eguir) hole

## Test

The statistical test of the repository (docs/_validate.py, letters of the key alone): 113 signs, 20 kinds; verdict: pass.

## What was checked

- The key was run over all the signs by script (decode.py --check), and the reading was compared with its output (docs/_replay.py): the counts are in the table.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts.
- The printed literature and DECODE were not searched for these telegrams.

## Transcription doubts

- none settled by guess: the contributor's transcription is kept as posted. Where the signs do not give the word, the word is in the list above, as a hole or as settled by a clear text of the time.

## Remaining gaps

- 11505 p. 123: 3 of 12 cipher words: not sure or not read. Blocker: workable; one wrong letter in each; a second look at the sheets (file 11505, 116 MB, not opened in the review) may settle them.
- 11505 p. 130: 3 of 9 cipher words: not sure or not read. Blocker: workable; one wrong letter in each; a second look at the sheets (file 11505, 116 MB, not opened in the review) may settle them.
- 11505 p. 135: 1 of 4 cipher words: not sure or not read. Blocker: workable; one wrong letter in each; a second look at the sheets (file 11505, 116 MB, not opened in the review) may settle them.

## Escalation

- [x] siblings: the contributor went through the file page by page; the telegrams found in this key are those of the table.
- [x] clear-pages: used.
- [x] known-keys: compared by script with the key files of the repository, in both directions: 7 of 20 signs agree with hernandez1876. That is more than chance, so the two tables may be made in the same way, but it is another key.
- [x] print: not searched; the reading does not rest on it.
- [ ] key-rebuild: open for the letters that are alike on the sheets.
- [ ] retry: a second look at the sheets is still to be done.

## Open avenues

- Look at the sheets of file 11505 again for the seven words with a slip (*diputados*, *Tepeaca*, *Alatorre*, *carácter*, *seguir*).
- See whether the table was made by the same rule as that of hernandez1876.

## Credit

tox5tox5, with Claude (Anthropic) (issue #5888, CC BY 4.0): the copies, the key, the readings and the translations. The War Ministry of the time: its clear text. Counts and checks: the review (AI agent). Images: AHSEDENA, Memórica México (linked, not copied).
