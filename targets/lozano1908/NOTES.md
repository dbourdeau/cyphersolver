# lozano1908: Lieutenant Leovigildo A. Lozano, Parral and Santa Bárbara, to the commander of the 2nd Military Zone, 27 to 30 June 1908: read in part

Status: read in part (18 of 23 cipher words over all four telegrams, the figure of record; 16 of 18 in the three read ones; escalation pass of 24 Dec 2026)

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/14710 (catalogue 11492). The scans are linked, not copied.

**Read in part · 18 of 23 cipher words** over all four telegrams (0.783, strict count, 24 Dec 2026; the figure of record): 7 of 8, 4 of 4 and 5 of 6 (Santa Bárbara no. 2, held out at the test, which gave 3 of 6) in the three read ones, 16 of 18. Parral no. 16, Santa Bárbara no. 1 and no. 2 are read under the short-text floor (under 40 cipher words, at most 2 holes); Parral no. 3 is below the floor: decoded, not read, its 2 of 5 counted in the 18 of 23. The key's own held-out test failed (3 of 6 words, bar 60 %); the key is now borne out by a sibling: Noriega's table in the same file is the same table numbered another way and gives 76 of its 79 values and 70 = r (see *Sibling table* below). Before this pass: 16 of 23 (0.696), decoded, not read.

[Parral no. 3, PDF p. 21](texts/t1_reading.md) ([English](texts/t1_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_14710.pdf#page=21)) · [Parral no. 16, PDF p. 23](texts/t2_reading.md) ([English](texts/t2_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_14710.pdf#page=23)) · [Santa Bárbara no. 1, PDF p. 26](texts/t3_reading.md) ([English](texts/t3_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_14710.pdf#page=26)) · [Santa Bárbara no. 2, PDF p. 30 (the test telegram; the test gave 3 of 6)](texts/t4_reading.md) ([English](texts/t4_translation.md), [scan](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_14710.pdf#page=30))

| Text | Groups | Cipher words | Sure | Restored | Not read |
|---|---|---|---|---|---|
| Parral no. 3, PDF p. 21 (decoded, not read) | 30 | 5 | 2 | 3 | 0 |
| Parral no. 16, PDF p. 23 | 47 | 8 | 7 | 1 | 0 |
| Santa Bárbara no. 1, PDF p. 26 | 28 | 4 | 4 | 0 | 0 |
| Santa Bárbara no. 2, PDF p. 30 (the test telegram; the test gave 3 of 6) | 34 | 6 | 5 | 1 | 0 |

A word is *sure* when every letter comes from the key as written. A word with a slip, a number missing from the key or a letter restored by sense is not counted.

## Key (recovered from the ciphertext; own test failed, sibling table agrees)
Units 0, 9, 8 ... 2 stand for a, b, c, d, e, f, g, h, i when the tens figure is 1, 2 or 3; units 8 to 1 for l, ll, m, n, ñ, o, p, q and unit 9 for r when it is 4, 5 or 6; units 8 to 2 for s, t, u, v, x, y, z when it is 7, 8 or 9. Full list in [key.tsv](key.tsv). 70 = r, which looked like a break, is the first cell of the third row: read with the cells counted 0, 9, 8 ... 1, the rows are *a b c d e f g h i j*, *(?) r l ll m n ñ o p q* and *r (rr) s t u v x y z (?)*, the table of Noriega's key (below). Cells never used here: 40/50/60, 71/81/91, and 79/89/99 (rr in Noriega's table).

An annealing run on a table model failed to solve the telegrams but printed 'recibi orden de' in the second one. From that phrase the rest was worked out by hand (*regresar*, *mi destino*, *mañana temprano salgo*), then checked on the first and third.

## Sibling table (escalation, 24 Dec 2026)
Zenón Noriega's telegrams of 10 July 1908 in the same file (target `noriega1908`, key built and tested on his telegrams alone, its held-out test passed) use a table of the same three rows: tens 7-9 *a ... j*, tens 4-6 *(?) (?) l ll m n ñ o p q*, tens 1-3 *r rr s t u v x y z (?)*, cells counted 1 ... 9, 0. `verification/sibling_table.py` tries the 120 ways to give Noriega's rows to Lozano's tens groups and to number the cells (10 shifts, 2 directions), scores each on Lozano's t1-t3 only (es-modern without spaces) and applies the best unchanged (output in `verification/sibling_table_out.txt`):

- best numbering: Noriega's row of tens 7-9 to Lozano's 1-3, 4-6 to 4-6, 1-3 to 7-9, cells counted backwards from 0; -3.218 per letter, next best -5.714;
- it gives 76 of the 79 values of key.tsv, none different, and 70 = r (Noriega's 11/21/31): 32 of them seen in the telegrams, 70 included; the other 44 follow from the table's order;
- 49/59/69 = r fall on a cell empty in Noriega's table: that cell rests on Lozano's t2 and t3 only (recibi, orden, regresar, temprano, enterado, superior);
- the held-out telegram (t4) decodes the same with it, *seincorporounoficialveintiuiotropa*, every one of its 34 groups on a cell attested in Noriega's own telegrams: 5 of 6 words strictly. This is not a new held-out test (t4 had been decoded before), but the key that reads it was not built from it.

Not independent in every way: both keys were made in the same contributor's session of 22 Dec 2026, and both transcriptions are by the same model.

## Test
| Held-out passage | |
|---|---|
| Groups (in the key) | 34 (31) |
| Score with the frozen key | -4.509 |
| Best of 2000 shuffled keys | -5.281 |
| Shuffled keys at or above | 0 |
| Words read strictly | 3 of 6 (bar 60 %) |

**The test failed**: 3 of 6 words is under 60 %. Details in [verification/README.md](verification/README.md). With Noriega's table (above) the same telegram reads 5 of 6.

## Limits
- No person has checked the transcription or the readings. Both readers are the same model.
- 70 was not in the frozen key. It was added after the test, as r, from *incorporó* and *tropa* in the held-out telegram; Noriega's table gives the same value for that cell (24 Dec 2026).
- A word with one wrong number is a hole: the key is a rebuild, not a surviving key of the period, so the one-digit rule (README Conventions) does not apply.
- `SHA256SUMS` records the files as contributed on 22 Dec 2026; NOTES.md, profile.json, key.tsv (status column) and the t4 reading changed on 24 Dec 2026.

## Maintainer decisions, 25 Dec 2026
Daniel Bourdeau delegated these decisions on 20 Dec 2026 and asked that no one be contacted. Applied with the claims review of the page (25 Dec 2026):
- The figure of record stays 18 of 23 cipher words over all four telegrams (0.783). Parral no. 3 is counted in it and is not read (below the short-text floor: decoded, not read); 16 of 18 is the figure for the three read telegrams only.
- Brice Dudout's credit role is "solution": transcription, key (own test failed; borne out 24 Dec 2026 by Noriega's table), readings and test.
- The read-in-part state dates from 24 Dec 2026 (the escalation pass); 22 Dec 2026 was the decoded-not-read landing.

## Prior work
None found on 22 Dec 2026: catalogue 11492 (its check of 21 Dec found no DECODE record and nothing in the Cryptiana pages unsolved.htm and GL.htm), targets/, open pull requests with their files, issues, HCPortal cryptogram names, three web searches, and the text of Roberto Narváez, 'Sobre algunos sistemas criptográficos mexicanos de principios del siglo XX' (Documenta & Instrumenta 2015), searched for the names. The key was compared with those of the other Mexican folders in open pull requests: #3112 (sapien1908), #3084 (ballesteros1908), #3105 (diezgutierrez1878), #3107 (escobedo1876), #3116 (corona1871), #3082 (canales1878) and #3059 (mierteran1879). No key is the same. Not checked: DECODE and Cryptiana live, Narváez's articles in Historia Mexicana (the site excludes our crawler) and his book of 2019. No claim of priority.

## Transcription doubts
- 56, 42, 54 (Parral no. 3, PDF p. 21, lines 1 and 3) - read: 56, 42, 54; checked: image, decode, transcription; the second blind transcription has the same figures, and the scan, enlarged on 24 Dec 2026 (an AI look after the decode was known), shows them plainly: the words stay holes
- 38 in *regresar* (Parral no. 16, PDF p. 23, line 3) - read: 38; checked: image, decode, transcription; same in the second transcription and on the scan
- 22 in *veintiuno* (Santa Bárbara no. 2, PDF p. 30, line 3) - read: 22; checked: image, decode, transcription; same in the second transcription and on the scan

## Remaining gaps
- llegué, sin, novedad (Parral no. 3) - blocker: no-key-material; one wrong number each on the received form (56 = m for u, 42 = p for i, 54 = ñ for o); no cell of the table gives sense and the sender's draft is not in the file; the telegram is decoded, not read
- regresar (Parral no. 16) - blocker: no-key-material; 38 (c) where e is wanted; the sender's draft is not in the file
- veintiuno (Santa Bárbara no. 2) - blocker: no-key-material; 22 (i) where n is wanted; the sender's draft is not in the file
- cells 40/50/60, 71/81/91, 79/89/99 - blocker: too-short; never used in the four telegrams (79/89/99 would be rr by Noriega's table)

## Escalation
Pass of 24 Dec 2026 by this project.
- [x] siblings - Ballesteros's key (ballesteros1908, numbers 1-65) cannot be Lozano's; Noriega's key (noriega1908) is the same table renumbered and confirms 76 of 79 values and 70 = r (above). The keys of gonzalezcosio1908, rivera1908, camargo1908 and sapien1908 are other tables. Every page of exp. 14710 not assigned to a target was viewed (1, 8, 18, 24-25, 27, 31, 36-39, 43, 49-50, 53, 60, 64, 73-79, 85, 87, 90-96, 98, 103-108, 110-113, 115-118): no other telegram from Parral or Santa Bárbara. Covers of exp. 14700-14703, 14705, 14706, 14709, 14711-14720 opened: none is Chihuahua 1908 (14708, 262 MB, not opened). Memórica's search (Lozano Parral 1908, Leovigildo Lozano, Telegramas en clave 1908 Chihuahua, Santa Bárbara Chihuahua 1908 telegrama) found nothing relevant.
- [x] clear-pages - pages 21, 23, 26 and 30 carry no pencil decipherment; the clear replies in the file (Mier p. 24, 'Enterado de su mensaje cifrado') answer other senders
- [x] known-keys - not the tables of Mier y Terán 1879, Canales 1878 or the other Mexican folders listed under Prior work; the same table as Noriega's (noriega1908)
- [x] print - see Prior work; nothing new searched in this pass
- [x] key-rebuild - the table structure from Noriega's key places 70 and predicts 79/89/99 = rr; every value used is now in a regular table
- [x] retry - every hole retried against all cells of the table (56, 42, 54, 38, 22): none gives sense under another cell; they stay holes
