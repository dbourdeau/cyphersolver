# NAP-CMP-23 RESULT v1.0, 24 Dec 2026 (Brisbane), P-CIPHER, Naples letters BL Add MS 20620 (DECODE R8108 to R8145)

INTERNAL. Nothing sent, filed or published. No key value and no decoded text in this file.

## Bottom line

1. [measured] The blind second readers agree with our frozen first transcriptions on 34,514 of 35,952 aligned figure columns, 96.00% over 35 records. That total is not the headline; every record is in the table below.
2. [measured] One record is under the 90% line and is flagged for a person's look: R8138, 1048/1171 = 89.50%. 36 of its columns are the hand's open a-shaped sign, which the blind reader kept as "a" and we read as 2; if a = 2 it is 1084/1171 = 92.57%. R8111 is just over the line at 1297/1441 = 90.01% (67 figures only in ours).
3. [measured] Decoded once with the frozen key of each record's figure of record, the blind transcription gives in-key figures within 6 points of ours on every held-out record (range -5.9 to +5.5). It is 3 or more points higher than ours on 3 of 30 held-out records (R8109, R8110, R8111: +3.2 to +5.5) and 3 or more points lower on 5 (R8127, R8129, R8135, R8136, R8139: -3.0 to -5.9).
4. [measured] Controls on the blind decode: for all 35 records the true key ranks 1 of 5,001 against 5,000 class-preserving key shuffles at seed 20261112 and again at seed 7. None of the 350,000 shuffles reached the true score (best shuffle -3.18; lowest blind true score -2.89).
5. [derived] The training letters (R8112, R8142 to R8145) lose much more read sense on the blind decode (vocab-word down 16.6 to 27.5 points on R8143 to R8145). This is expected, because the key was built on our reading of those letters and S2_01 carries training emendations. It does not test the key.

## Inputs and checks (before use)

1. [measured] BLIND_N2 v1.0 (R8108 to R8125, 18 records) SHA-256 97eca7d1...873204e; BLIND_N3 v1.0 (17 records) c511906e...c7b9a60. Both equal their own stamp manifests.
2. [measured] pkg/naples1745: all 817 files pass `sha256sum -c` against its stamp manifest ea3a6732...2536ede; its 4 RFC 3161 tokens verify. The three key JSON hashes equal the hash commitment in KEY_WITHHELD.md s.2. Each script checks the hashes again before loading a key.
3. BLIND_N1 (R8090 to R8107) is still running and is left out. R8130, R8137 and R8140 are not in BLIND_N3 (compared earlier in S2_BLINDCMP).
4. [measured] Parser check: every blind line's figure count equals the reader's own count except one. R8109 P line 16: 33 parsed against the reader's 31. The difference is two "a[?]" marks that the N2 reader's count left out. Reported, not changed.

## Per record (steps 1 and 3)

Columns: compared = all aligned figure columns; agree includes [a|b] matches, with their number in brackets; only = only in ours / only in blind; unread/a = UNREAD / A_SIGN columns (neither agreement nor disagreement); verdicts = our slip / blind slip / can't tell (step 2); first pass = our figure of record (per-unit S, hand-judged, ledger); in-key and vocab-word = mechanical read figures, ours / blind, same code; ranks = rank of the true key on the blind decode at seeds 20261112 and 7.

| record | compared | agree ([a\|b]) | differ | only ours / blind | unread/a | verdicts | agreement | first pass S | in-key % | vocab-word % | ranks |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R8108 | 1227 | 1168 (2) | 19 | 28 / 12 | 0/0 | 10/9/40 | **95.19%** | 79.0% | 80.4 / 80.0 | 35.7 / 31.5 | 1, 1 |
| R8109 | 644 | 604 (1) | 17 | 17 / 4 | 1/1 | 10/2/26 | **93.79%** | 73.6% | 74.7 / 78.0 | 18.8 / 24.8 | 1, 1 |
| R8110 | 1225 | 1162 (1) | 12 | 43 / 7 | 1/0 | 6/4/52 | **94.86%** | 73.0% | 73.8 / 78.3 | 24.9 / 29.9 | 1, 1 |
| R8111 | 1441 | 1297 (1) | 32 | 67 / 25 | 20/0 | 9/9/106 | **90.01%** | 67.1% | 69.9 / 75.4 | 15.4 / 15.9 | 1, 1 |
| R8112 | 868 | 864 (0) | 4 | 0 / 0 | 0/0 | 0/0/4 | **99.54%** | training (none) | 98.3 / 98.0 | 54.4 / 54.2 | 1, 1 |
| R8113 | 683 | 641 (0) | 12 | 16 / 14 | 0/0 | 5/3/34 | **93.85%** | 76.8% | 97.4 / 97.7 | 48.9 / 51.9 | 1, 1 |
| R8114 | 871 | 843 (3) | 15 | 8 / 2 | 3/0 | 3/4/18 | **96.79%** | 83.4% | 96.4 / 95.5 | 53.2 / 49.3 | 1, 1 |
| R8115 | 649 | 620 (0) | 9 | 9 / 11 | 0/0 | 0/9/20 | **95.53%** | 86.0% | 94.0 / 94.0 | 53.6 / 43.4 | 1, 1 |
| R8116 | 679 | 660 (1) | 11 | 4 / 4 | 0/0 | 3/3/13 | **97.20%** | 90.8% | 97.8 / 97.8 | 70.3 / 72.2 | 1, 1 |
| R8117 | 874 | 837 (0) | 13 | 12 / 11 | 1/0 | 7/10/19 | **95.77%** | 88.4% | 94.5 / 93.9 | 51.7 / 51.2 | 1, 1 |
| R8118 | 557 | 532 (0) | 11 | 5 / 8 | 1/0 | 1/4/19 | **95.51%** | 83.8% | 95.2 / 94.2 | 43.0 / 39.1 | 1, 1 |
| R8119 | 1996 | 1899 (0) | 27 | 55 / 13 | 2/0 | 8/6/81 | **95.14%** | 77.4% | 80.3 / 80.7 | 31.1 / 28.8 | 1, 1 |
| R8120 | 1259 | 1169 (0) | 20 | 30 / 35 | 5/0 | 12/22/51 | **92.85%** | 82.6% | 95.8 / 95.5 | 47.2 / 42.7 | 1, 1 |
| R8121 | 865 | 865 (0) | 0 | 0 / 0 | 0/0 | 0/0/0 | **100.00%** | 92.9% | 97.7 / 97.7 | 57.2 / 57.2 | 1, 1 |
| R8122 | 795 | 763 (0) | 18 | 5 / 6 | 3/0 | 3/11/15 | **95.97%** | 93.5% | 99.1 / 98.2 | 76.0 / 67.5 | 1, 1 |
| R8123 | 1095 | 1072 (3) | 9 | 11 / 1 | 2/0 | 6/6/9 | **97.90%** | 88.8% | 98.1 / 99.1 | 69.3 / 72.7 | 1, 1 |
| R8124 | 1114 | 1092 (3) | 8 | 5 / 4 | 5/0 | 2/9/6 | **98.03%** | 94.7% | 97.0 / 97.9 | 73.6 / 64.1 | 1, 1 |
| R8125 | 1493 | 1469 (0) | 4 | 14 / 4 | 2/0 | 3/5/14 | **98.39%** | 86.7% | 89.8 / 90.3 | 43.5 / 44.1 | 1, 1 |
| R8126 | 869 | 865 (2) | 3 | 1 / 0 | 0/0 | 1/1/2 | **99.54%** | 94.1% | 97.5 / 97.5 | 51.8 / 51.5 | 1, 1 |
| R8127 | 2134 | 2034 (13) | 31 | 28 / 39 | 2/0 | 4/27/67 | **95.31%** | 86.7% | 90.0 / 87.0 | 44.1 / 38.6 | 1, 1 |
| R8128 | 1453 | 1409 (9) | 16 | 12 / 6 | 10/0 | 3/9/22 | **96.97%** | 92.1% | 97.0 / 97.0 | 66.0 / 59.6 | 1, 1 |
| R8129 | 2215 | 2149 (10) | 32 | 10 / 18 | 6/0 | 5/14/41 | **97.02%** | 87.2% | 91.4 / 87.8 | 45.6 / 40.5 | 1, 1 |
| R8131 | 819 | 792 (2) | 6 | 17 / 2 | 2/0 | 8/6/11 | **96.70%** | 82.4% | 88.4 / 85.6 | 42.2 / 36.5 | 1, 1 |
| R8132 | 690 | 684 (1) | 5 | 1 / 0 | 0/0 | 0/2/4 | **99.13%** | 90.7% | 91.7 / 91.7 | 48.6 / 45.3 | 1, 1 |
| R8133 | 612 | 586 (4) | 7 | 15 / 3 | 1/0 | 5/6/14 | **95.75%** | 76.0% | 86.7 / 87.2 | 45.2 / 52.1 | 1, 1 |
| R8134 | 1222 | 1148 (1) | 19 | 17 / 20 | 18/0 | 3/9/44 | **93.94%** | 74.0% | 85.9 / 83.6 | 43.7 / 33.7 | 1, 1 |
| R8135 | 1016 | 996 (2) | 6 | 5 / 7 | 2/0 | 7/7/4 | **98.03%** | 93.8% | 95.2 / 91.8 | 57.3 / 55.6 | 1, 1 |
| R8136 | 491 | 467 (0) | 9 | 6 / 9 | 0/0 | 0/4/20 | **95.11%** | 71.6% | 88.2 / 82.3 | 33.8 / 25.8 | 1, 1 |
| R8138 | 1171 | 1048 (0) | 20 | 13 / 49 | 5/36 | 6/23/53 | **89.50%** | 70.8% | 80.3 / 78.3 | 35.6 / 26.8 | 1, 1 |
| R8139 | 758 | 719 (0) | 12 | 6 / 18 | 1/2 | 5/8/23 | **94.85%** | 71.0% | 79.0 / 74.9 | 27.7 / 22.6 | 1, 1 |
| R8141 | 1277 | 1275 (0) | 0 | 0 / 2 | 0/0 | 0/0/2 | **99.84%** | 93.2% | 97.3 / 97.3 | 52.3 / 52.3 | 1, 1 |
| R8142 | 216 | 211 (0) | 2 | 2 / 0 | 1/0 | 0/1/3 | **97.69%** | training (none) | 97.8 / 94.5 | 71.4 / 73.6 | 1, 1 |
| R8143 | 425 | 412 (0) | 6 | 3 / 2 | 2/0 | 0/7/4 | **96.94%** | training (none) | 96.5 / 94.3 | 82.7 / 66.1 | 1, 1 |
| R8144 | 1208 | 1160 (0) | 13 | 11 / 24 | 0/0 | 6/34/8 | **96.03%** | training (none) | 98.8 / 89.7 | 90.5 / 63.0 | 1, 1 |
| R8145 | 1041 | 1002 (1) | 17 | 9 / 13 | 0/0 | 6/29/4 | **96.25%** | training (none) | 99.1 / 93.6 | 85.6 / 65.2 | 1, 1 |
| TOTAL | 35952 | 34514 (60) | 445 | 485 / 373 | 96/39 | 147/303/853 | **96.00%** | | | | |

1. [measured] Arithmetic check, total row: 34514 + 445 + 485 + 373 + 96 + 39 = 35952. Verdicts 147 + 303 + 853 = 1303 = 445 + 485 + 373.
2. [measured] Our group counts from the frozen pipeline equal the ledger units on all 30 held-out records (validation_v1.0.txt).
3. The in-key and vocab-word figures are mechanical and are not the hand-judged S/E/N. The S/E/N lists cannot be rerun on new text without new judgments, and none were made.

## Step 2: disagreements

1. [measured] 1,303 rows in S2_disagree/disagreements_v1.0.tsv (record, blind page, line, position; our page, line, position; both figures; class; doubt flags; verdict; basis).
2. [measured] Verdicts by rule, with no image opened: our slip 147, blind slip 303, can't tell 853. Of the slip verdicts, 440 rest on the decode test (a word reads on one side only; 83 of them are in training letters and are biased towards ours), and 10 rest on one doubled run (R8120 P2 line 1, extra in blind; presumed a doubling, but the page may truly repeat).
3. [derived] "Decode, probable" is a weak test: it uses a corpus word list and one key. It ranks rows for the image check; it does not settle them.

## Step 4: flags for a person's look

1. FLAG R8138, 89.50%, 82 disagreements; most on blind P1 line 16 (8), P1 line 2 (7), P2 line 1 (7). The first question is the a-sign convention.
2. NEAR (not flagged) R8111, 90.01%, 124 disagreements; most on P1 lines 3 and 15 (9 each). Our S2_04 re-read of R8111 exists and was not used here.

## Limits and what was not done

1. No image was opened. Every verdict is provisional.
2. [measured] For R8143 to R8145 our figures were rebuilt from the tokenised S2_01 file; the rebuilt word list does not match the frozen decoder's exactly, so the step-2 verdicts on those three training letters may sit on a shifted word. Their read figures and controls use the frozen file and are unaffected.
3. [measured] The decode script was run twice. The first run's index mirror (used only for step-2 flags) did not close words at page headers; after the fix the decode file, read figures and blind tokenised file were byte-identical (SHA-256 checked).
4. N2 note braces were dropped by a word list (nap.NOTE_WORDS); a clear word caught by it would only move a lone-digit flag.

## Stamps (stamps/stamp.sh; all 4 of 4 RFC 3161 verified; OpenTimestamps submitted)

1. M0_method (declaration, stamped before any run): 3fd12858d3f8aefd5354a01b9f3d33d934540dbac309765abe9476f5ba4099ad, 2026-12-23T15:17:14Z
2. S1_align: 810b169cbca35acb60bb6e1b7ffecdbe2c4c628bc068d59c9228a586bce33c9d, 15:20:32Z
3. PRIVATE_KEY (blind decode, internal): 921ea66f8325ddf67c934b0b9a004485a9bd462d774f63b4966d478af400902f, 15:23:12Z
4. S3_decode: f659012271f75cf66afc032e7daaf46d95bdebaf9002667d937614ff48344f70, 15:23:17Z
5. S2_disagree: 3f764fd4f029b52b9dacf5df3b5c6faf440ce08b23ec89f860545bdb56286a01, 15:24:54Z
6. S3_controls: 48536813cf1d554293b4cb3c87be791cd44ee842fca9ff1cffb847f8e35d284d, 15:25:13Z
7. S4_flags: 9773fc0b4c602a5369f5ceb502595a6dbbe0917d77e75256bfdbe69011c9ff76, 15:25:24Z
8. This RESULT and the whole folder: top-level stamps/ (made after this file was written).

Check tool: no Cyphersolver checker applies to an internal comparison; the checks here are the script assertions and validation_v1.0.txt.

AI-checked; no person has checked this by hand.
