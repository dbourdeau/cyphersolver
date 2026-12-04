# H2 results: Zabłocki key v8 held-out test (Nos 239, 243, 246, 113, 125, 196), v1.0 4Dec2026

Made by an AI agent on 4 Dec 2026 (Brisbane). No person has checked it. Nothing has been pushed or posted. PRIVATE until filed.
Protocol: PROTOCOL_v7_prereg.md (MANIFEST_v7_prereg.sha256 d5513523...). Inputs: MANIFEST_v8_H2.sha256
275c7be234cdfd41457c46d06305b47803512c8516931739d56c3ca80acc92f7 (frozen 2026-12-04T01:20:41Z, folder RFC 3161 01:20:44Z),
hash posted on #1023: https://github.com/dbourdeau/cyphersolver/issues/1023#issuecomment-7397749633 (about 01:22Z, per the coordinator).
Handling rules fixed before any score: H2_INPUT_RULES_v1.0_4Dec2026.md (SHA-256 c4a1333f...).
Key v8 is the last key version the protocol allows. This report builds and proposes no new key.

## Bottom line

**All six H2 despatches pass the binding claim** (R >= 65% and rank 1 of 5,001 in all four A14 runs).
**measure.py says NOT VALIDATED for No 243** (char 0.4403, below the 0.50 threshold), so **No 243 is SPLIT**, not passed.
The other five are VALIDATED on both lines. Each despatch is judged on its own. Nothing is pooled.
No 113 is the thinnest measure.py pass (0.5445 against a bar of 0.5403). Nos 113 and 125 have the lowest R (79.0%, 78.9%).

## Binding table (one row per despatch, never pooled)

| No  | scorer A R (S+P strict) | A14 key shuffle s20261112 / s7 | A14 cipher shuffle s20261112 / s7 | measure.py char (best control; bar) | measure.py verdict | binding R claim | verdict |
|-----|-------------------------|--------------------------------|-----------------------------------|-------------------------------------|--------------------|-----------------|---------|
| 239 | 176 / 195 = 90.3%       | 1 of 5001 / 1 of 5001          | 1 of 5001 / 1 of 5001             | 0.7867 (0.3433; 0.5933)             | VALIDATED          | PASS            | VALIDATED |
| 243 | 393 / 451 = 87.1%       | 1 / 1                          | 1 / 1                             | 0.4403 (0.1845; 0.50)               | NOT VALIDATED      | PASS            | **SPLIT** |
| 246 | 1441 / 1574 = 91.5%     | 1 / 1                          | 1 / 1                             | 0.8617 (0.1941; 0.50)               | VALIDATED          | PASS            | VALIDATED |
| 113 | 139 / 176 = 79.0%       | 1 / 1                          | 1 / 1                             | 0.5445 (0.2903; 0.5403)             | VALIDATED          | PASS            | VALIDATED |
| 125 | 385 / 488 = 78.9%       | 1 / 1                          | 1 / 1                             | 0.8065 (0.2403; 0.50)               | VALIDATED          | PASS            | VALIDATED |
| 196 | 381 / 441 = 86.4%       | 1 / 1                          | 1 / 1                             | 0.8717 (0.2657; 0.5157)             | VALIDATED          | PASS            | VALIDATED |

Verdict rule (protocol section 5): VALIDATED = binding claim met and measure.py VALIDATED; SPLIT = the two disagree;
FAILED = both fail. No despatch is FAILED.

**Arithmetic.** R = hits / scored groups. The A8 marks are counted only and are not scored.
- 176/195 = 0.9026
- 393/451 = 0.8714
- 1441/1574 = 0.9155
- 139/176 = 0.7898
- 385/488 = 0.7889
- 381/441 = 0.8639

**Scored groups.** Scored groups = all groups minus the A8 marks (all-group counts equal CONVERT_LOG.txt "scorer groups"):
- No 239: 212 - 17 = 195
- No 243: 482 - 31 = 451
- No 246: 1706 - 132 = 1574
- No 113: 194 - 18 = 176
- No 125: 527 - 39 = 488
- No 196: 467 - 26 = 441

**A14 ranks.** Rank 1 means no shuffle scored at or above the real key. All 24 runs (6 despatches x 4 runs, 5,000 shuffles each)
give rank 1 on both the K and the R figure. Highest shuffle R in any run, per despatch: 239 0.3436; 243 0.3548; 246 0.2719;
113 0.3636; 125 0.2746; 196 0.2812 (all cipher shuffles).

**measure.py.** All six runs show 0 of 1,000 controls at or above the real score (p = 0.001). Bar = max(0.50, best control + 0.25):
- 239: 0.3433 + 0.25 = 0.5933; 0.7867 >= 0.5933
- 243: 0.1845 + 0.25 = 0.4345 < 0.50, bar 0.50; 0.4403 < 0.50 -> NOT VALIDATED
- 246: 0.1941 + 0.25 = 0.4441, bar 0.50; 0.8617 >= 0.50
- 113: 0.2903 + 0.25 = 0.5403; 0.5445 >= 0.5403 (margin 0.0042)
- 125: 0.2403 + 0.25 = 0.4903, bar 0.50; 0.8065 >= 0.50
- 196: 0.2657 + 0.25 = 0.5157; 0.8717 >= 0.5157

| No  | z     | groups | coverage |
|-----|-------|--------|----------|
| 239 | 12.78 | 212    | 0.9623   |
| 243 | 14.30 | 482    | 0.9212   |
| 246 | 29.38 | 1706   | 0.9613   |
| 113 | 8.75  | 194    | 0.8608   |
| 125 | 15.33 | 527    | 0.8899   |
| 196 | 19.89 | 467    | 0.9379   |

## No 243: why it is split (flagged before scoring; not compensated)

H2-2 fixed, before any score, that the No 243 reference is the whole numbered-despatch clear copy, including the clear French
that the cipher copy carries in clear after s305L12 (rest of s305L and all of s305R) and summarises only in '#' lines. Those
reference letters have nothing decoded against them, so they lower the char score. H2-2 named No 243 (with No 113) as the
despatch where this loss is largest. Scorer A agrees: its clear-coverage column (ccov) for No 243 is 42.3%, against 74% to 84%
for Nos 239, 246, 125, 196. The key side is strong (R 87.1%, S+P precision 95.2%, z 14.3, 0/1000 controls). By the protocol,
the despatch is still reported as SPLIT, not as passed. No recount without the clear passage was made.

## All other lines (reported, not the claim)

| No  | R with A12 lines removed | R, short values out | S+P+T hit rate | S+P precision | K (A15) | A7 S+P precision, short out (shuffle max) |
|-----|--------------------------|---------------------|----------------|---------------|---------|--------------------------------------------|
| 239 | 149/165 = 90.3%          | 104/119 = 87.4%     | 177/195 = 90.8%   | 176/187 = 94.1%   | shown | 0.9369 (0.1216) |
| 243 | 363/421 = 86.2%          | 205/258 = 79.5%     | 401/451 = 88.9%   | 393/413 = 95.2%   | shown | 0.9318 (0.1275) |
| 246 | 1343/1468 = 91.5%        | 876/986 = 88.8%     | 1457/1574 = 92.6% | 1441/1510 = 95.4% | shown | 0.9501 (0.0985) |
| 113 | no A12 spec (H2-3): = R  | 66/100 = 66.0%      | 141/176 = 80.1%   | 139/150 = 92.7%   | shown | 0.8919 (0.1157) |
| 125 | 359/457 = 78.6%          | 215/305 = 70.5%     | 396/488 = 81.1%   | 385/431 = 89.3%   | shown | 0.8669 (0.1085) |
| 196 | 357/413 = 86.4%          | 218/271 = 80.4%     | 384/441 = 87.1%   | 381/412 = 92.5%   | shown | 0.9008 (0.0959) |

- **A10.** No wavy-underlined group occurs in the six H2 cipher copies (H2-5; scorer A reports wavy 0 for all six), so the with/without lines are identical.
- **A9+A11 second line.** It is in each scorer A report (`scorerA_No<N>/No<N>_report.txt`) and changes no verdict.
- **Doubts (A13, no value).** Unsure groups per scorer A: 239 3; 243 2; 246 4; 113 11; 125 16; 196 3.

**Miss table.** Classes of MISS_TABLE.md, using classify() from zab_p1/scripts/miss_table.py unchanged on the headline ledgers
(MISS_TABLE_H2.tsv, scripts/miss_h2.py = miss_h1.py with the H2 paths, key and numbers). In each row, hits plus the misses add up to the scored groups.

| No  | hit  | doubt | unseen bare | unseen lettered (base in key / base unseen) | T right | T wrong | wrong P | wrong S | null/mark | total scored |
|-----|------|-------|-------------|---------------------------------------------|---------|---------|---------|---------|-----------|--------------|
| 239 | 176  | 3     | 0           | 0 / 0                                       | 1       | 0       | 7       | 4       | 4         | 195          |
| 243 | 393  | 2     | 8           | 8 / 1                                       | 9       | 3       | 8       | 12      | 7         | 451          |
| 246 | 1441 | 4     | 11          | 11 / 0                                      | 18      | 12      | 27      | 42      | 8         | 1574         |
| 113 | 139  | 11    | 5           | 2 / 0                                       | 2       | 4       | 6       | 5       | 2         | 176          |
| 125 | 385  | 16    | 8           | 4 / 1                                       | 11      | 8       | 21      | 25      | 9         | 488          |
| 196 | 381  | 3     | 4           | 3 / 0                                       | 3       | 8       | 14      | 17      | 8         | 441          |

Sum checks: 239: 176+3+0+0+0+1+0+7+4+4 = 195. 243: 393+2+8+8+1+9+3+8+12+7 = 451. 246: 1441+4+11+11+0+18+12+27+42+8 = 1574.
113: 139+11+5+2+0+2+4+6+5+2 = 176. 125: 385+16+8+4+1+11+8+21+25+9 = 488. 196: 381+3+4+3+0+3+8+14+17+8 = 441.

**Miss summary by cause class (V8_GATE grouping; per despatch, not pooled).** "Fixable by more pairs" = unseen bare, unseen
lettered (both), T right, T wrong, wrong P (MISS_TABLE.md v1.0). "Not fixable that way" = doubt, wrong S, null/mark.

| No  | misses = scored - hits | fixable-by-pairs | not fixable that way |
|-----|------------------------|------------------|----------------------|
| 239 | 195 - 176 = 19         | 0+0+0+1+0+7 = 8   | 3+4+4 = 11   |
| 243 | 451 - 393 = 58         | 8+8+1+9+3+8 = 37  | 2+12+7 = 21  |
| 246 | 1574 - 1441 = 133      | 11+11+0+18+12+27 = 79 | 4+42+8 = 54 |
| 113 | 176 - 139 = 37         | 5+2+0+2+4+6 = 19  | 11+5+2 = 18  |
| 125 | 488 - 385 = 103        | 8+4+1+11+8+21 = 53 | 16+25+9 = 50 |
| 196 | 441 - 381 = 60         | 4+3+0+3+8+14 = 32 | 3+17+8 = 28  |

This is descriptive only. Key v8 is the last version the protocol allows (cap: v7, v8). No key v9 is built or proposed.

## Flags (fixed by H2-1 to H2-6 before scoring; not compensated)

- **No 243:** char loss from the clear French on s305L/R kept in the reference (above). The second, unnumbered letter on s534 was cut by H2-1 (cut_clear.py).
- **No 113:** the 6-line clear French opening paragraph on s107R stays in the reference with nothing decoded against it (H2-2); this lowers the char score (0.5445, ccov 52.5%). No A12 spec (s620 blank), so the A12 line equals R. Highest doubt share in H2 (11 of 176).
- **No 239 and No 246:** the clear passages the cipher copies carry in braces / whole lines stay in the reference (H2-2). Lowers char only.
- **No 246:** H2-6: to_holdout.py v1.0 cut clear line s544R09 at ' #' (scribe's currency sign), so '; mais que je ne' (4 words) is lost from clear and reference. Can only lower No 246 figures.
- **No 125:** interlinear 's124R12i 35?' kept where placed (H2-5); doubtful, so no value either way.
- **A12 limit:** on the double-page scans s532, s542, s543, s544 only the left page's first two lines are removed. Item 6 of the exposure log (heading-scan thumbnails at 250 px) is not covered by A12 as written.
- **Order question (open, from H2_PACK_NOTES.md):** the H2 fetches (2026-12-04T01:00:35Z to 01:02:23Z) may predate the posting of the key v8 hash on #1023 (stated "about 01:05Z"); the key was frozen and RFC 3161 stamped at 00:57:42Z, before the first fetch. Not checked here (see below). If the post is later than 01:00:35Z, it is a protocol deviation to record.

## Order of events and checks

| Time (UTC)            | Event |
|-----------------------|-------|
| 2026-12-04T00:57:42Z  | Key v8 frozen and RFC 3161 stamped |
| (about 01:05Z, stated)| Key v8 freeze hash posted on #1023 (not checked here) |
| 01:00:35Z to 01:02:23Z | H2 fetches |
| 01:15:19Z             | H2 blind copies stamped (manifest faded242...) |
| 01:20:27Z             | Conversion (convert_h2.sh), rules file hashed |
| 01:20:41Z             | MANIFEST_v8_H2 frozen |
| 01:20:44Z             | Measure folder stamped with RFC 3161 |
| (about 01:22Z, stated)| Manifest hash posted on #1023 by the coordinator (issuecomment-7397749633) |
| 01:25:22Z             | Scratch repo commit 022a1d2 holds the frozen files; freeze.py verify: all files match |
| 01:25:29Z to 01:48:19Z | measure.py runs (results record the issue comment URL; no remote branch) |
| 01:35:42Z to 02:00:27Z | Scorer A runs |
| 02:01:02Z             | Results committed locally (commit 476de7c) |
| 02:01:02Z             | check.py offline and --online |

- Before any run: all 66 files in MANIFEST_v8_H2.sha256 matched (sha256sum -c, 66 OK, 0 mismatch); the manifest's own SHA-256 is 275c7be2... as posted; freeze.py verify in the scratch repo printed "all files match".
- tools/holdout seeded by `git archive 64a0ad9f3`; measure.py, freeze.py, gitstate.py, check.py SHA-256 equal those in the pre-registration.
- Each measure.py and scorer A run was made once, with exit 0 and no rerun. No mechanical fix was needed.
- `check.py zablocki1780` printed `result: valid` both offline and with `--online`. As in H1, it validated through LOCAL git ancestry (scratch repo, never pushed). It did NOT check the issue comment.
- The comment could not be read here: `gh api` and unauthenticated REST were refused (GitHub API access not enabled for this session), and a web fetch needed an approval that nobody answered.
- **To do before filing:** confirm that the #1023 comment carries 275c7be2... and was posted before 01:25:29Z; settle the key v8 posting time against the 01:00:35Z first fetch; then rerun `check.py --online` in the real checkout once the results are committed there.
- Scratch repo: /home/claude/zab_h2_repo, a local `git init` seeded with tools/holdout from 64a0ad9f3. Not a clone of upstream; never pushed.
- A copy of everything is in /home/claude/zab_p1/h2/results/verification/.
- SCORER_A_LOG_H2.txt keeps each run's full stdout (H1's log kept only the head of each report); the reports themselves are identical in form.

## Files (results/verification/)

| Kind | Files |
|------|-------|
| measure.py results | RESULT_v8_H2_No<N>.json |
| scorer A outputs (`scorerA_No<N>/`) | report.txt, figures.json, controls.json, ledger.tsv |
| Run logs | MEASURE_LOG_H2.txt, SCORER_A_LOG_H2.txt |
| Miss table | MISS_TABLE_H2.tsv, scripts/miss_h2.py |
| Scorer A run script | scripts/run_scorerA_h2.sh |
| Check log | ../CHECK_LOG_H2.txt |
| Git history of the scratch repo | ../SCRATCH_REPO_GITLOG.txt |
