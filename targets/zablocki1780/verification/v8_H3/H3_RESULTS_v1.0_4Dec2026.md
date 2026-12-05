AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.

# H3 results: Zabłocki key v8 held-out test, 13 Berlin despatches of March to October 1793, v1.0 4Dec2026

Made by the PC session (McBLawAlliedPC) on 4 December 2026. Nothing has been pushed, posted or emailed by the PC.
Pre-registration: PREREG_H3_v8_v1.0_4Dec2026.md (sha256 b6ee3e54..., #1023 issuecomment-7401931329, 05:02:32Z).
Inputs: MANIFEST_v8_H3.sha256 6e509323ecf07e57eca0696207a05a41349317b2e1cfbd553c0b8241a3e29aac (129 files, frozen
2026-12-04T12:10:08Z; folder RFC 3161 FreeTSA 12:10:16Z, Sectigo 12:10:17Z). Hash posted on #1023 by Malcolm:
https://github.com/dbourdeau/cyphersolver/issues/1023#issuecomment-7411772934, created 2026-12-04T12:40:43Z (read
back through the GitHub API at 12:59Z; body carries the full hash; saved as COMMENT_7411772934.json). Input rules:
H3_INPUT_RULES_v1.0_4Dec2026.md (sha256 67ed2940..., written 12:08:44Z, before conversion).
Measured once, 13:00:14Z to 13:33:41Z (MEASURE_LOG_H3.txt). No re-run, no re-copy. Key v8 is unchanged; this report
builds no new key.

## Bottom line

- **12 of 13 despatches are VALIDATED on both lines**: R >= 65% and rank 1 of 5,001 in all four A14 runs, and
  measure.py VALIDATED.
- **No 334 (11 June 1793) is SPLIT.** Its R is 373 / 653 = 57.1%, under the 65% line, so the binding claim fails.
  measure.py says VALIDATED (char 0.6551 against a bar of 0.50). It still ranks 1 of 5,001 in all four A14 runs.
- **Every despatch ranks 1 of 5,001 in all 52 A14 runs** (13 x 4), and 0 of 1,000 measure.py controls reach the real
  score in any of the 13 runs.
- **Section 7:** System A (key v8) runs to at least 15 October 1793 (No 344). No despatch fails rank 1, so no change of
  system is claimed.

## Binding table (one row per despatch, never pooled)

| No  | date (1793) | scorer A R (S+P strict) | A14 ranks (key s20261112 / cipher s20261112 / key s7 / cipher s7) | measure.py char (best control; bar) | measure.py | binding R claim | verdict |
|-----|-------------|-------------------------|------------------|----------------------------|---------------|------|-----------|
| 311 | 2 Mar       | 353 / 409 = 86.3%       | 1 / 1 / 1 / 1    | 0.8677 (0.2815; 0.5315)    | VALIDATED     | PASS | VALIDATED |
| 316 | 23 Mar      | 513 / 606 = 84.7%       | 1 / 1 / 1 / 1    | 0.7810 (0.2494; 0.50)      | VALIDATED     | PASS | VALIDATED |
| 317 | 26 Mar      | 381 / 477 = 79.9%       | 1 / 1 / 1 / 1    | 0.7087 (0.2504; 0.5004)    | VALIDATED     | PASS | VALIDATED |
| 318 | 30 Mar      | 486 / 570 = 85.3%       | 1 / 1 / 1 / 1    | 0.8388 (0.2554; 0.5054)    | VALIDATED     | PASS | VALIDATED |
| 324 | 20 Apr      | 910 / 1034 = 88.0%      | 1 / 1 / 1 / 1    | 0.7417 (0.2218; 0.50)      | VALIDATED     | PASS | VALIDATED |
| 325 | 23 Apr      | 389 / 532 = 73.1%       | 1 / 1 / 1 / 1    | 0.8574 (0.2448; 0.50)      | VALIDATED     | PASS | VALIDATED |
| 328 | 18 May      | 401 / 477 = 84.1%       | 1 / 1 / 1 / 1    | 0.8207 (0.2520; 0.5020)    | VALIDATED     | PASS | VALIDATED |
| 334 | 11 Jun      | 373 / 653 = 57.1%       | 1 / 1 / 1 / 1    | 0.6551 (0.1869; 0.50)      | VALIDATED     | FAIL | **SPLIT** |
| 337 | 2 Jul       | 487 / 583 = 83.5%       | 1 / 1 / 1 / 1    | 0.8389 (0.2569; 0.5069)    | VALIDATED     | PASS | VALIDATED |
| 338 | 16 Jul      | 240 / 304 = 78.9%       | 1 / 1 / 1 / 1    | 0.7148 (0.2852; 0.5352)    | VALIDATED     | PASS | VALIDATED |
| 339 | 24 Aug      | 558 / 674 = 82.8%       | 1 / 1 / 1 / 1    | 0.8526 (0.2438; 0.50)      | VALIDATED     | PASS | VALIDATED |
| 340 | Aug (day blank) | 363 / 445 = 81.6%   | 1 / 1 / 1 / 1    | 0.6754 (0.2814; 0.5314)    | VALIDATED     | PASS | VALIDATED |
| 344 | 15 Oct      | 491 / 578 = 84.9%       | 1 / 1 / 1 / 1    | 0.8627 (0.2446; 0.50)      | VALIDATED     | PASS | VALIDATED |

Rule (prereg section 6): pass = R >= 65% AND rank 1 in all four A14 runs. SPLIT = scorer A's pass and measure.py's
verdict disagree. measure.py VALIDATED = score >= 0.50 and >= best control + 0.25. Dates are from HEADER_CHECK_H3.tsv.
Rank 1 holds on both the K and the R figure in every run.

**Scored groups** = all groups minus A8 marks (all-group counts equal CONVERT_LOG.txt "scorer groups"):
311 438-29=409; 316 645-39=606; 317 505-28=477; 318 607-37=570; 324 1080-46=1034; 325 561-29=532; 328 507-30=477;
334 696-43=653; 337 630-47=583; 338 319-15=304; 339 721-47=674; 340 474-29=445; 344 626-48=578.

**measure.py bars** = max(0.50, best control + 0.25): 311 0.5315; 316 0.4994 -> 0.50; 317 0.5004; 318 0.5054;
324 0.4718 -> 0.50; 325 0.4948 -> 0.50; 328 0.5020; 334 0.4369 -> 0.50; 337 0.5069; 338 0.5352; 339 0.4938 -> 0.50;
340 0.5314; 344 0.4946 -> 0.50. Every score clears its bar. p = 0.001 in all 13 (0 of 1,000 controls at or above).

## Other lines (protocol section 4; reported, never the claim)

| No  | R strict | R, A12 lines removed | R, short values out (A6) | S+P+T R | precision (S+P) | K (A7) | A7 shuffle max | highest A14 shuffle R | unsure (A13) | measure.py coverage | z |
|-----|-------|------------------------|-------|-------|-------|--------|--------|--------|----|--------|-------|
| 311 | 86.3% | 338/391 = 86.5%        | 81.4% | 87.5% | 93.4% | 0.9366 | 0.0946 | 0.2934 | 13 | 0.9292 | 18.92 |
| 316 | 84.7% | 462/543 = 85.1%        | 77.5% | 85.8% | 94.3% | 0.9340 | 0.1055 | 0.2888 | 27 | 0.9039 | 16.82 |
| 317 | 79.9% | 349/438 = 79.7%        | 70.9% | 81.3% | 90.9% | 0.8706 | 0.1000 | 0.2830 | 12 | 0.8851 | 14.17 |
| 318 | 85.3% | 448/526 = 85.2%        | 79.0% | 87.0% | 92.2% | 0.9033 | 0.0909 | 0.2807 | 14 | 0.9292 | 17.55 |
| 324 | 88.0% | 862/982 = 87.8%        | 83.9% | 89.4% | 95.4% | 0.9615 | 0.1104 | 0.2940 | 26 | 0.9250 | 18.39 |
| 325 | 73.1% | 367/500 = 73.4%        | 69.1% | 74.1% | 80.4% | 0.8158 | 0.0923 | 0.2782 | 21 | 0.9127 | 22.42 |
| 328 | 84.1% | 379/453 = 83.7%        | 74.7% | 86.4% | 93.9% | 0.9178 | 0.1037 | 0.2851 | 16 | 0.9014 | 14.82 |
| 334 | 57.1% | 352/623 = 56.5%        | 51.5% | 58.2% | 61.9% | 0.5896 (not shown) | 0.0778 | 0.2404 | 20 | 0.9282 | 18.94 |
| 337 | 83.5% | 450/541 = 83.2%        | 78.9% | 85.6% | 93.5% | 0.9479 | 0.1097 | 0.2676 | 18 | 0.8984 | 18.33 |
| 338 | 78.9% | 218/277 = 78.7%        | 71.7% | 79.9% | 91.2% | 0.9133 | 0.1082 | 0.2928 | 22 | 0.8683 | 13.02 |
| 339 | 82.8% | 511/609 = 83.9%        | 76.9% | 84.7% | 92.1% | 0.9091 | 0.1085 | 0.2567 | 23 | 0.9043 | 21.10 |
| 340 | 81.6% | 321/389 = 82.5%        | 73.5% | 83.2% | 92.6% | 0.9099 | 0.1156 | 0.3011 | 32 | 0.8861 | 12.88 |
| 344 | 84.9% | 464/545 = 85.1%        | 77.4% | 86.9% | 95.2% | 0.9410 | 0.0926 | 0.2837 | 20 | 0.8994 | 20.03 |

Source: scorerA_No<N>/No<N>_report.txt and _figures.json; RESULT_v8_H3_No<N>.json. All figures in H3_TABLE.tsv.
H3-7 gap: none in any despatch (H3_INPUT_RULES). K "not shown" for No 334: precision 0.5896 is under A7's 0.80 line.

## No 334: where the misses are (diagnostic only, not part of any figure)

The No 334 ledger (headline line, S = hit, E = valued but not matched) by cipher page:

| cipher page | hits | valued, not matched | no S/P value | hit rate |
|-------------|------|---------------------|--------------|----------|
| s133R | 215 | 21  | 21 | 83.7% |
| s134L | 157 | 116 | 19 | 53.8% |
| s134R | 1   | 93  | 10 | 1.0%  |

The clear copy of No 334 is one of the three partial copies named under H3-9: it ends at the foot of s133L on a
catchword ("The text runs on past this image", copyist's note), with no further leaf in the series. The cipher copy
runs on to the signature on s134R, and s134L holds a postscript after a gap (cipher copyist's page note). The cipher
groups past the end of the clear copy have nothing to match, which is consistent with the near-zero rate on s134R and
the drop on s134L. Under H3-9 and H2-2 the reference is the clear copy as written, with no matching against the cipher,
so the binding figure stands at 57.1% and No 334 stays SPLIT. This paragraph explains the number; it does not change it.

Nos 318 and 325 are also partial clear copies under H3-9 and pass. No 325's R (73.1%) is the lowest of the passes.

## Section 7: System A after March 1793

- Every H3 despatch ranks 1 of 5,001 in all four A14 runs. No despatch is "key v8 does not fit at D".
- PASS at D (System A in use at D): 2 Mar, 23 Mar, 26 Mar, 30 Mar, 20 Apr, 23 Apr, 18 May, 2 Jul, 16 Jul, 24 Aug,
  August (No 340, day blank) and 15 Oct 1793. No 334 (11 Jun) is SPLIT, not PASS, and also not a rank failure.
- **System A runs to at least 15 October 1793** (No 344, the latest PASS).
- **No change of system is claimed.** The section 7 test for a change needs every despatch after some D1 to fail rank
  1; none does.

## Checks and limits

- **check.py --online could not run on the PC.** gh is not installed, and repo2lf is not a git checkout, so check.py
  stops before checking. The check used here is `freeze.py verify MANIFEST_v8_H3.sha256`: "all files match", before and
  after the run. The cloud session will run check.py --online when it files the PR (Malcolm, 4 Dec 2026).
- **measure.py's git gate** ran in a local scratch repo, C:\cb\h3\mrepo (commit 2a2db077..., no remote, not pushed).
  The gate passed on the issue comment URL: every RESULT file records manifest_commit_on_remote [] and the
  issue_comment URL. SCRATCH_REPO_GITLOG.txt holds the log.
- **Miss table not produced.** The MISS_TABLE classes come from zab_p1/scripts/miss_table.py (as miss_h2.py used),
  which is not on the PC. The ledgers are in scorerA_No<N>/ for the cloud session to classify.
- **Char losses (H2-2, H3-10).** Nos 316, 317, 318, 324, 325, 338 and 340 carry clear passages in the reference with
  no cipher behind them. Their char scores are lower for it. All still pass.
- **Exposure (H3-12).** Clear lines seen on heading pages (No 324 s100R, No 325 on the s101R strip, No 340 s159R) are
  not covered by A12; reported, not compensated. On the pages A12 does cover, removing the glimpsed lines moves R by at
  most 1.1 points for any despatch (No 339, up from 82.8% to 83.9%).
- **Platform step W1.** CRLF to LF on the converter outputs (H3_INPUT_RULES W1). No other byte changed.
- **Copies are model copies.** All 26 blind copies were made by key-naive Claude copyists. No person checked any group.
  The No 113 check earlier today found a copyist tendency to add a digit at some three-against-four-digit places
  (DEVIATIONS_H3 item 11); no H3 copy was changed for it.
- The checks were done with AI tools and no person checked each record by hand.

## Files (this folder)

H3_INPUT_RULES_v1.0_4Dec2026.md; RULES_WRITTEN.txt; CONVERT_LOG.txt; FREEZE_COMMAND.txt; FREEZE_STDOUT.txt;
MANIFEST_v8_H3.sha256; PROTOCOL_v8_H3_No<N>.json (13); RESULT_v8_H3_No<N>.json (13); scorerA_No<N>/ (13);
MEASURE_LOG_H3.txt; H3_TABLE.tsv; COMMENT_7411772934.json; SCRATCH_REPO_GITLOG.txt; scripts/ (convert_h3.sh, run_h3.sh,
and the unchanged scripts); src/ (the 26 copies, cut log and cut clear files); stamps/.
