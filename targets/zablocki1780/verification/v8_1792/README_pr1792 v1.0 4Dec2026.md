AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.

# 1792 PR-ready folder, v1.0 4Dec2026

**What this is.** A copy of the Round 2 1792 read-bar outputs, laid out so the cloud session can open the PR from it. All files are copied byte for byte from `PC2\r1792\`. Nothing is recomputed here.

**Filing state (Malcolm's decision, per the Round 3 plan).** File 1792 as read in part, per piece, with the 169 open C6 groups treated as holes. The figures in RESULTS_1792 and results_table were computed before that decision. Treating the 169 as holes is for the PR to apply. No verdict can change, because no piece reaches the 0.950 bar now and extra holes only lower a share.

## Contents

| File | What it is |
|---|---|
| RESULTS_1792 v1.0 4Dec2026.md | the result, with per-piece arithmetic |
| results_table.md | one row a piece: words, holes, share, C8 grade, C6 agreement, verdict |
| DEVIATIONS_1792.md | items 1 to 23 |
| FREEZE_INPUTS_1792.txt | the input freeze (SHA-256 1125c0763f44173c8fc237cf6711aed18ac5050dbbda86e1b80216e29829a476, posted on #1023 at 03:45:07Z) |
| POST_1023_INPUTS.txt | the record of that post |
| FREEZE_FIRST_PASS_1792.txt | the first-pass freeze |
| FIRST_PASS_HASHES.sha256 | the hashes it freezes (SHA-256 ab2f4d17ec24bafd8a1392eea6cc9c1ceb0a296505d696fd12ef5b30bac576e6) |
| stamps_r1792\ | the r1792 folder manifest (fa62f475f5c9b1bf0994dd5a577691e74227aba6e173bc1990c24af663eed637) with its FreeTSA and Sectigo replies and the OTS proof (upgraded to Bitcoin on 4 December 2026) |
| readings\No<piece>_R<nn>.txt | the 39 linted first-pass readings, one a piece (37 despatches, the annex to No 249 and the slip to No 298). All 39 match FIRST_PASS_HASHES (`record/linted/READING_R<nn>.md`) |
| readings\decoys\ | the 8 decoy readings, which match the same list |
| UNMARKED_1237_36.tsv | the 36 unmarked words still in the #1237 readings (head 746e01a0fc), with file line, column, nearest scan marker and word number after it |
| words36.py | the script that found those positions, from the audit's alignment output |

## The 36 unmarked #1237 words

Source: PR1237 Audit2 v1.0 4Dec2026, finding S1. There are 34 in the 37 despatches and 2 in the annex. Every one was located in the PR head readings: 36 of 36 found, none missing. Marking all 34 would move the 37-despatch share to 1 - (3,978 + 34) / 17,553 = 1 - 4,012 / 17,553 = 0.771, against 0.773 filed.

The checks were done with AI tools and no person checked each record by hand.
