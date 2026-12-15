# Plan: the two Hong (洪) keys tested against each other, 9 Dec 2026 (written before any test below was run)

Written by an AI agent (Claude Opus 5.5) for Andrew Beling's project. This file, the scripts in `scripts/`, the inputs in
`inputs/` and the tool check `plan/t2_plants_toolcheck.txt` are hashed in `plan/MANIFEST.sha256`, and the manifest is
sent to DigiCert's public RFC 3161 service (`plan/MANIFEST.sha256.tsr`) BEFORE tests 1-3 are run and before the image
checks of test 4 are made. Results go to `results/`. Nothing in `inputs/` or `scripts/` changes after the stamp; a
fix would be a new file, named and dated, and reported as made after the stamp.

## The two keys
- **H1** (`inputs/H1_hong_key.tsv`, sha256 70bf8ab2..., 218 codes, frozen 9 Dec 2026 04:50 EST): built only from
  catalogue 7150 (Sheng Xuanhuai's telegram) aligned with its print in 愚齋存稿 卷23. `inputs/key_qinghong1909.tsv` is the
  package's key.tsv (H1 plus four H1r codes, 222).
- **Upstream** (`inputs/upstream_key.tsv`, `inputs/upstream_transcription.txt`): `targets/qing1909t331/` of
  dbourdeau/cyphersolver at commit a8da9d36b357 (main, 10 Dec 2026 01:27 UTC), 104 codes graded C (fixed by a parallel
  text), P (probable from context and code position), U (open). Built from catalogue 7153 and its neighbours.

## What was seen before this plan (disclosed, not blind)
- The orchestrator's code-by-code comparison (`output/qing_hong_compare_2026-12-09/`), made the same day without a
  plan: 35 shared codes, 28 identical, 2 variant pairs (3883 煙/烟, 7071 非/啡), 5 disagreements (0144, 0240, 1026,
  4152, 5893). So the code-level outcome of test 1 is known; its group-level counts and the null are not yet computed.
- The upstream NOTES, reading and grades of 7153; the package's H1 decodes of 7144, 7145, 7148, 7153 (`readings/SUMMARY.txt`).
- While reading the 7150 alignment at the five disputed codes, I looked by eye at the radicals of about twenty
  characters and saw that the alignment looks shifted by one group at 德法亦允行但欲邀 and at 雖未必遽允然辦外交 (0144
  next to 允 in both), that 0676 sits next to upstream 京 0678, 5893 next to 等 5878, 4152 between 玉 4121 and our 理
  4154, and 0240 after 共 0215. Test 2's statistics are computed over all 218 frozen entries and cannot be steered by
  this; its diagnostics for the five codes are not blind and are reported as supporting evidence only.
- No script below has been run on the real inputs. They were run once on scrambled copies of the inputs (digits
  rotated, key values shuffled) as a smoke test, and test 2's tool was run on synthetic plants (below).

## Test 1: does frozen H1 reproduce the upstream reading of 7153? (`scripts/t1_reproduce.py`)
- Over the 118 upstream body groups, each group's upstream value and grade against H1's value for the same code:
  same, declared variant (煙/烟, 非/啡; `scripts/common.py`), differs, or not in H1. Counted by grade C, P, U, by group
  and by distinct code.
- Null: H1's characters permuted over its codes, 1,000 times (seed 20261209).
- **Pass mark:** among the C groups H1 covers, agreement (same or variant) at least 0.90 and above the null maximum.
  P groups: reported (each agreeing P group gains a second, independent source; each differing one is listed). U
  groups: H1's value reported, if any.
- Secondary: the 222-code key.tsv (H1r adds 2328 決 among others; upstream reads 2228 決).
- Transcriptions of 7153: our settled body (readers B and D) aligned group by group with the upstream body; identical,
  ours unsettled, differ, present on one side only. Each difference listed with both keys' values.

## Test 2: does the radical-and-stroke order hold for H1? (`scripts/t2_order.py`)
- Upstream describes the book as one-part, by radical in a sequence of its own, residual strokes rising within a
  radical, common characters in front, rare ones at the end. Neither side has tested this on H1, whose values come
  from 7150 and its print, not from code position.
- Radicals and residual strokes: Unihan kRSUnicode, first value (`inputs/unihan_kRSUnicode.txt`, from the Unihan
  database saved under `sources/raw/qing_opium1909_2026-12-09/tables/`).
- **Statistic A**: share of code-adjacent entries (sorted by code) with the same radical. **Statistic B**: over all
  same-radical pairs with different residual strokes, the share whose code order agrees with the stroke order.
- Null: H1's characters permuted over its codes, 10,000 times (seed 20261209). A shuffled key gives A near 0.02-0.04
  and B near 0.5 on the plants.
- **Pass mark (primary, all 218 H1 entries):** A and B both above the null maximum, and B >= 0.75. Otherwise a miss.
- Secondary (no pass mark): H1 codes from 0100 up (outside the front section); upstream C codes alone; H1 and upstream
  C together.
- Tool check before the freeze (`python3 scripts/t2_order.py plants`, `plan/t2_plants_toolcheck.txt`): 20 synthetic
  books on H1's codes (random characters, random radical sequence, rising strokes, a 15-entry front section, 10% of
  entries swapped) all pass; the same 20 shuffled all fail.
- Diagnostics: H1 entries out of place (both code neighbours share a radical the entry lacks), with their overlap with
  the 12 DOUBTFUL entries of the package; and the entries bracketing each of the five disputed codes.

## Test 3: do the upstream codes H1 lacks raise the share of 7144, 7145 and 7148, and do they then read? (`scripts/t3_extend.py`)
- Keys: E_C = H1 + upstream C codes not in H1; E = H1 + upstream C and P codes not in H1. Upstream U values are not
  used. On the five codes in both keys H1's frozen value is kept.
- Input: our settled transcriptions; body after 3163; unsettled groups count as undecoded.
- Measures: decoded share with H1, E_C, E. New pairs: adjacent decoded pairs under E with at least one added code; a hit
  is a bigram of the reference set frozen for the H1 test (Sheng's print, the 267 clear copy, the taotai's telegram,
  Duanfang's item 121).
- Null: the added values permuted among the added codes, H1 fixed, 1,000 times (seed 20261209).
- **Pass mark (pooled over 7144, 7145, 7148):** hits above the null 99th percentile and at least 3 hits; undecided if
  fewer than 10 new pairs. 7153 is shown for reference only (the upstream key was built on it).
- **Reading (by me, after the numbers):** a telegram is "read in part" only if its strict share (groups given by H1 or by
  upstream C values; upstream P values count as holes, as the repo's strict count requires) is at least 60%, and the
  decode builds sentences I can paraphrase; the repo's own tier needs 80% overall. Otherwise it stays "decoded, not
  read". Fluent-looking fragments with no sentence are a negative.

## Test 4: the five disagreements settled at the source (0144, 0240, 1026, 4152, 5893)
For each code:
- **Our side:** every occurrence in 7150 (settled transcription); its digits checked on the facsimile, enlarged, no
  overlay (vol. 7 part 04 pp. 44-46, part 05 pp. 1-2); the printed character at the aligned place; the alignment checked
  locally (the codes within three groups each side must match the print one for one, allowing an omitted or added
  character). Our value stands at a place only if the digits are confirmed and the local alignment is one for one.
- **Upstream side:** the phrase in item 139 (p. 3846), item 143 (pp. 3849-3852) or the docket that fixes the value
  (grade C), or the context and code position (grade P), read on the facsimile.
- **Verdict rule:** ours if our side holds and upstream rests on context and position only; upstream if our side fails
  (a misread or an alignment shift) and the upstream phrase holds; open if both hold or neither does (a one-part code
  cannot give one code two characters, so both holding means an error somewhere, named with what would settle it).
  Code order (test 2 bracketing) is supporting evidence and never decides alone.
- **One helper** (a separate AI agent, Claude Opus) reads from the images, blind to both keys: the digits at the 7150
  cells of these codes and three neighbours each side (cells given by position only), item 139 in full, and the item
  143 lines on Brent and 慰勞. Its reading is compared with ours after it reports.
- Further H1 entries found wrong in the course of tests 2 and 4 are listed as proposed corrections, labelled as made
  after the test; no new key is built or tested here.

## Order of work
1. Hash and stamp this plan, the scripts, the inputs and the plant check. 2. Run tests 1-3 once each, then a second
time from a clean copy to show they reproduce. 3. Test 4 image checks and the helper. 4. Rebuild the contribution on
upstream main; run the repo's checks with and without it.
