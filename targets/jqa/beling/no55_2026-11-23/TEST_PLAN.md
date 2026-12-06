# Test plan: the State Department code sheet against the clerk's decipherment of John Quincy Adams's No. 55 (22 June 1811), then the half line Ford left out

Written Monday 23 November 2026 from about 00:31 Eastern (the clock labels in this file are my own; the file's modification time and the checksum file written before the run are the record of order) by an AI agent (Claude Opus 5.5, the session running this task). No person has checked it. Script: `scripts/run_test.py`; its sha256 and this file's are recorded in `SHA256_before_run.txt` before the run.

## What the planner had seen before writing this

Said plainly, because it is not blind:
- Upstream `targets/jqa` (commit 05f3d890, fetched 23 Nov 00:05 Eastern): `codes_ford_B.txt` with that repository's transcription of frame 0103 (both blocks), Ford 4:113-116, and the lead 990 vetting note.
- The frames 0100-0106 themselves, at preview size; on frame 0104 left I saw that the code ends with nine lines and that line 8 has an underlined group 229.
- The clerk's decyphered copy, frames 0101 right to 0102 ("Mr. Adams's No. 55. June 22. 1811. Decyphered"), which upstream does not mention. At the place Ford prints "[one-half line of cipher not deciphered]" the clerk wrote, above his own partial words "pued by hos po do rs", the figures 229.520. 792. 198 (or 178). 1148. 854. 1497. So the clerk did attempt the half line; Ford left it out.
- I have NOT looked up any number of this despatch in the key sheet, and have not read transcriptions A or B beyond the helpers' summaries. Reader C's reading of line 8 (made blind at 00:23-00:25) I have seen.

## Question

Is the key sheet (`targets/morris1813/beling/key/codebook_M97_13_transcription.csv` upstream, columns `code_number` and `reading`, file sha256 `2ece5836416fc5ff3565c7b0ad13bddcfe2102a09e8af7e9732bf07dcca4d00c`, National Archives microfilm M97 roll 13 frames 1056-1057, used unchanged) good enough, number by number, on this despatch, to be applied unchanged to the half line?

## Data

- Transcriptions A and B (`trans_A/transcription_A.txt`, `trans_B/transcription_B.txt`), made blind by two helper agents from crops of frames 0103 and 0104 left, 00:26-00:31 Eastern. (A first pair, made 00:13-00:21, was lost when a shared scratch folder was emptied by another process before anyone read the files; only their summaries survive. These are fresh runs by new helpers.)
- The clerk's text: `clerk/clerk_block1.txt`, `clerk/clerk_block2.txt` (my transcription of frame 0102; words cut by the edge supplied from Ford and bracketed).

Token rules (fixed): a token with `?` or `/` is doubtful (all alternatives are candidates in the alignment, the first is the reading); `x`, `[?]`, `GAP` are holes; `—` is ignored; marks `^ + _` are stripped. A token of letters is a plain word Adams wrote; it is aligned as a word whose reading is itself and is never scored.

A number is SCORED only if the two transcriptions (aligned with difflib, per manuscript line) give the same number in the same place and neither marks it doubtful.

Letters: lower case, letters only, `j` as `i`, `v` as `u`. A sheet reading with a bracketed alternative (e.g. `stru[c/t?]`) yields each variant. An empty or `[blank]` reading cannot agree.

## Part 1 (the verdict): block 2, the passage round the half line

Numbers: frame 0103 block 2 (two lines) then frame 0104 left lines 1-9, against `clerk_block2.txt`. A hole is placed at the end of each 0104 left line (the gutter).

The target: the run of numbers on 0104 left line 8 that the clerk copied in figures, located in each transcription as the first group read 229 on that line and the six tokens after it (seven groups). They are removed from the number stream and replaced by a segment break; the clerk's GAP is a segment break. They are never scored. (If a transcription does not have 229 on line 8, the target is located from the other one at the same position, and this is reported.)

Alignment within each segment: monotone, maximising the count of matched numbers, a number matching when one of its readings equals the clerk's letters at the current position; bounded skipping: after a matched number at most 2 clerk letters may be passed over; an unmatched number may pass over at most 14; a hole at most 30. Leading and trailing clerk letters of a segment may be skipped freely.

Score = agreeing scored numbers / scored numbers, on base A and base B (each transcription's own readings, scored set as above).

## Part 2 (supporting, reported but not part of the verdict): block 1

Frame 0103 block 1 against `clerk_block1.txt`, same rule (no gutter holes; this page has none).

## Pass mark

Part 1: PASS if base A and base B both reach 0.85 and base A exceeds the largest control score, and the control tolerance holds. Between the control and 0.85: MISS, reported as a miss; then the half line is decoded for the record only and labelled unvalidated. Fewer than 60 scored numbers in part 1: NOT ENOUGH DATA for part 1, and the verdict is taken on parts 1 and 2 pooled with the same mark.

## Controls

The sheet's readings shuffled among its numbers, 1,000 shuffles, seed 20261123, scored on base A with the same rule, for each part. Tolerance: the largest control may not exceed 0.40; above that the part is INCONCLUSIVE.

## After the run

- One run: `python3 -I scripts/run_test.py`, output saved as `TEST_RESULT.txt`.
- Then, once, `scripts/decode_gap.py` decodes the seven target groups from A, B and reader C (`trans_C/transcription_C.txt`) with the sheet unchanged; every group shown with its reading; a disputed group shown with all readings.
- The reading: a word with any supplied letter is a hole; supplied words are bracketed and counted. Under the repository's short-text rule a text under 40 cipher words with at most 2 holes is "read".
- Whether it joins "to be ... independent of her and of the Porte" into a sentence is reported, and Ford's page is quoted for how he prints the place.

## Amendment before the run (00:34 Eastern; no reading of the key sheet opened)

- The alignment was rewritten for speed (sliding-window form of the same rule; same skip limits). The script was checked on a synthetic key (1,600 random strings of 1-4 common letters, seed 1; no real reading used): part 1 0.230 / 0.215, its own shuffled controls up to 0.370; part 2 0.244 / 0.252, controls up to 0.359 (`pilot_synthetic_key.txt`). Both under the 0.40 tolerance, so the skip limits stand. The pilot also confirms 135 scored numbers in part 1 (above the 60 floor) and 234 in part 2, and that the target located in both transcriptions is the run from 229 on 0104L line 8 (A: 229 520?/020 792 198 1148 257?/254 1497; B: 229 520 792 198?/190 1148 857?/851 1497).
- Scoring maximises the count of all matched numbers in the alignment and then counts the scored ones among them (as in the plan for Nos. 85 and 74).
