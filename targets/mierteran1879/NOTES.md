# mierteran1879: Luis Mier y Terán to the Ministry of War, Veracruz, February-April 1879 (catalogue 11486)

**State: decoded, not read (no reading_review yet; on our count T4 would be read in part).** The held-out telegram of 16 April reads at 24 of 27 cipher words sure (3 probable); the three
training telegrams are decoded with every slip marked but stay *decoded, not read* (73-76% of their words sure). The
pre-registered held-out test **failed its absolute bar** (0.806 < 0.85) while clearing the margin over shuffled keys.
Nothing here has been read by a person.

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

Readings in `texts/reading_T*.md` (normalised Spanish; `{x}` probable, `[x]` supplied, `[...]` unread), raw output in
`texts/decryption_T*.txt` (clear words of the form in capitals). Counts are of cipher words only:

| doc | sure | probable | holes | words | state |
|---|---|---|---|---|---|
| T1 | 25 | 9 | 0 | 34 | decoded, not read |
| T2 | 17 | 4 | 2 | 23 | decoded, not read |
| T3 | 83 | 23 | 8 | 114 | decoded, not read |
| T4 | 24 | 3 | 0 | 27 | read in part |
| all | 149 (75.3%) | 39 | 10 | 198 | sure + probable 94.9% |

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
ayudante: 63 for u in the frozen transcription. Gutiérrez: *gubierrez*. For Caro García, Suárez Agüero and the plural *subtenientes* see the
corrections of 24 December below.
oficiales *oficaales*, mismo *mdsmo*, Nación *nacbnn*, Jefatura with 65 (f) written above. The run
`62 91 98 37 38 97 42 63 37 31 98 97 52` after *igual* decodes *anloloscon los*: *igualándolos con los*, with 98 (l) for 89 (d).

**Corrections to T3 (24 Dec 2026).** The frozen transcription is not changed; these were checked on the scan by an AI agent.

- p. 29 lines 1-2, `83 62 24 27 | 87 62 24 63 76 62`: *Caro García*, every group at its key value. marcelolacanna proposed the name in issue
  #3198; pablomartinezbernal confirmed it in issue #3534.
- p. 28 line 2 and p. 29 line 3 have 45: *diez y ocho*, *Pedraza y José*. So 45 = y (two places; 45 on p. 28, not the 46 transcribed). First given in #3198.
- p. 29 line 2 has 12 (s) before *Lorenzo*, not 19: *subtenientes*. The word still has 89 (d) for b. The 12 was first given in #3198.
- p. 29 lines 5-6: `72 74 37 se` ends *Ruvalcaba* and begins *José* (74 for 84); then `52 53 62 34 61 47 | 62 67 53 71 34 37` = *Suárez Agüero*
  (47 = z), every group at its key value. pablomartinezbernal, #3534.
- p. 30 lines 5-6: *igualándolos con los* (98 for 89). pablomartinezbernal, #3534.
- The crossed-out groups are not deletions. On p. 57 almost every cipher group is crossed out and p. 59 has the decipherment; the struck groups of
  T3 are all needed by their words (63 in *García*, 47 in *Suárez*). pablomartinezbernal, #3534.
- p. 28 line 10, `13 82 42 18 94 91`: *Castro* is only a guess, because it needs two wrong groups. The name stays unread.

Three words of T3 are still unread: group 77 after *refundirse*, the captain of the 17th, and *Salas* (supplied). The table above keeps the count of 22 December. A
recount after these corrections, with every mended or supplied word outside "sure", gives 77 sure, 29 probable and 3 holes of 109 cipher words (70.6% sure).
T3 stays *decoded, not read*.

**The officers of the 25th Battalion.** Tello Díaz ("Mátalos en caliente", Letras Libres, October 2018) names Lieutenant Juan Caro and Second Lieutenant Antonio
Rubalcaba of the 25th as shot at Veracruz on 25 June 1879 under Mier y Terán, and Captain Antonio Loredo as arrested with them and spared. The preliminary
note to vol. 25 of the Archivo del General Porfirio Díaz (UNAM) has the forms "J. A. Rubalcaba" and "Juan Caro y García". They match the names, ranks and battalion of
T3. The link was found by pablomartinezbernal (#3534).

**T4** (16 Apr). ordenar: last group 23 (ll) for r. batallones: `batall-25-es`, 25 not in the key. Arroyo: `72 94 24`,
torn corner, `55 27`; 55 taken as y by analogy with 15.

## Transcription doubts

- `7?` (T1, p. 19 line 9) - read: a lone 7; checked: image; no second figure visible. Unresolved.
- `38?` (T1, p. 20 line 1) - read: 38 or 30, overwritten; checked: image, decode (30 = p gives *pueden*). Unresolved.
- `84? 85? 88? 93? 78?` (T3, p. 28) - read as given; checked: image only; hand B, 8/2 and 4/9 confusable. Unresolved.
- `??` (T4, p. 27 line 1) - torn corner after 24; one group may be lost. Unresolved.
- No second, blind transcription was made; no person compared the transcription with the scan.

## Remaining gaps

- T3 (hand B): a blind second transcription against the scan at the doubtful figures. Blocker: workable.
- Groups 25, 55, 77: other cipher telegrams of Mier y Terán in AHSEDENA files. Blocker: workable.
- The same file holds other cipher telegrams (Canales, Matamoros, 1878, p. 2-4; others p. 15-16, 25, 33-34, 40, 47) not
  tried here.

## Credits

Daniel Bourdeau found and vetted the entry (catalogue 11486, hunt of 21 Dec 2026) and pointed to the pair on p. 31-32.
The key comes from the decipherment of the time on p. 32. Transcription, key extension, test and readings: Brice Dudout
with a Claude agent (Opus 5.5), 22 Dec 2026. Independent checks: marcelolacanna (issue #3198) and two-cool (comment there). Corrections
to T3 and the link with the officers shot in June 1879: pablomartinezbernal with Claude (issue #3534), 24 December 2026. `reading_review` is left to the reviewer.
