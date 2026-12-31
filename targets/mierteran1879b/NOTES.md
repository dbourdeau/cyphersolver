# Three part-cipher telegrams of 1879 with clear copies (AHSEDENA XI/481.4/9926)

Status: already known in clear; the clear texts of the time are in the same file. New here: the letter table of the Mier y Terán telegram of 19 July 1879, which is not in the file, with a held-out test. The other two telegrams use tables already in this repository. No person has checked the images or the transcriptions; a blind second copy of T1 was made by another Claude reader (see Limits).

30 December 2026: all three telegrams set to read by the rule of issue #4889 (words given by a clear copy of the same message count). 98 of 99, 64 of 67 and 10 of 10; by the key alone 84, 49 and 7. T2 has no word to spare. The class stays already solved.

Archivo Histórico de la Secretaría de la Defensa Nacional, exp. XI/481.4/9926, on Memórica México ([PDF](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9926.pdf), 28 pages). The scans are linked, not copied.

| Telegram | Cipher | Clear copy | Numbers | Aligned and sure | Table |
|---|---|---|---|---|---|
| T1 Mier y Terán, Veracruz, 19 July 1879 | p. 2-3 (f. 1) | p. 4-5 (f. 2) | 513 | 501 | [key.tsv](key.tsv), this folder |
| T2 Treviño, Encarnación, 20 June 1879 | p. 14-15 (f. 10-11) | p. 16-17 (f. 12) | 301 | 260 | trevino1879 |
| T3 Pacheco, Cuernavaca, 2 September 1879 | p. 21 (f. 16) | p. 22 (f. 17) | 38 | 38 | pacheco1879 |

## Table of T1

One number for one letter, three numbers for most letters. The table has three alphabetical rows, the model of mierteran1879, trevino1879 and pacheco1879, with its own order of the units.

| Tens | 0 | 7 | 6 | 8 | 4 | 9 | 2 | 3 | 1 | 5 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3, 5, 8 | a | b | c | d | e | f | g | (h) | i | j |
| 1, 4, 6 | (k) | l | ll | m | n | ñ | o | p | q | r |
| 2, 7, 9 | s | t | u | v | x | y | z | | | |

Letters in brackets come from the table only. The pattern was seen after the test and is not a preregistered result. [key.tsv](key.tsv) has the 64 numbers met in the aligned passages: 47 sure (three times or more, at least 80 % agreement), 7 probable (twice), 10 doubtful (once). The table as a whole gives 498 of the 501 numbers; the other three are 17 for *m* (*ciegamente*), 17 for *r* (*vapores*) and 66 for *p* (*primero*).

It is not the table of mierteran1879 and mierteran1878, which served the same general from August 1878 to May 1879: that one gives 0 of the 501 numbers. A program compared T1 with 1,003 two-figure tables of the repository; the best gives 0.222.

## Test

The rule was written and hashed before any count: 0.85 of the held-out numbers, and 0.30 above the best of 200 shuffled keys. A number missing from the key counts as an error.

| Test | Score | Best shuffled key | Result |
|---|---|---|---|
| T1, table from the first half, second half held out | 234/249 = 0.940 | 0.173 | met |
| T2, the same | 119/126 = 0.944 | 0.238 | met |
| T3, the same (25 and 13 numbers) | 9/13 = 0.692 | 0.385 | not met; the other 4 numbers do not occur in the first part |
| T1, mierteran1879/key.tsv unchanged | 0/501 | 0.174 | not met |
| T2, trevino1879/key.tsv unchanged | 243/260 = 0.935 | 0.169 | met |
| T3, pacheco1879/key.tsv unchanged | 36/38 = 0.947 | 0.237 | met |

Not preregistered: trevino1879/key_11665.tsv, which has the tens figure 6, gives 0.977 on T2.

To run it again: copy the `key.tsv` of mierteran1879, trevino1879 and pacheco1879 to `verification/publie/` as `targets_<folder>_key.tsv` (their hashes are in `verification/GEL.sha256`), then `python mesure.py .` in `verification/`.

In T3, 46 = *d* is new and is what the table of pacheco1879 predicts. The second miss is 29 (*o*) where *Tello* needs *ll*. In T2, 60 = *p* and 6 = *i* are outside the published table, once each.

## Texts and count in words

Added 30 December 2026. Readings and translations: T1 [reading](texts/reading_t1.md), [translation](texts/translation_t1.md); T2 [reading](texts/reading_t2.md), [translation](texts/translation_t2.md); T3 [reading](texts/reading_t3.md), [translation](texts/translation_t3.md).

| Telegram | Cipher words | Key alone | Key or clear copy (issue #4889) |
|---|---|---|---|
| T1 | 99 | 84 | 98 |
| T2 | 67 | 49 | 64 |
| T3 | 10 | 7 | 10 |

The key of T1 was built from its clear copy, so its first count is not independent. T2 stands exactly on the 95 percent bar and has one copy only. Rule, table of words and open holes: [dudout/count-3012/README.md](dudout/count-3012/README.md).

## Where the clear copy differs from the cipher

- T1: *quien dará informes*; the copy has *que dará informes*.
- T2: *telégramas relativas*; the copy has *relativos*.
- T2: *á que está cubriendo linea bravo y está en tan mal estado por falta de recursos que no puedo contar con ella*; the copy has *la que está al Estado; por falta de recursos no puedo contar con ella*. The cipher says that the cavalry covers the Bravo line and is in a bad state.
- T1: *persona segura*; the copy has *personas seguras*.
- T2: *en el estado en que me hallo*; the copy has *en el estado que me hallo*.

## Limits

- The first copy was made by one reader, from screen captures 732 pixels wide, and knew the clear copies while copying. The held-out halves were not blind for the reader. The published tables were not opened before the measure, except for their headings and first two lines, so the tests on T2 and T3 with those tables do not depend on them.
- A second copy of the 513 numbers of T1 was made blind (a reader who had seen neither the first transcription nor the key), from enlarged captures about twice as sharp as the first ones: [verification/blind_copy2_t1.txt](verification/blind_copy2_t1.txt). The two copies agree on 508 of the 509 numbers readable in both (0.998); they differ on one number (p. 3, line 11: 11 or 41) and four numbers are doubtful on one side or the other. Both readers are Claude, so this is not a check by a person.
- Passages where the number of groups and of letters differ, doubtful numbers and numbers lost at a folded edge are left out of the counts: 12 of 513 in T1, 41 of 301 in T2.
- Doubtful numbers, T1: 88 (*de Juan*), 28 (*vapores*), 17 (*tripulacion*), 11 (*quien*), and an 8 cut by the fold (*conciencia*). T2: 33 twice (written over; struck through) and 28 (*las tropas*, blotted).
- The hashes were kept locally, with no outside time stamp.

## Prior work

Checked on 28 December 2026: catalogue.json, CATALOGUE.md, unsolved.htm, research/leads.json, targets/, pull requests and issues. The file 9926 is not in them. DECODE, Cryptiana and print were not searched. No claim of priority.

## Three more telegrams, June 1879 (issue #5574): the steamer Libertad

Added on 31 December 2026 from issue #5574 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_11997.md) · [English](translation_11997.md) · [numbers](transcription_11997.txt) · [word by word](words_11997.tsv) · [check](decode_11997.py) · [new cells](key_11997.tsv)

Three telegrams of Mier y Terán in the table of T1, three to four weeks earlier than T1: the crew of the steamer *Libertad* has revolted. New numbers: 33, 53, 83 h; 29, 79 y; 61 q; 78 v; 91 rr; 66 is ll here, where key.tsv had a doubtful p.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11997 pp. 8, 13](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11997.pdf#page=8) | Luis Mier y Terán | Veracruz, 1879-06-24 | p. 17 | 323 | 66 | 57 | 9 | 0 |
| [11997 p. 18](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11997.pdf#page=18) | Luis Mier y Terán | Veracruz, 1879-06-24 | p. 20 | 168 | 38 | 34 | 4 | 0 |
| [11997 p. 36](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11997.pdf#page=36) | Luis Mier y Terán | Veracruz, 1879-06-28 | p. 37 | 115 | 27 | 27 | 0 | 0 |

Together: 606 numbers, 131 cipher words, 118 from the key, 13 more from the clear copies, 0 not settled.

Words with a slip (the word, and in brackets what the key gives):

- 11997 pp. 8, 13: *Municipal* (mpal), *seis* (?eis), *pronunciado* (pronunciabo), *Alvarado* (alvaredo), *Tlacotalpan* (tlacotalpam), *vapor* (vaoor), *mientras* (mienrrras), *U* (v), *conveniente* (conv)
- 11997 p. 18: *Libertad* (libcrtad), *He* (hc), *hombres* (hombles), *Jalapa* (balapa)

Checks:

- The key was run over all the signs by script (decode_11997.py --check): the counts are in the table.
- Compared with the scan in the review by an AI agent: 11997 pp. 8, 13: all numbers and the clear copy.
- Compared with the scan in the review by an AI agent: 11997 p. 18: all numbers and the clear copy.
- Compared with the scan in the review by an AI agent: 11997 p. 36: all numbers and the clear copy.
- No person has checked the images or the texts.
- The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.
- 11997 pp. 8, 13: the cipher has *mandado* by Abelardo Pinto, the clear copy *armando*. 11997 p. 18: the cipher has *en* Jalapa, the clear copy *por*. The words of the cipher are kept.

Credit: tox5tox5, with Claude (Anthropic) (issue #5574): the find, the copies and the readings.
