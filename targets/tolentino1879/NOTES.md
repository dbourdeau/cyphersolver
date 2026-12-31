# tolentino1879: General Francisco Tolentino, Guadalajara, to the Secretary of War, seven telegrams about Colima, November 1879 to June 1880

Status: already solved. The clear copies of the time are in the same files. This folder adds the key and the copies. Key alone: 136 of 150 cipher words; with the clear copies 149. Eleven more telegrams were added on 31 December 2026 (below): 353 of 448 from the key, 429 with the clear copies. One more, of 9 December 1881, was added the same day (last section): 15 of 17.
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

- 19 words in five telegrams of July 1880 (12067) - blocker: no-key-material; the clear copies have a blank there or do not follow the cipher

## Escalation

- [x] siblings: the contributor went through the files; the telegrams found in this key are those of the table.
- [x] clear-pages: used.
- [x] known-keys: The book is that of plata1879 (KubaFracek, pull request #3436).
- [x] print: a short web search only.
- [x] key-rebuild: the cells that do not occur stay empty.
- [x] retry: the contributor looked at the slips again.

## Credit

Tarruck Wheeler (github.com/Tarrucks), with Claude (Anthropic) (issue #5406): the telegrams, the copies, the key and the readings. KubaFracek: the word book (plata1879). tox5tox5: that Tolentino uses it (issue #4376). Counts and checks: the review (AI agent).

## Eleven more telegrams, June 1879 and July 1880 (issues #5571 and #5572)

Added on 31 December 2026 from issues #5571 and #5572 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_later.md) · [English](translation_later.md) · [numbers](transcription_later.txt) · [word by word](words_later.tsv) · [check](decode_later.py) · [new cells](key_later.tsv)

One telegram is from Tolentino himself (11996 p. 84). In ten the War Ministry writes to him with the same cover words, in July 1880, when he was sent against General Ramírez, who had taken Mazatlán. Tolentino's staff wrote the clear texts below them. Three letters are new (152 x, 156 b, 145 q). The cover words are in key_later.tsv.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11996 p. 84](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11996.pdf#page=84) | Francisco Tolentino | Guadalajara, 1879-06-30 | p. 87 | 2 | 12 | 10 | 2 | 0 |
| [12067 pp. 63-64](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12067.pdf#page=63) | José Montesinos, War Ministry | Mexico City, 1880-07-01 | p. 64 | 104 | 56 | 44 | 8 | 4 |
| [12067 p. 65](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12067.pdf#page=65) | José Montesinos, War Ministry | Mexico City, 1880-07-01 | p. 65 | 42 | 32 | 24 | 8 | 0 |
| [12067 p. 67](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12067.pdf#page=67) | José Montesinos, War Ministry | Mexico City, 1880-07-01 | p. 67 | 56 | 18 | 13 | 4 | 1 |
| [12067 pp. 61-62](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12067.pdf#page=61) | José Montesinos, War Ministry | Mexico City, 1880-07-01 | pp. 59-60 | 312 | 131 | 105 | 22 | 4 |
| [12067 p. 57](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12067.pdf#page=57) | José Montesinos, War Ministry | Mexico City, 1880-07-03 | pp. 57-58 | 88 | 60 | 41 | 14 | 5 |
| [12067 p. 111](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12067.pdf#page=111) | José Montesinos, War Ministry | Mexico City, 1880-07-05 | p. 112 | 11 | 20 | 19 | 1 | 0 |
| [12067 p. 119](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12067.pdf#page=119) | José Montesinos, War Ministry | Mexico City, 1880-07-06 | p. 119 | 35 | 7 | 5 | 2 | 0 |
| [12067 pp. 111-112](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12067.pdf#page=111) | José Montesinos, War Ministry | Mexico City, 1880-07-08 | p. 112 | 39 | 25 | 21 | 4 | 0 |
| [12067 pp. 51-52](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12067.pdf#page=51) | José Montesinos, War Ministry | Mexico City, 1880-07-10 | p. 53 | 100 | 73 | 58 | 10 | 5 |
| [12067 p. 109](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12067.pdf#page=109) | José Montesinos, War Ministry | Mexico City, 1880-07-18 | p. 109 | 21 | 14 | 13 | 1 | 0 |

Together: 810 numbers, 448 cipher words, 353 from the key, 76 more from the clear copies, 19 not settled.

Words with a slip (the word, and in brackets what the key gives):

- 11996 p. 84: *ascensos* (?), *Bandala* (?)
- 12067 pp. 63-64: *fuerzas* (fuerza), *[?]* (?), *la* (la), *guarnecida* (?uarnecida), *corresponda* (correspon?a), *Hernández* (hernaneef), *las* (?), *Hacienda para* (??), *suficientes* (sufmciente?), *la fuerza* (??), *[?]* (?), *[?]* (sardrey)
- 12067 p. 65: *últimos* (?), *s* (es), *tienen* (???), *luego* (?), *marcha* (?), *de* (que), *procure* (procqre), *partes* (?)
- 12067 p. 67: *Bernardo* (berncrdo), *[?]* (?), *se* (qe), *uniera* (unira), *pronunciado* (pro?nunciado)
- 12067 pp. 61-62: *[?]* (?), *[?]* (matabacaoteroferroto), *[?]* (?), *Márquez* (marq?z), *huyendo* (huyende), *Romano* (pomano), *que* (?), *confusión* (confucion), *las* (la), *exactos* (exact?s), *trasmítalos* (trasmi?alo?), *[?]* (?), *Rosario* (roqarii?o), *avance* (ava?ce), *dan* (??), *Bibiano* (biyiano), *plaza* (flaza), *de guerra* (?), *mercante* (merca?te), *proveerse* (nroveerse), *o* (conflicto), *violentamente* (violenramente), *auxilio* (auxil?o), *conservará* (conserara), *lo que ocurra* (??), *concentre* (concn?re)
- 12067 p. 57: *equivocados* (??), *sido* (s), *difícil* (ifisil), *[?]* (?), *claridad* (?laridad), *marcha* (?), *contestado* (??), *[?]* (que), *salió* (saio), *para* (?), *5º* (?), *[?]* (?), *en* (on), *[?]* (ojoen), *Ramírez* (r?mirez), *Ministerio Hacienda* (?), *le trasmití* (??), *[?]* (?), *último* (?)
- 12067 p. 111, M6: *anteriores* (?ntetiotes)
- 12067 p. 119: *este* (esme), *Ministerio* (toisuesio)
- 12067 pp. 111-112, M8: *contestado* (conntestado), *recibido* (???), *procure* (cure), *plaza* (paza)
- 12067 pp. 51-52: *línea* (l?nea), *la* (?), *[?]* (?), *Romano* (roromano), *po* (p?), *sale* (sal?), *salido* (?alido), *[?]* (y), *[?]* (a), *prudente* (pr?dente), *provocar* (provoca?), *un* (?n), *[?]* (ficto), *salga* (salg?), *[?]* (??)
- 12067 p. 109: *emprendió* (emrrendio)

Checks:

- The key was run over all the signs by script (decode_later.py --check): the counts are in the table.
- Compared with the scan in the review by an AI agent: 11996 p. 84: the sheet and the clear copy.
- Compared with the scan in the review by an AI agent: 12067 pp. 63-64: the numbers and the clear copy. The copy here is the agent's own.
- Compared with the scan in the review by an AI agent: 12067 p. 65: the numbers and the clear copy. The copy here is the agent's own.
- Compared with the scan in the review by an AI agent: 12067 p. 67: the numbers and the clear copy. The copy here is the agent's own.
- Compared with the scan in the review by an AI agent: 12067 pp. 61-62: the numbers and the clear copy. The copy here is the agent's own.
- Compared with the scan in the review by an AI agent: 12067 p. 57: the numbers and the clear copy. The copy here is the agent's own.
- Compared with the scan in the review by an AI agent: 12067 p. 111, M6: the numbers and the clear copy. The copy here is the agent's own.
- Compared with the scan in the review by an AI agent: 12067 p. 119: the numbers and the clear copy. The copy here is the agent's own.
- Compared with the scan in the review by an AI agent: 12067 pp. 111-112, M8: the numbers and the clear copy. The copy here is the agent's own.
- Compared with the scan in the review by an AI agent: 12067 pp. 51-52: the numbers and the clear copy. The copy here is the agent's own.
- Compared with the scan in the review by an AI agent: 12067 p. 109: the numbers and the clear copy. The copy here is the agent's own.
- No person has checked the images or the texts.
- The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.
- 12067: the review copied the sheets again. The contributor's list of numbers follows the clear words and differs from the sheets in places.
- 12067 p. 57 came a second time (p. 93), and 12067 p. 119 too (p. 56), with other mistakes; only the first copies are used here.
- 12067 p. 63: *S y Bibiano* is sent twice.
- 12067 pp. 61-62: the staff gave up on the end of the first sentence (*matabacaoteroferroto*). The contributor reads *Otero derrotó á Márquez* in it; it is counted as a hole.
- 12067 p. 51: the last line and the edge of the sheet are cut or folded.

Credit: tox5tox5, with Claude (Anthropic) (issues #5571 and #5572): the find, the copies and the readings.

## A telegram of December 1881 (issue #5638)

Added on 31 December 2026 from issue #5638 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_12077.md) · [English](translation_12077.md) · [numbers](transcription_12077.txt) · [word by word](words_12077.tsv) · [check](decode_12077.py) · [new values](key_12077.tsv)

A year and a half after the telegrams above, Tolentino still uses the same letters. Eleven of the fifteen cover words are new. The sheet has *herzago vino* after *alarma y*; the clear copy has nothing against these two words, and they stay open.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [12077 p. 184](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12077.pdf#page=184) | Francisco Tolentino | Guadalajara, 1881-12-09 | p. 185 | 3 | 17 | 15 | 0 | 2 |

Together: 3 numbers, 17 cipher words, 15 from the key, 0 more from the clear copies, 2 not settled.

Words that the key does not give exactly (in brackets the signs):

- 12077 p. 184: *(no word)* (herzago) - not settled, *(no word)* (vino) - not settled

Checks:

- The key was run over all the signs by script (decode_12077.py --check): the counts are in the table.
- 12077 p. 184: compared with the scan in the review by an AI agent: the numbers and the clear copy. Clear copy: p. 185.
- No person has checked the images or the texts. The printed literature and DECODE were not searched.
- *Heages* is copied as written; the word meant is perhaps *herrajes*.
- The ministry noted on 12 December: "Noted, and publish it" (p. 185).

Credit: tox5tox5, with Claude (Anthropic) (issue #5638): the find, the copies and the readings. Images: AHSEDENA, Memórica México (linked, not copied).
