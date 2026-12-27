# Bernard Zabłocki (Berlin) → King Stanisław August: the later Berlin code, 1789-1793 (catalogue 425, 426, 427)

Status: in progress

Filed 4 Dec 2026 by Malcolm McBratney (work by AI agents, Claude Opus 5.5), on the hold of PR #1216. This folder files the
key, every held-out test, the transcriptions, the unedited decryptions of the 37 cipher despatches of 1792 that have no
clear copy, and the first readings of them. The readings are being finished: the target is not written up yet.

## Bottom line

- **Key recovered based on plaintext from external sources.** The code of Zabłocki's despatches from late 1789 to 1793 is
  a one-part numerical nomenclator of about 3,700 groups. Its key was rebuilt by aligning cipher despatches with the
  decipherments of the time written on ZbPop 423 and with the Warsaw clear copies of the same despatches in ZbPop
  372/373, the files the catalogue entry itself names ("compare with the clear Zabłocki files ZbPop 372/373"). The keys
  that pass their held-out tests (v6.1 onwards) rest on those Warsaw clear copies, which are archival units separate from
  the cipher volume ZbPop 14; the keys built from the adjacent decipherments of ZbPop 423 alone (v1 to v4) failed. So the
  method is external plaintext (`docs/_methods.py`, EXT_PT), not adjacent plaintext as first filed (changed 4 Dec 2026
  after the independent audit of PR #1237).
- **Key v6.3** (`key/v6_3/key_v6_3.tsv`): 1,703 codes, S 392, P 477, T 710, N 124, built from 15,999 aligned tokens only.
  **Key v6.4** (`key/KEY.tsv`): 2,049 codes, S 392, P 628, T 929, N 100. Of its 1,020 S/P values, 880 rest on aligned text
  and 140 need an AI reader's guess to reach two contexts (129 on guesses alone, 11 on one aligned context plus guesses).
  The 140 are flagged in the `guess_flag` column and are proposals, not recovered values.
- **Eleven held-out tests** (a despatch with a clear copy, kept out of the key, scored against that clear copy). First
  pass, figure of record: 64.3% to 86.1% of cipher groups decode to the clear copy's text; nine of eleven meet the line of
  65% set before the first of them, two (Nos 176 and 205, key v6.1) do not. Every real key ranks 1 of 5,001 against shuffled
  keys and shuffled ciphertext at two seeds. All eleven are below, with the blind reruns beside them.
- **Pre-registered tests of keys v7 and v8** (4 Dec 2026, `tools/holdout` format, manifests posted on #1023 before
  scoring). Key v7 on H1: six of six pass (R 68.2% to 89.8%). Key v8, the last version allowed, on H2: all six meet
  the R rule (78.9% to 91.5%); five are VALIDATED and No 243 is SPLIT (measure.py 0.4403, below 0.50).
- **Held-out test H3 of key v8** (13 despatches of March to October 1793, pre-registered, manifest posted on #1023
  before measuring; added 5 Dec 2026): twelve VALIDATED (R 73.1% to 88.0%); No 334 is SPLIT (R 373/653 = 57.1%, under
  the 65% line, because its clear copy stops partway). All 52 shuffle runs rank 1 of 5,001. Key v8 (System A) holds to
  at least 15 October 1793. See section Held-out test H3.
- **The 1792 despatches re-decoded with key v8** on blind second copies (added 5 Dec 2026): first-pass read shares 0.746
  to 0.922 per piece; none reaches the 0.950 read bar. Profile states are unchanged (`not read`); our proposal is
  `read in part` per piece, for the maintainer to rule. See section 1792 with key v8.
- **The 37 despatches of 1792** (No 248, Nos 258-300 with gaps) are transcribed and decrypted. After the review marks
  of 4 Dec 2026 (every supplied ending bracketed and counted as a hole, every other unmarked change and dropped group
  marked), their working readings give 1 - 4,012 / 17,553 = **0.771** of cipher words read, after 34 further marks from a second
  audit (0.773 before them; holes counted by
  words, only sure words counted; it was 1 - 3,111 / 17,516 = 0.822 before the marks). This is a working figure: none
  reaches 95%, and all 37 (and the two attached pieces) are filed as `decoded, not read`, each with its working reading
  and English translation attached. An independent reading review (4 Dec 2026) grades all 39 pieces B and finds none
  read; 34 of the 37 build fewer than 0.60 clean sentences (35 before the second audit's marks)
  (`docs/_check_reading.py`). The target's class is `not read` (key obtained; the text does not yet reach the bar).
- **Near-miss pass of 6 Dec 2026** (PR #1318, `nearmiss_pass_6Dec2026/`; blind multi-reader, key v8 unchanged): per piece, never pooled, 34 of
  35 measured pieces clear 0.65 (0.745 to 0.922), none reaches 0.95, the slip to No 298 fails (0.622), and Nos 271, 272, 289 and 291 fail the lint and
  count as not read. Eight decoys scored 0.000 to 0.619, so the share overstates understanding. The contributor withdraws the pooled 0.796 and 0.773.
  The state of every piece stays `decoded, not read` until the maintainers rule. See section Near-miss pass.
- **Correction, 26 Dec 2026: use key v8, not v9.6.** Against clear copies, v9.6 matches fewer groups than v8 in all 47
  despatches tested, of 1789 to 1793, ten of them of 1792 (sure and probable values, the rule's line). Two changed values are wrong: 3018 is *-s* (v9.6: *-et*) and 485 is
  *-ni* (v9.6: *-ne*). v9.6 stays filed only as a record. Our own error, found with the clear copies of 1789 and the rule
  published by Brice Dudout. See section Key v9.6.
- **Key v9.6 released** (24 Dec 2026, `key/v9_6/`): a revision of v8 built after the v7/v8 pre-registration,
  withheld on Zenodo 10.5281/zenodo.25448421 v1.0 (hashes only) and now filed byte for byte; its SHA-256 matches the
  committed hash (`scripts/check_v9_6_hashes.py`). It fails the contributor's own 65% line: fresh test of v9.4, J2
  62.43%; leave-one-letter-out of v9.6, J2 63.45%. See section Key v9.6.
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
  (#1023) existed, and not in the `tools/holdout` format, so they do not meet the README rule of 27 Nov 2026 ("Held-out
  tests are frozen and published before they are measured") and are not to be presented as meeting it (audit of PR
  #1237, S3; the v7 and v8 tests below are in that format). The order rests on RFC 3161 time-stamps (Sectigo and FreeTSA)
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
- **Next (as of H1):** key v8 from tranches T3 and T4 (and No 255), then H2 once, as pre-registered. Done: see the next
  section. No 255 was not added (found after the pool and the draw were frozen; `TRANCHES.tsv`).

## Key v8 (built and frozen 4 Dec 2026; held-out test H2: five VALIDATED, No 243 SPLIT)

Made by AI agents; no person has checked it. Key, build, scripts and gate are in `key/v8/`; the blind copies in
`transcription/blind_T3T4/` and `transcription/blind_H2/` (copies, briefs, pack notes and scan hashes; no scans); the H2
test in `verification/v8_H2/`; stamps in `timestamps/v8_H2/`. Key v8 is the last key version the pre-registration allows
(cap: v7 and v8). No key v9 is built or proposed.

- **Gate.** The pre-registration allows key v8 only if the H1 miss table shows a fixable cause.
  `key/v8/gate/V8_GATE_v1.0_4Dec2026.md` was written and stamped (RFC 3161 00:55:24Z) before any v8 alignment or build.
  Decision: YES. H1 misses 4,154 scored - 3,506 hits = 648. Fixable by more pairs: unseen bare 51 + unseen lettered 38 + 9
  + T right 72 + T wrong 63 + wrong P 126 = 359. Not fixable that way: wrong S 203 + doubt 62 + mark 24 = 289.
  359 + 289 = 648; 359/648 = 55.4%. With the 112 misses after a despatch's last hit taken out: 312/536 = 58.2%.
- **New training pairs (tranches T3 and T4).** 22 despatches of 1790-1791 (Nos 67 72 82 84 85 86 88 97 106 115 117 130
  149 150 152 153 155 157 210 217 220 234), cipher and clear each transcribed blind by a separate key-naive agent, frozen
  and stamped (manifest SHA-256 38222b5c..., RFC 3161 00:52:30Z). Header checks
  (`transcription/blind_T3T4/HEADER_CHECK_T34.tsv`): index Nos 84 and 155 are written "85" and "156" on both sides, with
  matching dates; the index labels are kept. Two drawn despatches were left out: No 129 (no cipher pack: its first scan,
  s126, is closed because its left page may hold the end of H2 No 125) and No 156 of 21 Dec 1790 (the clear copy's
  heading reads 154, so the number check failed).
- **Alignment.** Scorer A with key v7 as anchor, numbered despatch only (`cut_clear.py` v1.0). Evidence for the 22 in the
  build report (`key/v8/build/build_stdout.txt`): 13,330 scored groups = 11,272 hits + 899 slots + 385 unsure + 235 N +
  539 X (11,272 + 899 + 385 + 235 + 539 = 13,330); 888 stops and marks skipped. Hits per pair from 376/469 = 80.2%
  (No 88) to 499/548 = 91.1% (No 220). These are training pairs, not a test.
- **Build.** `build_v8.py` = `build_v7.py` with input changes only (G1-G4 in its head); rule unchanged. The H1 ledgers
  were not entered (gate file, "Fixed choices"). Regression: with the 22 left out it reproduces key v7 (0 differing
  rows). Command: `key/v8/BUILD_COMMAND.txt`.
- **Key v8: 2,511 codes = S 407 + P 1,008 + T 818 + N 278** (407 + 1,008 + 818 + 278 = 2,511; v7: 2,205 = 405 + 823 +
  775 + 202). S+P 1,415, up 1,415 - 1,228 = 187. Against v7: 306 new codes (P 10 + T 199 + N 97 = 306), none gone
  (2,205 + 306 = 2,511); 199 status changes, 174 of them T to P; 8 S/P values changed (for example 2257 Brunswick/P to
  Brunsvic/S, 2428 Comte/S to Cte/P; list in `key/v8/build/compare_v7_v8_stdout.txt`).
- **Frozen** 2026-12-04T00:57:41Z: `key_v8.tsv` SHA-256 f90fb1b2..., `key_v8_SP.tsv` (1,415 S/P codes) SHA-256
  610fa367...; folder stamp manifest SHA-256 da1f35c4..., RFC 3161 00:57:42Z. Hashes posted on #1023
  (issuecomment-7397364970) at 00:59:26Z, 69 seconds before the first H2 fetch (01:00:35Z).

### Held-out test H2 (key v8), 4 Dec 2026

- The set was drawn and frozen with H1 under the v7 pre-registration (`prereg_v7/HELDOUT_H1_H2.md`): Nos 239 (31 Dec
  1791), 243 (14 Jan 1792), 246 (25 Jan 1792), 113 (15 Jun 1790), 125 (3 Aug 1790), 196 (12 May 1791). Header checks
  passed for all six; no replacement. The draw record had two dates wrong (239: "27?"; 196: "1?"); the headers give the
  dates above.
- Packs by a key-naive packer (stamp 5210ca2e..., 01:05:33Z). Cipher and clear copies by separate key-naive agents,
  frozen and stamped (manifest faded242..., 01:15:19Z). Briefs, pack index, scan hashes and header check:
  `transcription/blind_H2/`.
- Inputs frozen by `tools/holdout/freeze.py` in `verification/v8_H2/MANIFEST_v8_H2.sha256` (SHA-256 275c7be2...,
  66 files, 01:20:41Z; folder stamp 73b53c7b..., RFC 3161 01:20:44Z), posted on #1023 (issuecomment-7397749633) at
  01:22:17Z; first measurement 01:25:29Z. Handling rules written before scoring (H2-1 to H2-6):
  `verification/v8_H2/H2_INPUT_RULES_v1.0_4Dec2026.md`.
- **Where the manifest sits.** The #1023 comment gives the path as `verification/MANIFEST_v8_H2.sha256`. It is filed one
  level down, in `verification/v8_H2/`, because three frozen files of the H2 manifest (`RULES_WRITTEN.txt`,
  `CONVERT_LOG.txt`, `src/CUT_LOG.tsv`) share their names with different H1 files in `verification/`. In one folder one
  of the two manifests would fail. No file or hash changed: `sha256sum -c` passes for both manifests where they are filed.
- One run per despatch. Binding rule: scorer A R (S+P strict hit rate) >= 65% and rank 1 of 5,001 in all four A14 runs.
  Verdict (protocol section 5): VALIDATED = binding rule met and measure.py VALIDATED; SPLIT = the two disagree;
  FAILED = both fail. Never pooled.

| No | R = hits / scored | A14 ranks | measure.py char | bar = max(0.50, best control + 0.25) | measure.py | verdict |
|---|---|---|---|---|---|---|
| 239 | 176/195 = 90.3% | 1,1,1,1 | 0.7867 | 0.3433 + 0.25 = 0.5933 | VALIDATED | VALIDATED |
| 243 | 393/451 = 87.1% | 1,1,1,1 | 0.4403 | 0.1845 + 0.25 = 0.4345, so 0.50 | NOT VALIDATED | **SPLIT** |
| 246 | 1441/1574 = 91.5% | 1,1,1,1 | 0.8617 | 0.1941 + 0.25 = 0.4441, so 0.50 | VALIDATED | VALIDATED |
| 113 | 139/176 = 79.0% | 1,1,1,1 | 0.5445 | 0.2903 + 0.25 = 0.5403 | VALIDATED | VALIDATED |
| 125 | 385/488 = 78.9% | 1,1,1,1 | 0.8065 | 0.2403 + 0.25 = 0.4903, so 0.50 | VALIDATED | VALIDATED |
| 196 | 381/441 = 86.4% | 1,1,1,1 | 0.8717 | 0.2657 + 0.25 = 0.5157 | VALIDATED | VALIDATED |

- Scored groups = all groups - A8 marks: 239: 212 - 17 = 195; 243: 482 - 31 = 451; 246: 1706 - 132 = 1574; 113:
  194 - 18 = 176; 125: 527 - 39 = 488; 196: 467 - 26 = 441.
- In every measure.py run, 0 of 1,000 controls scored at or above the real key (p = 0.001).
- Outcome: all six meet the binding rule; five are VALIDATED; No 243 is SPLIT; none FAILED.
- **No 243, why it is split.** Part-way down the left page of scan s305 (after line 12) the cipher copy stops using
  cipher and goes on in plain French for the rest of s305 (left and right pages). The cipher transcriber summarised that French in note
  lines. The measure.py reference is the whole clear copy of the despatch, French part included. measure.py compares
  decoded letters with reference letters, so the reference letters of the French part, which have no cipher against
  them, pull the char score down (0.4403 against a bar of 0.50). Scorer A counts cipher groups and is not affected:
  R 87.1%, S+P precision 393/413 = 95.2%. Its clear-coverage figure for No 243 is 42.3%, against 74% to 84% for Nos 239,
  246, 125 and 196. Rule H2-2 fixed this treatment before any score and named No 243 (with No 113) as the despatch most
  affected. By the protocol it stays SPLIT. No recount without the French part was made.
- **No 113, thin margin.** char 0.5445 against a bar of 0.5403: margin 0.5445 - 0.5403 = 0.0042. Its cipher copy opens
  with six lines of plain French (s107R); that text stays in the reference with nothing decoded against it (H2-2),
  which lowers the char score (clear coverage 52.5%). Nos 113 and 125 have the lowest R in H2 (79.0%, 78.9%). No 113 has
  the highest doubt share (11 of 176 groups). It has no A12 spec (s620 blank), so its A12 line equals R.
- Other flags fixed before scoring (H2-1 to H2-6): the second, unnumbered letter of 14 Jan 1792 on z373 s534 was cut from
  No 243's clear copy; the clear passages in braces in Nos 239 and 246 stay in the reference (char only); in No 246,
  `to_holdout.py` cut clear line s544R09 at the scribe's currency sign, losing four words (can only lower No 246); No 125
  keeps a doubtful interlinear group as placed; on the double-page scans s532, s542, s543 and s544 A12 removes only the
  left page's first two lines.
- **Exposure** (`transcription/blind_H2/H2_PACK_NOTES.md`, packer's log; nothing seen was written down): (1) the first
  header band on ZbPop 14 showed only book edges, so a second band was used; (2) the s124L strip showed the top cipher
  line of No 123 (H1, spent), and s124L was cut from the pack; (3) the strips of s125R, s305L and s310L showed the top
  cipher line of Nos 125, 243 and 246 at readable size (s311L and s312L in part); (4) the s305R and s234R strips showed
  part of one clear line (s234R belongs to No 197, not H2); (5) the z373 s735 strip showed the first line of No 125's
  clear copy (about eight French words) at readable size, and the s303, s542-s544 and s545 strips fragments of one line;
  (6) a layout image of the first pages of the six clear copies at 250 px wide has some legible words (a method error: H1
  used 300 px for cipher volumes only); (7) cipher layout thumbnails at 300 px and the crop check at 150 px: groups not
  legible; (8) neighbouring scans fetched but not viewed beyond strips and layout. A12 as written does not cover items 3,
  5 and 6.
- **Order of events** (UTC, 4 Dec 2026; RFC 3161 times from the stamps; #1023 posting times as recorded by the
  coordinator, not opened by the filing agent because GitHub API access was not enabled in its session):

| time | event |
|---|---|
| 00:52:30 | T3+T4 blind copies stamped (38222b5c...) |
| 00:55:24 | V8 gate stamped (a0689582...); alignment starts 00:55:44 |
| 00:57:41 to 00:57:42 | key v8 frozen and stamped (da1f35c4...) |
| 00:59:26 | key v8 hashes posted on #1023 |
| 01:00:35 to 01:02:23 | H2 scans fetched |
| 01:05:33 | H2 packs stamped (5210ca2e...) |
| 01:15:19 | H2 blind copies stamped (faded242...) |
| 01:20:41 to 01:20:44 | MANIFEST_v8_H2 frozen (275c7be2...); measure folder stamped (73b53c7b...) |
| 01:22:17 | manifest hash posted on #1023 |
| 01:25:29 to 01:48:19 | measure.py runs, once each |
| 01:35:42 to 02:00:27 | scorer A runs, once each |
| 02:01:02 | results committed in a local scratch repo; `check.py zablocki1780` result: valid (offline and --online; local git order only) |
| 02:02:09 | results folder stamped (1126cdc0...) |

- The packer's note "ORDER NOT CONFIRMED" was written when the key v8 posting time was given as "about 01:05Z". The
  recorded time, 00:59:26Z, is before the first fetch, so no deviation is recorded.
- Full figures, all other lines and the miss table: `verification/v8_H2/H2_RESULTS_v1.0_4Dec2026.md`. Results stamp
  SHA-256 1126cdc0... (RFC 3161 02:02:09Z). Frozen files keep the working machine's paths, as in H1.

### Held-out test H3 (key v8), 4 Dec 2026 (added 5 Dec 2026)

- Pre-registration: `prereg_v8_H3/PREREG_H3_v8_v1.0_4Dec2026.md` (SHA-256 b6ee3e54..., posted on #1023
  issuecomment-7401931329 at 05:02:32Z), with the header check (`HEADER_CHECK_H3.tsv`, `H3_HEADER_NOTES.md`), its
  freeze and stamps. Thirteen despatches of 1793 with Warsaw clear copies in ZbPop 21: Nos 311, 316, 317, 318, 324, 325,
  328, 334, 337, 338, 339, 340, 344.
- Blind cipher copies: `transcription/blind_H3/`. Inputs frozen in `verification/v8_H3/MANIFEST_v8_H3.sha256` (SHA-256
  6e509323..., 129 files, 12:10:08Z; FreeTSA 12:10:16Z, Sectigo 12:10:17Z); hash posted on #1023
  (issuecomment-7411772934, 12:40:43Z) before the first measurement (13:00:14Z). Measured once, 13:00:14Z to 13:33:41Z
  (`MEASURE_LOG_H3.txt`). Handling rules written before conversion: `H3_INPUT_RULES_v1.0_4Dec2026.md`. Key v8 unchanged.
- Rule (prereg section 6): pass = R >= 65% and rank 1 in all four A14 runs. SPLIT = scorer A and measure.py disagree.
  One row per despatch, never pooled:

| No | date (1793) | R (S+P strict) | A14 ranks | measure.py | verdict |
|---|---|---|---|---|---|
| 311 | 2 Mar | 353/409 = 86.3% | 1/1/1/1 | VALIDATED (0.8677) | VALIDATED |
| 316 | 23 Mar | 513/606 = 84.7% | 1/1/1/1 | VALIDATED (0.7810) | VALIDATED |
| 317 | 26 Mar | 381/477 = 79.9% | 1/1/1/1 | VALIDATED (0.7087) | VALIDATED |
| 318 | 30 Mar | 486/570 = 85.3% | 1/1/1/1 | VALIDATED (0.8388) | VALIDATED |
| 324 | 20 Apr | 910/1034 = 88.0% | 1/1/1/1 | VALIDATED (0.7417) | VALIDATED |
| 325 | 23 Apr | 389/532 = 73.1% | 1/1/1/1 | VALIDATED (0.8574) | VALIDATED |
| 328 | 18 May | 401/477 = 84.1% | 1/1/1/1 | VALIDATED (0.8207) | VALIDATED |
| 334 | 11 Jun | 373/653 = 57.1% | 1/1/1/1 | VALIDATED (0.6551) | **SPLIT** |
| 337 | 2 Jul | 487/583 = 83.5% | 1/1/1/1 | VALIDATED (0.8389) | VALIDATED |
| 338 | 16 Jul | 240/304 = 78.9% | 1/1/1/1 | VALIDATED (0.7148) | VALIDATED |
| 339 | 24 Aug | 558/674 = 82.8% | 1/1/1/1 | VALIDATED (0.8526) | VALIDATED |
| 340 | Aug (day blank) | 363/445 = 81.6% | 1/1/1/1 | VALIDATED (0.6754) | VALIDATED |
| 344 | 15 Oct | 491/578 = 84.9% | 1/1/1/1 | VALIDATED (0.8627) | VALIDATED |

- No 334: the clear copy stops partway, so the later cipher pages have nothing to match; the binding R claim fails and it
  is SPLIT, though it ranks 1 in all four runs.
- Section 7 of the pre-registration: every despatch ranks 1, so System A (key v8) is in use to at least 15 October 1793;
  no change of system is claimed.
- Full figures, other lines (reported, never the claim) and checks: `verification/v8_H3/H3_RESULTS_v1.0_4Dec2026.md`.
  Frozen files keep the working machine's paths, as in H1 and H2. The result was posted on #1023 on 5 Dec 2026.

### Note on H2 No 113 (added 5 Dec 2026)

A person (the contributor) checked the 13 disputed groups of H2 No 113 against the images on 4 Dec 2026, after
measurement: his calls agree with copy A at 12 of 13 places and with the measured copy B at 0 of 13. The figure of record
stays H2's 79.0% (measured once); this is disclosed as a transcription error in the measured copy, not a re-grade.

### 1792 with key v8 (read-bar test, added 5 Dec 2026)

- Inputs frozen (`verification/v8_1792/FREEZE_INPUTS_1792.txt`, SHA-256 1125c076..., posted on #1023 at 03:45:07Z
  on 4 Dec 2026) before any decode; first pass frozen (`FREEZE_FIRST_PASS_1792.txt`, `FIRST_PASS_HASHES.sha256`
  ab2f4d17...); folder stamps in `verification/v8_1792/stamps_r1792/` (manifest fa62f475..., FreeTSA, Sectigo, OTS).
- 39 pieces (37 despatches, the annex to No 249, the slip to No 298), one linted first-pass reading each in
  `verification/v8_1792/readings/` (8 decoys in `readings/decoys/`), all matching FIRST_PASS_HASHES.
- Per-piece table: `verification/v8_1792/results_table.md`; arithmetic and deviations (items 1 to 23):
  `RESULTS_1792 v1.0 4Dec2026.md`, `DEVIATIONS_1792.md`. First-pass read shares 0.746 (No 286) to 0.922 (No 282); none
  reaches 0.950. The shares there were computed before the 169 open C6 groups were treated as holes; treating them as holes
  can only lower a share, so no verdict changes.
- Proposal (contributor's decision): each piece `read in part`, per piece, never pooled. The profile states are left as
  `not read` for the maintainer to rule.
- `UNMARKED_1237_36.tsv` lists the 36 unmarked words found by the second audit of #1237 (34 in the despatches, 2 in the
  annex) with their positions; the 34 are already marked on main (0.771 above).

## The 37 despatches of 1792

No clear copy is known for them: ZbPop 373 ends with No 257 (16 Apr 1792); no 1792 volume of clear copies exists in the
Zbiór Popielów; ZbPop 21 holds 1793-94 only (`record/CLEAR_SEARCH_1792.md`, 3 Dec 2026). Two attached pieces are filed with
them and counted apart: the annex to No 249 and a cipher slip of 8 Dec 1792. Two headers read "298" (8 and 11 Dec 1792)
cannot both be right; they are files 298a and 298b.

Files per piece: transcription (`transcriptions/targets_1792/SOURCES.tsv`), unedited decryption with v6.3 (the one the
reading was made from, `decryptions/V6_3_CITED.tsv`) and with v6.4 (`decryptions/v6_4_frozen/`), reading
`readings/No<n>.fr.md`, translation `readings/No<n>.en.md`, working reading as frozen `readings/working/`.

State: every piece is `decoded, not read`. The independent reading review of 4 Dec 2026 grades all 39 B (sentences build,
holes not scattered) and finds none read; the state has not been moved on the strength of it (CI reading check, PR
#1237, 4 Dec 2026). Read shares below are after the review marks of 4 Dec 2026 (section Review marks). Read share = 1 - holes / cipher words, counted by `research/reading_audit/v10_relabel.py` (measure_text) on the reading
file. Holes: every reader's guess, every T (tentative) value, every value that gives no word, every unvalued or doubtful
group, every supplied letter or word, by words. Clear passages are not transcribed and stand as comments, so the count is
over cipher words only. Opening and closing groups are counted as holes. Clean sentences: `docs/_check_reading.py`.

| piece | date | groups | S/P at v6.4 | cipher words | holes | read share | clean sentences | state |
|---|---|---|---|---|---|---|---|---|
| No 248 | Berlin, 4 Feb 1792 | 989 | 834/904=92.3% | 737 | 142 | 0.807 | 24/74 = 0.324 | `decoded, not read` |
| Annex to No 249 | no date on the sheet; follows No 248 (4 Feb 1792) | 172 | 144/159=90.6% | 143 | 38 | 0.734 | 13/22 = 0.591 | `decoded, not read` |
| No 258 | Berlin, 5 May 1792 | 509 | 433/475=91.2% | 400 | 94 | 0.765 | 14/46 = 0.304 | `decoded, not read` |
| No 259 | Berlin, 26 May 1792 | 838 | 702/778=90.2% | 661 | 141 | 0.787 | 25/70 = 0.357 | `decoded, not read` |
| No 260 | Berlin, 2 Jun 1792 | 1291 | 1100/1190=92.4% | 952 | 190 | 0.800 | 31/87 = 0.356 | `decoded, not read` |
| No 261 | Berlin, 5 Jun 1792 | 413 | 346/383=90.3% | 331 | 74 | 0.776 | 20/42 = 0.476 | `decoded, not read` |
| No 262 | Berlin, 9 Jun 1792 | 698 | 594/652=91.1% | 528 | 127 | 0.759 | 19/59 = 0.322 | `decoded, not read` |
| No 263 | Berlin, 16 Jun 1792 | 1001 | 860/933=92.2% | 786 | 160 | 0.796 | 25/80 = 0.312 | `decoded, not read` |
| No 264 | Berlin, 19 Jun 1792 | 951 | 815/886=92.0% | 718 | 150 | 0.791 | 30/72 = 0.417 | `decoded, not read` |
| No 265 | Berlin, 23 Jun 1792 | 424 | 364/390=93.3% | 335 | 72 | 0.785 | 27/44 = 0.614 | `decoded, not read` |
| No 266 | Berlin, 30 Jun 1792 | 689 | 587/635=92.4% | 487 | 106 | 0.782 | 20/53 = 0.377 | `decoded, not read` |
| No 267 | Berlin, 3 Jul 1792 | 302 | 262/283=92.6% | 234 | 43 | 0.816 | 15/31 = 0.484 | `decoded, not read` |
| No 268 | Berlin, 7 Jul 1792 | 578 | 506/532=95.1% | 422 | 82 | 0.806 | 22/48 = 0.458 | `decoded, not read` |
| No 269 | Berlin, 10 Jul 1792 | 435 | 384/407=94.3% | 313 | 68 | 0.783 | 13/36 = 0.361 | `decoded, not read` |
| No 270 | Berlin, 14 Jul 1792 | 560 | 479/525=91.2% | 441 | 105 | 0.762 | 18/47 = 0.383 | `decoded, not read` |
| No 271 | Berlin, 17 Jul 1792 | 587 | 502/545=92.1% | 448 | 95 | 0.788 | 21/51 = 0.412 | `decoded, not read` |
| No 272 | Berlin, 21 Jul 1792 | 635 | 564/593=95.1% | 487 | 81 | 0.834 | 33/54 = 0.611 | `decoded, not read` |
| No 273 | Berlin, 24 Jul 1792 | 824 | 716/768=93.2% | 623 | 144 | 0.769 | 27/63 = 0.429 | `decoded, not read` |
| No 274 | Berlin, 28 Jul 1792 | 746 | 638/688=92.7% | 597 | 122 | 0.796 | 26/64 = 0.406 | `decoded, not read` |
| No 275 | Berlin, 31 Jul 1792 | 575 | 473/529=89.4% | 439 | 98 | 0.777 | 18/50 = 0.360 | `decoded, not read` |
| No 279 | Berlin, 14 Aug 1792 | 814 | 671/755=88.9% | 634 | 142 | 0.776 | 22/64 = 0.344 | `decoded, not read` |
| No 280 | Berlin, 18 Aug 1792 | 797 | 681/738=92.3% | 605 | 118 | 0.805 | 28/65 = 0.431 | `decoded, not read` |
| No 282 | Berlin, 25 Aug 1792 | 68 | 61/65=93.8% | 52 | 8 | 0.846 | 11/16 = 0.688 | `decoded, not read` |
| No 284 | Berlin, 4 Sep 1792 | 307 | 256/285=89.8% | 238 | 52 | 0.782 | 15/32 = 0.469 | `decoded, not read` |
| No 285 | Berlin, 8 Sep 1792 | 377 | 303/353=85.8% | 309 | 85 | 0.725 | 13/35 = 0.371 | `decoded, not read` |
| No 286 | Berlin, 11 Sep 1792 | 608 | 500/573=87.3% | 453 | 147 | 0.675 | 14/52 = 0.269 | `decoded, not read` |
| No 288 | Berlin, 18 Sep 1792 | 525 | 440/495=88.9% | 385 | 88 | 0.771 | 18/46 = 0.391 | `decoded, not read` |
| No 289 | Berlin, 22 Sep 1792 | 546 | 457/514=88.9% | 438 | 114 | 0.740 | 19/49 = 0.388 | `decoded, not read` |
| No 290 | Berlin, 2 Oct 1792 | 340 | 282/313=90.1% | 251 | 68 | 0.729 | 12/32 = 0.375 | `decoded, not read` |
| No 291 | Berlin, 9 Oct 1792 | 1042 | 885/976=90.7% | 797 | 222 | 0.721 | 27/84 = 0.321 | `decoded, not read` |
| No 292 | Berlin, 13 Oct 1792 | 332 | 268/305=87.9% | 244 | 67 | 0.725 | 13/34 = 0.382 | `decoded, not read` |
| No 293 | Berlin, 23 Oct 1792 | 799 | 669/756=88.5% | 608 | 161 | 0.735 | 25/66 = 0.379 | `decoded, not read` |
| No 294 | Berlin, 3 Nov 1792 | 400 | 326/373=87.4% | 274 | 94 | 0.657 | 16/38 = 0.421 | `decoded, not read` |
| No 296 | Berlin, 24 Nov 1792 | 852 | 735/800=91.9% | 633 | 140 | 0.779 | 23/67 = 0.343 | `decoded, not read` |
| No 297 | Berlin, 4 Dec 1792 | 375 | 324/351=92.3% | 283 | 73 | 0.742 | 17/37 = 0.459 | `decoded, not read` |
| 8 Dec 1792 (file 298a) | Berlin, 8 Dec 1792 | 1007 | 864/941=91.8% | 785 | 176 | 0.776 | 30/82 = 0.366 | `decoded, not read` |
| No 298 (file 298b) | Berlin, 11 Dec 1792 | 508 | 436/475=91.8% | 383 | 87 | 0.773 | 20/47 = 0.426 | `decoded, not read` |
| slip of 8 Dec (file 298slip) | no place, 8 Dec 1792 | 54 | 43/49=87.8% | 40 | 10 | 0.750 | 9/15 = 0.600 | `decoded, not read` |
| No 300 | Berlin, 18 Dec 1792 | 307 | 242/282=85.8% | 242 | 76 | 0.686 | 17/37 = 0.459 | `decoded, not read` |

37 despatches (the annex and the slip left out), after the review marks of 4 Dec 2026 and the second audit's 34 further
marks: words 737 + 400 + 661 + 952 + 331 + 528 + 786 + 718 + 335 + 487 + 234 + 422 + 313 + 441 + 448 + 487 + 623 + 597 +
439 + 634 + 605 + 52 + 238 + 309 + 453 + 385 + 438 + 251 + 797 + 244 + 608 + 274 + 633 + 283 + 785 + 383 + 242 = 17,553;
holes 142 + 94 + 141 + 190 + 74 + 127 + 160 + 150 + 72 + 106 + 43 + 82 + 68 + 105 + 95 + 81 + 144 + 122 + 98 + 142 + 118
+ 8 + 52 + 85 + 147 + 88 + 114 + 68 + 222 + 67 + 161 + 94 + 140 + 73 + 176 + 87 + 76 = 4,012; read share 1 - 4,012 /
17,553 = 0.7714 (0.7734 = 1 - 3,978 / 17,553 before the 34 further marks of the second audit). All 39 pieces: 1 - 4,060
/ 17,736 = 0.7711 (was 1 - 4,024 / 17,736 = 0.7731). Before the marks: 1 - 3,111 / 17,516 = 0.8224 (37) and 1 - 3,138 /
17,699 = 0.8227 (39).

- S/P coverage of word groups at v6.4: 19,559 of 21,446 = 91.2% (the 140 guess-based values count as valued in this
  figure). At v6.3: 19,187 of 21,676 = 88.5% (the v6.3 decoder counted written dashes as groups).
- The readings were made from the v6.3 decryptions. Where v6.4 changed a value (24 S/P codes, `key/v6_4/V6_4_NOTES.md`)
  the reading follows v6.3 or the reader's tagged guess.
- The working readings and the summaries in `profile.json` include the readers' guesses; a summary is a working gist,
  not a reading.

## Review marks (4 Dec 2026)

An independent audit of PR #1237 and a reading review of all 39 pieces (a separate session: Claude Opus 5.5 checked each
reading word by word against the v6.3 decryption it cites, Claude Fable graded the sentences; neither made the readings)
found that the readings changed the decryption without marking it, which README Conventions (16 Nov 2026) forbids.
In the 37 despatches: 836 reading words not given by the decryption (500 supplied endings, 336 other: letters changed,
supplied inside a word, cut from a key value or resting on a T value) and 37 decrypted groups left out. In the two
attached pieces: 19 more words (8 endings). By decision of 4 Dec 2026 every change the review listed is now marked in
`readings/No<n>.fr.md` and counted as a hole: a supplied ending in square brackets (`ordre[s]`), any other change as
`[?word]`, a dropped group put back as `[?code value]`. One convention now runs through all 39 readings (Nos 279 onwards
already bracketed endings; Nos 248 to 275 did not). The list is `readings/REVIEW_MARKS_4Dec2026.tsv` (one row per
change, with the line and position of the first group it rests on), applied by `scripts/mark_review_changes.py`; the
working readings in `readings/working/` stay as frozen. No piece changes state.

- 6 of the 836 listed words were already inside a hole mark in the filed readings (No 262 `[?il n'a pas été]`: 3;
  No 271 `[?pour ce qui]`, No 279 `[?il faut que]`, No 297 `[blanc dans l'original]`: 1 each). They were holes already and
  are not changed, so 830 words were newly marked.
- Of the 500 supplied endings, the review notes 214 that follow a key value written as a stem (`répon-`, `nécess-`).
  They are bracketed and counted as holes like the rest; whether a stem value may be completed without a mark is not
  settled by README Conventions.
- Not counted as changes (the review's own rule, kept here): a final letter giving way to the next group's ending
  (avoit + -ent = avoient), a doubled letter, an elision.
- The English translations are not re-marked; the French file is the one measured.
- Counts, 37 despatches: 3,978 holes in 17,553 cipher words = 3,111 holes before + 830 newly marked words + 37
  dropped groups (3,978); words 17,516 + 37 = 17,553. Read share 1 - 3,978 / 17,553 = 0.7734.
  The review's own figure, 1 - 3,986 / 17,554 = 0.773, counts the 6 words above as new holes and differs on Nos 279 and 291 by
  its own word counter; the figures here are the repository's counter (`v10_relabel.measure_text`).
- **Second audit (4 Dec 2026).** A separate audit session aligned each marked reading letter by letter with its v6.3
  decryption and found 36 more unmarked changes that the review had missed: 34 in the 37 despatches and 2 in the annex
  to No 249. Most are a feminine `e` supplied inside a plural (`arriv- -s` read as `arrivées`) or an ending supplied before
  a word that starts with the same letter (`donn- est` read as `donné est`); three rest on a T value (`il` in the annex,
  `à` in `[?tout] à [?fait]` in Nos 261 and 262). All 36 are now marked the same way (20 endings bracketed, 16 as
  `[?word]`; in the 37 despatches 19 and 15) and listed in `REVIEW_MARKS_4Dec2026.tsv` with a 7th column naming the
  second audit. Per despatch: 258: 1, 260: 1, 261: 3, 262: 2, 263: 1, 264: 1, 265: 2, 266: 2, 267: 2, 268: 2, 269: 1,
  270: 3, 272: 2, 273: 2, 274: 2, 279: 1, 288: 1, 294: 2, 296: 1, 297: 2 (sum 34). Re-measured: 1 - (3,978 + 34) / 17,553
  = 1 - 4,012 / 17,553 = 0.771; the lowest piece, No 294, 1 - 94 / 274 = 0.657 (was 0.664), still over 0.65. No piece
  changes state. "Every change is marked" holds for the changes the two passes listed; a third independent pass has not
  been run. A 35th (No 298a `[?tout] à [?fait]`, a plain `a` after the T value) is probable but cannot be told by the
  alignment, so it is not marked.
- Not marked, the owner's call (second audit S2): 43 places where two or more letters are cut from a key value so that
  it serves as a syllable (`assez ignor- -ation` read as `assignation`, `point son` as `poison`). Marking them would give
  about 1 - 4,055 / 17,553 = 0.769, No 294 about 0.653.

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

## Key v9.6 (released 24 Dec 2026; corrected 26 Dec 2026: key v8 is better)

### Correction, 26 December 2026

- **Key v8 is the better key, for 1789 and for every other year we can check. Key v9.6 stays only as a record.** The mistake is ours.
- Brice Dudout found Warsaw clear copies of sixteen despatches of 1789 and compared key v8 with them (`targets/zablocki1789/verification/clear423/`).
  With his rule and his files, v8 matches 80.1 to 87.2% of the groups and v9.6 72.8 to 80.6%: lower in all sixteen.
- The same holds for our own 25 held-out despatches of June 1790 to October 1793 and for six more of 1792 used to build v8: lower in all
  (sure and probable values).
  With tentative values counted too, v9.6 is lower in 46 of the 47, by at most 22 groups.
- Two changed values do most of the harm among the values: 3018 (*-s* made *-et*) and 485 (*-ni* made *-ne*). The clear copies never
  have *et* or *ne* there, and neither does the evidence column of v9.6. Keys v9.4 and v9.6r carry the same two values. A further loss comes from 22 codes
  moved from S or P to T.
- One row per despatch, the script and its limits: `verification/v9_6_clear/RESULTS.md`. AI-checked; no person has checked this by hand.
- The frozen key files are not changed. No reading, state or share changes: none was made with v9.6.

### As released

- **What it is.** Keys v9 to v9.6 revise key v8 (19 and 20 Dec 2026, Claude Opus 5.5 and Fable 5.2 agents for Malcolm
  McBratney). They were built after the v7/v8 pre-registration, which allowed no further key (section Key v7), so they
  sit outside that protocol and have no held-out test under it. Their own tests are in Zenodo 10.5281/zenodo.25448421.
- **Files** (`key/v9_6/`, its `README.md`): `key_v9_6.tsv` (figure of record), `key_v9_6r.tsv` (reading-led variant) and
  `key_v9_4.tsv` (the key of the fresh test), as frozen on 20 Dec 2026 (10:15:48Z and 05:44:00Z); `key_v9_6_evidence.tsv`,
  one row per code with an evidence summary and a `since_v8` column (`scripts/make_evidence_tsv.py`). Decoder:
  `scripts/decode_v9.py` (no fallback for lettered numbers; 3377 and 3378 take the key's sign).
- **Counts.** v9.6: 2,530 codes, S 402, P 1,001, T 850, N 277. Against v8: 50 codes changed, 19 new, 2,461 as v8
  (2,461 + 50 + 19 = 2,530). v9.4 to v9.6: 17 codes changed (13 + 4). v9.6r: 1 code changed and 3 added.
- **Commitment.** Zenodo v1.0 (20 Dec 2026) gave only the SHA-256 of the three keys, with RFC 3161 tokens from four
  services. The filed files give the same values: 0e6d9dd8...e178 (v9.6), beea9961...f8ff (v9.6r), 8a71fe83...e1d0
  (v9.4); `python3 -I scripts/check_v9_6_hashes.py` prints `result: all match`. The tokens are on Zenodo, not here.
- **Figures** (as published, unchanged). Fresh test of v9.4 on 10 letters of 1790 to January 1792 (Nos 73, 81, 114,
  118, 159, 175, 177, 182, 197, 244): J2, the figure of record, 1,346 / 2,156 = 62.43%, 56 hits short of 65%: **fail**
  against the contributor's own line. J4 alongside 1,866 / 2,778 = 67.17%. Rank 1 of 5,001 random keys at seeds
  20261112 and 7; shuffled ciphertext 28.65% and 26.39% J2. Leave-one-letter-out on 49 training pieces: v9.4 62.49%,
  v9.5 63.23%, v9.6 5,795 / 9,133 = 63.45% (142 hits short), v9.6r 63.19%. v9.6 has had no fresh test of its own.
  J2 and J4 are language-model plausibility scores, not the R rule of the held-out tests above, so the two sets of
  figures are not comparable.
- **Seal.** A separate blind test holds some 1792 material under seal. No decode is filed with this key. The evidence
  columns of the three keys cite no position in Nos 266, 267 or 270 and none in the 11 FRESH2 letters (0 references,
  by script); the key was not run on them for this release.
- **Reuse.** Text CC BY 4.0, scripts MIT. Issue 1023 builds on keys v8 and key B v3; for new work please use v8.
- The 1792 readings and every profile state are unchanged by this release: the 37 stay `decoded, not read`.

## Remaining gaps

Every gap below is open; most have no outside blocker yet, which is why the target is in progress.

- Holes in the 37 readings: 4,012 of 17,553 cipher words after the review marks of 4 Dec 2026 and the second audit (per despatch in the table) - blocker: open-codes; T 929 and N 100 codes at v6.4, the 140 guess-based values, and readers' guesses still to settle.
- Sentence quality and review: 34 of the 37 build fewer than 0.60 clean sentences after the review marks and the second audit's marks; the independent review of 4 Dec 2026 grades all 39 B and none read, and its `reading_review` entries are not yet recorded in `profile.json`, so all 37 stay `decoded, not read` - blocker: open-codes; the holes above.
- 390 doubtful digits in the 1792 transcriptions, and 90 blind-reading differences - blocker: not-attempted; not yet checked on the image. The scans of the training pairs were deleted after their freezes (hashes and URLs in `IMAGES.md`), so they must be fetched again for any check.
- Second transcriptions for 34 of the 37 despatches - blocker: not-attempted; not made.
- The 140 guess-based values in key v6.4 - blocker: open-codes; untested outside six groups of No 301 (all six hit).
- The working readings of the 37 despatches of 1792 (0.771 above) still rest on v6.3 and v6.4 - blocker: not-attempted;
  key v8 was applied to them in the 1792 re-decode of 5 Dec 2026 (first-pass shares 0.746 to 0.922, none at 0.950, see
  section 1792 with key v8), but those readings are not yet merged into the filed ones and the profile states stay `decoded, not read`. Key v8 is the last version the pre-registration allows, so any later key change has no
  held-out test of its own.
- H2: No 243 is SPLIT (measure.py char 0.4403 < 0.50) and No 113 passes measure.py by 0.0042 - blocker: not-attempted;
  by the protocol the verdicts stand as measured. A recount of No 243 without its French part would be descriptive
  only and has not been made.
- H2 exposure: items 3, 5 and 6 of the packer's log (top cipher lines and clear-copy words seen at strip or layout
  size) are not covered by A12 as written - blocker: not-attempted; logged and disclosed, no figure adjusted.
- English translations - blocker: not-attempted; they mark guesses and unvalued groups but not T-valued words; the French file is the one measured.
- Clear copies of 1790 to April 1792 not transcribed (79 unused despatch rows; 38 rows in the barred ranges, kept for a ciphertext-only test) - blocker: not-attempted.
- Text in this code outside the 37 - blocker: not-attempted; ZbPop 13 s377-427: see `targets/zablocki1789` (No 65 has a clear copy); ZbPop 21 for 1793-94 (no despatch inventory); missing numbers 276-278, 281, 283, 287, 295, 299 not located.
- Decoder rules not yet applied - blocker: not-attempted; a lettered group with no key line of its own takes the bare number's value in the frozen decoders (note N3 says it should stay a gap); each value borrowed that way is a supplied value, so a hole, and the rule is to be fixed before any piece is moved to read (audit of PR #1237, S4); 1010 is Potocki as a surname and -cki in the signature (N11).
- Near-miss pass of 6 Dec 2026: the 169 open transcription-comparison groups are not settled on the images (contributor makes no claim on them); Nos 271, 272, 289, 291 and the slip to No 298 did not pass lint v1.1 or the floor; every reader knew key v8, and the decoys show the share scores unbracketed words as read - blocker: not-attempted; images not checked, no reading made with a stricter bracket rule, and the ruling on the class of each piece is the maintainers' (the contributor's proposal is read in part per piece, none read).
- No human check - blocker: not-attempted; no passage has been checked against the images by a person; no blind sign check yet.
- Prior art, Szachno (1937) - blocker: needs-physical-access; he solved 14 keys of the period, not itemised in print; AGAD and the Czartoryski Library were asked on 3 Dec 2026.
- Build scripts in `scripts/frozen/` keep the working paths (prefix shown as `<workdir>/`) - blocker: not-attempted; they run from this folder only after the paths are mapped. The scorer and `scripts/decode.py` run from this folder as filed.

## Escalation

Steps of the writeup skill, section 0a. `[x]` done, `[ ]` open.

- [ ] siblings: Warsaw clear copies of 1790 to April 1792 used for 18 training and 7 held-out despatches up to key v6.4, then 24 (T1+T2, key v7) and 22 (T3+T4, key v8) training pairs and 5 (H1) and 6 (H2) held-out despatches: 18 + 24 + 22 = 64 training, 7 + 5 + 6 = 18 held-out (H1 No 312 is of 1793 and has no Warsaw copy). The "about 79 more unused" count predates T1 to T4 and has not been recounted. The v7/v8 protocol allows no further key version.
- [ ] clear-pages: the clear passages of ZbPop 14 were checked at thumbnail size and are Zabłocki's own prose, not decipherments (RUN_LOG 06:55Z). Still to use: the King's and the cabinet's replies (ZbPop 373 s1-138; ZbPop 21 s253-297 for 1793), which restate what a despatch said and are cribs for names and rare codes.
- [ ] known-keys: cabinet volumes ZbPop 445-454 sampled, 0 of 13 testable entries agree. Szachno's keys asked for, not yet seen.
- [x] print: no edition of the Berlin despatches found (`PRIOR_ART.md`); DECODE, Tomokiyo and Lasry searched.
- [ ] key-rebuild: alphabetical window per gap (the words that fit between neighbouring S values), as grade I proposals. Done: key v7 and key v8 from aligned evidence only (no reader guesses), each frozen and tested once; still open: the alphabetical window; the 37 are decrypted with v8 (re-decode of 5 Dec 2026) but not yet reconciled with the filed readings.
- [ ] retry (near-miss pass, PR #1318, 6 Dec 2026): a second blind multi-reader pass with a decoy per batch and a C5 re-read of batch 3 was run and filed; it does not move any piece to read. Still open: a re-read of Nos 271, 272, 289, 291 and the slip with a reader who brackets every unvalued key word, and the image check of the 169 groups.
- [ ] retry: image check of the 390 doubts; blind second transcription of the other 34. Done: held-out tests of key v7 (H1, six of six pass) and key v8 (H2, five VALIDATED, No 243 SPLIT; H3, twelve VALIDATED, No 334 SPLIT) in the `tools/holdout` format, manifests on #1023 before the runs.

## Credits

- Malcolm McBratney: the project; work by AI agents (Claude Opus 5.5) under his direction. He did not transcribe or read.
- Andrew Aymeloglu: surveyed the ZbPop units online and recorded the scans on catalogue 422-427 (issue #1098, 30 Nov 2026).
  His record is a survey: "Nothing above is a reading."
- The catalogue entries' own pointer to the clear files ZbPop 372/373 (Polish archives sweep, Oct 2026) named the
  plaintext source that made the key recovery possible.
- The independent audit of PR #1237 and reading review of 4 Dec 2026 (a separate AI session for Malcolm McBratney:
  Claude Opus 5.5 and Claude Fable) found the unmarked changes and the method question fixed in the Review marks
  section and the Bottom line.
- Brice Dudout: the Warsaw clear copies of the sixteen despatches of 1789 and the comparison rule, which showed that key v9.6
  is worse than v8 (26 Dec 2026).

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

Line endings (added 4 Dec 2026, audit of PR #1237, M5): the frozen SHA-256 values are of the LF files. On a Git for
Windows checkout with `core.autocrlf=true` (its default) every file is CRLF and `restore_frozen.py` reports MISMATCH for
all 269 restorable files, although nothing was changed. Check on an LF checkout (`git clone -c core.autocrlf=false`, or `git archive` of
the commit). The script now says so: on a MISMATCH file holding CRLF it also reports whether the LF bytes match. Tested
4 Dec 2026 on an LF export of 746e01a0: 269 restore, 1 cannot (`record/RUN_LOG.md`, the note line), output identical to
the script as filed; on the same 270 files turned to CRLF: 269 MISMATCH, each with "with CRLF turned to LF it matches".

## Folder map

- `key/`: KEY.tsv, frozen keys v6.2, v6.3, v6.4 with evidence, earlier keys; `key/v7/` and `key/v8/` (with the v8 gate). `key/v9_6/`: keys v9.4, v9.6, v9.6r as frozen, with the evidence table (released 24 Dec 2026; a record only, use v8).
- `prereg_v7/`: the pre-registration of keys v7 and v8 and of the H1/H2 draw.
- `transcription/`: blind copies for keys v7 and v8 (`blind_T1T2/`, `blind_T3T4/`) and for H1 and H2 (`blind_H1/`,
  `blind_H2/` with briefs and pack notes).
- `verification/`: the H1 test (`tools/holdout` format, manifest `MANIFEST_v7_H1.sha256`); `verification/v8_H2/`: the H2 test; `verification/v9_6_clear/`: keys v8 and v9.6 against clear copies (26 Dec 2026).
- `transcriptions/`: training (glossed pages, pairs), held-out (cipher, clear, blind, adjudication), 1792 targets
  (freezes, blind second), blind comparisons, `DOUBTS_1792.md`.
- `tests/`: every held-out test (inputs, conversion, outputs with controls, manifests), draws, early tests, results table,
  reproducibility rerun. `tests/README.md` maps them.
- `decryptions/`: unedited v6.3 and v6.4 decryptions with their frozen decoders.
- `readings/`: readings and translations in the project convention, working readings as frozen, read shares, the
  review marks list `REVIEW_MARKS_4Dec2026.tsv`.
- `scripts/`: scorer, decoder, reading converter, key-flag and doubt-list scripts, frozen build and working scripts.
- `timestamps/`: every RFC 3161 token and OpenTimestamps proof, `INDEX.tsv`; `v7_H1/` and `v8_H2/` for the v7 and v8 work.
- `record/`: run log, inventories, prior-art and clear-copy searches, scan lists.
- `nearmiss_pass_6Dec2026/`: the near-miss pass of 6 Dec 2026 (PR #1318): declaration, packs, decodes, blind readings, lint, measure, C5 re-read, stamps, scripts; its `README.md` maps it.
- `IMAGES.md`, `PRIOR_ART.md`, `CHANGES_FROM_FROZEN.tsv`.

## Class proposal for the 1792 despatches on the sure-word count (5 Dec 2026, PR #1284, round 11; Claude (AI agent) for Daniel Bourdeau, maintainer review)

Files: `z1792/Z1792_CLASS_PROPOSAL.md`, `z1792/Z1792_SURE_WORD_COUNT.tsv` (Malcolm McBratney with Claude; AI work, no person has checked it). Pre-registered on #1023
(issuecomment-7429435499) before the count. Per piece, never pooled; the 169 open transcription-comparison groups are holes.
- **Count rule** (19 Nov 2026): a word is sure only when the v8 reading gives it with nothing supplied, the filed (v6.3) reading has the same unmarked word, and none
  of its groups is one of the 169 open groups; where the two readings differ the v8 word stands only if the key ledger records a sign-level reason.
- **Result**: sure shares 0.687 (No 294) to 0.922 (No 282); 13,969 of 17,541 cipher words in all (0.796, pooled for information only). Re-added here from the TSV: every row's holes equal
  cipher words minus sure words, and the hole causes sum to the holes. None reaches 0.95, so no piece is read. The pooled figure is 2.3 points above the review-marks figure of
  4 Dec 2026 (0.773, above) because the rule differs (a v8 word stands on a ledger reason); the two are not reconciled word by word here.
- **Class**: the contributor proposes read in part for all 39. Not applied: every `outcome.texts[]` entry stays "decoded, not read" and `outcome.class` stays "not read" until the
  maintainers rule. The independent review of 4 Dec 2026 graded all 39 B (sentences build, holes not scattered) while the PR lists 28 A and 11 B from its own reviewer; the
  two gradings are not reconciled, and the reading check's clean share is 0.23 to 0.66 per piece (none at 0.70), the README's warning that it cannot be the verdict applying.
- **Floor**: the slip to No 298 (37 words, 10 holes) is marked `floor_used = yes` in the TSV; the floor allows 2 holes, so it does not hold. The class is unaffected.
- **Remaining gaps** (also above): the 169 open groups are not settled on the images (blocker: not-attempted); the readings were made by readers who knew key v8, the filed ones from v6.3.
- **Docs**: no page exists (`docs/zablocki1780.html`); `Status: in progress` stays.

## Near-miss pass of 6 Dec 2026 (PR #1318, round 14; Claude (AI agent) for Daniel Bourdeau, maintainer review)

Folder `nearmiss_pass_6Dec2026/` (Malcolm McBratney with AI agents; no person has checked any record or passage). A second,
blind multi-reader pass over the 39 pieces of 1792 with key v8 unchanged, after the 4 Dec first pass (PR #1280). Every stage was frozen
and stamped and posted on #1023 before the next. Reviewed here: scope (new subfolder only, no image, no key file), and every share
recomputed from `score/s6_measure/MEASURE_1792.tsv`: 43 rows, 35 real pieces, 34 at or above 0.65 (0.745 to 0.922), none at 0.95, no
mismatch between a row's share and 1 - (holes + doubtful) / (words + holes). The readers were AI agents; those readings are not blind in the
sense of ignorance of the key (they were given the v8 decode), and they count here as a measurement of the share, not as a reading by a person.
- **Decoys**: R13 0.619, R20 0.468, R09 0.452, R38 0.452, four at 0.000. A meaningless text can score about 0.45 to 0.62 because an
  unbracketed key word is scored as read. So the share is not "percent of the despatch understood", and the real pieces' 0.75 to 0.92 is a
  ceiling on understanding, not a figure of it. We state this wherever the shares are quoted.
- **C5**: batch 3 (Nos 266 to 270) was re-read by a fresh blind reader after decoy R13 reached 0.619: 0.855 to 0.897, decoy 0.000. The first
  figures stay of record, as the contributor declared.
- **Not measured**: Nos 271, 272, 289, 291 failed lint v1.1 (counted as not read); the slip to No 298 measured 0.622 (23 words) and fails the 0.65 line.
- **Pooled figures**: the contributor withdraws the pooled 0.796 (PR #1284, sure-word count) and 0.773 (second audit) as figures of record.
- **Ruling (maintainer's delegate, 6 Dec 2026)**: (1) No piece moves to `read in part`. None reaches the 95% read bar, and eight decoys score
  0.000 to 0.619 on the same counter (a meaningless text can score 0.45 to 0.62), so a share of 0.66 to 0.85 does not show that a piece builds
  coherent sentences; the independent review grades all 39 pieces B. Every `outcome.texts[]` entry stays `decoded, not read` and `outcome.class`
  stays `not read`. (2) The pooled headline is dropped: `outcome.fraction_read` (0.771) is removed from profile.json, the site and any chip
  state the share per piece only (`outcome.texts[].read_share`, 0.657 to 0.846), and say the counter does not separate a reading from a decoy. 0.771,
  0.773 and 0.796 stay in this file as history only. (3) Reopen when a reader brackets every unvalued key word and a decoy scores near 0.
- **Docs**: no page exists (`docs/zablocki1780.html`); `Status: in progress` stays.
