# canales1878: Servando Canales to the Ministry of War, Camargo and Matamoros, April-July 1878 (catalogue 11485)

Status: read in part, open avenues. Five telegrams of 1877 were added on 28 Dec 2026 and are read (section below). The six of 1878: 187 of 215 cipher words read (87.0%, strict count of 24 Dec 2026; no counted telegram under 60%). The Canales telegrams of exp. 9925 were tried on 24 Dec 2026 (rerun): all are of 1879 and in another number table, so none is a sibling in this key and none is the rectified telegram of 13 July 1878.

1 January 2027: 8 more telegrams (exp. XI/481.4/12099, tomo I; 7 read, 1 read in part), in the section "Eight more telegrams, April to July 1878". The Ministry's clerks read most of them at the time. With the earlier texts of the folder: 455 of 493 cipher words (92.3%).

Six cipher telegrams of General Servando Canales are decoded with
every slip marked: by the key alone 177 of 215 cipher words sure (82.3%), 34 probable, 4 holes. Two of the six have a decipherment of the
time in the same file (14 June and 21 June). The pre-registered held-out test **failed its absolute bar** (0.811 < 0.85)
while clearing the margin over shuffled keys (+0.39). The readings were graded in the review of PR 3082 by an AI model
(`reading_review` in profile.json); no person has read the texts.

## The documents

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/9921
(Secretaría de Guerra y Marina, 1878), on Memórica México:
[PDF](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9921.pdf)
(49 pages, SHA-256 a265c7e3f3f2cb454c1a5ce492bdd28f21830b61c551d825ed6116e44e3dffb3, downloaded 22 Dec 2026).
Telegram forms of the Líneas Telegráficas del Gobierno Federal, signed by Servando Canales:

| id | PDF pages | date | from | role |
|---|---|---|---|---|
| key source | 5-6 / 7 | 30 Apr 1878 | Matamoros | cipher telegram and its decipherment of the time |
| key evidence | 34 / 33 | 7 Jun 1878 | Matamoros | cipher telegram and its decipherment of the time |
| key evidence | 49 / 48 | 5 Jul 1878 | Matamoros | cipher telegram and its decipherment of the time |
| 9921-A | 13 | 27 Apr 1878 | Camargo | training |
| 9921-S14 | 14 | 27 Apr 1878 | Camargo | decoded after the test |
| 9921-S29 | 29 / 27 | 14 Jun 1878 | Matamoros (to Gen. Manuel González) | decoded after the test; decipherment of the time on p. 27 (not in entry 11485) |
| 9921-S42 | 42-43 | 19 Jun 1878 | Matamoros | decoded after the test |
| 9921-S46 | 46 / 45 | 21 Jun 1878 | Matamoros | decoded after the test; decipherment of the time on p. 45 (not in entry 11485) |
| 9921-H | 40-41 | 13 Jul 1878 | Matamoros | held out |

Images: Memórica serves the PDF without an account; no reuse licence was found, so no image or crop is in this folder.

## Prior art

- Repository (main 69c4edb7, 22 Dec 2026): no target, lead, PR or issue on Canales or exp. 9921 (`gh search prs/issues`
  "Canales", "9921"; `git grep` on targets/, research/leads.json, unsolved.htm). Our sister target `mierteran1879`
  (exp. 9925, 1879) uses a different system.
- Catalogue vetting of 21 Dec 2026 (entry 11485): no decipherment filed, no DECODE record.
- In the file itself, the ministry's decipherments of five telegrams: p. 7 for p. 5-6 (30 April, the key source), p. 27 for
  p. 29 (14 June), p. 45 for p. 46 (21 June), p. 33 for p. 34 (7 June) and p. 48 for p. 49 (5 July). Until 23 December
  this page said that none of the six targets had one; that was wrong, and the maintainer's review of PR 3082 pointed out
  the four pages. So the texts of 14 and 21 June are "read from existing decipherment" (`outcome.parts`).
- The other four targets have none; we looked at all 49 pages. On p. 41 the ministry noted of the telegram of 13 July "que
  rectifique su parte en cifras porque no se entiende" and asked Canales to resend it.

## The system and the key

The numbers 1-59 stand for letters in alphabetical order, vowels first:

| numbers | letters |
|---|---|
| 1-15 | o o o u a a a e e e i i i u u |
| 16-37 | b c d f g h j l ll m n ñ p q r rr s t v x y z |
| 38-59 | b c d f g h j l ll m n ñ p q r rr s t v x y z |

`key_K0_pair.tsv` (46 values) comes from `pair_alignment.tsv`, a word-by-word alignment of the telegram of 30 April
(372 numbers) with its decipherment of the time; every one of its values fits the table above, which gives `key.tsv` (K1,
59 values). The table is our reading of the values found, not a key sheet of the time.
The clerks slip often: a wrong number (4 = u for a in *lado*, 13 = i for o in *pero*), a dropped or doubled letter, a run written twice.
The clerk of 1878 also paraphrased: where the cipher of 30 April spells *inutil* and *indios*, the decipherment has
*inservible* and *enganchados*.

### Key evidence from four more pairs

`key_evidence_pairs.tsv` sets the telegrams of 7, 14 and 21 June and 5 July against the ministry's decipherments, word by
word (`scripts/c_pairs.py` checks and sums it). None of the four was used to build the key. The cipher was read on the
scan before the clear page was opened; the reader knew the key and, for p. 29, the maintainer's remarks.

| pair | words | letter for letter | one named slip | other word in the clear | left out |
|---|---|---|---|---|---|
| p. 27 for p. 29 | 39 | 28 | 8 | 2 | 1 |
| p. 45 for p. 46 | 26 | 21 | 1 | 4 | 0 |
| p. 33 for p. 34 | 17 | 14 | 2 | 1 | 0 |
| p. 48 for p. 49 | 9 | 5 | 3 | 1 | 0 |
| all | 91 | 68 | 14 | 8 | 1 |

The 68 words bear out 47 of the 59 values, on 270 groups, and no value is contradicted: no slip comes back as a second
meaning. Five of these values were missing from the first pair: 21 and 43 (h), 22 (j), 27 (ñ), 37 (z). With the first
pair, 51 values rest on words with a decipherment. *caballada* on p. 5, read correctly now, adds 24 (ll). The other seven
come from the structure: 31 (rr) also fits *derramamiento* in the telegram of 13 July; 46, 53 and 59 occur only in words
with a slip; 44, 49 and 57 do not occur at all.

The pairs also show one habit of the clerks: the point inside a pair of numbers is lost (*aduanas* 7 40 46 48 for 7 40 4 6
48; *fuerzas* 41 48 30 for 41 4 8 30). It explains *que* (29 48) in the telegram of 14 June and *guarnecen* (45 for 4 5) in
that of 13 July. These words stay probable, because the groups as written do not give them.

## Held-out test (verification/)

Written in French, hashed and timestamped by DigiCert (RFC 3161) before each step:

1. `PREREG-11485.md` (protocol; 08:08:08 GMT, 22 Dec 2026): telegram of 13 July held out; criterion lexical coverage
   >= 0.85 and >= best of 200 shuffled keys + 0.30. It declares what the agent had seen before (the pair and a 15-group
   check of its head).
2. `GEL-TRANSCRIPTION-11485` (08:12:21 GMT): `transcription.txt` frozen (SHA-256 dd6250cf...).
3. `GEL-CLE-K1-canales` (08:12:38 GMT): `key.tsv` (1f70bae3...).
4. `MESURE-11485.txt` (08:13:02 UTC): 294 numbers in 14 runs; coverage 0.811, runs fully covered 0.000; 200 shuffled keys
   (seed 1878): best 0.421, mean 0.252. **Criterion not met** (0.811 < 0.85). Not re-run.

`scripts/c_measure.py` (SHA-256 37daaa8a...) was written after the key freeze and before the measurement; it was not
timestamped separately. The word list (29,691 Spanish words, SHA-256 a404de88...) is a local list, not committed. The
freeze was not posted on issue #1023 before the measurement, so the order rests on the RFC 3161 tokens only.
Why it missed: the held-out telegram is the one the ministry could not understand in 1878; its clerk's slips
(*americanrr*, *baaotante*, *nipipgunpunso*) break the segmentation of every run. Decoded after the measurement, it reads
as plain Spanish (`texts/reading_H.md`).

Two remarks of 23 December, which change nothing in the test: the 294 numbers include the clear figure 11 of "el dia 11",
which is not cipher; and the check of p. 40 on the scan found no 7 read as 4, one group left out (a small 3, now
restored) and one group that can be read (82).

## Figures corrected on 23 December 2026

The 7 of the hand of p. 29 has a bar and looks like a 4. The maintainer named five places on p. 29; the scan confirms all
five (37 in *fuerzas*, 7 in *hasta* and *para*, 17 in *con* and *actual*). We then checked every figure of the seven
telegrams. `transcription_corrections.tsv` lists each change with its reason; `scripts/c_correct.py` applies it to the
hashed files, which stay as they were, and writes `transcription_corrected.txt` and `texts/decryption_*.txt`.

| telegram | 7 read as 4 | other changes |
|---|---|---|
| 30 April (p. 5-6) | 2 (*hay*, *caballada*) | 1 (16 for 18) |
| 27 April (p. 13) | none | 4 (*un*, *y los*, one figure of *vecinos*), and 98 confirmed |
| 27 April (p. 14) | none | 64 confirmed |
| 14 June (p. 29) | 5 | 401 where we had put a doubtful 41 |
| 19 June (p. 42) | 3 (*para*; *remitan* and *me*, already settled on the review sheet) | 68 confirmed |
| 21 June (p. 46) | none | 4 (three 4s read as 11, one 33 read as 32) |
| 13 July (p. 40) | none | 2 (82; a small 3 restored) |

The first figure of *fuerzas* on p. 29 stays a slip: the telegram has 401, not 41, so the word stays probable. So does
*causa*: its 34 is a 34 on the scan.

## Readings

Readings in `texts/reading_*.md` (normalised Spanish; `{x}` probable, `[x]` supplied, `[...]` unread, clear words in
italics), notes on every slip and unread run in
`reading_notes.md`, raw output in `texts/decryption_*.txt`. A word is sure when its groups give it through `key.tsv` with
nothing changed, never because the decipherment of the time has it. `word_table.tsv` lists every word and
`scripts/c_words.py` checks and counts it:

| doc | sure | probable | holes | words |
|---|---|---|---|---|
| A (27 Apr) | 31 | 7 | 1 | 39 |
| S14 (27 Apr) | 27 | 3 | 2 | 32 |
| S29 (14 Jun) | 29 | 9 | 1 | 39 |
| S42 (19 Jun) | 21 | 3 | 0 | 24 |
| S46 (21 Jun) | 25 | 1 | 0 | 26 |
| H (13 Jul, held out) | 44 | 11 | 0 | 55 |
| all | 177 (82.3%) | 34 | 4 | 215 |

Sure + probable 98.1%. The counts before 23 December were 163, 44 and 6 of 213, made by hand. The word table also corrects
two of them apart from the figures. In S14 we had counted two sure words too many (one is the supplied *a* before *su
convinaciones*), and *darte* there reads with no change. In S46 we had counted one sure word as probable. On p. 42 a person
had compared doubtful figures with samples of the same hand, no values shown (`review_sheet.tsv`, 22 Dec 2026): 47 twice,
and 98, 68 and 64 confirmed as written. The review of PR 3082 (23 Dec 2026, an AI model) graded
the six readings. The telegrams of 14 and 21 June count as read, because the decipherment of the time gives their words (38 of 39 and 26 of 26); the other
four are read in part (123 of 150).

## Content

The telegrams cover the Lerdist raids across the Rio Grande in 1878 (Escobedo's men hired in Texas, the attack expected on
Reynosa), Canales's lack of money to pay his troops (fiscal year, inspector Cortez, General Soto's 3,000 pesos), and on
13 July a report through Naranjo that American forces were about to cross at Piedras Negras: Canales cannot resist a
formal attack, but no post will be lost without bloodshed; he has told the consul at Brownsville to inform Zamacona in
Washington.

## Two more pairs in file 9920, and a print of 1878 (issue #4057, 25 Dec 2026)

**Pairs.** warrofua found two telegrams of General Rómulo Cuéllar in this key in exp. XI/481.4/9920, each with the ministry's decipherment: Linares, 15 July 1878 (PDF p. 75, decipherment p. 74) and Ciudad Victoria, 2 August 1878 (p. 72, decipherment p. 71). They are in `pairs_9920.txt`. `key.tsv`, unchanged, gives 11 of 18 and 26 of 30 cipher words letter for letter apart from spelling (215 figures). The review looked at the four pages and found the figures as copied. The other words show the clerks' faults already known: a point moved (15 4 for 1 54 in *fondos*), a point lost (25 89 for 25 8 9 in *me encarga*), a wrong number (*caballada*, *gastos*). This is not a blind test: the key was known. The pairs are outside the count of 215 words.

**Print of 1878.** Papers relating to the Foreign Relations of the United States, 1878, [document 388](https://history.state.gov/historicaldocuments/frus1878/d388) (Zamacona to Evarts, 8 June 1878, inclosure 2) has two of the six telegrams in English, both dated Camargo, 27 April 1878. S14, shortened: "The Lerdists have moved from Brownsville: they will cross to-morrow; their plan is to strike a blow [...] to help them in the operation of the Sierrita". And the first sentence of A: "As stated by Cuellar, the enlisted men from the other side crossed to-day." So these two were known in part, in translation.

**What it changes in the readings.** In S14 the run 17 1 48 34 12 26 6 39 13 3 48 8 32 is *convinación es*, not *convinaciones* ("their plan is"), and the supplied *a* before *su* falls away. 64 5 7 is probably *a la* ("in the operation"), as the pass of 24 December had seen (6 45 7). It stays probable, and a hole in the count, because the figures as written do not give it. Counting *convinación es* as two words would make 188 of 216 (87.0%); the table keeps it as one, so the count stays 187 of 215.

**Proposed and not taken over.** S14, 2 33 13: *á tí* (one wrong figure). A, 33 30 6 33 9 26 40 1: *trayendo* for *tratando*. S29, 4 5 9: *le*, already noted. They rest on the sense only. The run of A before "el resto" stays open.

**Around the telegrams, from the issue, not checked by us.** Exp. 9921 p. 4 answers the telegrams of 27 April; p. 3 (Reynosa, 29 April) says that a cipher telegram of the minister was wrong or in a key other than that "del Sr. Gral. Díaz"; exp. 9920 p. 73 answers the telegram of 2 August. The corrected copy of 13 July was not found in exp. 9920, 9921 or 9923, nor on pp. 61-80 of exp. 9922.

## Five telegrams of September to November 1877, in the same key

Added on 28 December 2026 from issue #4505 (tox5tox5, with Claude Opus 5.6, CC BY 4.0). [Reading](reading_1877.md) · [English](translation_1877.md) · [numbers](transcription_1877.txt) · [word by word](words_1877.tsv) · [check](decode_1877.py)

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11685 p. 64](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11685.pdf#page=64) | Gen. S. Canales | Matamoros, 1877-09-20 | 11685 p. 66 | 42 | 9 | 7 | 2 | 0 |
| [11685 p. 91](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11685.pdf#page=91) | Gen. S. Canales | Matamoros, 1877-11-06 | 11685 p. 93 | 160 | 30 | 26 | 4 | 0 |
| [11685 p. 106](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11685.pdf#page=106) | Gen. S. Canales | Matamoros, 1877-11-12 | 11685 p. 105 | 46 | 8 | 6 | 2 | 0 |
| [11685 p. 115](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11685.pdf#page=115) | Gen. S. Canales | Matamoros, 1877-11-12 | 11685 p. 114 | 40 | 7 | 6 | 1 | 0 |
| [11685 p. 112](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11685.pdf#page=112) | Gen. S. Canales | Matamoros, 1877-11-14 | 11685 p. 111 | 89 | 18 | 15 | 3 | 0 |
| all | | | | 377 | 72 | 60 | 12 | 0 |

The clear copies of the time are in the file. The key, made from telegrams of 1878 and not changed, gives 364 of the 377 numbers; 13 are wrong and none is outside the key. So the key was in use seven months before the first telegram above, and this is a second test of it on texts that were not used to make it. The failed pre-registered test above stands as it is.

They are about the band of Amador. Canales asked to resign, but will not leave his post before he is relieved (20 September). He raises fifty local men under Colonel Arcadio Falcón (6 November) and asks for a hundred (14 November). The telegram of 9 November that Naranjo sent about the same events is in [naranjo1877](../naranjo1877/NOTES.md), and that of Cuéllar of 3 November in [cuellar1877](../cuellar1877/NOTES.md).

With them the folder has 259 of 287 cipher words read (90.2%); 187 of 215 (87.0%) in the six telegrams of 1878.

Words with a slip (in brackets what the numbers give):

- 11685 p. 64: *no* (n), *abandonada* (qaandonada)
- 11685 p. 91: *localidades* (loilidades), *clases* (claces), *mayor* (macr), *arcadio* (arcadie)
- 11685 p. 106: *naranjo* (naranso), *emprendidas* (emprendioeas)
- 11685 p. 115: *plaza* (plarra)
- 11685 p. 112: *coronel* (corojel), *persiguiendo* (peersiguiendo), *fuerza* (fuersa)

The numbers and the clear copies were not compared with the scans in the review. No person has checked them.

## Eight more telegrams, April to July 1878

Added on 1 January 2027 from AHSEDENA exp. XI/481.4/12099, tomo I. [Reading](reading_12099.md) · [English](translation_12099.md) · [transcription](transcription_12099.txt) · [word by word](words_12099.tsv) · [check](decode_12099.py)

**Who read them first:** the clerks of the Ministry of War, in 1878, whose clear texts are in the same file (except for p. 145). These are not independent solutions. Key: Brice Dudout, with AI agents (PR #3082), from a decipherment of the time. What is new here is the match of the telegrams with the key, two copies of the cipher, the word-by-word count, and the places named below.

| page | from | place, date | received | clear text of the time | numbers | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|---|
| [12099-1 p. 8](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12099_1.pdf#page=8) | Gen. Servando Canales | Mier, April 1878 | 8 April | p. 10 | 48 | 10 | 5 | 4 | 1 | read |
| [12099-1 p. 39](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12099_1.pdf#page=39) | Gen. Servando Canales | Matamoros, May 1878 | 29 May | p. 38, which begins in the middle of the text | 233 | 52 | 36 | 15 | 1 | read |
| [12099-1 p. 58](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12099_1.pdf#page=58) | Gen. Servando Canales | Matamoros, June 1878 | 22 June, 10.25 a.m. | on the sheet | 41 | 8 | 5 | 3 | 0 | read |
| [12099-1 p. 63](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12099_1.pdf#page=63) | Gen. Servando Canales | Matamoros, June 1878 | 23 June | p. 62 | 193 | 38 | 33 | 5 | 0 | read |
| [12099-1 p. 128](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12099_1.pdf#page=128) | Gen. Servando Canales | Matamoros, 5 July 1878 | 6 July, 10.15 p.m. | p. 127 | 117 | 29 | 26 | 3 | 0 | read |
| [12099-1 p. 145](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12099_1.pdf#page=145) | Gen. R. Cuéllar | Magueyes, 7 July 1878 | 13 July (by way of Matehuala, 12 July) | none in the file; the draft of the answer is on p. 146 | 125 | 23 | 17 | 0 | 6 | read in part |
| [12099-1 p. 151](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12099_1.pdf#page=151) | Gen. Servando Canales | Matamoros, 9 July 1878 | 15 July, 11.30 a.m. | p. 149 | 118 | 22 | 20 | 2 | 0 | read |
| [12099-1 p. 164](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_12099_1.pdf#page=164) | Gen. Servando Canales | Matamoros, 9 July 1878 | 17 July, 6.30 p.m. | p. 163 | 65 | 15 | 10 | 5 | 0 | read |

Together: 940 numbers, 197 cipher words, 152 from the key as it stood, 37 more from a clear text of the time, 8 holes (189 of 197, 95.9%).

New against the clerks' texts:

- p. 145, General Cuéllar, 7 July: no clear copy is in the file, only the draft of the answer (p. 146). General Cuéllar used this key too: two later telegrams of his are in `pairs_9920.txt`. 17 of its 23 cipher words come from the key; the six others have slips or are not settled, so it is read in part.
- p. 151: the clerk wrote *poco después de medio, pocas habían salido*; the key gives *poco después de medio día habían salido*.
- p. 128: the clerk wrote *de este lado*; the key gives *por el otro lado*, the Texan side.

Holes (the word that the sentence asks for, and in brackets what the key gives; or the numbers):

- 12099-1 p. 8: *por* (poao)
- 12099-1 p. 39: *aun* (au)
- 12099-1 p. 145: *para* (par?a), *proveerme* (poberma), *fondos* (fooados), *guarnicion* (ruarnicion), *hago* (jago), *exigencias* (exigencoas)

Checks:

- The key was run over all the numbers by script (decode_12099.py --check): the counts are in the table. A word with a wrong, missing or extra number is a hole, unless a clear text of the time gives it.
- An AI agent copied the cipher from the images; a second one copied it again without seeing the first copy, the key or the reading. Over the whole file (34 telegrams) and exp. 9309 they differed in seven places, each looked at again on the enlarged image.
- A third agent, which had not made the reading, worked out every count of the earlier word list again from the copies and the key files, and compared a sample of its words with the images. The count here is stricter than the one it checked: a word that only the sentence supports is now a hole.
- A further agent, which had made neither the reading nor these files, copied 13 of the 34 telegrams of the file again, counted from the key files with a script of its own, and compared the words with the clear texts. Its corrections are in the text and the counts above.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: Andrew Beling, with AI agents: the find, the copies, the match with the key, the reading and the translation. The key and the Ministry's clerks: see the top of this section. Images: AHSEDENA, Memórica México (linked, not copied).

## Remaining gaps

- Four runs, "edocoaoln" (A), "oti" and "64 5 7" (S14), "uae" (S29) - blocker: workable; the figures are as written on the scan, so
  they are slips of the clerk; a second reader may see the word.
- 13 probable words in A, S14 and S42 - blocker: workable; slips of the clerk that the key alone does not settle.
- The 11 probable words of H (13 July) - blocker: workable; the figures were checked again on the scan on 24 Dec 2026 and
  are as written (slips of the clerk of 1878; the ministry itself could not read this telegram). H alone has more holes
  than the 10 the whole target may have at 95% (205 of 215). What would close it: the rectified telegram the ministry
  asked for on 22 July 1878, or Canales's draft. It is not in exp. 9921 or exp. 9925; another file of the series
  XI/481.4 for July-August 1878 may hold it (not searched: the series has no item-level index online that was found).
- 12099-1 p. 145: 6 of 23 words (*para*, *proveerme*, *fondos*, *guarnición*, *hago*, *exigencias*) - blocker: no-key-material; slips of the sender or the telegraph, and no clear copy is in the file
- 12099-1 p. 8: 50 3 5 2 (*poao*, for *por*?), and p. 39: 5 4 (*au*, for *aún*?) - blocker: no-key-material; the clear copies have other words there

## Escalation

- [x] siblings: the telegrams of 7 June and 5 July in the same file are used. Exp. 9925 (59 PDF pages, SHA-256 97eaca87...) opened on 24 Dec 2026 (rerun): its Canales telegrams (9 Apr 1879, PDF p. 2-4, with a decipherment of the time on p. 5; 5 Apr 1879, p. 33-34, with its decipherment on p. 35-36; 12 Apr 1879, p. 10, all in clear; 13 Jun 1879, p. 56; PDF page numbers, not the stamped folios) are of 1879 and use numbers up to 97 (77, 87, 94, 97 ...), outside this key's 1-59, so they are in another table and are not counted here. No telegram of July-August 1878 by Canales is in it.
- [x] clear-pages: all 49 pages looked at; five decipherments of the time found.
- [x] known-keys: the key of `mierteran1879` (exp. 9925) is a different system.
- [x] print: 24 Dec 2026 web search (Canales, Naranjo, Piedras Negras, Zamacona; FRUS 1878; the UNAM Porfirio Díaz archive volumes) found other Canales telegrams of 1878 in clear, none of these six; that was wrong for FRUS 1878, document 388, which has S14, shortened, and the first sentence of A in English (issue #4057). Narváez, "Algunos ejemplos de criptografía militar mexicana (1860-1879)", *Historia Mexicana* 65/2 (2015), works on AHSEDENA telegrams; historiamexicana.colmex.mx was refused by the session's network allowlist, so whether it prints exp. 9921 is not checked. Rerun of 24 Dec 2026: historiamexicana.colmex.mx answers with a Cloudflare bot check (HTTP 403; needs a browser, none in this session); the copies at revistas.colmex.mx, redib.org, doaj.org and www.scielo.org.mx are refused by the session's network allowlist. The catalogue vetting of 21 Dec 2026 (entry 11485, `vetting.searches`) records the article as read in full: it reads telegrams of Carrillo (1869), Larrañaga (1869) and Escobedo (1870) from exp. 9288, two of 1876 from exp. 11632 and one of 1879 from exp. 9924, not exp. 9921; the search snippets seen here (Ayestarán 1860, Carrillo 1869) agree. Not re-read in this session.
- [x] key-rebuild: 59 values, 47 of them borne out by four more pairs.
- [x] retry: every figure checked again on the scan on 23 December 2026. On 24 Dec 2026 every unread run was tried again
  by script (`scripts/c_holes.py`: every regrouping of its digits, every one-group substitution and every one-group drop,
  decoded with `key.tsv` and looked up in `lang/lexicons/es.json.gz`): 64 5 7 as 6 45 7 gives *a la* ("ayudarles a la
  operación de la Sierrita"), 4 5 9 as 45 9 gives *le*; both change the groups as written, so they stay probable (holes on
  the strict count). 2 33 13 and the run of A give nothing that fits.

## Escalation pass of 24 Dec 2026 (this project)

Recount by the current word rule: 187 of 215 cipher words read (A 31/39, S14 27/32, S29 38/39 with the decipherment of
p. 27, S42 21/24, S46 26/26 with that of p. 45, H 44/55). Unchanged. Nothing new could be read: the two sources that
could move it (the scans of exp. 9921 and 9925 on memoricamexico.gob.mx; Narváez 2015 on historiamexicana.colmex.mx) were
refused by the session's network allowlist. The offline retry of the holes is under Escalation, retry.

## Escalation pass of 24 Dec 2026, rerun (this project)

With memoricamexico.gob.mx now reachable: exp. 9921 downloaded again (SHA-256 a265c7e3..., unchanged) and exp. 9925 (97eaca87...).
- Telegram H (p. 40) looked at again at 300 dpi on lines 2-4 and 7-8, which hold seven of its 11 probable words:
  26 53 (*americanrr*), 38 6 5 3 33 (*baaotante*), 1 30 1 (*territoro*), 39 12 48 (*nacinal*), 50 1 38 (*pob*),
  25 48 25 82 30 and 48 17 15 (*me encuentro*): the figures are as transcribed (82 stays doubtful). The other four
  (*ameriuanos*, *ningún*, *punto*, *guarnecen*) were not looked at again in this pass; they were checked on 23 Dec 2026.
  No count moves.
- The run of A re-checked on p. 13 at 300 dpi: as transcribed (the runs of S14 and S29 were not looked at again). The two
  4s of *utro* and *ludo* on line 3 are 4s, not barred 7s. The run 18 2 17 3 6 2 23 26 is underlined,
  as is *Reynosa* on lines 6-7, so it may be the name of the place the fifty dragoons were sent to; no place name was
  found that its letters (d o c o a o l n) give. Still a hole.
- Exp. 9925: no telegram in this key (see Escalation, siblings), and not the rectified telegram of 13 July.
- Narváez 2015: not reachable here (see Escalation, print); by the catalogue vetting of 21 Dec 2026 it does not treat exp. 9921.
- Count unchanged: 187 of 215 (87.0%). The target meets the open-avenues tier (README Conventions, 9 Dec 2026): 87.0%
  overall, lowest telegram A at 79.5%, key evidence from four pairs not used to build the key, siblings, clear pages,
  known keys and print done. The write-up is drafted with an Open avenues section.

## Transcription doubts

- 401 (p. 29, *fuerzas*) - read: 401; checked: image, decode, clear text of the time; a slip for 41.
- 64 (p. 14) - read: 64; checked: image, decode; confirmed as written, outside the table.
- 98 (p. 13) and 68 (p. 42) - read: 98 and 68; checked: image, decode; confirmed by a person on the review sheet.
- `32` or `82` or `02`, in `5 32 2` (12099-1 p. 8) - read: 32; checked: image, decode, transcription; squeezed in, the lower loop of the first figure closed; it belongs to *paso*
- `28` or `38`, in `9 28 4` (12099-1 p. 39) - read: 28; checked: image, decode, transcription; the first figure is retouched; it belongs to *que*, which the clear copy gives
- `18` or `186`, in `18 6` (12099-1 p. 39) - read: 18; checked: image, decode, transcription; whether a stop stands between 18 and 6; the two copies differ; by the image alone it stays open; it belongs to *demandan*, which the clear copy gives
- `28` or `285`, in `28 5 30` (12099-1 p. 128) - read: 28; checked: image, decode, transcription; the stop between 28 and 5 is faint; it belongs to *para*
- `17` or `11`, in `2 17 1` (12099-1 p. 145) - read: 17; checked: image, decode, transcription; a tail from the line above runs through the figure; it belongs to *con*
- `26` or `20`, in `8 26 9` (12099-1 p. 164) - read: 26; checked: image, decode, transcription; the loop of the 6 is filled with ink; it belongs to *enemigo*

## Maintainer decisions, 24 Dec 2026

Daniel Bourdeau delegated these decisions to the session on 20 Dec 2026 and asked that no one be contacted.
- Written up in the "read in part, open avenues" tier at 187 of 215 (87.0%): the 13 July telegram's 11 probable
  words need the rectified telegram, which is in neither file; other XI/481.4 files of July-August 1878 are unsearched.
- Claims review of the page (24 Dec 2026) applied: the review credit of 23 Dec is a verification, not the
  transcription (Brice Dudout's); the vowels take three numbers each; the run of 27 April is underlined from its
  second group; the 24 Dec escalation pass is credited; the two telegram summaries count "by the key alone".

## One more telegram (issue #5240, tox5tox5)

One more telegram, sent to Porfirio Díaz, and one clear copy.

**The clear copy of telegram H (13 July 1878)** is in exp. 11891, PDF pp. 201-202 (tox5tox5, issue #5240). It had been noted as not found. By the contributor it bears out the 11 words of that telegram that are marked as probable in this folder. In the review an AI agent saw p. 201 and found the text there; the 11 words were not gone through one by one, so the count of that telegram is left as it was.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11889 p. 155](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11889.pdf#page=155) | Servando Canales, to Porfirio Díaz | Matamoros, 1877-08-02 | none found | 48 | 9 | 7 | 0 | 2 |

Together: 48 numbers, 9 cipher words, 7 from the key, 0 more from the clear copies, 2 not settled.

Files: [reading](reading_11889.md) · [English](translation_11889.md) · [word by word](words_11889.tsv) · [check](decode_11889.py)

Words with a slip (the word, and in brackets what the key gives):

- 11889 p. 155: Not settled: *estar* (8 32 13 5 30 = esiar), *campaña* (17 5 25 28 6 2 7 7 = campaoaa)

Checks:

- The key was run over all the signs by script (decode_11889.py --check): the counts are in the table.
- The other sheets were not compared with the scans in the review.
- No person has checked the images or the texts.
- A short web search on 30 December 2026 found no print of these telegrams. The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.

Gaps of these telegrams:

- 11889 p. 155: 2 of 9 words not settled - blocker: no-key-material; no clear copy of the telegram was found in the file, so nothing settles the slips or the numbers without a value.

Credit: tox5tox5, with Claude (Anthropic) (issue #5240): the find, the copies and the readings.
