# Bernard Zabłocki (Berlin) → King Stanisław August: the later Berlin code, 1789-1793 (catalogue 425, 426, 427)

Status: in progress

Filed 4 Dec 2026 by Malcolm McBratney (work by AI agents, Claude Opus 5.5), on the hold of PR #1216. This folder files the
key, every held-out test, the transcriptions, the unedited decryptions of the 37 cipher despatches of 1792 that have no
clear copy, and the first readings of them. The readings are being finished: the target is not written up yet.

## Bottom line

- **Key recovered based on adjacent plaintext.** The code of Zabłocki's despatches from late 1789 to 1793 is a one-part
  numerical nomenclator of about 3,700 groups. Its key was rebuilt by aligning cipher despatches with the decipherments of
  the time written on ZbPop 423 and with the Warsaw clear copies of the same despatches in ZbPop 372/373, the files the
  catalogue entry itself names ("compare with the clear Zabłocki files ZbPop 372/373").
- **Key v6.3** (`key/v6_3/key_v6_3.tsv`): 1,703 codes, S 392, P 477, T 710, N 124, built from 15,999 aligned tokens only.
  **Key v6.4** (`key/KEY.tsv`): 2,049 codes, S 392, P 628, T 929, N 100. Of its 1,020 S/P values, 880 rest on aligned text
  and 140 need an AI reader's guess to reach two contexts (129 on guesses alone, 11 on one aligned context plus guesses).
  The 140 are flagged in the `guess_flag` column and are proposals, not recovered values.
- **Eleven held-out tests** (a despatch with a clear copy, kept out of the key, scored against that clear copy). First
  pass, figure of record: 64.3% to 86.1% of cipher groups decode to the clear copy's text; nine of eleven meet the line of
  65% set before the first of them, two (Nos 176 and 205, key v6.1) do not. Every real key ranks 1 of 5,001 against shuffled
  keys and shuffled ciphertext at two seeds. All eleven are below, with the blind reruns beside them.
- **The 37 despatches of 1792** (No 248, Nos 258-300 with gaps) are transcribed and decrypted. Their working readings
  give 1 - 3,111 / 17,516 = **0.822** of cipher words read (holes counted by words, only sure words counted). None reaches
  95%. All 37 (and the two attached pieces) are filed as `decoded, not read`, each with its working reading and English
  translation attached: 34 build fewer than 0.60 clean sentences (`docs/_check_reading.py`), and none has had an
  independent reading review. The target's class is `not read` (key obtained; the text does not yet reach the bar).
- No person has checked any passage against the images yet. Everything here is AI work.

## Scope and claim

- Covered: the later Berlin code (here "System A"), from late 1789 to 1793. Catalogue **426** (ZbPop 14, 1790-1792) is
  the main entry; **425** (ZbPop 423, 1789) as far as its glossed pages in this code; **427** (ZbPop 21, 1793-94) as far
  as Nos 302, 303 and 309, used as held-out tests.
- Not covered: the codes of 1780-1788 and the earlier code of spring 1789 (ZbPop 20, 19, most of 13 and the first part of
  423; catalogue 422, 423, 424). They are different codes (RUN_LOG 3 Dec 2026, 05:54Z and 06:19Z). The hold title named
  422-427; this filing narrows the claim to 425-427.
- Units seen: ZbPop 423 (573 scans), 14 (423), 13 (428), 19 (147), 20, 21 (298), 372 (928), 373 (613) on
  szukajwarchiwach.gov.pl. Image ids and hashes are in `IMAGES.md`; no image is committed.

## The code

- One-part order: groups run alphabetically (H to Y from about 1 to 1776; A to G from about 1806 to 3334; numbers above
  3400), with I=J and U=V on the initial letter only (2163 *autre* comes before 2168 *avant*). The order check is the
  "alphabetical audit" of the key builds (`syll_init`, `--protect 4`).
- Words, syllables, letters, names and numbers. About 1.2 to 1.4 groups per word.
- A letter written under a group gives a variant, often a cut-short form (1244 *saisi*, 1244a *sai-*). 426 lettered codes
  are seen at v6.4.
- Punctuation groups: 3371 paragraph, 3377 comma, 3378 and 3381 full stop, 3380 semicolon, 3373 question mark, 3374/3375
  brackets, 3382/3383 open and close a quotation. Opening and closing groups stand outside the text (3078 is one of them).
- Hands: the 1789 hand confuses 3 and 5 (a small tick marks 5); the hands of 1791-92 are clearer.
- The cabinet key volumes ZbPop 445-454 were sampled: 0 of 13 testable entries agree with this code
  (`key/earlier/COMPARE_445-454.md`). No key of the period is known for it.

## Method, in order (full log: `record/RUN_LOG.md`; steps in `profile.json`)

1. Glossed pages of ZbPop 423 (decipherments of the time between the lines or around the cipher box): keys v1 to v4.
   Their held-out tests failed (below).
2. Warsaw clear copies found in ZbPop 372/373 (Nos 65-257, Dec 1789 to Apr 1792); header inventories of ZbPop 14 and
   372/373 (`record/INVENTORY_*.tsv`, `record/PARALLEL_TEXTS.tsv`).
3. Training pairs: Nos 199, 200, 201, 202, 207 and 13 pair folders (Nos 66, 83, 96, 111, 121, 131, 151, 160, 180, 188, 214,
   224, 236), cipher and clear copy transcribed by separate AI agents and aligned group by group
   (`transcriptions/training/`). Five ranges of ZbPop 14 were barred from all work for a later ciphertext-only test.
4. Keys v6, v6.1, v6.2, v6.3 by the two-context rule (`scripts/frozen/build_v6_*.py`): S = two or more agreeing aligned
   contexts; P = two or more agreeing contexts; T = one context or no agreement; N = seen, no value. Then the alphabetical
   audit.
5. Held-out tests after each freeze (below).
6. The 37 despatches of 1792: key-naive transcription, decryption with v6.3, readings by AI readers who tagged every
   guess; key v6.4 adds No 301 and the readers' guesses; the 37 decrypted again with v6.4.

## Key files

- `key/KEY.tsv`: key v6.4 with `guess_flag` added (`scripts/make_key_tsv.py`). Counts of the 1,020 S/P values:
  aligned 878, aligned+guess 2, ONE-ALIGNED+GUESS 11, GUESS-ONLY 129 (878 + 2 + 11 + 129 = 1,020). Grades used in
  `profile.json`: S and aligned P = C (from a known-plaintext letter), T = M, guess-flagged P = I. No H: no key of the time.
- `key/v6_2/`, `key/v6_3/`, `key/v6_4/`: each frozen key with its pre-audit key, evidence file (every context per value),
  changes, inputs (md5 of every input), build report, FREEZE file and notes. `key/earlier/`: keys v1 to v6.1 and drafts.
- Every row carries its evidence: the despatch, line and position of each context and its kind (aligned, `[hit]`,
  `[slot]`, `[hand]`, `[read]`).

## Held-out tests

Rules (FREEZE_v6.txt to FREEZE_v6_2.txt, `key/`): scorer A (`scripts/scorer/scorer_A.py`, md5
f6159b86220f9c0ecd87148df6452108) aligns the key's S/P values with the frozen clear copy; R = groups whose value is found
in order in the clear copy, over all scored groups (stops and marks out), per despatch, never pooled. Line set before the
first test: R at least 65%. Controls: 5,000 key shuffles and 5,000 ciphertext shuffles at seeds 20261112 and 7, plus 100
key shuffles (A7). The held-out cipher was transcribed by a key-naive agent and the clear copy by another, in separate
folders, each frozen and stamped before the scorer ran once. The first pass is the figure of record. A blind second
transcription was frozen afterwards and the scorer rerun once on it; for set 2 an adjudicated transcription too.

| key | despatch | chosen by | first pass R (record) | short values out | blind rerun | adjudicated | 65% |
|---|---|---|---|---|---|---|---|
| v6.1 | No 119 (10 Jul 1790) | seed 20261112 | 393/595 = 66.0% | 185/384 = 48.2% | none | none | met |
| v6.1 | No 176 (5 Mar 1791) | same draw | 562/874 = 64.3% | 263/567 = 46.4% | none | none | **not met** |
| v6.1 | No 205 (16 Aug 1791) | same draw | 466/724 = 64.4% | 250/490 = 51.0% | none | none | **not met** |
| v6.2 | No 108 (29 May 1790) | seed 7 | 675/865 = 78.0% | 376/557 = 67.5% | 644/865 = 74.5% | 662/864 = 76.6% | met |
| v6.2 | No 162 (15 Jan 1791) | same draw | 443/572 = 77.5% | 226/342 = 66.1% | 416/572 = 72.7% | 442/572 = 77.3% | met |
| v6.2 | No 185 (5 Apr 1791) | same draw | 586/733 = 80.0% | 323/460 = 70.2% | 545/733 = 74.4% | 588/733 = 80.2% | met |
| v6.2 | No 302 (Jan 1793) | seed 20261203 | 235/313 = 75.1% | 129/197 = 65.5% | 236/313 = 75.4% | none | met |
| v6.2 | No 303 (Jan 1793) | same draw | 302/381 = 79.3% | 147/220 = 66.8% | 309/381 = 81.1% | none | met |
| v6.3 | No 301 (29 Dec 1792) | chosen: the one clear sheet of late 1792 | 347/403 = 86.1% | 169/220 = 76.8% | 345/403 = 85.6% | none | met |
| v6.4 | No 309 (23 Feb 1793) | seed 20261204 | 547/699 = 78.2% | 295/436 = 67.7% | 564/699 = 80.7% | none | met |
| v6.4 | No 70 (16 Jan 1790) | same draw | 874/1105 = 79.1% | 450/662 = 68.0% | 866/1105 = 78.4% | none | met |

- Every first pass ranks 1 of 101 (A7) and 1 of 5,001 on all four controls (`tests/RESULTS_SCORER_A.tsv`).
- Glimpses: where a page of the clear copy may have been seen before the test, scorer A12 drops it and the figure is given
  both ways: No 70 874/1105 = 79.1% full, 854/1076 = 79.4% without; set 1 and set 2 lines are in `tests/RESULTS_SCORER_A.tsv`.
- "Short values out" drops groups whose value is one or two letters, where a hit can be chance.
- Key v6.4 did no better than v6.2 on held-out text (78.2% and 79.1% against 75.1% to 80.0%).
- Earlier tests, before the Warsaw clear copies were found (different scorer rules, S values only, all below the line):
  key v1 on ZbPop 423 s243, 127/262 = 48.5%; key v2 on s240, 40/66 = 60.6%, and on s219, 80/172 = 46.5%; key v3 on
  ZbPop 13 s377, 77/165 = 46.7% (a sense rule, no decipherment of the time); key v4 on ZbPop 13 s389, 86/194 = 44.3%, and
  s401, 64/150 = 42.7% (`tests/early_v1_to_v4/`). Key v6 was never tested.
- **Order of freeze and measurement.** These tests ran on 3 Dec 2026, before this folder or any entry in the freeze registry
  (#1023) existed, and not in the `tools/holdout` format. The order rests on RFC 3161 time-stamps (Sectigo and FreeTSA)
  and OpenTimestamps of each freeze and each result, all in `timestamps/` (index with manifest SHA-256 and times:
  `timestamps/INDEX.tsv`), and on the contributor's record. Sectigo times, 3 Dec 2026 UTC, manifest SHA-256 (first 16):

| test | key frozen | draw | clear frozen | cipher frozen | inputs frozen | result |
|---|---|---|---|---|---|---|
| v6.1: 119, 176, 205 | 07:52:45 ac9c588487303982 | 07:26:51 ac4a74d1eb27bf45 | with inputs | with inputs | 08:09:34 965118ff0316761d | 08:15:04 9a495c204acb2879 |
| v6.2: 108, 162, 185 | 08:48:05 2765ee9fb95b6603 | 08:17:26 486cbebadd12b8d1 | 08:49:36 8e9feeba6c2f5de0 | 09:01:30 1d12c05d0b7bb5c2 | 09:02:26 1e98da5c42ac9c7f | 09:07:46 29f3c1df6f6a8590 |
| v6.2: 302, 303 | 08:48:05 (as above) | 10:17:37 0f880fcae934aa05 | 10:21:21 65290506fdf351e6 | 10:30:48 077942f294446964 | 10:30:58 2e878133525c2906 | 10:35:00 3294ffbfde7681ab |
| v6.3: 301 | 10:46:47 117f5b090ba6abb7 | 11:46:36 cbcf158252d001b4 | 11:48:43 0ac6fc72a6b714dc | 11:52:15 3b138a46fd0f58f1 | 11:52:17 4e883adeb305c015 | 11:53:35 83886aba94170fb5 |
| v6.4: 309 | 12:28:51 3a03549769ab0e55 | 12:24:12 860d024d6516b6c7 | 12:40:32 0ad7fa5cf409ca83 | 12:40:35 278f4b26b9eb6dcb | 12:40:56 4f921c64ad06f1fd | 12:43:50 a67243dec659effc |
| v6.4: 70 | 12:28:51 (as above) | 12:24:12 (as above) | 12:40:29 991eb0cf57a9cfce | 12:44:01 c2d182f8ae54c9c0 | 12:44:16 7eaf78365d9ce698 | 12:49:31 7038d9a6856c64f1 |

- The scorer itself was frozen at 08:04:13 (8636298f56653a7b). The early tests (v1 to v4) were stamped with their key in
  one stamp each (06:07:00, 06:16:07, 06:22:39, 06:34:36), so for them the order rests on the FREEZE files and the run log
  only. For the set 2 blind and adjudicated reruns the tokens in `timestamps/` were re-requested at 09:50 (FreeTSA retry);
  the first stamps of 09:19 to 09:48 are recorded in the run log only.
- A stamp cannot exclude a trial run before the freeze. A corrected key (v7) will be tested once on a new draw in the
  `tools/holdout` format with its manifest posted on #1023 before the run.
- Reproducibility: the No 309 test was rerun on 4 Dec 2026 from this folder's scorer, key and frozen inputs: R 547/699 =
  78.2%, K 0.9049, rank 1 of 5,001, controls file byte-identical, ledger and figures identical except the path fields
  (`tests/repro_No309_4Dec2026/`).

## Key v7 (built and frozen 4 Dec 2026; held-out test H1: six of six pass)

Made by AI agents; no person has checked it. Key, build and scripts are in `key/v7/`; the pre-registration in `prereg_v7/`;
the blind copies in `transcription/blind_T1T2/` and `transcription/blind_H1/`; the H1 test in `verification/`; stamps in `timestamps/v7_H1/`.

- **New training pairs.** 24 despatches of 1791-1792 with clear copies (Nos 172 181 187 189 192 206 208 211 213 215 216
  218 222 227 228 230 232 235 237 251 253 254 256 257), cipher and clear each transcribed blind by a separate key-naive
  agent, frozen and stamped (manifest SHA-256 bb30d8a1...). Clear copies cut to the numbered despatch: the second letters of
  the same date (Nos 187, 215, 227, 228, 237), the annexe of No 235 and a numeral passage with a French note after No 218
  are left out. Nos 73 81 89 98 105 148 171 (next to barred despatches) stay out; No 255 is a candidate for v8.
- **Alignment.** Scorer A with key v6.4 as anchor: 14,301 scored groups = 12,748 hits + 865 slots + 90 doubtful + 598
  without value; 779 sure groups where a v6.4 S/P value was not matched. Key v6.4 aligns 79.8% to 88.1% per pair (training
  pairs, not a test).
- **Build.** `build_v7.py` = `build_v6_4.py` with input changes only (F1-F8 in its head): key v6.3 lineage + No 301 +
  the ledgers of Nos 70 and 309 + the 24 pairs. Per the v7 pre-registration the 140 reader-guess values and 71 hand rows
  of v6.4 are left out. Regression: without the 27 newer ledgers it reproduces key v6.3 row for row.
- **Key v7: 2,205 codes = S 405 + P 823 + T 775 + N 202** (v6.4: 2,049 = 392 + 628 + 929 + 100). S+P 1,228, up 208.
  190 reading-only codes of v6.4 are gone; 346 codes are new. 32 S/P values differ from v6.4; three to check on the
  scans: 1706 Votre_Majesté became VMté (the clear copies' own abbreviation), 3063 encore (S) became emporté (P), 2840
  directe (S) became direct- (P).
- Descriptive only, not a test: of the 629 fixable misses in the miss table, key v7 now hits 293 on the eight spent tests
  (all in its training).
- **Frozen** 2026-12-03T23:07:44Z (UTC): `key_v7.tsv` md5 b06def0a9b10b50a91aaf253153e8d39, `key_v7_SP.tsv` (1,228 S/P
  codes) for scoring; folder stamp manifest SHA-256 716920de...; hashes posted on #1023 at 2026-12-03T23:11:08Z, before the first H1 fetch (23:15:24Z).

### Held-out test H1 (key v7), 4 Dec 2026
- Pre-registration on #1023 (manifest `prereg_v7/MANIFEST_v7_prereg.sha256`, SHA-256 d5513523...) before key v7 existed.
- Header checks passed for all six; no replacement. Cipher and clear copies made by separate key-naive agents, frozen and
  stamped (manifest c3fa3ffb...). Exposure beyond header strips by the packer is logged in `verification/` notes.
- Inputs frozen by `tools/holdout/freeze.py` in `verification/MANIFEST_v7_H1.sha256` (SHA-256 7c4fc672...), posted on
  #1023 at 2026-12-03T23:38:52Z; first measurement 23:44:33Z. Handling rules written before scoring:
  `verification/H1_INPUT_RULES_v1.0_4Dec2026.md`.
- One run per despatch. Binding rule: scorer A R (S+P strict) >= 65% and rank 1 of 5,001 in all four A14 runs. Never pooled.

| No | R | A14 ranks | measure.py char (best control) | result |
|---|---|---|---|---|
| 240 | 867/965 = 89.8% | 1,1,1,1 | 0.7786 (0.2238) VALIDATED | pass |
| 241 | 458/521 = 87.9% | 1,1,1,1 | 0.6956 (0.2466) VALIDATED | pass |
| 312 | 341/500 = 68.2% | 1,1,1,1 | 0.8026 (0.2414) VALIDATED | pass |
| 123 | 635/724 = 87.7% | 1,1,1,1 | 0.7999 (0.2341) VALIDATED | pass |
| 178 | 759/909 = 83.5% | 1,1,1,1 | 0.8643 (0.2219) VALIDATED | pass |
| 183 | 446/535 = 83.4% | 1,1,1,1 | 0.5184 (0.2186) VALIDATED | pass |

- Weakest: No 312 (1793), precision 75.1%, K not shown (short values out 0.763 < 0.80), R with short values out 63.8%;
  its clear sheet stops at a catchword, so later cipher groups count as misses (rule H1-2).
- Results stamp SHA-256 ce33f4f4... (RFC 3161 2026-12-04T00:08:56Z). Full figures and miss table:
  `verification/H1_RESULTS_v1.0_4Dec2026.md`. Frozen files keep the working machine's paths, because changing them would
  break the manifest hashes the held-out check verifies.
- **Next:** key v8 from tranches T3 and T4 (and No 255), then H2 once, as pre-registered.

## The 37 despatches of 1792

No clear copy is known for them: ZbPop 373 ends with No 257 (16 Apr 1792); no 1792 volume of clear copies exists in the
Zbiór Popielów; ZbPop 21 holds 1793-94 only (`record/CLEAR_SEARCH_1792.md`, 3 Dec 2026). Two attached pieces are filed with
them and counted apart: the annex to No 249 and a cipher slip of 8 Dec 1792. Two headers read "298" (8 and 11 Dec 1792)
cannot both be right; they are files 298a and 298b.

Files per piece: transcription (`transcriptions/targets_1792/SOURCES.tsv`), unedited decryption with v6.3 (the one the
reading was made from, `decryptions/V6_3_CITED.tsv`) and with v6.4 (`decryptions/v6_4_frozen/`), reading
`readings/No<n>.fr.md`, translation `readings/No<n>.en.md`, working reading as frozen `readings/working/`.

State: every piece is `decoded, not read` until a reader who is not the author records a `reading_review` (CI reading
check, PR #1237, 4 Dec 2026). Read share = 1 - holes / cipher words, counted by `research/reading_audit/v10_relabel.py` (measure_text) on the reading
file. Holes: every reader's guess, every T (tentative) value, every value that gives no word, every unvalued or doubtful
group, every supplied letter or word, by words. Clear passages are not transcribed and stand as comments, so the count is
over cipher words only. Opening and closing groups are counted as holes. Clean sentences: `docs/_check_reading.py`.

| piece | date | groups | S/P at v6.4 | cipher words | holes | read share | clean sentences | state |
|---|---|---|---|---|---|---|---|---|
| No 248 | Berlin, 4 Feb 1792 | 989 | 834/904=92.3% | 734 | 105 | 0.857 | 24/72 = 0.333 | `decoded, not read` |
| Annex to No 249 | no date on the sheet; follows No 248 (4 Feb 1792) | 172 | 144/159=90.6% | 143 | 20 | 0.860 | 13/21 = 0.619 | `decoded, not read` |
| No 258 | Berlin, 5 May 1792 | 509 | 433/475=91.2% | 399 | 65 | 0.837 | 17/44 = 0.386 | `decoded, not read` |
| No 259 | Berlin, 26 May 1792 | 838 | 702/778=90.2% | 659 | 103 | 0.844 | 27/66 = 0.409 | `decoded, not read` |
| No 260 | Berlin, 2 Jun 1792 | 1291 | 1100/1190=92.4% | 952 | 132 | 0.861 | 35/84 = 0.417 | `decoded, not read` |
| No 261 | Berlin, 5 Jun 1792 | 413 | 346/383=90.3% | 330 | 48 | 0.855 | 22/41 = 0.537 | `decoded, not read` |
| No 262 | Berlin, 9 Jun 1792 | 698 | 594/652=91.1% | 528 | 88 | 0.833 | 22/56 = 0.393 | `decoded, not read` |
| No 263 | Berlin, 16 Jun 1792 | 1001 | 860/933=92.2% | 785 | 102 | 0.870 | 31/76 = 0.408 | `decoded, not read` |
| No 264 | Berlin, 19 Jun 1792 | 951 | 815/886=92.0% | 716 | 98 | 0.863 | 30/70 = 0.429 | `decoded, not read` |
| No 265 | Berlin, 23 Jun 1792 | 424 | 364/390=93.3% | 334 | 45 | 0.865 | 25/39 = 0.641 | `decoded, not read` |
| No 266 | Berlin, 30 Jun 1792 | 689 | 587/635=92.4% | 482 | 81 | 0.832 | 22/53 = 0.415 | `decoded, not read` |
| No 267 | Berlin, 3 Jul 1792 | 302 | 262/283=92.6% | 234 | 28 | 0.880 | 20/31 = 0.645 | `decoded, not read` |
| No 268 | Berlin, 7 Jul 1792 | 578 | 506/532=95.1% | 422 | 48 | 0.886 | 21/46 = 0.457 | `decoded, not read` |
| No 269 | Berlin, 10 Jul 1792 | 435 | 384/407=94.3% | 313 | 49 | 0.843 | 14/36 = 0.389 | `decoded, not read` |
| No 270 | Berlin, 14 Jul 1792 | 560 | 479/525=91.2% | 441 | 73 | 0.834 | 18/45 = 0.400 | `decoded, not read` |
| No 271 | Berlin, 17 Jul 1792 | 587 | 502/545=92.1% | 447 | 64 | 0.857 | 23/50 = 0.460 | `decoded, not read` |
| No 272 | Berlin, 21 Jul 1792 | 635 | 564/593=95.1% | 487 | 46 | 0.906 | 31/52 = 0.596 | `decoded, not read` |
| No 273 | Berlin, 24 Jul 1792 | 824 | 716/768=93.2% | 622 | 87 | 0.860 | 24/59 = 0.407 | `decoded, not read` |
| No 274 | Berlin, 28 Jul 1792 | 746 | 638/688=92.7% | 597 | 83 | 0.861 | 28/61 = 0.459 | `decoded, not read` |
| No 275 | Berlin, 31 Jul 1792 | 575 | 473/529=89.4% | 438 | 84 | 0.808 | 19/49 = 0.388 | `decoded, not read` |
| No 279 | Berlin, 14 Aug 1792 | 814 | 671/755=88.9% | 633 | 119 | 0.812 | 22/62 = 0.355 | `decoded, not read` |
| No 280 | Berlin, 18 Aug 1792 | 797 | 681/738=92.3% | 604 | 101 | 0.833 | 29/64 = 0.453 | `decoded, not read` |
| No 282 | Berlin, 25 Aug 1792 | 68 | 61/65=93.8% | 52 | 8 | 0.846 | 11/16 = 0.688 | `decoded, not read` |
| No 284 | Berlin, 4 Sep 1792 | 307 | 256/285=89.8% | 238 | 50 | 0.790 | 15/32 = 0.469 | `decoded, not read` |
| No 285 | Berlin, 8 Sep 1792 | 377 | 303/353=85.8% | 309 | 75 | 0.757 | 13/34 = 0.382 | `decoded, not read` |
| No 286 | Berlin, 11 Sep 1792 | 608 | 500/573=87.3% | 450 | 132 | 0.707 | 14/51 = 0.275 | `decoded, not read` |
| No 288 | Berlin, 18 Sep 1792 | 525 | 440/495=88.9% | 383 | 78 | 0.796 | 22/46 = 0.478 | `decoded, not read` |
| No 289 | Berlin, 22 Sep 1792 | 546 | 457/514=88.9% | 438 | 106 | 0.758 | 19/49 = 0.388 | `decoded, not read` |
| No 290 | Berlin, 2 Oct 1792 | 340 | 282/313=90.1% | 251 | 62 | 0.753 | 12/32 = 0.375 | `decoded, not read` |
| No 291 | Berlin, 9 Oct 1792 | 1042 | 885/976=90.7% | 797 | 209 | 0.738 | 30/84 = 0.357 | `decoded, not read` |
| No 292 | Berlin, 13 Oct 1792 | 332 | 268/305=87.9% | 244 | 57 | 0.766 | 15/33 = 0.455 | `decoded, not read` |
| No 293 | Berlin, 23 Oct 1792 | 799 | 669/756=88.5% | 606 | 137 | 0.774 | 26/64 = 0.406 | `decoded, not read` |
| No 294 | Berlin, 3 Nov 1792 | 400 | 326/373=87.4% | 274 | 80 | 0.708 | 16/37 = 0.432 | `decoded, not read` |
| No 296 | Berlin, 24 Nov 1792 | 852 | 735/800=91.9% | 629 | 116 | 0.816 | 25/65 = 0.385 | `decoded, not read` |
| No 297 | Berlin, 4 Dec 1792 | 375 | 324/351=92.3% | 283 | 59 | 0.792 | 14/35 = 0.400 | `decoded, not read` |
| 8 Dec 1792 (file 298a) | Berlin, 8 Dec 1792 | 1007 | 864/941=91.8% | 781 | 148 | 0.810 | 33/79 = 0.418 | `decoded, not read` |
| No 298 (file 298b) | Berlin, 11 Dec 1792 | 508 | 436/475=91.8% | 383 | 80 | 0.791 | 20/47 = 0.426 | `decoded, not read` |
| slip of 8 Dec (file 298slip) | no place, 8 Dec 1792 | 54 | 43/49=87.8% | 40 | 7 | 0.825 | 9/15 = 0.600 | `decoded, not read` |
| No 300 | Berlin, 18 Dec 1792 | 307 | 242/282=85.8% | 241 | 65 | 0.730 | 19/37 = 0.514 | `decoded, not read` |

37 despatches (the annex and the slip left out): words 734 + 399 + 659 + 952 + 330 + 528 + 785 + 716 + 334 + 482 + 234 +
422 + 313 + 441 + 447 + 487 + 622 + 597 + 438 + 633 + 604 + 52 + 238 + 309 + 450 + 383 + 438 + 251 + 797 + 244 + 606 +
274 + 629 + 283 + 781 + 383 + 241 = 17,516; holes 105 + 65 + 103 + 132 + 48 + 88 + 102 + 98 + 45 + 81 + 28 + 48 + 49 +
73 + 64 + 46 + 87 + 83 + 84 + 119 + 101 + 8 + 50 + 75 + 132 + 78 + 106 + 62 + 209 + 57 + 137 + 80 + 116 + 59 + 148 + 80
+ 65 = 3,111; read share 1 - 3,111 / 17,516 = 0.8224. All 39 pieces: 1 - 3,138 / 17,699 = 0.8227.

- S/P coverage of word groups at v6.4: 19,559 of 21,446 = 91.2% (the 140 guess-based values count as valued in this
  figure). At v6.3: 19,187 of 21,676 = 88.5% (the v6.3 decoder counted written dashes as groups).
- The readings were made from the v6.3 decryptions. Where v6.4 changed a value (24 S/P codes, `key/v6_4/V6_4_NOTES.md`)
  the reading follows v6.3 or the reader's tagged guess.
- The working readings and the summaries in `profile.json` include the readers' guesses; a summary is a working gist,
  not a reading.

## Transcription doubts

Format of README Conventions (20 Nov 2026). Settled doubts:

- 131 differences (ZbPop 423 glossed pages, training) - read: adjudicated (blind 103, first transcription 20, neither 4, unsure 4 left out); checked: image (4x crops), transcription (blind reread); `transcriptions/training/glossed_and_v6_pairs/ADJUDICATED_CORRECTIONS_3Dec.tsv`
- 66 groups, 3 or 5 (ZbPop 423 s219, ZbPop 13 s377, s389, s401) - read: tick rule applied; checked: image (3x to 4x line strips); `CHANGES_3v5.tsv` in the same folder; 27 calls are low confidence and stay marked
- 11 differences (training pairs Nos 200, 201, 207) - read: blind 3, first 5, notation 1, unsure 2 left out; checked: image (4x), transcription (blind); `transcriptions/training/glossed_and_v6_pairs/v62parts/DIFF_CALLS_v6_2.tsv`
- 87 disputed groups (held-out Nos 108, 162, 185) - read: 29 sure, 58 kept doubtful; checked: image, transcription (blind second); `transcriptions/heldout/ho2_adj/ADJ.tsv`. Scored once as the adjudicated rerun; the first pass stays the figure of record.

Open doubts:

- 390 groups marked `?` in the transcriptions of the 37 despatches and two pieces - read: kept doubtful, each a hole; checked: decode; image not yet checked; blind second reading for Nos 248, 258, 289 (35 of the 390: same digits 31, different 4). One line per group in `transcriptions/DOUBTS_1792.md`.
- 90 differing groups between first and blind second transcriptions (Nos 248, 258, 289, 301, 309, 70) - read: first transcription kept, difference open; checked: transcription (blind second: 4,323 of 4,413 groups agree, 98.0%: No 248 992/993, 258 508/510, 289 540/547, 301 431/433, 309 728/755, 70 1124/1175); image not yet checked; `transcriptions/blind_comparisons/`
- Transcription doubts listed in each training pair's NOTES (`transcriptions/training/pairs/P*/NOTES.md`) and in `OTHER_DOUBTS_v5.tsv` - read: as listed there; checked: transcription, decode; not settled on the image.

## Remaining gaps

Every gap below is open; most have no outside blocker yet, which is why the target is in progress.

- Holes in the 37 readings: 3,111 of 17,516 cipher words (per despatch in the table) - blocker: open-codes; T 929 and N 100 codes at v6.4, the 140 guess-based values, and readers' guesses still to settle.
- Sentence quality and review: 34 of the 37 build fewer than 0.60 clean sentences, and no independent reader has reviewed any of them (`reading_review`), so all 37 are filed as `decoded, not read` - blocker: open-codes; the holes above, then a review by a reader who is not the author.
- 390 doubtful digits in the 1792 transcriptions, and 90 blind-reading differences - blocker: not-attempted; not yet checked on the image. The scans of the training pairs were deleted after their freezes (hashes and URLs in `IMAGES.md`), so they must be fetched again for any check.
- Second transcriptions for 34 of the 37 despatches - blocker: not-attempted; not made.
- The 140 guess-based values in key v6.4 - blocker: open-codes; untested outside six groups of No 301 (all six hit).
- English translations - blocker: not-attempted; they mark guesses and unvalued groups but not T-valued words; the French file is the one measured.
- Clear copies of 1790 to April 1792 not transcribed (79 unused despatch rows; 38 rows in the barred ranges, kept for a ciphertext-only test) - blocker: not-attempted.
- Text in this code outside the 37 - blocker: not-attempted; ZbPop 13 s379-428 (Oct to Dec 1789, no clear copy known); ZbPop 21 for 1793-94 (no despatch inventory); missing numbers 276-278, 281, 283, 287, 295, 299 not located.
- Decoder rules not yet applied - blocker: not-attempted; a lettered group with no key line of its own takes the bare number's value in the frozen decoders (note N3 says it should stay a gap); 1010 is Potocki as a surname and -cki in the signature (N11).
- No human check - blocker: not-attempted; no passage has been checked against the images by a person; no blind sign check yet.
- Prior art, Szachno (1937) - blocker: needs-physical-access; he solved 14 keys of the period, not itemised in print; AGAD and the Czartoryski Library were asked on 3 Dec 2026.
- Build scripts in `scripts/frozen/` keep the working paths (prefix shown as `<workdir>/`) - blocker: not-attempted; they run from this folder only after the paths are mapped. The scorer and `scripts/decode.py` run from this folder as filed.

## Escalation

Steps of the writeup skill, section 0a. `[x]` done, `[ ]` open.

- [ ] siblings: Warsaw clear copies of 1790 to April 1792 used for 18 training and 7 held-out despatches; about 79 more unused. Next: tranches of 1791-92 pairs nearest the 1792 vocabulary (Nos 237-257 first), aligned values only (key v7).
- [ ] clear-pages: the clear passages of ZbPop 14 were checked at thumbnail size and are Zabłocki's own prose, not decipherments (RUN_LOG 06:55Z). Still to use: the King's and the cabinet's replies (ZbPop 373 s1-138; ZbPop 21 s253-297 for 1793), which restate what a despatch said and are cribs for names and rare codes.
- [ ] known-keys: cabinet volumes ZbPop 445-454 sampled, 0 of 13 testable entries agree. Szachno's keys asked for, not yet seen.
- [x] print: no edition of the Berlin despatches found (`PRIOR_ART.md`); DECODE, Tomokiyo and Lasry searched.
- [ ] key-rebuild: alphabetical window per gap (the words that fit between neighbouring S values), as grade I proposals; key v7 from aligned evidence only.
- [ ] retry: image check of the 390 doubts; blind second transcription of the other 34. The first held-out test of key v7 in the `tools/holdout` format (H1, six of six pass) is done; another fresh test is still open.

## Credits

- Malcolm McBratney: the project; work by AI agents (Claude Opus 5.5) under his direction. He did not transcribe or read.
- Andrew Aymeloglu: surveyed the ZbPop units online and recorded the scans on catalogue 422-427 (issue #1098, 30 Nov 2026).
  His record is a survey: "Nothing above is a reading."
- The catalogue entries' own pointer to the clear files ZbPop 372/373 (Polish archives sweep, Oct 2026) named the
  plaintext source that made the key recovery possible.

## Prior art

`PRIOR_ART.md`. No key, transcription or reading of these despatches was found in Cyphersolver, DECODE (public search
and a signed-in search, 3 Dec 2026), Zenodo, arXiv, HistoCrypt 2018-2026 or the Polish literature checked. Not
established: whether Szachno's keys of 1937 include this code. If one does, this work is an independent re-solution.
The contributor's restricted Zenodo deposit of 3 Dec 2026 (doi 10.5281/zenodo.24784602) holds the stamped evidence.

## Changes from the frozen files

Two text fixes were made when this folder was assembled, line by line in `CHANGES_FROM_FROZEN.tsv`: the writer's first
name (the working files named him wrongly; he is Bernard Zabłocki, minister-resident at Berlin) on 43 lines, and the
working machine's path prefix, shown as `<workdir>/`, on 805 lines (plus one line of the run log rewritten in words);
270 files carry one or more of these fixes. `python3 -I scripts/restore_frozen.py <file>` undoes them and checks the frozen SHA-256, so every file can be
matched to its time-stamp manifest. Nothing else in a frozen file was edited.

## Folder map

- `key/`: KEY.tsv, frozen keys v6.2, v6.3, v6.4 with evidence, earlier keys.
- `transcriptions/`: training (glossed pages, pairs), held-out (cipher, clear, blind, adjudication), 1792 targets
  (freezes, blind second), blind comparisons, `DOUBTS_1792.md`.
- `tests/`: every held-out test (inputs, conversion, outputs with controls, manifests), draws, early tests, results table,
  reproducibility rerun. `tests/README.md` maps them.
- `decryptions/`: unedited v6.3 and v6.4 decryptions with their frozen decoders.
- `readings/`: readings and translations in the project convention, working readings as frozen, read shares.
- `scripts/`: scorer, decoder, reading converter, key-flag and doubt-list scripts, frozen build and working scripts.
- `timestamps/`: every RFC 3161 token and OpenTimestamps proof, `INDEX.tsv`.
- `record/`: run log, inventories, prior-art and clear-copy searches, scan lists.
- `IMAGES.md`, `PRIOR_ART.md`, `CHANGES_FROM_FROZEN.tsv`.
