# tolentino1879: General Francisco Tolentino, Guadalajara, to the Secretary of War, seven telegrams about Colima, November 1879 to June 1880

Status: already solved. The clear copies of the time are in the same files. This folder adds the key and the copies. Key alone: 136 of 150 cipher words; with the clear copies 149.
Found by Tarruck Wheeler (github.com/Tarrucks) (issue #5406, December 2026). Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Reading](reading.md) · [English](translation.md) · [key](key.tsv) · [word by word](words.tsv) · [check](decode.py) · [replay](replay.py)

## The telegrams

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4, on Memórica México. PDF pages. The scans are linked, not copied.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11793 p. 35](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11793.pdf#page=35) | Francisco Tolentino | Guadalajara, 1879-11-11 | p. 36 | 24 | 16 | 13 | 3 | 0 |
| [11793 pp. 43-44](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11793.pdf#page=43) | Francisco Tolentino | Guadalajara, 1879-11-13 | pp. 45-46 | 35 | 47 | 46 | 1 | 0 |
| [11793 p. 47](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11793.pdf#page=47) | Francisco Tolentino | Guadalajara, 1879-11-13 | pp. 48-49 | 46 | 37 | 34 | 2 | 1 |
| [11794 p. 27](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11794.pdf#page=27) | Francisco Tolentino | Guadalajara, 1880-05-29 | p. 28 | 40 | 23 | 20 | 3 | 0 |
| [11794 p. 35](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11794.pdf#page=35) | Francisco Tolentino | Guadalajara, 1880-06-01 | p. 36 | 25 | 15 | 11 | 4 | 0 |
| [11794 p. 40](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11794.pdf#page=40) | Francisco Tolentino | Guadalajara, 1880-06-02 | p. 41 | 29 | 7 | 7 | 0 | 0 |
| [11794 p. 55](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11794.pdf#page=55) | Francisco Tolentino | Guadalajara, 1880-06-17 | p. 56 | 5 | 5 | 5 | 0 | 0 |

Together: 204 numbers, 150 cipher words, 136 from the key, 13 more from the clear copies, 1 not settled.

## The key

[plata1879](../plata1879/NOTES.md) is the same book. A number of Plata is a number of Tolentino plus 4 for the words that both have (tox5tox5, issue #4376; 20 of 20 in the longer list of issue #5406). His letters are not all at +4: that holds for *j* to *z* only (issue #5406). key.tsv has the letters, the numbers (103 in the issue, with those of the four telegrams of May 1880 in exp. 12076), the numbers with their ending marks as the clear copies write them, and the cover words.

Evidence: The clear copies of the time behind each telegram.

## Test

The statistical test of the repository was not run: most signs are words. The check is the order of the alphabet: the numbers follow it, and 20 of the 20 words shared with plata1879 lie at +4 (contributor).

## Remarks

Doubtful or not explained: 438 stands for *de* here (p. 35) and for *dispuesto* in exp. 12076; 589 for *Estado* and for *elecciones*; o28 (*Constitución*) and 302 (p. 47) have no value.

The four telegrams of May 1880 in exp. 12076 (PDF pp. 72, 79, 115, 120) are on the same numbering; they are not copied here.

## Words with a slip

The word, and in brackets what the key gives:

- 11793 p. 35: *de* (?), *cerca* (a c e r c a), *que* (?)
- 11793 pp. 43-44: *camino* (camino)
- 11793 p. 47: *Constitución* (?), *elecciones* (Estado ?). Not settled: a word (302 = ?)
- 11794 p. 27: *las* (los) [1018 is los in A3; the clear copy has las here], *las* (los) [1018 is los in A3; the clear copy has las here], *alturas* (a l t u s a s)
- 11794 p. 35: *junta* (? e), *Gobierno* (?), *la* (?), *fuerza* (?)

## What was checked

- The key was run over all the signs by script (decode.py --check): the counts are in the table.
- Compared with the public scans in the review by an AI agent: 11793 p. 47 (the sheet). They agree.
- The other sheets were not compared with the scans in the review.
- No person has checked the images or the texts.
- A short web search on 30 December 2026 found no print of these telegrams. The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.

## Transcription doubts

- none marked by the contributor.

## Remaining gaps

- 11793 p. 47: 1 of 37 words not settled - blocker: no-key-material; the clear copy of the time has a blank here or does not settle them.

## Escalation

- [x] siblings: the contributor went through the files; the telegrams found in this key are those of the table.
- [x] clear-pages: used.
- [x] known-keys: The book is that of plata1879 (KubaFracek, pull request #3436).
- [x] print: a short web search only.
- [x] key-rebuild: the cells that do not occur stay empty.
- [x] retry: the contributor looked at the slips again.

## Credit

Tarruck Wheeler (github.com/Tarrucks), with Claude (Anthropic) (issue #5406): the telegrams, the copies, the key and the readings. KubaFracek: the word book (plata1879). tox5tox5: that Tolentino uses it (issue #4376). Counts and checks: the review (AI agent).
