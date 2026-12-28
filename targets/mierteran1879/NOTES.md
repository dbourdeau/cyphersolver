# mierteran1879: Luis Mier y Terán to the Ministry of War, Veracruz, February-April 1879 (catalogue 11486)

Status: read in part, open avenues (158 of 195 cipher words, 81.0%). Written up on 26 Dec 2026 on the page of the same key,
[mierteran1878](../mierteran1878/NOTES.md). Maintainer decision of 24 Dec 2026 (below): a word is sure only if it is sure on the frozen `transcription.txt` or on an independent transcription;
words whose figures an AI agent changed or admitted on the scan after the decode was known are holes. Strict count of
the v2 readings: 158 of 195 cipher words sure (0.810) after a fourth blind copy (b1228d) of 28 Dec 2026 voted
(`verification/blind_copy4_2026-12-28/COLLATION4.md`: *repartieron* a hole, *Robleda* sure, the totals unchanged), as
after a further blind copy (b1228c) of the same day (`verification/blind_copy3_2026-12-28/COLLATION3.md`); 160 of 195 (0.821) in the collation of the blind copy of 28 Dec 2026,
recounted the same day with the copies made with the key (marcelolacanna's, twocool's) compared but not voting
(`verification/blind_copy_2026-12-28/COLLATION.md`, decisions of 28 Dec below); the first collation of 28 Dec, with those two voting, also gave 160 of 195 by other words; 157 of 196 (0.801) on 26 Dec, 155 before a person read six words on the scan on 26 Dec 2026, 151 before the second copy; 27 Feb 1.40 p.m. 27/34, 27 Feb 2.10 p.m. 21/23 (read by the
short-text floor, 2 holes in 23 words, not at 95%), 20 Mar 87/111, 16 Apr 23/27. Over the 80% floor of the open-avenues tier by two words; no telegram under 78%. Before the decision: 159 of 197
(0.807); before the escalation pass: 149 of 198 (0.753). The pre-registered held-out test on the telegram of 16 April
**failed its absolute bar** (0.806 < 0.85) while clearing the margin over shuffled keys; key K2 of 24 Dec 2026 is not
covered by it. Scan re-readings are by AI agents, not blind; four blind AI copies of all four telegrams (issue #4024, 25 Dec; three of 28 Dec 2026) are collated with the frozen one, and marcelolacanna's and twocool's copies (made with the key) are compared with them; a person (Joshua Farrow, warrofua, issue #4024) has read six words of T3 on the scan, and no person has compared the rest.
A first page, its ledger entries and its catalogue removal were withdrawn on 24 Dec 2026, when the count was under the floor. It has been over it since 26 Dec 2026.

## The documents

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/9925
(Secretaría de Guerra y Marina, 1879), on Memórica México:
[PDF](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9925.pdf)
(59 pages, SHA-256 97eaca87c813f1fbad7d3573bdf0c07c3730926be1cbf1e1ab467ba4bc433777, downloaded 22 Dec 2026),
[record](https://memoricamexico.gob.mx/swb/memorica/Cedula?oId=pNhNC4ABlptk0C-x6KZn). Telegram forms of the Líneas
Telegráficas del Gobierno Federal, Veracruz to the Palacio Nacional, signed Luis Mier y Terán (governor of Veracruz):

| id | PDF pages | date | to |
|---|---|---|---|
| 9925-T1 | 19-20 | 27 Feb 1879, 1.40 p.m. | Gen. Manuel González |
| 9925-T2 | 21 | 27 Feb 1879, 2.10 p.m. | Minister of War |
| 9925-T3 | 28-30 | 20 Mar 1879, 4.11 p.m. (three forms, another hand) | Secretary of War |
| 9925-T4 | 26-27 | 16 Apr 1879, 4 p.m. | Secretary of War |
| key source | 31 / 32 | 8 Apr 1879 (9 April in marcelolacanna's issue #3198; not checked on the form) | Secretary of War; decipherment of the time on p. 32 |

Images: Memórica serves the PDF without an account; no reuse licence was found, so no image or crop is in this folder.

## Prior art

- Repository (main 21f22ce1, 22 Dec 2026): no target, lead, PR or issue on AHSEDENA, XI/481.4, exp. 9925, Mier y Terán
  or Memórica (`gh search prs/issues`, `git grep` on targets/, research/leads.json, unsolved.htm).
- Catalogue vetting of 21 Dec 2026 (entry 11486): no DECODE record; nothing in unsolved.htm or GL.htm; Narváez,
  "Algunos ejemplos de criptografía militar mexicana (1860-1879)", reads other telegrams (exp. 9288, 11632, 9924).
- In the file itself: the decipherment of the time of the telegram of 8 April (p. 32), the key source. None of the four
  targets has one.

## The system and the key

Letters as two-figure groups, two to four homophones per letter, clear words and even single syllables mixed in
(*sub*-TE-*niente*, *Mar*-TI-*n*). The units figure mostly names the letter within three families of tens:

| tens | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 6, 7, 8 | h | e | a | c | j | f | i | g | b | d |
| 2, 3, 9 | p | n | ? | ll | r | ? | q (36; K1 had l) | o | l | m |
| 1, 4, 5 | ? | e (11 x) | s | u (43 c) | r (54) | y | (46 i) | z | t | v |

The table is our reading of the values found, not a key sheet of the time. `key_K0_pair.tsv` (40 values) is aligned by
hand from the telegram of 8 April and its decipherment (p. 31-32); the pair itself has two slips (52 and 43 for u).
`key.tsv` (K1, 69 values) adds what the training telegrams (T1-T3) show; groups 25, 55, 77, 45, 74 and a lone 7? are
not in it.

**August 1878.** The same table opens two telegrams of 22 and 24 August 1878 ([mierteran1878](../mierteran1878/NOTES.md), tox5tox5, issue #4350). There 43 is u, as the units figure asks (53, 13 = u) and as in `key_K0_pair.tsv`; `key.tsv` has c.

## Held-out test (verification/)

Written in French, hashed and timestamped by DigiCert (RFC 3161) before each step; the tokens are in verification/:

1. `PREREG-11486.md` (protocol; 04:49:24 GMT, 22 Dec 2026): T4 held out; criterion lexical coverage >= 0.85 and >= best
   of 200 shuffled keys + 0.30. It declares what the agent had seen before (the pair, and "comandante militar" checked by
   eye on p. 21).
2. `GEL-TRANSCRIPTION` (04:52:27 GMT): `transcription.txt` frozen (SHA-256 d2d77339...).
3. `GEL-CLE-K1` (04:54:46 GMT): `key.tsv` (= cle/K1.tsv, 0e919bff...), `scripts/measure.py`, `scripts/dec.py`.
4. `MESURE-11486.txt`: 153 groups in 13 runs; coverage 0.806, runs fully covered 0.308; 200 shuffled keys (seed 1879):
   best 0.477, mean 0.223. **Criterion not met** (0.806 < 0.85). Not re-run.

The word list (29,691 Spanish words, SHA-256 a404de88...) is a local list and is not committed; `measure.py` needs it.
The freeze was not posted on issue #1023 before the measurement, so the order rests on the RFC 3161 tokens only.
Why it missed: names (Camacho, Arroyo), two groups outside the key (25, 55) and a torn corner in a 153-group text; the
held-out telegram, decoded after the measurement, reads as plain Spanish (`texts/reading_T4.md`).

## Readings

Readings v2 (24 Dec 2026, the counted ones) in `texts/reading_v2_T*.md`: ⟨x⟩ clear on the form, [?x] probable,
[...] unread, every hole explained in the file's notes; decryption `texts/decryption_v2_T*.txt` (`scripts/dec2.py`,
`key_K2.tsv`, `transcription_v2.txt`); translations `texts/translation_v2_T*.md`. The readings of 22 Dec 2026
(`texts/reading_T*.md`, K1 on the frozen transcription) are kept as they were. Counts are of cipher words only, a word
half clear and half cipher counting as cipher:

| doc | sure | holes | words | share | state |
|---|---|---|---|---|---|
| T1 | 27 | 7 | 34 | 0.794 | read in part |
| T2 | 21 | 2 | 23 | 0.913 | read (short-text floor: under 40 words, 2 holes) |
| T3 | 87 | 24 | 111 | 0.784 | read in part |
| T4 | 23 | 4 | 27 | 0.852 | read in part |
| all | 158 (81.0%) | 37 | 195 | | read in part, open avenues |

Counted under the maintainer decision of 24 Dec 2026 and the decisions of 28 Dec 2026 (below), with the blind copies
b1228c and b1228d voting (`verification/blind_copy4_2026-12-28/COLLATION4.md`; with b1228c alone the same figures, by
*repartieron* sure and *Robleda* a hole, `verification/blind_copy3_2026-12-28/COLLATION3.md`). Recount of 28 Dec before it (marcelolacanna's
and twocool's copies not voting): T1 28/34, T3 88/111, all 160 of 195 (82.1%). First collation of 28 Dec 2026 (both voting): T1 29/34, T3 86/111,
T4 24/27, all 160 of 195. On 26 Dec 2026: T1 27/34, T3 85/112, T4 24/27, all 157 of 196 (80.1%). Before it (escalation pass of 24 Dec 2026): T3 87 of 113,
all 159 of 197 (0.807).

Before 24 Dec 2026 (count of 22-23 Dec): T1 25 sure of 34, T2 17/23, T3 83/114, T4 24/27; 149 of 198 (0.753), with
probable words 0.949. The notes below are those of 22-23 Dec; where they differ, `texts/reading_v2_T*.md` holds.

**T1** (27 Feb, 1.40 p.m.). Independencia: the form omits the syllable *den*. Félix: 11 = x, its only occurrence.
Carrasco: c enciphered twice (`43 83`); *encuentra*: n twice. presencia: first group transcribed as 70 (h); the scan has 90 (p).
esto: 34 (r) for o. pueden: first group on p. 20 overwritten (38? or 30; 30 = p). `79 7? 47 36 53` not read.

**Corrections on review (22 Dec 2026).** The frozen transcription is not changed. On the scan: p. 19 line 9 begins 90 (p), so
*presencia* is clean, and the unread run there is `79 7? 77 36 53`; p. 21 has the clear word *expreso*, not *espero*; p. 28 line 3 has
19 (v), so *vino* is clean; the last lines of p. 28 have 53 (u) in *ayudante*. The commander in T2 is Abelardo Pinto: `62 68 61 28 62 99 69 37`
is *abelamdo*, with 99 (m) for 94 (r), after a stray 67; a clear letter in the same file (p. 59) names "Comandante Abelardo Pinto" of the
Independencia. The name and the readings 90, 77, 19 and *expreso* were first given by marcelolacanna (issue #3198, 22 Dec 2026), who recovered
the same key independently from the same pair, about fifteen hours after PR #3059. The word counts are those of the frozen transcription, except *de aquel* below.

**De aquel (23 Dec 2026).** twocool, who had transcribed T1, T2 and T4 and found the key before seeing issue #3198, reads the run after *presencia* as
*de aquel*: `79 7 77 36 53 71 | 38`, d . . q u e | l. 36 is q here; 7 and 77 stand where 71 (e) and 72 (a) are wanted, so both words are probable, not sure.
A pencil stroke on the form comes just before 79, and the l that began the next line now has its word. T1 goes from 33 to 34 words.
By that comment 463 of 471 groups agree with the transcription in issue #3198. In line 4 we read `73 97` (c, o) on the scan in *Carrasco*, where the frozen transcription has `43 97`; both give c.

**T2** (27 Feb, 2.10 p.m.). Cuesta: no slip, name not confirmed elsewhere. `67 62 68 61 28 62 | 99 69 37` decode
*gabela mdo* before *Pinto*: Abelardo, see the corrections above. licencia: a stray 19 before it.

**T3** (20 Mar). Hand B: its 8 is close to 2, 1 to 7, 4 to 9, and the ruled lines cross the figures, so many slips
may be our misreadings of the scan rather than errors on the form. 17 = z in *fuerza*, *diez*; the 17 transcribed in
*vino* is 19 (v) on the scan. Batallón diez y siete: *jiez* (84 for d), *shete* (60 for i). capitán *cbpitan*; Juan *ruan* (24 for j).
veintitrés: 84 for t. Flores: *ilores*. Atanasio Salas: *atana* + clear SI + *osa* + clear LAS (split inferred).
ayudante: 63 for u. [?Carogaria] and [?Suárez] [?Agüero]: struck groups, unread. Gutiérrez: *gubierrez*.
oficiales *oficaales*, mismo *mdsmo*, Nación *nacbnn*, Jefatura with 65 (f) written above. The run
`62 91 98 37 38 97 42 63 37 31 98 97 52` after *igual* decodes *anloloscon los*: not understood.

**T4** (16 Apr). ordenar: last group 23 (ll) for r. batallones: `batall-25-es`, 25 not in the key. Arroyo: `72 94 24`,
torn corner, `55 27`; 55 taken as y by analogy with 15.

## Transcription doubts

Checked on 24 Dec 2026 by an AI agent on the scan enlarged 2-5x without overlay, and against the decode. These are AI
observations: not blind, to be checked by a person. Under the maintainer decision of 24 Dec 2026 a word that rests on
one of them is a hole.

- `7?` (T1, p. 19 line 9) - read: a lone 7; checked: image, decode; no second figure visible. Unresolved: *de* stays a hole.
- `34` (T1, p. 19 last line, *esto*) - read: 34 or 37, the second figure heavy, perhaps written over; checked: image, decode (37 = o gives *esto*). Unresolved on the image; 28 Dec 2026: 37 in the copy of issue #4024 and the blind copy of 28 Dec against 34 in the frozen copy, settled and sure.
- `38?` (T1, p. 20 line 1) - read: 38 or 30, overwritten; checked: image, decode (30 = p gives *pueden*). Unresolved: a hole (doubtful in every voting copy; only the two copies made with the key read 30 without doubt).
- `84? 85? 88? 93? 78?` (T3, p. 28) - read: as given; checked: image, decode; each compared with the 8, 2, 4 and 9 of the same lines: the forms are those of hand B's 8, 4, 3. Settled as transcribed by the AI agent (jefe, fuerza, refundirse's 85, batallón, subteniente, Jacinto); 88 in *capitán* (b for a) stays a slip on the form. fuerza (85), batallón (88, 93) and subteniente (88) are sure on marcelolacanna's independent transcription; jefe and Jacinto are 24 there, so both are holes.
- `24` (T3, p. 28 line 9, last group) - read: 84; checked: image, decode (84 = j gives *Juan*). Corrected in `transcription_v2.txt` (14 in marcelolacanna's): *Juan* is a hole.
- struck groups `[52] [97] [47] [37] [30] [86] [63]` (T3, p. 28-29) - read: written by the writer and crossed by thin grey pencil strokes like the word-division strokes of p. 19 and 26; checked: image (colour, 5x), decode. Read as written (`nn^`) in `transcription_v2.txt`; Antonio, Suárez, Agüero and capitán (before Juan Manuel) rest on this alone and are holes.
- `[63?]` (T3, p. 29 line 2, García) - read: 62 or 63 under a pencil stroke; checked: image, decode (only 63 = c gives García). Unresolved: a hole. 28 Dec 2026: 68 (b) without doubt in the further blind copy b1228c, doubtful in the others: settled as 68, a slip or misreading; still a hole. With b1228d (62, a, without doubt) one against one: not settled, a hole.
- `[6?]` (T3, p. 29 line 5, Ruvalcaba) - read: 6 and a figure under two pencil strokes; checked: image, decode (68 = b wanted). Unresolved: a hole.
- first group of p. 28 line 14 (Flores) - read: 86 or 85 under a pencil stroke; checked: image, decode (85 = f gives *Flores*). Unresolved: a hole.
- `??` (T4, p. 27 line 1) - read: torn corner after 24; one group may be lost; checked: image, decode. Unresolved.
Four blind AI copies were made later (issue #4024, 25 Dec; three of 28 Dec 2026) and are collated in
`verification/blind_copy_2026-12-28/COLLATION.md`, `verification/blind_copy3_2026-12-28/COLLATION3.md` and `verification/blind_copy4_2026-12-28/COLLATION4.md`; no person compared the whole transcription with the scan.

## A second copy of the four telegrams (issue #4024, warrofua with Anthropic Claude, 25 Dec 2026)

An AI agent copied all four telegrams again from the scan before it opened this folder or the key. The copy is in `verification/blind_copy_4024/` as posted
(CC BY 4.0 by the statement in issues #3719 and #3726); the five SHA-256 values were recomputed in the review of 26 Dec 2026 and agree. The order of the steps
rests on the contributor's word. The first agent had been told six names: Suárez, Agüero, Carogaria, Flores, Salas, Camacho. A second agent of the same model read 188 groups again with the same figures. No
person has checked it, and the review did not compare it with the scan.

What it would change in the count, with `key_K2.tsv` (decoded again in the review):

| rule | words sure of 196 |
|---|---|
| before (without this copy) | 151 (77.0%) |
| with it, leaving out Suárez and Agüero (names known to the reader) and diez, siete, ayudante, Gutiérrez (both older copies agree against it) | 155 (79.1%): Jefe, Juan, Atanasio, Ruvalcaba |
| with it, every word without a doubt mark | 161 (82.1%) |
| with it, doubtful figures settled by another copy (pueden, Jacinto, capitán) | 164 (83.7%) |

**Decision of the maintainer (Daniel Bourdeau, 26 Dec 2026): the blind AI copy counts as an independent transcription, and the cautious count holds, 155 of 196
(79.1%).** *Jefe*, *Juan* (after the first capitán), *Atanasio* and *Ruvalcaba* in T3 become sure: T3 83 of 112. Under the 80% floor at that point.

**A person's reading of the six words left out (warrofua, issue #4024, 26 Dec 2026, 06:55 UTC; CC BY 4.0).** Joshua Farrow read the six places on enlarged
pictures of p. 28 and 29, without the figures of any copy in front of them. Farrow directed the work on the second copy and had posted the six words the day
before, so this is a person's reading but not an outsider's. After a first answer that lacked pairs in *siete* and *diez*, those two pictures were shown again,
larger; the doubtful 66 of *siete* was already in the first answer.

| word | the person's figures | with `key_K2.tsv` | counted |
|---|---|---|---|
| siete | 52 66 61 48 71 | siete | sure (the second copy has the same) |
| Suárez | 52 53 62 34 61 47 (47 struck) | suarez | sure (the second copy has the same) |
| Agüero | 69 67 53 71 31 37 | dgueno | hole |
| diez | 85 86 81 17 | fiez | hole |
| Gutiérrez | 67 13 68 66 61 34 24 81 57 | gubierrez | hole |
| ayudante | 62 15 63 69 62 21 58 71 | aycdante | hole |

The count goes from 155 to 157 of 196 (80.1%), T3 to 85 of 112. For *Gutiérrez* (68) and *ayudante* (63) the person agrees with the two older copies against the
second copy: slips on the form, or a 5 and a 6 that cannot be told apart.

Names from print, not checked in the review: Cuesta is Colonel Miguel Cuesta, military commander at Veracruz; a second lieutenant Jacinto Robleda of the 23rd Battalion is
named in a telegram of the War Minister of 11 June 1879 (Carlos Tello Díaz, "Mátalos en caliente", Letras Libres, October 2018, pp. 50-51).

## The escalation pass of 24 Dec 2026

Made by this project (an AI agent), 24 Dec 2026; no contributor's work is re-credited by it.

1. **Recount.** The four readings were recounted word by word under the README rule of 19 Nov 2026 with the scan
   corrections of 22-23 Dec applied: names the key spells in full (Cuesta, Robleda, Loredo, Salas) and Félix
   (11 = x) count as read; every word with a slip, an extra or missing letter, an unknown group or an illegible
   figure is a hole, so the probable words of 22 Dec are now holes and the 0.949 "with probable words" is no longer
   quoted as a figure.
2. **The key is a table.** The 37 consistent values of the 40 in K0 (the period pair alone) fix three alphabetical rows with
   one order of the units, 2 8 3 9 1 5 7 0 6 4: tens 6/7/8 = a-j, tens 2/3/9 = k l ll m n ñ o p q r, tens 1/4/5 =
   s t u v x y z. 24 of the 28 values K1 took from the training telegrams are cells of that table (checked after
   the fact, not a held-out test); the others are 41 and 51 = e, 54 = r and 36 = l. `key_K2.tsv` = K1 + three new cells
   (74 = j, 45 = y, 55 = y) and one change (36 = q replaces K1's l, which came from one slip in T3). It gives *y José* and *José Suárez*
   in T3 and the q of twocool's *de aquel*. **K2 is not covered by the held-out test**, and there is no fresh
   telegram in this key for a new one.
3. **Pencil strokes.** The groups the frozen transcription brackets as struck in T3 (the last group of Antonio,
   Ruvalcaba, Suárez, Agüero and *tres*, 30 86 in *capitán*, the c of García and of Jefatura) are crossed by thin
   grey strokes, the same pencil as the word-division strokes on p. 19 and 26, not by the writer's ink; each gives
   the wanted letter except the 63 of Jefatura. They are read in `transcription_v2.txt` (`nn^`).
4. **Scan re-read** at the doubtful places by an AI agent (not blind, not a person): p. 28 line 9 ends 84 (Juan),
   not 24. Not settled: 34/37 (esto), 38/30 (pueden), 86/85 (Flores, under a pencil stroke), 62/63 (García), the
   6? of Ruvalcaba. The hand-B slips listed in `reading_v2_T3.md` are on the forms as the AI agent sees them (8/2, 1/7, 4/9,
   and others: plaza 83 for a, siete 60 for i, Gutiérrez 68 for t; compared group by group); a slip on the form stays a hole, because the key is rebuilt, not the surviving key of the period.
5. **V. licencia.** In T2 the 19 (v) before *licencia* is V. (*usted*): *le conceda V. licencia para pasar a esa
   capital a hablar con V.*
6. **Siblings.** Exp. 9925's other cipher telegrams are from other senders. Exp. 9924 (*Telegramas reservados y
   cifrados*, 1878-79, 282 PDF pages, SHA-256 88f2048ee661bea4c6bea81cfb93ce88a74060d4f383a50a3b4a8568e5cbb2c5,
   downloaded 24 Dec 2026 and deleted after use): every header viewed. Mier y Terán's cipher telegrams there are of
   June 1879 (folios 76, 80, 82, 84, 101) and use another table: on folio 80 (PDF p. 89) *referente á 82.65.30.17.68.
   80.14.76.54.47.52.80.65.36.81.50* is *Gral Manuel García* (clear copy on folio 81), so g = 82, a = 30/80/50. Folio
   44 (PDF p. 45) is the clear copy of his telegram of 13 Feb 1879 on the 13th battalion, with no cipher form. No
   telegram in the key of February-April 1879 was found, and no pencil decipherment of the time at the foot of the
   target forms.
7. **Retry.** `scripts/retry_lm.py` scores every one-digit variant of each group in the unread runs with lang
   es-modern: nothing settles (*uastrn* best *uastre*; the 19 before Lorenzo best d, perhaps D. for Don; 25 in
   *batall-25-es* best p or n). No variant is counted.

## Points from issue #3534 (pablomartinezbernal with Claude), 24 Dec 2026

Checked on the scan by an AI agent in the review; no count above is changed by them.

- p. 29 lines 1-2, `83 62 24 27 | 87 62 24 63 76 62` = *Caro García*, every group at its key value. First proposed by marcelolacanna (#3198).
- p. 29 lines 5-6: *José* is `74 37 se`; then `52 53 62 34 61 47 | 62 67 53 71 34 37` = *Suárez Agüero* (47 = z).
- p. 30 lines 5-6, `62 91 98 37 38 97 42 63 37 31 98 97 52` after *igual*: *igualándolos con los*, with 98 (l) for 89 (d). It explains the unread run *anlolos*; the word stays a hole.
- p. 29 line 2 may have 12 (s) before *Lorenzo*, not 19: *subtenientes*. The 12 was first given in #3198.
- The crossed-out groups are not deletions: on p. 57 almost every cipher group is crossed out and p. 59 has the decipherment.
- **The officers of the 25th Battalion.** Tello Díaz ("Mátalos en caliente", Letras Libres, October 2018) names Lieutenant Juan Caro and Second Lieutenant Antonio Rubalcaba of the 25th as shot at Veracruz on 25 June 1879 under Mier y Terán, and Captain Antonio Loredo as arrested with them and spared. The preliminary note to vol. 25 of the Archivo del General Porfirio Díaz (UNAM) has "J. A. Rubalcaba" and "Juan Caro y García". They match the names, ranks and battalion of T3.
- The telegram of Canales, 13 June 1879 (p. 56, decipherment on p. 35), is in another key and needs its own folder.

## Remaining gaps

- 20 Mar 1879 (hand B): 24 holes in 111 cipher words, mostly single slips on the form in names and common words, the same in every copy - blocker: workable; a second hand-B telegram in this key; slips on the form stay holes under a rebuilt key
- 20 Mar 1879: places where the voting copies split (repartieron 94/92, Batallón veinticinco 68/69 with a third reading 67 in b1228d, Pérez 90/40, each two against two; García 68/62 one against one since b1228d voted) - blocker: workable; a person's blind reading of those groups on the scan, or a sharper image than the 150 ppi scan from AHSEDENA
- Unread runs uastrn (a surname), 12 77, anlolos (T3), 25 in batallones (T4) - blocker: workable; the language-model retry settles none; the two telegrams of 9 May 1879 (exp. 11850, in [mierteran1878](../mierteran1878/NOTES.md)) are in this key: they confirm 77 as g, so *de aquel* and 12 77 stay slips, and they have no 25
- 27 Feb 1879, 1.40 p.m.: de aquel (the lone figure 7, not in the key, and 77 = g where a is wanted), pueden (the overwritten first group of p. 20: 38 without doubt only in b1228c, after a "#"-like mark, doubtful in the other voting copies) and presencia (90 in two voting copies, 70 in two; b1228d doubtful between 90 and 70) - blocker: workable; a higher-resolution image from AHSEDENA or a person at the scan
- 16 Apr 1879: vestuario (84, j, in the three blind copies of 28 Dec against 82 in the frozen copy: settled as a slip, or a misreading they share) - blocker: workable; a person at the scan or a sharper image
- 16 Apr 1879: Arroyo - blocker: illegible; torn corner after 24 on p. 27, no other copy known; every copy marks the group lost

## Escalation

- [x] siblings: exp. 9925 other cipher telegrams (other senders); exp. 9924 all 282 pages: Mier y Terán's June 1879 telegrams use another table (folio 80, Gral Manuel García); nothing in this key
- [x] clear-pages: exp. 9925 p. 32 (the pair, used); exp. 9924 folio 44 (clear copy of 13 Feb 1879, no cipher form), folios 81, 83, 85, 102 (clear copies of the June telegrams, another key); no pencil decipherment at the foot of the target forms
- [x] known-keys: K0 from the pair; the June 1879 Mier y Terán table (exp. 9924) does not fit; the keys of canales1878, trevino1879, diezgutierrez1878b, ballesteros1908 compared in those folders: other rows (trevino1879 shares the order of the units)
- [x] print: Narváez, "Algunos ejemplos de criptografía militar mexicana (1860-1879)", Historia Mexicana 65/2 (2015), reads telegrams of exp. 9288, 11632 and 9924, not these (catalogue vetting of 21 Dec 2026); historiamexicana.colmex.mx needs a browser (Cloudflare check, canales1878 NOTES); web search of 21 Dec 2026 found no edition of these telegrams
- [x] key-rebuild: table of three alphabetical rows from K0; K2 adds 74, 45, 55, 36 (not covered by the held-out test)
- [x] retry: every unread run and doubtful figure re-read on the scan and scored with one-digit variants (scripts/retry_lm.py); T2 19 = V.; 28 Dec 2026 a third blind copy of all four telegrams collated with the frozen copy and the copy of issue #4024, marcelolacanna's and twocool's compared (verification/blind_copy_2026-12-28/COLLATION.md): esto, Antonio, Agüero, capitán, siete, repartieron and Jacinto settled; pueden, Robleda and vestuario not settled; the same day a further blind copy (b1228c, verification/blind_copy3_2026-12-28/COLLATION3.md) voted: Jefatura settled and sure; presencia, Batallón veinticinco and Pérez split two against two (holes); vestuario and García settled at slips; then a fourth blind copy (b1228d, verification/blind_copy4_2026-12-28/COLLATION4.md) voted: none of the three two-against-two places broken; Robleda settled and sure; repartieron split two against two (a hole); García unsettled; 158 of 195 unchanged

## Credits

Daniel Bourdeau found and vetted the entry (catalogue 11486, hunt of 21 Dec 2026) and pointed to the pair on p. 31-32.
The key comes from the decipherment of the time on p. 32. Transcription, key recovery, test and readings: an AI agent
working with Brice Dudout, 22 Dec 2026. Checks: marcelolacanna (issue #3198) and twocool (comment there), both made with the key in hand. `reading_review` is left to the reviewer.
The escalation pass of 24 Dec 2026 (recount, table key K2, pencil strokes, siblings in exp. 9924, retry) was made by this project with an AI agent. Both independent transcribers (marcelolacanna, twocool) worked with AI models.
The blind copies of 28 Dec 2026 (b1228, b1228c, b1228d) and the collations were made by this project with AI agents.

## Maintainer decisions, 24 Dec 2026

**Decision.** Daniel Bourdeau delegated decisions to the session on 20 Dec 2026 and asked that no one be contacted; the
rule below was applied as on marburg1635, ballesteros1908 and spinelli1512 the same day. A word counts as sure only if
it is sure on the frozen `transcription.txt` or on an independent transcription (marcelolacanna's, issue #3198). Where a
figure was changed, or a struck or doubtful group was admitted, by an AI agent looking at the scan after the decode was
known, the word is a hole (probable at best): an AI re-read is not blind. The re-reads stay recorded under
Transcription doubts as AI observations, to be checked by a person.

**Words made holes (T3, 20 Mar 1879).** *Juan* after the first capitán (p. 28 line 9: 24 frozen, 84 on the AI re-read,
14 in marcelolacanna's); *ayudante* (63 in both transcriptions, 53 on the AI review of 22 Dec); *Antonio* (José Antonio),
*Suárez*, *Agüero* and *capitán* before Juan Manuel (struck groups admitted on the AI re-read of 24 Dec; marcelolacanna's
copy lacks the struck groups of the first three and has an extra 87 before Agüero's o); *Jefe* and *Jacinto* (84? frozen,
24 in marcelolacanna's, settled as 84 by the AI agent). fuerza (85?), Batallón (88? 93?) and subteniente (88?) stay sure:
marcelolacanna's copy has the same figures.

**[en].** The *en* before *este estado* in T3 is not in the cipher (`58 82 91 | 61 12 58 61` = *tán este*). The read
share counts cipher words only (README), so it is removed from the count and written (en) in the reading: T3 has 112
cipher words, not 113.

**Figures.** T3: before 87 sure, 26 holes, 113 words (0.770); after 79 sure, 33 holes, 112 words (0.705). T1 27/34,
T2 21/23 (short-text floor), T4 24/27 unchanged. All: before 159 of 197 (0.807), after 151 of 196 (0.770); with [en]
kept as a hole it would be 151 of 197 (0.766). Under the 80% floor of the open-avenues tier, so the status is in
progress and the class read in part. The page, the ledger entries and the catalogue removal were reverted by the
coordinator the same day and are not recreated.

**Review fixes (claims review of the withdrawn page against these files).**
- `reading_v2_T3.md` header count was "112 cipher words, 25 holes, 87 sure", inconsistent with its own reading (113,
  26, 87); now 112, 33, 79.
- K2: 36 = q replaces K1's l, so K2 is three new cells (74, 45, 55) and one change, not four new cells (NOTES,
  `key_K2.tsv` header, profile).
- "The 37 consistent values of the 40 in K0" fix the table (not all of K0); the table above now shows 36 = q.
- T2 is read by the short-text floor (21 of 23, 2 holes), not at 95%.
- The hand-B slips are not only 8/2, 1/7, 4/9: plaza (83 for a), siete (60 for i), Gutiérrez (68 for t) are others.
- Roles: an AI agent working with Brice Dudout transcribed, recovered the key and wrote the readings.
- twocool's name: spelt so since 28 Dec 2026, as he asked (the GitHub login has a hyphen).
- The key-source telegram is dated 8 April here and 9 April in marcelolacanna's issue #3198: not checked on the form.
- Profile: `conditions.last_date` 2026-12-24; tools `scripts/dec2.py`, `scripts/retry_lm.py`.

**Open avenue: marcelolacanna's T3 was never collated.** The "463 of 471 groups agree" figure covers T1, T2 and T4 only.
marcelolacanna's T3 (issue #3198, marked low-confidence there) differs from the frozen transcription at least at:
repartieron 94/92, capitán (Batallón veintitrés) 83/23, Batallón veinticinco 68/64, capitán before Antonio Loredo 83/88,
militar 99/44 and 58/52, la 98/97, este 58/52 (frozen/marcelolacanna), besides Juan, Jefe, Jacinto and the struck groups
above. A person's collation of the two against the scan would settle these. Both transcribers
(marcelolacanna, twocool) worked with AI models, so neither copy is a person's blind reading either. (Collated on 28 Dec
2026, `verification/blind_copy_2026-12-28/COLLATION.md`; since the recount of that day both copies are compared only,
because they were made with the key.)

## A third copy, blind, and the collation (28 Dec 2026)

An AI agent with no access to this repository, no key and no sight of the key page (p. 31-32) copied all four telegrams
on 28 Dec 2026 from 300 dpi renders of the Memórica PDF (the scans are 150 ppi): 19 doubtful figures, one group of p. 27
lost to the hole, T3's looped figure read as 8 throughout (8/2 its main risk). The copy is in
`verification/blind_copy_2026-12-28/` as written. `collate.py` there aligns it group by group with the frozen
transcription, `transcription_v2.txt`, marcelolacanna's copy (issue #3198, all four telegrams), twocool's copy frozen
before seeing that issue (T1, T2, T4) and the copy of issue #4024; `COLLATION.md` lists every place. Of 1,118 places,
1,013 are the same and undoubted in every copy, 56 differ and 49 are doubted only; the blind copy has the frozen copy's
figures at 1,091. No person has checked it.

Under the decisions below: T1 *esto* (37 in three copies against 34 in two) and *pueden* (30 in marcelolacanna's and
twocool's copies, doubtful in the other three) become sure; in T3 *Antonio*, *Agüero* and *capitán* before Juan Manuel
become sure (the blind copy reads their struck groups without doubt, as the frozen copy and issue #4024 do), *siete*
(60 frozen and marcelolacanna's, 66 issue #4024 and the person) and *repartieron* (94 frozen and issue #4024, 92
marcelolacanna's and the blind copy) become holes, and the lone group before Lorenzo is 12 (s) in three copies, the
plural of *subtenientes*, so the unread word counted there goes. T1 29/34, T3 86/111; all 160 of 195 (82.1%).
`transcription_v2.txt` takes the nine settled groups that differed from it.

**Recount the same day.** The claims review of 28 Dec 2026 found that marcelolacanna's and twocool's copies were both made
with the key in hand. Under the last decision below they are compared but do not vote; the figures in the paragraph above
are those of the first collation. Recount: T1 28/34 (*pueden* a hole), T3 88/111 (*repartieron*, *siete*, *Jacinto*
sure, *Robleda* a hole), T4 23/27 (*vestuario* a hole); all 160 of 195 (82.1%).

## Decisions of 28 Dec 2026 (session, under the maintainer's delegation of 20 Dec)

Daniel Bourdeau delegated these decisions to the session on 20 Dec 2026 and asked that no one be contacted.

- The blind copy of 28 Dec 2026 is an independent transcription under the decision of 24 Dec 2026. A word whose v2
  figures an AI agent admitted after the decode (struck groups) becomes sure if the blind copy reads the same figures
  without doubt: *Antonio*, *Agüero*, *capitán* before Juan Manuel.
- Where copies disagree, a place is settled when at least two independent copies (the frozen transcription,
  marcelolacanna's, twocool's first copy, the copy of issue #4024, the person's readings, this blind copy) read it the
  same way without doubt and no other reading has as many. `transcription_v2.txt` is not a vote. A place left two
  against two is not settled and its word is a hole, whichever copy it is sure on (*siete*, sure from 26 Dec, and
  *repartieron*, sure on the frozen copy). A copy that is only doubtful does not unsettle a place no copy reads
  otherwise without doubt (*Ruvalcaba*, sure since 26 Dec on the copy of issue #4024).
- Words that are holes because the form itself carries a slip (the sender's or the clerk's, the same in every copy) are
  not settled by any copy; they stay holes, as the rule above (a slip on the form stays a hole under a rebuilt key) has it.
- Applied by an AI agent for this project. The rule as first put named marcelolacanna's copy for T3; it is used for all four
  telegrams, as in the decision of 24 Dec 2026, and twocool's first copy is used too. Without those two for T1,
  *pueden* would stay a hole (159 of 195, 81.5%). Superseded by the next point.
- After the claims review of 28 Dec 2026: copies made with the key or the decode in hand (marcelolacanna's: "Transcription
  and decipherment were done with an AI assistant", decryption interleaved; twocool's, frozen together with the key: "In
  several places my first pass had read the digit the plaintext needs rather than the digit written") are not independent
  votes where the copies disagree; they are listed for comparison only. Votes come from the frozen `transcription.txt`,
  the blind copy of 25 Dec (warrofua's issue #4024 run; its first agent was told six names: Suárez, Agüero, Carogaria,
  Flores, Salas, Camacho), Joshua Farrow's six readings (a person, but not an outsider: Farrow directed the copy of 25
  Dec) and the blind copy of 28 Dec. A place that only one voting copy reads without doubt, and no voting copy reads
  otherwise without doubt, also counts (as *Ruvalcaba* since 26 Dec). Recount (`collate.py`, `VOTERS`): *pueden* (T1),
  *Robleda* (T3) and *vestuario* (T4) become holes; *repartieron*, *siete* (66: issue #4024 and Farrow against the frozen
  60; `transcription_v2.txt` 60>66) and *Jacinto* (T3) become sure; *esto* stays sure (37 in two voting copies against
  34; twocool, who had 37, withdrew it in his table on #3198: "crossed; 'esto' needs 37"). T1 28/34, T2 21/23, T3 88/111,
  T4 23/27; all 160 of 195 (82.1%). The claims review's own run gave 158 of 195, with *esto* a hole; the rule as written
  settles *esto*.

## A further blind copy, b1228c, and the recount (28 Dec 2026)

A further AI agent with no repository access, no key, no sight of the key page and no sight of the other copies copied
all four telegrams again on 28 Dec 2026 from 300 dpi renders: 28 doubtful figures, a "#"-like mark before 38 on p. 20
line 15, the first line of p. 27 damaged at the right edge after "24." (a group may be lost), heavy show-through on p. 28.
The copy is in `verification/blind_copy3_2026-12-28/` as written; `collate.py` reads it as `b1228c` and counts it as a
voter, under the same rule (decisions of 28 Dec 2026). It has the frozen copy's figures at 1,091 of 1,118 places; no
person has checked it. `COLLATION3.md` lists every place whose class changed.

- Become holes: *presencia* (T1; 90 in issue #4024 and b1228, 70 in the frozen copy and b1228c), *Batallón* before
  *veinticinco* (T3; 68 frozen and issue #4024, 69 in both copies of 28 Dec) and *Pérez* (T3; 90 frozen and issue #4024,
  40 in both copies of 28 Dec): two voting copies against two.
- Becomes sure: *Jefatura* (T3; 53 in both copies of 28 Dec against 63 in the frozen copy; `transcription_v2.txt` 63>53).
- Settled, the word staying a hole: *vestuario* (T4; 84 in both copies of 28 Dec, a slip; `transcription_v2.txt`
  82>84), *pueden* (38 in b1228c only), *García* (68 in b1228c only).
- Count: T1 27/34, T2 21/23, T3 87/111, T4 23/27; all 158 of 195 (81.0%), 37 holes. Over the 80% floor by two words.
- Applied by an AI agent for this project under the maintainer's delegation of 20 Dec 2026.

## A fourth blind copy, b1228d, and the recount (28 Dec 2026)

A fourth AI agent with no repository access, no key, no sight of the key page and no sight of the other copies copied
all four telegrams again on 28 Dec 2026 from 300 dpi renders: 19 doubtful figures; the last group of p. 27 line 17 (the
group after 24 that every copy marks lost) unreadable under a worn patch. The copy is in
`verification/blind_copy4_2026-12-28/` as written; `collate.py` reads it as `b1228d` and counts it as a voter, under the
same rule (decisions of 28 Dec 2026). It has the frozen copy's figures at 1,090 of 1,118 places; no person has checked
it. `COLLATION4.md` lists every place whose class changed.

- The three two-against-two places of the last recount stay split: *presencia* (b1228d `90/70?`, doubtful),
  *Batallón* before *veinticinco* (b1228d 67, g, a third reading) and *Pérez* (b1228d `40/90?`, doubtful): holes.
- Becomes a hole: *repartieron* (T3; 94 frozen and issue #4024, 92 in b1228 and b1228d, b1228c 92 doubtful): two
  voting copies against two.
- Becomes sure: *Robleda* (T3; 98 in the frozen copy and b1228d against 38 in issue #4024, b1228 and b1228c doubtful).
- Settled, the word as before: *Independencia*'s n (T2; 91, a hole for the stray 67), *guarnecen*'s c (73) and
  *ciertos*' s (42), sure either way; *subtenientes*' t (58) and *Gutiérrez*' 68 (a slip), holes. *siete* stays sure
  (66 in issue #4024, b1228c and Farrow's reading against 60 in the frozen copy and b1228d). *García* is no longer
  settled (68 in b1228c, 62 in b1228d): a hole, as before.
- `transcription_v2.txt` unchanged (every settled group already has its figure there).
- Count: T1 27/34, T2 21/23, T3 87/111, T4 23/27; all 158 of 195 (81.0%), 37 holes, as before.
- Applied by an AI agent for this project under the maintainer's delegation of 20 Dec 2026.
