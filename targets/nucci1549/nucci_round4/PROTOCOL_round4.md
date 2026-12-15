# Nucci figure cipher, round 4: Brice Dudout's proposed values tested on held-out text (protocol written 29 Nov 2026, 10:55 EST, before any transcription or reading of 401 cc. 177-178 by us)

Written by Claude Opus 5.5 (AI agent) at Andrew Beling's request ("Yes, test locally", 29 Nov 2026). No person has checked it. Local only; nothing is posted.

## What is tested
On PR #1070 (29 Nov 2026, 08:43 UTC) Brice Dudout tested our frozen round-3 table (`../nucci_round3/table_r3_frozen.json`, SHA-256 9ea1976a...) on ASF Mediceo del Principato 401 c. 177r, figure lines 1-16, against the decipherment on c. 178r. After his score he proposed new values. They were not tested. He said that lines 17 to the end of 177r, and 177v, are untouched by him.

Round-4 table (`table_r4.json`) = round-3 table unchanged, plus only these proposals, taken word for word from his comment:
- `4^ 0` (pair) = non. It overrides `4^` = che followed by `0` = p.
- `6^ 5` (pair) = S. M.ta C. (Sua Maestà Cesarea). It overrides `6^` = title followed by `5` = per.
- `2^` = Imb.re (Imbasciatore), a word sign.
- `16^` = franzesi, a word sign.
- `82^` = i.
Not adopted: his doubt about lone `5` (not settled by him); his "otobuono" point (a transcription matter, not a value).

Our side had not transcribed, decoded or read any part of 401 cc. 177-178 before this protocol. I (the orchestrator) have read Brice's comment, including his quoted decodes from his lines 2, 4, 6 and 13, and nothing else about these pages.

## Who does what
- Helpers A and B (Claude Opus, blind, independent): transcribe every figure line of 177r and 177v. They never open 178r or 178v, and are not told the proposals or what the text says.
- Reader R (Claude Opus): reads the clear decipherment on 178r and 178v. R never opens 177r or 177v, any transcription, or any table.
- Orchestrator (me): settles A against B where they differ, by looking at the 177 images only. Before the freeze I do not open 178 and do not decode any figure line.

## Held-out split, fixed now
- Our line numbers: L01 is the first figure line under the address or heading of 177r. The 177v lines go on as V01, V02 ...
- **Build/seen part, not scored:** 177r L01-L16 (the part Brice used).
- **Held-out part, scored:** 177r L17 to the end, plus every figure line of 177v.
- If our line count of 177r differs from Brice's, the split still stays at our L17. All of his proposals come from his lines 2-13, so an offset of a line or two cannot put their source inside the held-out part.
- If 177r has fewer than 20 figure lines and 177v has none, the held-out part is too small (under about 150 symbols). I then report "not tested" and score nothing.

## Reference and split of the reference, mechanical
- Reference = R's reading of 178r(+178v), normalised as in round 3 (`nucci_lib.slip_units`: brackets removed with their contents kept, j>i, v>u, y>i, k>c, letters only; V.S. and S. Ex. as title units; che/per as units).
- Word-sign expansions used to score (fixed now): NON>non, IMB>imbasciatore, FRANZESI>franzesi, SMC>suamaestacesarea, together with round 3's CHE>che, PER>per, VS>vs, SEX>sex.
- Split: the round-3 table decodes 177r L01-L16 (not held out). That decode is aligned by edit distance to the whole reference with free end gaps (scoring as below). The reference position where its alignment ends, minus a 60-letter margin, is the start of the held-out reference. The script does this; I do not look at that decode before the run.

## Score, controls and rules (run once, `scripts/r4_test.py`)
- S, as in rounds 2-3: decode to letters ('?' never matches), align to the held-out reference by edit distance with free end gaps on the reference side, S = matched letters / decoded letters.
- Controls: 1,000 tables made by shuffling the round-4 table's single-symbol values among its symbols (seed 20261129). The pair rules are kept.
- **Rule 1 (round-4 table), fixed now:** S(r4) >= 0.70 and S(r4) above the maximum of the 1,000 controls. Both are needed. Also reported, not in the rule: Brice's stricter rule (S >= 0.85 and S >= best control + 0.30); S of the unchanged round-3 table on the same lines and the same reference, with its own 1,000 controls; and S(r4) - S(r3).
- **Rule 2 (each proposal), fixed now:** every occurrence in the held-out part of each proposed sign is located. After aligning the round-4 decode to the reference with traceback, the reference letters aligned to that sign's expansion are taken. It is a **hit** if their edit distance to the expansion is at most one third of the expansion's length, rounded down (for `82^` = i: the aligned letter must be i). Verdict per proposal: **supported** if hits >= 2 and hits > half of the occurrences; **contradicted** if occurrences >= 2 and hits = 0; otherwise **not settled** (this includes no occurrence at all, which is reported as "not met").
- Also reported, not in any rule: S of the round-3 table on L01-L16 against the whole reference, as a check of Brice's 0.821.

## Freeze
After the settled transcription and R's reading exist, and before any decode: a manifest of SHA-256 hashes (this protocol, the briefs, the table, the scripts, A, B and the settled transcription, R's reading, the round-3 table and libraries). Only its hash goes to FreeTSA. The .tsq and .tsr are kept beside it. Then `r4_test.py` runs once, and its output is saved unedited. Whatever the result, nothing in the table, the transcription or the reading is changed afterwards for the score. Corrections seen afterwards are listed separately, as post-hoc.
