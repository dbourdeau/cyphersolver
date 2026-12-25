# law-lauriston-c2-099-1767 — Law de Lauriston to the duc de Praslin, Pondichéry, 30 Oct 1767 (ANOM COL C2 99)

Status: in progress. **Not read. Key partial. A hand-aligned key passed a test on another piece of the same code on 24 Dec 2026 (`## Hand alignment`); it does not yet read the letter.** The letter carries an interlinear decipherment of the time (EXISTING: the plaintext of the ciphered passage is the clerk's gloss, not ours). The consolidated tables v1 and v2 were never measured: the first three measurements (3 keys tried on view 088, frozen protocol) all failed the pre-registered criterion, and view 088 is now spent as a held-out piece. Text only: no image or image derivative is in this folder.

## Document
- Archives nationales d'outre-mer (Aix-en-Provence), COL C2 99 (Inde, correspondance générale, 1767-1768), views 084-089 of the viewer (numbering as in our working notes).
- Letter from Jean Law de Lauriston (governor of Pondichéry) to the duc de Praslin, Minister of the Navy. Heading on view 084: « Pondichéry le {30}. 8.bre 1767 » (the day is read as probable; 8bre = October), « M. Law Lauriston », and in the margin « M. Dubucq, me renvoyer déchiffré » (a clerk's note asking for the letter to be sent back deciphered). The clear text of views 084-086 reports the defeat of Nizam Ali and Haidar Ali by the English on 26 September.
- Ciphered passage on views 086 (bottom), 087, 088 and 089 (top): 55 rows of numbers, 491 numbers read with a certain digit (8 more with an uncertain digit, about a dozen hidden by the seal or the fold), 219 distinct codes, none above 849. An interlinear gloss of the time is written under each row, at the level of the row (not word by word, and offset from the numbers).
- The gloss, as the transcription reads it, speaks of the English in Bengal, the Dutch, M. Chevalier (probably Jean-Baptiste Chevalier, head of Chandernagor; not checked), French deserters and M. Aumont, former officer of the Bataillon de l'Inde.

## Reading
- Portion A (views 086, 087, 089 top) and view 088 were transcribed by one reader (Claude Opus 5.5, 21 Dec 2026) at full resolution; the gloss is read in full on about 90 % of the rows. View 088 was then read blind a second time by Fable (`claude-fable-5-2`, one run, no key and no text sent). Agreement on the numbers of view 088: 166 of 172 paired numbers identical (96.5 %), 170 (98.8 %) with Fable's secondary readings; two numbers differ outright (R10 674|671, R19 38?|3?). Six real disagreements on the gloss: four settled by looking again at enlargements (R03 for Fable, weakly; R06 and R17 for the first reader; R16 one word each), two left open (R02, R08). Arbitration is recorded in `verification/consolidation/scripts/build_v2_table.py` (column `contest_088` of the v2 table). The enlargements are not in this folder.
- `T_086-087-089_glossed.txt` and `T_088_glossed.txt`: transcription of the first reader (row = gloss | numbers). `T_088_blind_reading.txt` (+ `_notes.txt`): Fable's blind reading of view 088, unchanged. Their headers are in French, kept as frozen.

## System
Numerical nomenclator of the same family as the « chiffre remis à M. Law en 1766 » (a minute of our own work on ANOM COL F5A 45, 1775-1776, not in this repository): 148 of the 219 codes of C2 99 occur in F5A 45, with 46 shared bigrams of codes (200 shuffles of C2 99: at most 32) and 6 shared trigrams (at most 2). It is **not** the C2 95 (1759, `pondichery1759`) nomenclature: 47 of 219 codes in common, no shared bigram, and the 5 codes shared with the C2 95 table carry different values. Codes stand for syllables, short words and names (Bengale, compagnie, hollandois); homophones are likely.

## Method
1. Three keys were tried on the gloss of view 088, one measurement each, protocol and keys hashed before the transcription of 088 (`verification/PREREG.md`, `AVENANT-1.md`; criterion: character score S ≥ 0.85 and ≥ best of 200 shuffled-value controls + 0.30; 21 Dec 2026). **All three failed**: C2 95 table (`pondichery1759`), S = 0.027, best control 0.083; EM key learned on portion A, S = 0.338, best control 0.367 (A is too small); draft key of F5A 45, S = 0.491, best control 0.410, word agreement 0.303 against 0.121 for the controls (a clear signal above the controls, still far from the bar). Raw output in `verification/mesure_*.txt`, summary in `verification/MESURES.md` (French).
2. Consolidated table v1 (F5A 45 key K_AB + EM key learned on C2 99 A): a window test (is the value found in the gloss of its row ± 14 letters, against a chance baseline) with only cross-corpus tests counted; levels sure (p ≤ 0.002), probable (p ≤ 0.02), doubtful, unresolved (two incompatible candidates, none kept). v1 did not use view 088 (3 sure, 17 probable, 240 doubtful, 102 unresolved).
3. **Table v2 (the one behind `K_inde1766_partial.tsv`) uses view 088 as learning material.** View 088 is spent (already measured), so no result on 088 is claimed; it is added to portion A as a second C2 99 corpus, after the Fable arbitration: lines R03 and R16 (gloss contested) left out, and the positions still contested (R08 543, R12 845, R15 644, R19 261/581 and the hidden ones) left out; R10 671 read 674. Same rules and thresholds as v1. A code with no occurrence in 088 keeps its v1 row (the only change of its p would come from the base rate). Result: 8 sure, 19 probable, 239 doubtful, 96 unresolved, 17 codes seen only in 088 with no value. 11 levels moved: 6 unresolved → probable (38, 240, 346, 516, 694, 724), 4 probable → sure (335, 428, 794, 832) and 1 doubtful → sure (308). Source of each change: columns `changement_v2` and `source_v2` of `verification/consolidation/INDE1766-consolidee-v2.tsv`. The v1 table (SHA-256 005d5c589ca4…, 362 rows) is in `verification/keys/INDE1766-consolidee.tsv`, and every v2 row carries its `niveau_v1` and `valeur_v1`; the replay is described in `## Replay`. `inputs/F5A_kA_key.tsv` has its trailing tabs removed (content unchanged); the F5A 45 inputs are transcriptions of our own work on that piece, which is not in this repository.
4. Partial key: `K_inde1766_partial.tsv` = the 27 sure and probable codes only. Doubtful and unresolved codes are in `K_inde1766_doubtful.tsv` and must not be used as a key.

Sure: 308 dans, 335 anglois, 428 la, 774 leur, 779 les, 794 de, 832 un, 845 pour. Values are syllables or word pieces, normalised (v/u, i/j merged; no accents).

## Hand alignment (24 Dec 2026)

The 37 rows of portion A were aligned by hand, number by number, with their gloss (`hand_alignment/aligned_A.txt`; Claude Opus 5.6). The code is
syllabic and the values meet across rows: 138 = *t* in bu-t, Au-mon-t and ce-s-t; 172 = *re* in re-me-de, ré-ta-bli, ré-pan-du, va-re;
403 = *che* in che-va-li-er and at-ta-ché; 316 = *lon* in se-lon and pavil-lon; 748 = *au* in au-jourd'hui and Au-mon-t.

- **Key.** `K_hand_A.tsv`: 148 codes, 55 of them with the same value at two places or more. 125 had not been seen before.
- **Test (protocol, key and script hashed first: `PREREG-HAND.md`, `FREEZE.sha256`).** Are the values found in the glossed pieces of ANOM COL F5A 45
  (1775-1776), which the alignment did not use? Rows A and B1, values of three letters or more, only codes not seen before: **72 of 106
  occurrences (0.679), against 0.311 for the best of 2,000 shufflings (median 0.104). The bar was 0.60 and best control + 0.20: passed.**
  Values fixed at two places reach 0.846 (best control 0.731), those fixed at one place 0.519 (0.222). Two-letter values: 0.768 (0.717).
  B2, measured in an earlier session and so no test: 0.673 (0.309).
- **What it shows.** The letter of 1767 and the pieces of 1775-1776 use the same code. The set of values is validated, not each value: a hit means
  that the value stands in the gloss of the row, widened by 14 letters.
- **Table with a status per value**: `hand_alignment/K_inde1766_hand.tsv` (`build_table.py`): 31 confirmed on F5A 45, 23 published before, 20 with one hit, 4 weak,
  6 not found, 8 contradicted, 56 untested. The contradicted ones (45, 242, 375, 464, 549, 651, 740, 829) are not to be used as they stand.
  The status was set after the test, by a rule written then.
- **View 088 is no test**: it had been measured three times and was read before the alignment. For the record, the hand key alone gives S = 0.469 there
  (best control 0.383) with 98 of 173 numbers covered; the bar of 21 Dec (0.85) is not reached.
- **Coverage of the letter**: 387 of 491 numbers (79%) and 146 of 219 codes have a value, with the published ones; before, 220 numbers and 103 codes.
- Differences from the published partial key: 346 *dre* (was *ndre*), 380 *plus* (was *pl*).
- Not opened: the images. The gloss stays the source of the plaintext (EXISTING).

## Replay
The frozen keys and hash files used by the measurements and the tables are in `verification/`. From `verification/`:
- `shasum -a 256 -c GEL-CLES.sha256` (keys `keys/K_V5.tsv`, `keys/KA_key.tsv`, `keys/K_F5A_AB.tsv`, the C2 95 source of K_V5, and the four scripts frozen with them; the file also holds one timestamp line that `shasum` reports as improperly formatted) and `shasum -a 256 -c H.sha256` (`transcription/H_088.txt` = `../T_088_glossed.txt`, byte for byte, and `transcription/H_measure.txt`).
- H1, H2, H3: `python3 scripts/measure.py keys/K_V5.tsv transcription/H_measure.txt 200` (then `keys/KA_key.tsv`, `keys/K_F5A_AB.tsv`); the output equals `mesure_K_V5.txt`, `mesure_KA_key.txt`, `mesure_K_F5A_AB.txt` byte for byte. `H_measure.txt` is `python3 scripts/derive_train.py ../T_088_glossed.txt H_measure.txt`; `keys/K_V5.tsv` is `python3 scripts/make_v5.py keys/V5_source_848681edd84.tsv K_V5.tsv`.
- Table v2, in this order (they write `consolidation/out/`, `consolidation/out_v2/` and the v2 table; work on a copy of the folder if you want the repository left untouched): `python3 consolidation/scripts/make_h088_arbitre.py`, `consolidate.py`, `consolidate_v2.py`, `build_v2_table.py` (all in `consolidation/scripts/`). Each one finds its folder from its own path. The two EM keys `consolidation/em_runs/KB_key.tsv` and `KJ_key.tsv` are shipped, and `python3 scripts/em_win.py PREFIX consolidation/inputs/F5A_B1_train.txt consolidation/inputs/F5A_B2.txt [consolidation/inputs/C2099_A_train.txt]` rebuilds KB (without the last file) and KJ (with it) identically.
- Not replayable from this folder: the F5A 45 inputs and `K_F5A_AB.tsv` come from our own work on ANOM COL F5A 45, which is not in this repository (the files are given as they were frozen; the EM that produced `K_F5A_AB.tsv` was not rerun here). The images are not in the folder either, so the transcriptions cannot be re-read from this folder.

## Changes since the first push
Folder paths were fixed in four scripts so that they read and write inside this folder; the logic and the results are unchanged (outputs compared byte for byte, see `## Replay`). Keys, hash files and transcription copies were added (`verification/keys/`, `verification/GEL-CLES.sha256`, `verification/H.sha256`, `verification/transcription/`, `verification/consolidation/em_runs/`, `verification/scripts/make_v5.py`).
| Script (in `verification/consolidation/scripts/`) | First push | Now | Change |
|---|---|---|---|
| `consolidate.py` | e05143d3… | abbfc389… | folder argument optional (default: the script's parent) |
| `consolidate_v2.py` | b58937d4… | f0e02865… | same |
| `build_v2_table.py` | 51640b9b… | b42fe417… | folder argument optional; writes `consolidation/INDE1766-consolidee-v2.tsv` (the published copy) instead of `keys/` |
| `make_h088_arbitre.py` | 0a693f1f… | 79441b2d… | folder argument optional; reads `../T_088_glossed.txt` instead of `transcription/H_088.txt` |

## Who found the letter and how
- Fact (our working notes, 21 Dec 2026): the letter was found by our own screening (TAMIS sweep) of the ANOM COL C2 volumes (viewer files 203MIOM097, COL C2 99, files 084-090), run by Claude agents under Brice Dudout's direction. Row-level numeric codes with a contemporary interlinear gloss were seen on views 086-089, the heading and the marginal note on view 084. It was not taken from a lead, a catalogue entry, a DECODE record, a pull request or an outside contributor's message: none of those was found before the folder (see Prior art).
- Fact: the sweep also looked at COL C2 98 (1762-1764, clear text only, no cipher) and COL C2 101-103 (sample only); these gave nothing and are not part of this folder.
- Credit: `new cipher` for `dudout` (profile.json, `outcome.credits`), as for the other documents our own sweeps brought in. Not "with solution": the plaintext is the clerk's gloss of the time.
- Hypothesis: none about an earlier finder; we have found no sign of one.

## Prior art (DECODE, Lasry's list, Cryptiana)
Searched on 21 Dec 2026 for « Lauriston », « Law de Lauriston », « Praslin », « Pondichéry » with 1767, « C2 99 » and « COL C2 99 ». Not found in the sources below; this says nothing about sources not consulted.
- DECODE (de-crypt.org, record list search, 21 Dec 2026): query "Lauriston": no records found. Only that query was run.
- Lasry's list: no single list of historical ciphers by George Lasry was identified by web search (21 Dec 2026, two queries); the lists found concern WWI ADFGVX and WWII cryptograms (Schmeh's blog), BnF manuscripts (Cryptiana blog) and Lasry's own papers: none mentions Law de Lauriston, Pondichéry or ANOM COL C2 99 in the results seen. Not checked in depth; to be confirmed by someone who knows where the list is kept.
- Cryptiana (http://cryptiana.web.fc2.com/code/crypto.htm, read 21 Dec 2026): the index has no mention of Lauriston, Praslin, Pondichéry, India or ANOM; its French 18th-century section lists Rohan 1721, Maurepas 1733, Puisieulx 1748, Barbé-Marbois 1782, Rochambeau-Barras 1781 and others. Only the index page was read, not the full text of each page.
- Web (two searches, 21 Dec 2026): nothing on a ciphered letter of Law de Lauriston to Praslin in 1767; only biographies and the 1768 crisis of the French establishments in India.

## Declared contaminations and limits
- Several p-values are indicative only: windows of a same row overlap, about 300 codes were tested (a few false positives at p ≤ 0.02 are expected), and a row-level gloss shifted from the numbers (the same codes 410.584.425.268 sit under « troubles » on R08 and « Comptoirs » on R17).
- **The thresholds were set after seeing the distribution of v1, with no held-out piece**, and v2 was built after seeing the three failed measurements and the Fable comparison.
- **View 088 is spent**: measured with three keys before being used here as learning material. Nothing about the consolidated table was measured on it.
- The first reader saw the beginning of about a dozen gloss lines of 088 in the fold of view 087 before the keys were frozen; no key was changed after that, and H1 and H3 use files that existed before.
- About 60 values of K_AB for view 086 were consulted during the prior-art check, before the C2 99 learning key was built: 10 of the 27 codes of the partial key occur on view 086 (column `seen_on_view_086_before_freeze`), among them 7 of the 8 sure codes (308, 335, 774, 779, 794, 832, 845).
- K_AB was trained on every F5A 45 piece, including the one it had been tested on, and is a noisy draft (top share 0.48).
- One transcriber for portion A; view 088 has two readings. The gloss uncertain words ({…}) are kept as such.
- The agent that prepared the Fable batch saw the start of the first reader's file of 088 (no value reached Fable); the agent that wrote the comparison read it after Fable's outputs.

## Reading labels in the C2 95 source table (22 Dec 2026)

`verification/keys/V5_source_848681edd84.tsv` is kept byte for byte: it is the frozen copy of `targets/pondichery1759/K_glosses_partial.tsv` at 848681edd84, and its hash is in `GEL-CLES.sha256` and `SHA256SUMS`. Where its remark column calls the answers on planches 203b and 203c (and likewise 203d) an independent human reading or reader, read instead: **one reading by the contributor (B. Dudout), who had not been shown the expected value; not an independent reader**. Where it counts "independent readers" in the arbitration of the 203c disagreements, one of the three is the contributor and the other two are AI readers.

What is known about these passes (19 Dec 2026): the question sheets did not show the expected values and the contributor declared not having seen the expected reading. They were not all first passes. 17 of the 19 pairs under test on 203b had already been put to the same reader on planche 203 (judged invalid), and four transcription values had been corrected from those earlier answers (test-retest). On 203c, one pair (093:10, "de") had been on 203b, and its 95/96 outcome had been told to the contributor before 203c; some other pairs had appeared there as neighbouring words. On 203d, seven places had already been shown on 203c.

Effect here: none on any count or class of this folder. `K_V5.tsv` takes values only, and `make_v5.py` gives the same entries when every `human-confirmed` grade of the source is lowered to `probable` (checked 22 Dec 2026). The grades and counts of `pondichery1759` itself are outside this folder.

## Prior art (checked 21 Dec 2026)
- This repository, origin/main 9c2d6ec7495: no hit for « C2 99 », « C2-099 », Law de Lauriston as a target, « missions-f5a45 », « Inde 1766 »; « Lauriston » only in unrelated entries. 58 open pull requests listed (titles, branches, files): none on this letter, Law de Lauriston, C2 99 or the 1766 code. `targets/mercier1761/NOTES.md` records as a lead (not online) Archives nationales MAR/G/178 « Chiffres employés dans les dépêches aux diverses colonies, 1741-1776 », with a key for Law de Lauriston (1766): it would be the key to this letter. `pondichery1759` (C2 95) is a different code.
- Printed editions of Law de Lauriston's correspondence: not searched, apart from the web searches listed under `## Prior art (DECODE, Lasry's list, Cryptiana)`.
- The gloss is a decipherment of the time; the credit for it goes to the clerk who wrote it (name unknown).

## Remaining gaps
- Held-out measurement: the hand key has one, on F5A 45 (window test, 24 Dec 2026). A word-by-word measurement (blocker: workable) needs another glossed letter of the same code that no one has read; none identified yet (C2 99-100 and C2 101+ not screened).
- Coverage of the letter: 103 of its 219 codes have a value in the table, 20 of them sure or probable; the 20 cover 106 of the 491 numbers (22 %), the 103 cover 220 (45 %). 96 codes of the table are unresolved (24 Dec 2026: the hand alignment of portion A is done and brings this to 146 codes and 387 numbers; view 088 and F5A 45 are still to be aligned by hand, blocker: workable).
- Gloss start of each row of view 088 (fold), the two stained rows at the bottom of 088 and R16-R19 (blocker: illegible).
- Second independent reader of the gloss of 088 at the contested words (R02, R03, R16) (blocker: workable).
- MAR/G/178 key of 1766 (blocker: needs-physical-access).
- Plates P04-P09 of C2 99 not looked at (blocker: not-attempted).

## Escalation
- Siblings: same code in ANOM COL F5A 45 (used); C2 95 (different code, tested: failed). Other C2 99-100 letters not screened.
- Clear pages: the clear parts of views 084-086 give the context only.
- Known keys: MAR/G/178 listed, not consulted.
- Print: no edition checked.
- Second reader: Fable blind reading of 088 done; none for portion A.
