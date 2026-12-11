# H1 results: Zabłocki key v7 held-out test (Nos 240, 241, 312, 123, 178, 183), v1.0 4Dec2026

Made by an AI agent on 4 Dec 2026 (Brisbane). No person has checked it. Nothing has been pushed or posted. PRIVATE until filed.
Protocol: PROTOCOL_v7_prereg.md (MANIFEST_v7_prereg.sha256 d5513523...). Inputs: MANIFEST_v7_H1.sha256
7c4fc6727ffa6e660227500a3544ef0ee1418a192eb1cc9b35e39d257c129312 (frozen 2026-12-03T23:36:29Z, folder RFC 3161 23:36:35Z),
hash posted on #1023: https://github.com/dbourdeau/cyphersolver/issues/1023#issuecomment-7395819789 .
Handling rules fixed before any score: H1_INPUT_RULES_v1.0_4Dec2026.md (SHA-256 5bd2ef4f...).

## Bottom line

**All six H1 despatches pass the binding claim** (R >= 65% and rank 1 of 5,001 in all four A14 runs). measure.py says
VALIDATED for all six too, so no despatch is split. Each despatch is judged on its own. Nothing is pooled.
No 312 (1793, ZbPop 21) is the weak one: R 68.2%, precision 75.1%, K not shown, and R with short values left out is 63.8%.

## Binding table (one row per despatch, never pooled)

| No  | scorer A R (S+P strict) | A14 key shuffle s20261112 / s7 | A14 cipher shuffle s20261112 / s7 | measure.py char (best control; bar) | measure.py verdict | binding verdict |
|-----|-------------------------|--------------------------------|-----------------------------------|-------------------------------------|--------------------|-----------------|
| 240 | 867 / 965 = 89.8%       | 1 of 5001 / 1 of 5001          | 1 of 5001 / 1 of 5001             | 0.7786 (0.2238; 0.50)               | VALIDATED          | PASS            |
| 241 | 458 / 521 = 87.9%       | 1 / 1                          | 1 / 1                             | 0.6956 (0.2466; 0.50)               | VALIDATED          | PASS            |
| 312 | 341 / 500 = 68.2%       | 1 / 1                          | 1 / 1                             | 0.8026 (0.2414; 0.50)               | VALIDATED          | PASS            |
| 123 | 635 / 724 = 87.7%       | 1 / 1                          | 1 / 1                             | 0.7999 (0.2341; 0.50)               | VALIDATED          | PASS            |
| 178 | 759 / 909 = 83.5%       | 1 / 1                          | 1 / 1                             | 0.8643 (0.2219; 0.50)               | VALIDATED          | PASS            |
| 183 | 446 / 535 = 83.4%       | 1 / 1                          | 1 / 1                             | 0.5184 (0.2186; 0.50)               | VALIDATED          | PASS            |

**Arithmetic.** R = hits / scored groups. The A8 marks are counted only and are not scored.
- 867/965 = 0.8984
- 458/521 = 0.8791
- 341/500 = 0.6820
- 635/724 = 0.8771
- 759/909 = 0.8350
- 446/535 = 0.8336

**Scored groups.** Scored groups = all groups minus the A8 marks:
- No 240: 1056 - 91 = 965
- No 241: 573 - 52 = 521
- No 312: 540 - 40 = 500
- No 123: 779 - 55 = 724
- No 178: 963 - 54 = 909
- No 183: 582 - 47 = 535

**A14 ranks.** Rank 1 means no shuffle scored at or above the real key. All 24 runs (6 despatches x 4 runs) give rank 1 on both the K and the R figure.

**measure.py.** All six runs show 0 of 1,000 controls at or above the real score (p = 0.001).

| No  | z     | groups | coverage |
|-----|-------|--------|----------|
| 240 | 21.15 | 1056   | 0.9527   |
| 241 | 14.60 | 573    | 0.9372   |
| 312 | 18.68 | 540    | 0.9167   |
| 123 | 21.99 | 779    | 0.9320   |
| 178 | 21.04 | 963    | 0.9180   |
| 183 | 13.68 | 582    | 0.9003   |

The bar was 0.50 throughout: in every despatch the best control + 0.25 stayed below 0.50.

## All other lines (reported, not the claim)

| No  | R with A12 lines removed | R, short values out | S+P+T hit rate | S+P precision | K (A15) | A7 S+P precision, short out (shuffle max) |
|-----|--------------------------|---------------------|----------------|---------------|---------|--------------------------------------------|
| 240 | 824/907 = 90.8%          | 514/595 = 86.4%     | 884/965 = 91.6% | 867/916 = 94.7% | shown     | 0.9414 (0.1111) |
| 241 | 433/494 = 87.6%          | 269/323 = 83.3%     | 464/521 = 89.1% | 458/487 = 94.0% | shown     | 0.9308 (0.1090) |
| 312 | 325/478 = 68.0%          | 180/282 = 63.8%     | 348/500 = 69.6% | 341/454 = 75.1% | not shown | 0.7627 (0.0932): below the 0.80 line |
| 123 | 607/694 = 87.5%          | 369/450 = 82.0%     | 653/724 = 90.2% | 635/670 = 94.8% | shown     | 0.9318 (0.1002) |
| 178 | 708/851 = 83.2%          | 425/558 = 76.2%     | 773/909 = 85.0% | 759/830 = 91.5% | shown     | 0.8873 (0.0958) |
| 183 | 417/500 = 83.4%          | 216/301 = 71.8%     | 454/535 = 84.9% | 446/478 = 93.3% | shown     | 0.8852 (0.1411) |

- **A10.** No 123 has one wavy-underlined group. With it left out, R = 634/723 = 87.7%. No other H1 despatch has a wavy group.
- **A9+A11 second line.** It is in each scorer A report (`scorerA_No<N>/No<N>_report.txt`) and changes no verdict.

**Miss table.** These are the classes of MISS_TABLE.md, using classify() from zab_p1/scripts/miss_table.py unchanged on the headline ledgers (MISS_TABLE_H1.tsv). In each row, hits plus the misses add up to the scored groups.

| No  | hit | doubt | unseen bare | unseen lettered (base in key / base unseen) | T right | T wrong | wrong P | wrong S | null/mark | total scored |
|-----|-----|-------|-------------|---------------------------------------------|---------|---------|---------|---------|-----------|--------------|
| 240 | 867 | 4     | 5           | 4 / 0                                       | 17      | 12      | 12      | 37      | 7         | 965          |
| 241 | 458 | 5     | 6           | 5 / 0                                       | 6       | 10      | 12      | 17      | 2         | 521          |
| 312 | 341 | 6     | 10          | 8 / 2                                       | 7       | 12      | 39      | 74      | 1         | 500          |
| 123 | 635 | 10    | 10          | 7 / 0                                       | 18      | 5       | 10      | 25      | 4         | 724          |
| 178 | 759 | 16    | 13          | 10 / 5                                      | 15      | 16      | 38      | 33      | 4         | 909          |
| 183 | 446 | 21    | 7           | 4 / 2                                       | 9       | 8       | 15      | 17      | 6         | 535          |

Sum check for No 312: 341 + 6 + 10 + 8 + 2 + 7 + 12 + 39 + 74 + 1 = 500.

## Flags (fixed by H1-2 and H1-3 before scoring; not compensated)

- **No 241 and No 123:** the cipher copy stops at the end of the images given, but the char reference holds the whole clear copy. This lowers the char score only. R is not affected, because unmatched clear text does not enter R.
- **No 312:** the clear sheet stops at a catchword. Cipher groups past that point stay in the strict denominator as misses. This lowers R. The 74 wrong-S and 39 wrong-P groups have not been examined, so how much of the No 312 miss count comes from this cut is not known.
- **No 183:** the clear copy carries a long clear-only passage after the cipher (s218L19 to s218R). This is the most likely reason for its low char score (0.5184). R is not affected.
- **A12 limit:** on double-page scans the right page's top lines stay in the stream. No 178's heading-page glimpse is not removed. Both limits are written in H1-3.

## Order of events and checks

| Time (UTC)            | Event |
|-----------------------|-------|
| 2026-12-03T23:11:08Z  | Key v7 freeze posted on #1023 |
| 23:15:24Z             | First H1 fetch |
| 23:29:23Z             | H1 blind copies stamped (manifest c3fa3ffb...) |
| 23:36:04Z             | Rules file written and hashed |
| 23:36:29Z             | MANIFEST_v7_H1 frozen |
| 23:36:35Z             | Measure folder stamped with RFC 3161 |
| (no time recorded)    | Manifest hash posted on #1023 by the coordinator (issuecomment-7395819789) |
| 23:39:24Z             | Scratch repo commit f00fa9f holds the frozen files |
| 23:44:33Z to 23:54:45Z | measure.py runs (results record the issue comment URL; no remote branch) |
| 23:49:44Z to 2026-12-04T00:06:03Z | Scorer A runs |
| 00:06:36Z             | Results committed locally (commit f4aae16) |

- Each measure.py and scorer A run was made once, with exit 0 and no rerun. No mechanical fix was needed.
- `check.py zablocki1780` printed `result: valid` both offline and with `--online`. But it validated through LOCAL git ancestry, because the repo is a scratch repo and the commits were never pushed. It did NOT check the issue comment.
- The comment could not be read here:
  - `gh api` was refused, because GitHub API access for the repo is not enabled in this session.
  - A web fetch of the comment needed an approval that nobody answered.
- **To do before filing:** confirm that the #1023 comment carries 7c4fc672... and was posted before the scorer A and measure.py times above. Then rerun `check.py --online` in the real checkout once the results are committed there.
- Scratch repo: /home/claude/zab_h1_repo, a local `git init` seeded with tools/holdout from 64a0ad9f3. It is not a clone of upstream and has never been pushed.
- A copy of everything is in /home/claude/zab_p1/h1/results/verification/.

## Files (results/verification/)

| Kind | Files |
|------|-------|
| measure.py results | RESULT_v7_H1_No<N>.json |
| scorer A outputs (`scorerA_No<N>/`) | report.txt, figures.json, controls.json, ledger.tsv |
| Run logs | MEASURE_LOG_H1.txt, SCORER_A_LOG_H1.txt |
| Miss table | MISS_TABLE_H1.tsv, scripts/miss_h1.py |
| Scorer A run script | scripts/run_scorerA_h1.sh |
| Check log | ../CHECK_LOG_H1.txt |
| Git history of the scratch repo | ../SCRATCH_REPO_GITLOG.txt |
