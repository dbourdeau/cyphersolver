# trevino1879: General Gerónimo Treviño, Monterrey, to the Minister of War, corrected telegram of 11 June 1879: decoded, not read; test failed

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/9924 (catalogue 11502). The scans are linked, not copied.

**Decoded, not read; test failed** (5 of 2000 shuffled keys score higher on the 13 held-out groups). 13 of 16 cipher words are sure under the proposed key (81 %).

[Corrected telegram, PDF p. 107](texts/t1_reading.md) ([English](texts/t1_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9924.pdf#page=107))

| Text | Groups | Cipher words | Sure | Restored | Not read |
|---|---|---|---|---|---|
| Corrected telegram, PDF p. 107 | 72 | 16 | 13 | 3 | 0 |

A word is *sure* when every letter comes from the key as written. A word with a slip, a number missing from the key or a letter restored by sense is not counted.

## Key (proposed, not validated)
Same model as our pull request #3059 (mierteran1879, also of 1879): three alphabetical rows and the same order of the units; the rows of the tens differ.

Units 2, 8, 3, 9, 1, 5, 7, 0, 6, 4 stand for a to j when the tens figure is 1, 3 or 8, for k, l, ll, m, n, ñ, o, p, q, r when it is 2, 4 or 7, and for s, t, u, v, x, y, z when it is 5 or 9. The tens figure 6 does not occur. Full list in [key.tsv](key.tsv).

Found by machine on the first 59 groups: annealing over a table of three alphabetical rows (order of the units, row of each tens figure), scored with Spanish five-letter sequences. The order of the units is the one of the Mier y Terán key of the same year (pull request #3059); only the rows of the tens differ. That was noticed after the search, not used in it.

## Test
| Held-out passage | |
|---|---|
| Groups (in the key) | 13 (13) |
| Score with the frozen key | -3.953 |
| Best of 2000 shuffled keys | -3.344 |
| Shuffled keys at or above | 5 |
| Words read strictly | 2 of 3 (bar 60 %) |

**The test failed**: 5 of the 2000 shuffled keys score higher. The passage has only 13 groups, too few for this test. Details in [verification/README.md](verification/README.md).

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
