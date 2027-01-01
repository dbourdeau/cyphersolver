# trevino1879: General Gerónimo Treviño, Monterrey, to the Minister of War, corrected telegram of 11 June 1879: decoded, not read; test failed

1 January 2027: 1 more telegram (issue #5906; 1 read), in the section "One more telegram, 20 July 1878".

31 December 2026: 2 more telegrams (issue #5676; 2 read), in the section "Two more telegrams, January and May 1879".

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/9924 (catalogue 11502). The scans are linked, not copied.

**The telegram of 11 June: decoded, not read; test failed. Four later telegrams with clear copies, added on 28 December 2026, confirm the key** (below). For the telegram of June: 5 of 2000 shuffled keys score higher on the 13 held-out groups. 13 of 16 cipher words are sure under the proposed key (81 %).

[Corrected telegram, PDF p. 107](texts/t1_reading.md) ([English](texts/t1_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9924.pdf#page=107))

| Text | Groups | Cipher words | Sure | Restored | Not read |
|---|---|---|---|---|---|
| Corrected telegram, PDF p. 107 | 72 | 16 | 13 | 3 | 0 |

A word is *sure* when every letter comes from the key as written. A word with a slip, a number missing from the key or a letter restored by sense is not counted.

## Key (proposed, not validated)
Same model as our pull request #3059 (mierteran1879, also of 1879): three alphabetical rows and the same order of the units; the rows of the tens differ.

Units 2, 8, 3, 9, 1, 5, 7, 0, 6, 4 stand for a to j when the tens figure is 1, 3 or 8, for k, l, ll, m, n, ñ, o, p, q, r when it is 2, 4 or 7, and for s, t, u, v, x, y, z when it is 5 or 9. The tens figure 6 does not occur. Full list in [key.tsv](key.tsv).

Found by machine on the first 59 groups: annealing over a table of three alphabetical rows (order of the units, row of each tens figure), scored with Spanish five-letter sequences. The order of the units is the one of the Mier y Terán key of the same year (pull request #3059); only the rows of the tens differ. That was noticed after the search, not used in it.

## Test on the telegram of June
| Held-out passage | |
|---|---|
| Groups (in the key) | 13 (13) |
| Score with the frozen key | -3.953 |
| Best of 2000 shuffled keys | -3.344 |
| Shuffled keys at or above | 5 |
| Words read strictly | 2 of 3 (bar 60 %) |

**The test failed**: 5 of the 2000 shuffled keys score higher. The passage has only 13 groups, too few for this test. Details in [verification/README.md](verification/README.md).

## Four telegrams of October and November 1879: the key confirmed

Added on 28 December 2026 from issue #4553 (tox5tox5, with Claude Opus 5.6, CC BY 4.0). [Reading](reading_11665.md) · [English](translation_11665.md) · [numbers](transcription_11665.txt) · [word by word](words_11665.tsv) · [check](decode_11665.py)

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11665 pp. 97-98](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11665.pdf#page=97) | Gen. G. Treviño | Durango, 1879-10-18 | 11665 p. 99 | 221 | 46 | 28 | 18 | 0 |
| [11665 pp. 115-116](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11665.pdf#page=115) | Gen. G. Treviño | Durango, 1879-10-31 | 11665 p. 117 | 175 | 34 | 23 | 9 | 2 |
| [11665 pp. 120-121](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11665.pdf#page=120) | Gen. G. Treviño | Durango, 1879-10-31 | 11665 pp. 122-123 | 237 | 53 | 45 | 8 | 0 |
| [11665 p. 150](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11665.pdf#page=150) | J. M. Flores, for Gen. Treviño | Durango, 1879-11-26 | 11665 p. 153 | 40 | 8 | 6 | 2 | 0 |
| all | | | | 673 | 141 | 102 | 37 | 2 |

The clear copies of the time are in the file. The key above, not changed, gives 614 of the 673 numbers of these telegrams; 39 are wrong and 20 are not in it. So the key is right, though the test on 13 groups below failed. The failed test stands as it was made.

Most of the 20 have the tens figure 6, which does not occur in the telegram of June. It belongs to the row *s* to *z*, with 5 and 9: 62 = *s* (ten times), 63 = *u* (four times), 68 = *t* (once). With these the key gives 629 (contributor; 628 by our count). They are in [key_11665.tsv](key_11665.tsv).

This also decides the point that issue #3264 left open: the tens figure 5 is in the row *s* to *z* (52 = *s* 15 times, 53 = *u* 11 times, 58 = *t* 7 times).

In the telegram of 31 October the copy says *hasta ahora que se han sabido estos sucesos*; the cipher has 27 32 39 82, *oada*, which the contributor reads as *nada* (nothing has been known). It is counted as not settled, like *cabo* (*acab*): a man or a place, Guerrero.

Words with a slip (in brackets what the numbers give):

- 11665 pp. 97-98: *sublevados* (sublevads), *chihuahua* (chieuahsa), *esos* (esaza), *hechos* (hechss), *luego* (buego), *ese* (es?e), *columna* (colurna), *que* (pue), *emprendan* (empredan), *chihuahua* (chihuahu), *falta* (a?ba), *caballeria* (cabacerck), *2º* (xo), *disponer* (diasponjr), *gobdor* (gojdor), *compra* (comnra), *caballos* (cabcallos), *ejecutivo* (ejecu?ivo)
- 11665 pp. 115-116: *chihuahua* (chihsahua), *acaban* (acabann), *plaza* (plazs), *haciendo* (hacieedo), *al* (kl), *estos* (sstos), *sucesos* (succesos), *derrota* (merrota), *completa* (comleta)
- 11665 pp. 115-116, not settled: *cabo* (acab), *nada* (oada)
- 11665 pp. 120-121: *de* (re), *por* (hor), *presencia* (presenncia), *bage* (brage), *chihuahua* (chihxahua), *toma* (t?ma), *aquel* (aqueq), *observacion* (llvervacinn)
- 11665 p. 150: *llevaron* (lleyaron), *rescatarlo* (rscatarlo)

The numbers and the clear copies were not compared with the scans in the review. No person has checked them.

## A second solution
Bernardo Montalvo (0xmontalvo, issue #3264, 22 Dec 2026) found the table separately and reads the same text. The units and the rows of the tens 1, 2, 3, 4, 7, 8 and 9 are the same. Montalvo puts the tens figure 5 in the row a to j; we have it in the row s to z. Only 53 and 59 decide it: our row gives the u of *ninguno* and the v of *va*, the other gives *ningcno* and *da*. 71 of 72 groups agree; the tenth is 36 on the scan, not 56. This supports the key, but it is not a held-out test, and the failed test stands. The scan has *dé* with its accent before *U.*

## Context
*Gral Ord* fits General E. O. C. Ord, who commanded the Department of Texas in 1879. The telegram does not give his first names.

## Limits
- No person has checked the transcription or the readings. Both readers are the same model.
- The end of the telegram was read with the machine-made table before the key file was frozen.
- *insertó* could also be *inserta*.

## Prior work
None found on 22 Dec 2026: catalogue 11502 (its check of 21 Dec found no DECODE record and nothing in the Cryptiana pages unsolved.htm and GL.htm), targets/, open pull requests with their files, issues, HCPortal cryptogram names, three web searches, and the text of Roberto Narváez, 'Sobre algunos sistemas criptográficos mexicanos de principios del siglo XX' (Documenta & Instrumenta 2015), searched for the names. The key was compared with those of the other Mexican folders in open pull requests: #3112 (sapien1908), #3084 (ballesteros1908), #3105 (diezgutierrez1878), #3107 (escobedo1876), #3116 (corona1871), #3082 (canales1878) and #3059 (mierteran1879). No key is the same; it shares the order of the units with #3059. Not checked: DECODE and Cryptiana live, Narváez's articles in Historia Mexicana (the site excludes our crawler) and his book of 2019. No claim of priority.

## One more telegram (issue #5249, tox5tox5)

The key of 1879 (key_11665.tsv) was in use by October 1878. By the contributor it agrees with 0.93 of the clear copy, the next key of the project with 0.28.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11892 pp. 138-139](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11892.pdf#page=138) | Gerónimo Treviño, sent on by Inocente Rodríguez | Zaragoza (Coahuila), 1878-10-15 | p. 140 | 354 | 63 | 51 | 12 | 0 |

Together: 354 numbers, 63 cipher words, 51 from the key, 12 more from the clear copies, 0 not settled.

Files: [reading](reading_11892.md) · [English](translation_11892.md) · [word by word](words_11892.tsv) · [check](decode_11892.py)

Words with a slip (the word, and in brackets what the key gives):

- 11892 pp. 138-139: *combinar* (conbinar), *jefe* (oefe), *hacienda* (lcienda), *cantidad* (canbidad), *veintiun* (veitiun), *que* (qce), *situacion* (sqtuacion), *muy* (muf), *entorpecer* (enlorpecr), *combinacion* (conbinacion), *fuerzas* (fueozas), *elementos* (nmentos)

Checks:

- The key was run over all the signs by script (decode_11892.py --check): the counts are in the table.
- The other sheets were not compared with the scans in the review.
- No person has checked the images or the texts.
- A short web search on 30 December 2026 found no print of these telegrams. The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.

Credit: tox5tox5, with Claude (Anthropic) (issue #5249): the find, the copies and the readings.

## A short telegram of April 1880 (issue #5530, Tarruck Wheeler)

The latest telegram in this key so far. One run of 13 numbers in a clear text; no clear copy of the time was found in the file.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | not settled |
|---|---|---|---|---|---|---|---|
| [11965 p. 46](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11965.pdf#page=46) | Gerónimo Treviño | Monterrey, 1880-04-07 | none found | 13 | 3 | 2 | 1 |

*Enterado de su mensaje de ayer relativo* **a Gral. [Escobedo]** *ya tomó conocimiento de su contenido el Gral. Naranjo.* The numbers give *agralescobcmo*: 83 (c) stands where the name needs e (81), and 49 (m) where it needs d (19, 39 or 89). So the name is not counted: 2 of 3 words, one hole, read by the floor for short texts. Which General Escobedo is meant was not looked up.

An AI agent compared the 13 numbers with the scan in the review: no difference. No person has checked the image or the text.

Files: [reading](reading_11965.md) · [English](translation_11965.md) · [word by word](words_11965.tsv) · [check](decode_11965.py)

Gap: *Escobedo* - blocker: no-key-material; two wrong numbers and no clear copy.

Credit: Tarruck Wheeler (issue #5530): the find, the copy and the reading.

## Two more telegrams, April 1879 and April 1880 (issues #5576 and #5578)

Added on 31 December 2026 from issues #5576 and #5578 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_later.md) · [English](translation_later.md) · [numbers](transcription_later.txt) · [word by word](words_later.tsv) · [check](decode_later.py)

Both have clear copies. The key is key_11665.tsv, unchanged.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [9925 pp. 15-16](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9925.pdf#page=15) | Gerónimo Treviño | Monterrey, 1879-04-16 | p. 17 | 207 | 46 | 42 | 4 | 0 |
| [11965 p. 49](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11965.pdf#page=49) | Gerónimo Treviño | Monterrey, 1880-04-17 | p. 48 | 93 | 22 | 19 | 3 | 0 |

Together: 300 numbers, 68 cipher words, 61 from the key, 7 more from the clear copies, 0 not settled.

Words with a slip (the word, and in brackets what the key gives):

- 9925 pp. 15-16: *cuerpo* (c?erpo), *caballería* (caballe?ia), *en* (pen), *a* (ad)
- 11965 p. 49: *partida* (partiia), *le* (ll?), *facilite* (iaciqite)

Checks:

- The key was run over all the signs by script (decode_later.py --check): the counts are in the table.
- Compared with the scan in the review by an AI agent: 9925 pp. 15-16: all numbers and the clear copy.
- Compared with the scan in the review by an AI agent: 11965 p. 49: all 93 numbers and the clear copy.
- No person has checked the images or the texts.
- The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.
- 9925 pp. 15-16: the cipher gives no number for the regiment on the Río Bravo, and the clear copy leaves a blank. The contributor proposes 54 r and 66 u from this telegram; each occurs once and is not used.
- 9925 p. 15: 1 and 7 are much alike in this hand; one 77 may be 17.
- 11965 p. 49: *suplico á Vd.* stands only in the cipher.

Credit: tox5tox5, with Claude (Anthropic) (issues #5576 and #5578): the find, the copies and the readings.

## Six more telegrams, 1879 and 1880 (issues #5660 and #5671)

Added on 31 December 2026 from issues #5660 and #5671 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_12358-12749.md) · [English](translation_12358-12749.md) · [numbers](transcription_12358-12749.txt) · [word by word](words_12358-12749.tsv) · [check](decode_12358-12749.py)

Four of Treviño, one of Servando Canales that passes on a telegram of Treviño, and one of Francisco Naranjo. All have clear copies. Two cells are new: 69 = v and 67 = z. In the telegram of 27 September 1879 *v* is 91, 91 and 51; these are taken as slips for 99 and 59, and not as a second value.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [12358 p. 186](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12358.pdf#page=186) | Gerónimo Treviño | Saltillo, 1879-09-22 | p. 187 | 101 | 24 | 18 | 6 | 0 |
| [12358 p. 191](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12358.pdf#page=191) | Gerónimo Treviño | Monterrey, September 1879 | p. 193 | 127 | 27 | 22 | 5 | 0 |
| [12358 p. 204](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12358.pdf#page=204) | Gerónimo Treviño | Parras, 1879-09-27 | p. 203 | 45 | 8 | 4 | 4 | 0 |
| [12358 p. 242](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12358.pdf#page=242) | Gerónimo Treviño | Durango, 1879-10-17 | p. 244 | 90 | 16 | 11 | 5 | 0 |
| [12359 p. 29](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12359.pdf#page=29) | Servando Canales | Matamoros, 1880-05-17 | p. 30 | 13 | 3 | 3 | 0 | 0 |
| [12749 pp. 136-137](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12749.pdf#page=136) | Francisco Naranjo | Lampazos, 1880-06-28 | pp. 134-135 | 201 | 38 | 30 | 8 | 0 |

Together: 577 numbers, 116 cipher words, 88 from the key, 28 more from the clear copies, 0 not settled.

Words that the key does not give exactly (in brackets what the key gives):

- 12358 p. 186: *yo* (so), *marcha* (marchj), *columna* (cumna), *va* (v), *Durango* (durando), *Nuevo* (nuevg)
- 12358 p. 191: *gavillas* (gavills), *salga* (salgan), *ocupe* (ocume), *también* (tamiam), *mañana* (msñana)
- 12358 p. 204: *plan* (hlan), *revolucionario* (rexobucionario), *Valdespino* (xaldespino), *voy* (xoy)
- 12358 p. 242: *aún* (acn), *pero* (hero), *negocios* (negollis), *inclinar* (incrinar), *que* (quc)
- 12749 pp. 136-137: *revolucionario* (revñlucionarqo), *el* (els), *suficiente* (kuficiente), *contrarrestar* (contrarestar), *regimiento* (regimientog), *marcha* (maqcpa), *de* (??), *dicha* (aicha)

Checks:

- The key was run over all the signs by script (decode_12358-12749.py --check): the counts are in the table.
- 12358 p. 186: compared with the scan in the review by an AI agent: the numbers and the clear copy. Clear copy: p. 187.
- 12358 p. 191: compared with the scan in the review by an AI agent: the numbers and the clear copy. Clear copy: p. 193.
- 12358 p. 204: compared with the scan in the review by an AI agent: the numbers and the clear copy. Clear copy: p. 203.
- 12358 p. 242: compared with the scan in the review by an AI agent: the numbers and the clear copy. Clear copy: p. 244.
- 12359 p. 29: compared with the scan in the review by an AI agent: the numbers and the clear copy. Clear copy: p. 30.
- 12749 pp. 136-137: compared with the scan in the review by an AI agent: both pages and the clear copy. Clear copy: pp. 134-135.
- No person has checked the images or the texts. The printed literature and DECODE were not searched.
- The copy in issue #5671 has 198 numbers for the telegram of Naranjo. The sheet has 82 28 12 a second time (12749 p. 136, last line, to p. 137, first line); it is added here.
- These telegrams do not change the count or the test of the telegram of June 1879.

Credit: tox5tox5, with Claude (Anthropic) (issues #5660 and #5671): the find, the copies and the readings. Images: AHSEDENA, Memórica México (linked, not copied).

## Two more telegrams, January and May 1879 (issue #5676)

Added on 31 December 2026 from issue #5676 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5676.md) · [English](translation_5676.md) · [transcription](transcription_5676.txt) · [word by word](words_5676.tsv) · [check](decode_5676.py)

Both have clear copies in the file. No new cell. They do not change the count or the test of the telegram of June 1879, but they are two more messages in which the key works.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11652 p. 9](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11652.pdf#page=9) | Gen. G. Treviño to the Minister of War | Monterrey, 24 January 1879 | p. 10 | 35 | 8 | 5 | 3 | 0 | read |
| [11652 p. 33](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11652.pdf#page=33) | Gen. G. Treviño to the Minister of War | Monterrey, 16 May 1879 | p. 35 | 108 | 22 | 19 | 3 | 0 | read |

Together: 143 signs, 30 cipher words, 24 from the key, 6 more from a clear text of the time, 0 holes (30 of 30, 100.0%).

Words that the signs do not give exactly (in brackets what the key gives):

- 11652 p. 9: *Bravo* (bra), *destinarla* (dektinaroa), *San* (san)
- 11652 p. 33: *espera* (esplra), *doy* (do), *yo* (y)

Checks:

- The key was run over all the signs by script (decode_5676.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issue #5676): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## One more telegram, 20 July 1878 (issue #5906)

Added on 1 January 2027 from issue #5906 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5906.md) · [English](translation_5906.md) · [transcription](transcription_5906.txt) · [word by word](words_5906.tsv) · [check](decode_5906.py)

It is earlier than the others here. The hunt notes of this repository read it with this key on 23 December 2026. The notes of [trevino1878](../trevino1878/NOTES.md) said that it does not read with the key there: it reads with this one. It has four cipher words and no clear text, one of them with a slip. It does not change the test of the telegram of June 1879.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [9922 p. 75](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9922.pdf#page=75) | Gen. Gerónimo Treviño to the Minister of War | Saltillo, 20 July 1878 | none | 21 | 4 | 3 | 0 | 1 | read |

Together: 21 signs, 4 cipher words, 3 from the key, 0 more from a clear text of the time, 1 holes (3 of 4, 75.0%).

Words that the signs do not give exactly (in brackets what the key gives):

- 9922 p. 75: *clave* (clav) hole

Checks:

- The key was run over all the signs by script (decode_5906.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scan was not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issue #5906): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).
