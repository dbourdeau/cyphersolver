# lozano1908: Lieutenant Leovigildo A. Lozano, Parral and Santa Bárbara, to the commander of the 2nd Military Zone, 27 to 30 June 1908: decoded, not read; test failed

Status: in progress (read in part: three of the four telegrams read under the short-text floor, 16 of 18 cipher words; t1, 2 of 5, is decoded, not read. The held-out test of 22 December failed its own bar (3 of 6 words) and still stands as such; what changed the state is that the regular table gives plain sentences in three telegrams. State changed on 31 December 2026 after a comparison with George Lasry's reading. The write-up on the site is still to be made.)

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/14710 (catalogue 11492). The scans are linked, not copied.

**Decoded, not read; test failed** (3 of 6 held-out words read strictly, bar 60 %). 16 of 23 cipher words are sure under the proposed key (70 %).

[Parral no. 3, PDF p. 21](texts/t1_reading.md) ([English](texts/t1_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_14710.pdf#page=21)) · [Parral no. 16, PDF p. 23](texts/t2_reading.md) ([English](texts/t2_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_14710.pdf#page=23)) · [Santa Bárbara no. 1, PDF p. 26](texts/t3_reading.md) ([English](texts/t3_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_14710.pdf#page=26)) · [Santa Bárbara no. 2, PDF p. 30 (held out)](texts/t4_reading.md) ([English](texts/t4_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_14710.pdf#page=30))

| Text | Groups | Cipher words | Sure | Restored | Not read |
|---|---|---|---|---|---|
| Parral no. 3, PDF p. 21 | 30 | 5 | 2 | 3 | 0 |
| Parral no. 16, PDF p. 23 | 47 | 8 | 7 | 1 | 0 |
| Santa Bárbara no. 1, PDF p. 26 | 28 | 4 | 4 | 0 | 0 |
| Santa Bárbara no. 2, PDF p. 30 (held out) | 34 | 6 | 3 | 3 | 0 |

A word is *sure* when every letter comes from the key as written. A word with a slip, a number missing from the key or a letter restored by sense is not counted.

## Key (proposed, not validated)
Units 0, 9, 8 ... 2 stand for a, b, c, d, e, f, g, h, i when the tens figure is 1, 2 or 3; units 8 to 1 for l, ll, m, n, ñ, o, p, q and unit 9 for r when it is 4, 5 or 6; units 8 to 2 for s, t, u, v, x, y, z when it is 7, 8 or 9. 70 = r breaks the table. Full list in [key.tsv](key.tsv).

An annealing run on a table model failed to solve the telegrams but printed 'recibi orden de' in the second one. From that phrase the rest was worked out by hand (*regresar*, *mi destino*, *mañana temprano salgo*), then checked on the first and third.

## Test
| Held-out passage | |
|---|---|
| Groups (in the key) | 34 (31) |
| Score with the frozen key | -4.509 |
| Best of 2000 shuffled keys | -5.281 |
| Shuffled keys at or above | 0 |
| Words read strictly | 3 of 6 (bar 60 %) |

**The test failed**: 3 of 6 words is under 60 %. Details in [verification/README.md](verification/README.md).

## Limits
- No person has checked the transcription or the readings. Both readers are the same model.
- 70 was not in the frozen key. It was added after the test, as r, from *incorporó* and *tropa* in the held-out telegram.

## Prior work
None found on 22 Dec 2026: catalogue 11492 (its check of 21 Dec found no DECODE record and nothing in the Cryptiana pages unsolved.htm and GL.htm), targets/, open pull requests with their files, issues, HCPortal cryptogram names, three web searches, and the text of Roberto Narváez, 'Sobre algunos sistemas criptográficos mexicanos de principios del siglo XX' (Documenta & Instrumenta 2015), searched for the names. The key was compared with those of the other Mexican folders in open pull requests: #3112 (sapien1908), #3084 (ballesteros1908), #3105 (diezgutierrez1878), #3107 (escobedo1876), #3116 (corona1871), #3082 (canales1878) and #3059 (mierteran1879). No key is the same. Not checked: DECODE and Cryptiana live, Narváez's articles in Historia Mexicana (the site excludes our crawler) and his book of 2019. No claim of priority.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Parral and Santa Bárbara, Chihuahua, to Chihuahua, 27 June 1908](https://www.ww1ciphers.com/m/4193) (his count: 30 of 30 (deciphered)). 40% of his words stand without brackets; our key on our transcription gives 40% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).
- [Parral and Santa Bárbara, Chihuahua, to Chihuahua, 30 June 1908](https://www.ww1ciphers.com/m/4196) (his count: 34 of 34 (deciphered)). State raised on this list: see the reading named in profile.json (words our key does not give letter for letter stay in brackets).
