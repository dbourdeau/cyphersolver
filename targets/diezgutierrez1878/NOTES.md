# Carlos Díez Gutiérrez to Secretary of War, San Luis Potosí, 12–13 July 1878 (catalogue 11479)

Status: read in part (T1 13 July 1878: read, 279/279 groups mapped, 49/51 cipher words exact = 96.1%, one-letter slips in *unión* and *capturó*; T2 12 July 1878: read in part, 82/82 groups mapped, 14/16 cipher words exact = 87.5%, with 1 single-code slip and 1 five-group trailing telegraph corruption; T3 31 July 1878: read, 92/92 groups, 19/19 cipher words).

1 January 2027: 6 more telegrams (exp. XI/481.4/12099, tomo I; 6 read), in the section "Six more telegrams, May to August 1878". The Ministry's clerks read most of them at the time.

## 1. Source documents

All three documents are in AHSEDENA `exp. XI/481.4/9920` (1878 Nuevo León / Lerdo–Escobedo uprising file, `9920.pdf`):

- **T1 (`pp. 56–57`, folio `44`, target):** Telegram from Carlos Díez Gutiérrez (Governor of San Luis Potosí) to the Secretario de Guerra, deposited in Potosí 13 July 1878, received in Mexico at 5:40 PM. 12 cipher runs interspersed in clear Spanish, 279 numeric groups total. No ministerial translation is written on the sheet (the crossed-out marginal note only orders repeating the ministry's 12 July cipher telegram and forwarding this dispatch to Gen. Treviño).
- **T2 (`p. 58`, folio `45`, target):** Telegram from Carlos Díez Gutiérrez to the Secretario de Guerra, deposited in Potosí 12 July 1878, received in Mexico at 4:49 PM. 1 continuous cipher run of 82 numeric groups inside clear Spanish (*Parece ... Le estimaré se fije U en carta de ayer*). No translation on the sheet.
- **W1 (`pp. 68–69`, folios `54–55`, training witness):** Telegram from J. Altamirano (San Luis Potosí, 8 August 1878) to the Secretario de Guerra (`p. 69`) together with its full ministerial plaintext translation (`p. 68`), written in the exact same San Luis Potosí key (19 primary single-letter codes: `5=i, 8=o, 11=h, 13=g, 14=e, 15=f, 17=d, 19=c, 21=b, 22=a, 23=p, 26=l, 27=r, 30=m, 31=t, 33=u, 36=n, 39=s, 41=v`).

Measured on `ciphertext.txt`: 361 numeric groups (T1: 279, T2: 82), 35 distinct codes (`5..54`).

## 2. Key structure

A structured Spanish numeric homophonic substitution cipher (`5..54`, 35 attested codes) with arithmetic vowel bands and descending/ascending consonant bands:

- **Vowels:** `a = 22, 32, 42` (+10); `e = 14, 24, 34` (+10) plus `16`; `i = 5, 7, 9` (+2); `o = 8, 10, 12` (+2); `u = 33, 35` (+2).
- **Consonants:** `b=21, c=19` (plus single-occurrence `18` in *Coronel*), `d=17, f=15, g=13, h=11` (descending odd numbers from 21 down by 2); `j=20, l=26, ll=28` (Spanish digraph `ll`, attested twice in *llevaron* and *Maguelles*), `m=30, n=36, p=23, q=25, r=27, s=39, t=31, v=41, y=51, z=54`.

## 3. Strictly blind holdout test (`verification/RESULT_v1.json`)

Before inspecting or decoding any part of T1 (`pp. 56–57`), we built `verification/key_v1.tsv` (29 codes) strictly from the Altamirano witness pair (`W1`, pp. 68–69) and the shorter 12 July telegram (`T2`, p. 58), and froze it together with the unedited blind Pass A transcription of T1 (`verification/holdout_v1.txt`, 279 tokens) in `MANIFEST_v1.sha256` (commit `da0e0885bef`, pushed to `fork/diezgutierrez1878` before measurement).

Single run of `tools/holdout/measure.py` (`metric = lex`, `lexicon_es_v1.txt`, 200 shuffled-key controls, seed `18780713`):

- **Score:** `0.4247` (`coverage = 92.83%`, 259/279 tokens covered by the 29 training codes)
- **Shuffled controls (200):** `best = 0.1544`, `mean = 0.0492`, `sd = 0.0294`, `at_or_above_real = 0/200` (`p_empirical = 0.005`, **`z = +12.78`**)
- **Verdict:** **`NOT VALIDATED`** against the pre-registered `threshold = 0.55` (`margin = 0.25` was exceeded by `+0.2703` over the best control).

Reported openly as `NOT VALIDATED` without adjusting the test: the reason `lex` fell short of `0.55` despite `z = +12.78` and `0/200` controls is that four homophones unattested in `W1`+`T2` (`7=i` 8x, `9=i` 4x, `28=ll` 2x, `32=a` 3x) plus 5 blind Pass A `19`->`17` ink slips broke long Spanish words into uncounted fragments, and T1 contains many proper names (*Estanislao*, *Octaviano*, *Galeana*, *Maguelles*, *Naranjito*, *Pedraza*, *Camero*, *Palacios*).

## 4. Historical context and telegraph transmission errors

Both dispatches report the July 1878 rebel incursion into Zaragoza, Galeana, and Doctor Arroyo (southern Nuevo León) near the San Luis Potosí border (Matehuala), part of the Lerdo/Escobedo anti-Díaz movement tracked throughout `exp. XI/481.4/9920`.

Four minor transmission/clerk artifacts appear in the ink (documented verbatim in the decryptions rather than silently altered in the key):
- **T1 R02 (`p. 56`, line 5):** `33 36 35 5 8 36` decodes `unuion` (extra `35=u` inserted inside *unión*).
- **T1 R10 (`p. 57`):** the verb after *una partida y* decodes `cauturo` (`33=u` written where `23=p` is needed in *capturó*).
- **T2 R01 (`p. 58`, line 3):** `54 22 27 42 13 9 54 22` decodes `zaragiza` (`9=i` written for `8/10/12=o` in *Zaragoza*).
- **T2 R01 (`p. 58`, line 6):** `27 35 31 17 20` after `sobre aquel` decodes `rutdj` (three corrupted trailing groups; context strongly suggests *rumbo*, `27 35 30 21 10/12`, left bracketed `[?]` in `T2_reading.md`).

## A third telegram in the key (issue #4623)

T3: Díez Gutiérrez to the Secretary of War, San Luis Potosí, 31 July 1878, exp. XI/481.4/11738, [PDF p. 24](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11738.pdf#page=24), found and copied by tox5tox5 (28 December 2026, CC BY 4.0). `key.tsv`, unchanged, gives all 92 groups, and the ministry's clear copy on p. 23 agrees, by the contributor. This is a test of the key on a telegram that had no part in making it (`python decode_T3.py`). Colonel Inocente Rodríguez reports that the enemy is at Mazapil and that he has gone out against him. The scan was not compared in the review.

## Transcription doubts

Two independent blind AI vision passes transcribed all three pages (`pp. 56–58`) before adjudication against the high-resolution scans; all visual inspection was performed by AI sessions only (no independent human eye-check). On T2 (`p. 58`), both blind passes agreed on 82/82 groups (100.0%). On T1 (`pp. 56–57`), adjudication resolved five `17` vs `19` ambiguities, one `3` vs `5` (`Estanislao`), one `21` vs `41` (`Octaviano`), and two `34` vs `54` (`Gonzalez`), plus four omitted end-of-page groups (`14 36 30 22` on p. 56 line 19).

- `18` (`p. 56`, line 17, start of `Coronel`) - read: c; checked: image, decode, transcription; the second digit closes into a lower loop like `8` rather than the open tail of `19`, so it is recorded separately as `18=c` (medium confidence, single occurrence).
- `35` (`p. 56`, line 5, inside `33 36 35 5 8 36`) - read: u (clerk slip `unuion` for *unión*); checked: image, decode, transcription; ink clearly reads `35.` between `36.` and `5.`.
- `9` (`p. 58`, line 3, inside `54 22 27 42 13 9 54 22`) - read: i (clerk slip `zaragiza` for *Zaragoza*); checked: image, decode, transcription; ink clearly shows uncrossed `9.` identical to `9.` in `movimiento` on line 2.
- `27 35 31 17 20` (`p. 58`, line 6, end of cipher run) - read: rutdj (garbled, probably *rumbo*); checked: image, decode, transcription; every digit is crisp in a 200 DPI crop of `p. 58`, confirming the corruption entered in telegraph transmission or encoding rather than modern reading.
- `5` or `0` or `6`, in `39 5 31` (12099-1 p. 19) - read: 5; checked: image, decode, transcription; overwritten; it belongs to *positivos*, which the clear copy gives
- `80` or `30`, in `12 80 22` (12099-1 p. 179) - read: 80; checked: image, decode, transcription; the top loop is closed on the left, the bottom open; it belongs to *tomare*, which the clear copy gives
- `39` or `37`, in `24 39 25` (12099-1 p. 188) - read: 39; checked: image, decode, transcription; the loop of the last figure is narrow; it belongs to *es*
- `44` or `14` or `94`, in `13 44 36` (12099-1 pp. 233-234) - read: 44; checked: image, decode, transcription; a spot of ink or damage on the first figure; it belongs to *general*, which the clear copy gives

## Six more telegrams, May to August 1878

Added on 1 January 2027 from AHSEDENA exp. XI/481.4/12099, tomo I. [Reading](reading_12099.md) · [English](translation_12099.md) · [transcription](transcription_12099.txt) · [word by word](words_12099.tsv) · [check](decode_12099.py)

**Who read them first:** the clerks of the Ministry of War, in 1878, whose clear texts are in the same file. These are not independent solutions. Key: Viktor Kvant (PR #3105), with AI assistance, from General Altamirano's telegram in the same file. What is new here is the match of the telegrams with the key, two copies of the cipher, the word-by-word count, and the places named below.

| page | from | place, date | received | clear text of the time | numbers | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|---|
| [12099-1 p. 19](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12099_1.pdf#page=19) | Carlos Díez Gutiérrez | San Luis Potosí, 4 May 1878 | not noted | at the foot of the sheet | 26 | 4 | 3 | 1 | 0 | read |
| [12099-1 p. 179](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12099_1.pdf#page=179) | Carlos Díez Gutiérrez | San Luis Potosí, 19 July 1878 | 10 a.m. | p. 181 | 55 | 10 | 7 | 3 | 0 | read |
| [12099-1 p. 188](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12099_1.pdf#page=188) | Carlos Díez Gutiérrez | San Luis Potosí, 22 July 1878 | 6.10 p.m. | at the foot of the sheet | 24 | 5 | 5 | 0 | 0 | read |
| [12099-1 p. 191](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12099_1.pdf#page=191) | Carlos Díez Gutiérrez | San Luis Potosí, 23 July 1878 | 8 p.m. | p. 190 | 55 | 9 | 5 | 4 | 0 | read |
| [12099-1 pp. 224-225](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12099_1.pdf#page=224) | Carlos Díez Gutiérrez, passing on Gen. Treviño of 30 July | San Luis Potosí, August 1878 | 7 August | p. 226 | 224 | 49 | 40 | 9 | 0 | read |
| [12099-1 pp. 233-234](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12099_1.pdf#page=233) | Gen. J. Altamirano | San Luis Potosí, 10 August 1878 | 4.50 p.m. | p. 235 | 388 | 70 | 62 | 8 | 0 | read |

Together: 772 numbers, 147 cipher words, 122 from the key as it stood, 25 more from a clear text of the time, 0 holes (147 of 147, 100.0%).

New against the clerks' texts: on p. 224 they wrote that Naranjo should take Escobedo to the capital *para guardarlo*, "to hold him"; the key gives *por agua, para lo que se hace necesario venga á Bagdad un buque*: by sea, from the port of Bagdad. On p. 191 they wrote *300*; the cipher spells the number.

The telegram of 10 August (pp. 233-234) is General Altamirano's. His telegram of 8 August (exp. 9920 p. 69), with its clear text, gave the key.

Checks:

- The key was run over all the numbers by script (decode_12099.py --check): the counts are in the table. A word with a wrong, missing or extra number is a hole, unless a clear text of the time gives it.
- An AI agent copied the cipher from the images; a second one copied it again without seeing the first copy, the key or the reading. Over the whole file (34 telegrams) and exp. 9309 they differed in seven places, each looked at again on the enlarged image.
- A third agent, which had not made the reading, worked out every count of the earlier word list again from the copies and the key files, and compared a sample of its words with the images. The count here is stricter than the one it checked: a word that only the sentence supports is now a hole.
- A further agent, which had made neither the reading nor these files, copied 13 of the 34 telegrams of the file again, counted from the key files with a script of its own, and compared the words with the clear texts. Its corrections are in the text and the counts above.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: Andrew Beling, with AI agents: the find, the copies, the match with the key, the reading and the translation. The key and the Ministry's clerks: see the top of this section. Images: AHSEDENA, Memórica México (linked, not copied).

## Remaining gaps

- Trailing five-group word `27 35 31 17 20` (`rutdj`) in T2 (`p. 58`, line 6) - blocker: no-key-material; crisp digits decode `rutdj` after `sobre aquel`, indicating a telegraph/encoding corruption (likely *rumbo*), unrecoverable without the Potosí sending draft.
- Unattested rare letters of the 1878 San Luis Potosí key (`k`, `ñ`, `rr`, `w`, `x`) - blocker: no-key-material; none appear in T1, T2, or witness W1.

## Escalation

- [x] siblings: scanned the full 76-page AHSEDENA `exp. XI/481.4/9920` PDF and located the San Luis Potosí cipher/plaintext witness pair `W1` (`pp. 68–69`, J. Altamirano, 8 Aug 1878) in the exact same key.
- [x] clear-pages: the witness W1 (p. 69 in cipher, p. 68 in clear) is the only page of this key with its translation; used.
- [x] known-keys: matched `W1`'s 19 primary codes directly to T1 and T2.
- [x] key-rebuild: extended from 19 primary codes (`W1`) to 29 codes (`W1` + `T2`, frozen as `key_v1.tsv`) and then 35 codes across `W1` + `T1` + `T2`, confirming the arithmetic vowel progressions and descending consonant band.
- [x] print: catalogue vetting of 21 Dec 2026: no printed text or study of these two telegrams found; the UNAM edition of the Archivo del General Porfirio Díaz was not searched volume by volume.
- [x] retry: the 35-code key was replayed on both telegrams (361 of 361 groups mapped); the last word of T2 stays garbled.
- [x] blind-holdout: froze `key_v1.tsv` + `holdout_v1.txt` (T1, 279 tokens) before inspecting or decoding T1; measured once (`z = +12.78`, `0/200`, `lex = 0.4247` vs bar `0.55`, reported honestly as `NOT VALIDATED`).
- [x] image-check: adjudicated all 361 cipher groups across `pp. 56–58` against 200 DPI scans (AI vision only).

## One more telegram (issue #5240, tox5tox5)

The published key gives it. No clear copy was found; six of the 31 words have a slip, so the telegram is read in part. The sense is plain in all of them.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11891 p. 203](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11891.pdf#page=203) | Carlos Díez Gutiérrez | San Luis Potosí, 1878-07-24 | none found | 166 | 31 | 25 | 0 | 6 |

Together: 166 numbers, 31 cipher words, 25 from the key, 0 more from the clear copies, 6 not settled.

Files: [reading](reading_11891.md) · [English](translation_11891.md) · [word by word](words_11891.tsv) · [check](decode_11891.py)

Words with a slip (the word, and in brackets what the key gives):

- 11891 p. 203: Not settled: *llegaron* (28 14 15 22 27 8 36 = llefaron), *sublevados* (39 35 41 26 24 41 22 17 10 39 = suvlevados), *tengo* (31 14 36 15 10 = tenfo), *gefes* (15 34 13 14 39 = feges), *fuerza* (13 35 14 27 54 22 = guerza), *perseguirlos* (23 14 27 14 15 33 5 27 26 8 39 = perefuirlos)

Checks:

- The key was run over all the signs by script (decode_11891.py --check): the counts are in the table.
- The other sheets were not compared with the scans in the review.
- No person has checked the images or the texts.
- A short web search on 30 December 2026 found no print of these telegrams. The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.

Gaps of these telegrams:

- 11891 p. 203: 6 of 31 words not settled - blocker: no-key-material; no clear copy of the telegram was found in the file, so nothing settles the slips or the numbers without a value.

Credit: tox5tox5, with Claude (Anthropic) (issue #5240): the find, the copies and the readings.
