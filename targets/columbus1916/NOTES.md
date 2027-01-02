# columbus1916: four cipher telegrams of 11-12 March 1916, after Columbus (AHSEDENA XI/481.5/75)

Status: in progress. Read in part. No declared measure reached its bar. Nobody has checked the images or the readings.

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/75, on Memórica México (PDF; the address in `profile.json` follows the
pattern of the sibling files, e.g. `SEDENA_AH_XI_481_5_118.pdf`, and was not opened for this note). The scans are not copied here.

| Text | PDF pages | Numbers | Key | State |
|---|---|---|---|---|
| [T0](texts/reading_t0.md) ([English](texts/translation_t0.md)) V. Carranza (Irapuato) to Gen. A. Millán (Veracruz), 11 March 1916 | 5-7 | 164 | "Clave 43" | deciphered at the time between the lines: the source of our key, not a new reading |
| [T1](texts/reading_t1.md) ([English](texts/translation_t1.md)) Lt. Col. A. López Manzano (Veracruz) to Gen. C. Aguilar (Chapala), 11 March 1916 | 10-11, second copy 14 | 155 | "clave 43" | read in part |
| [T2](texts/reading_t2.md) ([English](texts/translation_t2.md)) López Manzano to Millán (Puebla), March 1916, day overtyped | 12-13 | 180 (one struck out) | disk, a = 15, 45, 59, 95 | read in part |
| [T3](texts/reading_t3.md) ([English](texts/translation_t3.md)) Campeche to the Jefe de las Armas, El Carmen, 12 March 1916 | 21-23 | 190 | disk, a = 20, 38, 77, 79 | read in part |

The file was catalogued as a partly read target on pp. 10-14 in clave 43. Pp. 12-13 are not in that key: they say again, in another system, the message of pp. 5-7.

A short telegram of López Manzano to Quiroga, 21 January 1916, uses the first two rows of the T2 disk, and its number 95 fits the fourth: [quiroga_1916-01-21/](quiroga_1916-01-21/NOTES.md) (Andrew Beling, with AI agents, PR #4975). It is not in the counts here.

## What they say

T1: the American consul showed General Jara a telegram in which President Wilson said he had ordered forces across the border to help capture Villa; the writer protests against it. T2 passes
Carranza's order of T0 to Millán (go to Veracruz, take precautions, beat American marines if they land) and adds that he acts in agreement with Generals Jara and Urquizo. T3 warns of an
incident with the United States, orders the garrison to be ready and forbids any vessel to leave port without permission; the clear orders on pp. 24-27 of the file say the same about vessels.

## Keys

- **Clave 43** ([key.tsv](key.tsv), 70 codes): values from the gloss of T0, the table of PR #4703 and values added from T1 after the tests. Each value carries its source.
- **Disk** ([key_disk_T2.tsv](key_disk_T2.tsv), [key_disk_T3.tsv](key_disk_T3.tsv)): the numbers 01-26, 27-52, 53-78 and 79-00 each run through the alphabet in order; four positions give the whole key.
  This is the table of four shifted alphabets known from other telegrams of this archive ([murguia1917](../murguia1917/NOTES.md), [caracas1915](../caracas1915/NOTES.md)): T2 starts its rows at M, I, U, K and T3 at H, P, C, A. caracas1915 (January 1915) has M, I, V: another key.
  The program found both settings from the numbers alone, with no word given. After the declared tests, p. 13 alone gave the same four positions as p. 12; pp. 22-23 alone gave three rings of four (the fourth has one number, 79).

## Measures: none reached the bar

The bar was written before pp. 10-14 were opened: at least 0.85 of the numbers covered by dictionary words and at least the best of 200 controls + 0.30
([CRITERION.md](verification/CRITERION.md), [amendment](verification/CRITERION-AMENDEMENT.md), [TEST-DISQUE.md](verification/TEST-DISQUE.md); hashes in [CRITERION.sha256](verification/CRITERION.sha256)).

| Measure | Coverage | Best control |
|---|---|---|
| Main: key frozen from the gloss of T0, on T1 + T2 | 0.206 | 0.161 |
| T1 alone | 0.400 | 0.258 |
| T1, gloss codes only | 0.342 | 0.277 |
| T1, table of #4703 as it stands | 0.342 | 0.271 |
| T3, clave 43 | 0.021 | 0.126 |
| T2, disk set on p. 12, measured on p. 13 | 0.600 | 0.400 |
| T3, disk set on p. 21, measured on pp. 22-23 | 0.745 | 0.302 |
| After the fact: merged table on T1 | 0.594 | 0.310 |

Why the bar was missed, and why it was not changed. The frozen key had no w, f, q, g, j; 37 was read as o when it is i. For the disks, the declared word list lacks *comandancia*, *incidente* and *reserva*, which
the telegrams use; T0, whose text is known, reaches only 0.823 on that list, so the bar was badly calibrated. Neither the bar nor the list was changed. A second list (`lexicon_es_v1.txt`) added after the fact still lacks
those words ([RESULTS_posthoc.txt](verification/RESULTS_posthoc.txt)).

**A second test, by the review of PR #4787** (28 Dec 2026, an AI agent; not blind). The score was four-letter sequences of Don Quijote, and the search started from random row letters. On T2, p. 12 alone, p. 13 alone and both together give M, I, U, K (-2.33 for both). On T3, p. 21, pp. 22-23 and all give H, P, C; the last row has four different numbers, and there A (-2.05) and Q (-2.03) score alike, so A rests on the words (*internacional, estados*). With the numbers shuffled, the best of 20 searches is -5.86 for T2 and -5.16 for T3. So the two settings are well supported, and the declared bar was the wrong tool. This does not change the failed measures above.

**Words.** By the sense every cipher word is understood: T1 25 of 25, T2 33 of 33, T3 24 of 24. Exact by the numbers: T1 16 (merged table; 9 carry a slip, e and c confused: *nucstra, pucblo, eivilizado*), T2 29, T3 23. The counts were made by one agent.

## Limits of the blinding

The tests are not blind. T2 was read by T0 and T3 by its context before the disk test was written; the test then redid the setting without any word given. In copying pp. 10-14 the reader recognised words of T1 and T2 before any measure.
The key and the script did not change after that. The agent also read five files of PR #4703 through `gh api` (read only) after the key was frozen and after T1 and T2 were copied; the instructions named only `gh pr list` and `gh pr view`. Nothing was written to GitHub.
One reader, one copy of each page; the bottom line of p. 5 is cut off in the capture (77 - 12 or 13 - 16).

## Clave 43 against #4703

PR #4703, now [lopezmanzano1916](../lopezmanzano1916/NOTES.md) (agp1p7: exp. XI/481.5/317, López Manzano to Aguilar, 16 February 1916, "Clave 43"), made its table from another telegram. The comparison below is with the table as it stood before its review. Of 41 shared codes 36 agree (32 of 36 counting only gloss codes).
We take from them 05 v, 06 i, 17 o, 26 e, 27 o, 59 o, 66 u, and 37 = i, 44 and 84 = *con*. We keep, against them, 56 = i (six times in the gloss; they have s once) and 82 = y (*muy*; they have a once), and 13 = *ll* rather than j (*Vi[ll]a*).
"12 = ll" in our frozen key is probably a 13 cut at the foot of p. 5. Values added from T1 (after the fact): 00 and 50 u, 02 q, 07 w, 11 j, 12 c, 34 and 74 f. The rule of paired tens (0/5, 1/2, 3/7, 4/8, 6/9) has 17 concordant pairs and one discordant (37/77, which goes with 37 = i).
[key_pr4703.tsv](verification/key_pr4703.tsv) is our reading of their table, used only for the measure above.

**After the review of both** (28 Dec 2026, an AI agent): the table of lopezmanzano1916 now has 13 = *ll*, from letters written at the time on Tejeda's telegram (p. 157), so 13 is settled. Of 53 codes in common 51 agree. The two that differ, 56 and 82, stand there on one place each. 82 is the sign in *levantarse [82] encabezar*, where *y* fits better than *a*; 56 is in *secreta*, where *i* would be a slip. The gloss here has 56 = *i* six times.

## Transcription doubts

- p. 10 and p. 14: 58 after 48 only on p. 14; after "38 27", p. 10 has 01 typed over 02, p. 14 has 02 (*protestamos* wants 01).
- p. 6: 43 glossed "rara"; last number of line 9 illegible; p. 5 last line cut off.
- T2: one number struck out (the o of *relaciones*), 19 under a strike, 95 doubtful, the day of the date overtyped. Three extra letters (*delicaadas, estadossunidos, Villaa*).
- The transcription files keep header lines of the working copy in French; the files are hashed and were not edited.

## Verification folder

| File | Content |
|---|---|
| CRITERION.md, CRITERION-AMENDEMENT.md, TEST-DISQUE.md, CRITERION.sha256 | The bar and the protocols, written before the measures (French) |
| key.tsv | Clave 43 frozen from the gloss of T0 (SHA-256 5a06ad14e9db7692119aae9acb280897be79a4e9946430db6018936fdc3ceb71) |
| transcription_*.tsv | The copies used |
| measure.py, disk.py, posthoc.py | Programs. Only the path lines differ from the hashed originals (see below) |
| RESULTS_*.txt | Their output |
| SHA256SUMS | Hashes of the other files |

The programs hashed before the tests had the working folder of the author as a path and read `lex_es_repo.json.gz`, an exact copy of `lang/lexicons/es.json.gz` (same SHA-256). Here the path lines read the folder of the script and `lang/lexicons/es.json.gz`;
nothing else changed, and `measure.py` and `disk.py` were run again from this folder with the same figures. Hashes of the originals: measure.py `df074d8780e01a230f0f75021e744874f926369218059222d2ae7256f94d4492`, disk.py `9c1b0061283c12fabe0c09e13a57d657b669555b8f6c09031bff049682dbe55c`.
Run from the repository root, e.g. `python3 targets/columbus1916/verification/measure.py targets/columbus1916/verification/key.tsv targets/columbus1916/verification/transcription_T1_p14_p10.tsv all`.
The hashes were kept locally, with no outside time stamp. `posthoc.py` writes its disk keys with mode `x`; they are the top-level key_disk files.

## Remaining gaps

- second independent transcription of T1, T2 and T3, and a new capture of the foot of p. 5 - blocker: workable
- a calibrated bar and a fuller word list, written and hashed before any new measure - blocker: workable
- codes 56, 82, 37, 44 and 84 of clave 43, where the gloss and lopezmanzano1916 differ or differed - blocker: open-codes

## Escalation

- [x] siblings: PR #4703 (same clave 43, another telegram); the clear orders of pp. 24-27 of this file
- [x] clear-pages: T0 gloss pp. 5-7 used for the key; T2 repeats T0
- [x] known-keys: the table of #4703 tried as it stands (0.342 on T1)
- [ ] try the disk on other Mexican telegrams open in two figures

## Credit order (2 January 2027)

At George Lasry's request (R0001, R0002, R0003, R0004, R0005 of `research/ww1ciphers_lasry_2027-01-02/requests.md`): Brice Dudout is credited with the solution of documents T0 to T3 (transcription, key and readings); Bernardo Montalvo is credited as an earlier solver of T3 (12 March 1916).
