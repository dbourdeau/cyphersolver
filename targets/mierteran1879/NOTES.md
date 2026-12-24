# mierteran1879: Luis Mier y Terán to the Ministry of War, Veracruz, February-April 1879 (catalogue 11486)

Status: read in part, open avenues (escalation pass of 24 Dec 2026: 159 of 197 cipher words sure, 0.807, on the strict
count of the v2 readings; 27 Feb 1.40 p.m. 27/34, 27 Feb 2.10 p.m. 21/23 (read by the short-text floor), 20 Mar 87/113,
16 Apr 24/27. Before the pass: 149 of 198, 0.753.) The pre-registered held-out test on the telegram of 16 April
**failed its absolute bar** (0.806 < 0.85) while clearing the margin over shuffled keys; key K2 of 24 Dec 2026 is not
covered by it. Scan re-readings are by Claude agents, not blind; no person has compared the transcription with the scan.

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
| key source | 31 / 32 | 8 Apr 1879 | Secretary of War; decipherment of the time on p. 32 |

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
| 2, 3, 9 | p | n | ? | ll | r | ? | (36 l) | o | l | m |
| 1, 4, 5 | ? | e (11 x) | s | u (43 c) | r (54) | y | (46 i) | z | t | v |

The table is our reading of the values found, not a key sheet of the time. `key_K0_pair.tsv` (40 values) is aligned by
hand from the telegram of 8 April and its decipherment (p. 31-32); the pair itself has two slips (52 and 43 for u).
`key.tsv` (K1, 69 values) adds what the training telegrams (T1-T3) show; groups 25, 55, 77, 45, 74 and a lone 7? are
not in it.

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
| T3 | 87 | 26 | 113 | 0.770 | read in part |
| T4 | 24 | 3 | 27 | 0.889 | read in part |
| all | 159 (80.7%) | 38 | 197 | | read in part, open avenues |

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

**De aquel (23 Dec 2026).** two-cool, who had transcribed T1, T2 and T4 and found the key before seeing issue #3198, reads the run after *presencia* as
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

Checked on 24 Dec 2026 by a Claude agent on the scan enlarged 2-5x without overlay, and against the decode (not blind).

- `7?` (T1, p. 19 line 9) - read: a lone 7; checked: image, decode; no second figure visible. Unresolved: *de* stays a hole.
- `34` (T1, p. 19 last line, *esto*) - read: 34 or 37, the second figure heavy, perhaps written over; checked: image, decode (37 = o gives *esto*). Unresolved: a hole.
- `38?` (T1, p. 20 line 1) - read: 38 or 30, overwritten; checked: image, decode (30 = p gives *pueden*). Unresolved: a hole.
- `84? 85? 88? 93? 78?` (T3, p. 28) - read: as given; checked: image, decode; each compared with the 8, 2, 4 and 9 of the same lines: the forms are those of hand B's 8, 4, 3. Settled as transcribed (jefe, fuerza, refundirse's 85, batallón, subteniente, Jacinto); 88 in *capitán* (b for a) stays a slip on the form.
- `24` (T3, p. 28 line 9, last group) - read: 84; checked: image, decode (84 = j gives *Juan*). Corrected in `transcription_v2.txt`.
- struck groups `[52] [97] [47] [37] [30] [86] [63]` (T3, p. 28-29) - read: written by the writer and crossed by thin grey pencil strokes like the word-division strokes of p. 19 and 26; checked: image (colour, 5x), decode. Read as written (`nn^`).
- `[63?]` (T3, p. 29 line 2, García) - read: 62 or 63 under a pencil stroke; checked: image, decode (only 63 = c gives García). Unresolved: a hole.
- `[6?]` (T3, p. 29 line 5, Ruvalcaba) - read: 6 and a figure under two pencil strokes; checked: image, decode (68 = b wanted). Unresolved: a hole.
- first group of p. 28 line 14 (Flores) - read: 86 or 85 under a pencil stroke; checked: image, decode (85 = f gives *Flores*). Unresolved: a hole.
- `??` (T4, p. 27 line 1) - read: torn corner after 24; one group may be lost; checked: image, decode. Unresolved.
No second, blind transcription was made; no person compared the transcription with the scan.

## The escalation pass of 24 Dec 2026

Made by this project (a Claude agent), 24 Dec 2026; no contributor's work is re-credited by it.

1. **Recount.** The four readings were recounted word by word under the README rule of 19 Nov 2026 with the scan
   corrections of 22-23 Dec applied: names the key spells in full (Cuesta, Robleda, Loredo, Salas) and Félix
   (11 = x) count as read; every word with a slip, an extra or missing letter, an unknown group or an illegible
   figure is a hole, so the probable words of 22 Dec are now holes and the 0.949 "with probable words" is no longer
   quoted as a figure.
2. **The key is a table.** The 37 consistent values of K0 (the period pair alone) fix three alphabetical rows with
   one order of the units, 2 8 3 9 1 5 7 0 6 4: tens 6/7/8 = a-j, tens 2/3/9 = k l ll m n ñ o p q r, tens 1/4/5 =
   s t u v x y z. 24 of the 28 values K1 took from the training telegrams are cells of that table (checked after
   the fact, not a held-out test); the others are 41 and 51 = e, 54 = r and 36 = l. `key_K2.tsv` = K1 + 74 = j,
   45 = y, 55 = y, 36 = q (36 replaces K1's l, which came from one slip in T3). It gives *y José* and *José Suárez*
   in T3 and the q of two-cool's *de aquel*. **K2 is not covered by the held-out test**, and there is no fresh
   telegram in this key for a new one.
3. **Pencil strokes.** The groups the frozen transcription brackets as struck in T3 (the last group of Antonio,
   Ruvalcaba, Suárez, Agüero and *tres*, 30 86 in *capitán*, the c of García and of Jefatura) are crossed by thin
   grey strokes, the same pencil as the word-division strokes on p. 19 and 26, not by the writer's ink; each gives
   the wanted letter except the 63 of Jefatura. They are read in `transcription_v2.txt` (`nn^`).
4. **Scan re-read** at the doubtful places by a Claude agent (not blind, not a person): p. 28 line 9 ends 84 (Juan),
   not 24. Not settled: 34/37 (esto), 38/30 (pueden), 86/85 (Flores, under a pencil stroke), 62/63 (García), the
   6? of Ruvalcaba. The hand-B slips listed in `reading_v2_T3.md` are on the forms (8/2, 1/7, 4/9 compared group by
   group); a slip on the form stays a hole, because the key is rebuilt, not the surviving key of the period.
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

## Remaining gaps

- 20 Mar 1879 (hand B): 26 holes in 113 cipher words, mostly single slips on the form in names and common words - blocker: workable; a person reading the scan blind at Flores, García, Ruvalcaba, and a second hand-B telegram in this key; slips on the form stay holes under a rebuilt key
- Unread runs uastrn (a surname), 12 77, the 19 before Lorenzo, anlolos (T3), 25 in batallones (T4) - blocker: workable; the language-model retry settles none; another Mier y Terán telegram of Feb-Apr 1879 in this key would test 25 and 77, none in exp. 9925 or 9924
- 27 Feb 1879, 1.40 p.m.: de aquel (the lone 7 and 77), esto (34/37), pueden (38/30 overwritten) - blocker: workable; a higher-resolution image from AHSEDENA or a person at the scan
- 16 Apr 1879: Arroyo - blocker: illegible; torn corner after 24 on p. 27, no other copy known

## Escalation

- [x] siblings: exp. 9925 other cipher telegrams (other senders); exp. 9924 all 282 pages: Mier y Terán's June 1879 telegrams use another table (folio 80, Gral Manuel García); nothing in this key
- [x] clear-pages: exp. 9925 p. 32 (the pair, used); exp. 9924 folio 44 (clear copy of 13 Feb 1879, no cipher form), folios 81, 83, 85, 102 (clear copies of the June telegrams, another key); no pencil decipherment at the foot of the target forms
- [x] known-keys: K0 from the pair; the June 1879 Mier y Terán table (exp. 9924) does not fit; the keys of canales1878, trevino1879, diezgutierrez1878b, ballesteros1908 compared in those folders: other rows (trevino1879 shares the order of the units)
- [x] print: Narváez, "Algunos ejemplos de criptografía militar mexicana (1860-1879)", Historia Mexicana 65/2 (2015), reads telegrams of exp. 9288, 11632 and 9924, not these (catalogue vetting of 21 Dec 2026); historiamexicana.colmex.mx needs a browser (Cloudflare check, canales1878 NOTES); web search of 21 Dec 2026 found no edition of these telegrams
- [x] key-rebuild: table of three alphabetical rows from K0; K2 adds 74, 45, 55, 36 (not covered by the held-out test)
- [x] retry: every unread run and doubtful figure re-read on the scan and scored with one-digit variants (scripts/retry_lm.py); T2 19 = V.

## Credits

Daniel Bourdeau found and vetted the entry (catalogue 11486, hunt of 21 Dec 2026) and pointed to the pair on p. 31-32.
The key comes from the decipherment of the time on p. 32. Transcription, key extension, test and readings: Brice Dudout
with a Claude agent (Opus 5.5), 22 Dec 2026. Independent checks: marcelolacanna (issue #3198) and two-cool (comment there). `reading_review` is left to the reviewer.
The escalation pass of 24 Dec 2026 (recount, table key K2, pencil strokes, siblings in exp. 9924, retry) was made by this project with a Claude agent.
