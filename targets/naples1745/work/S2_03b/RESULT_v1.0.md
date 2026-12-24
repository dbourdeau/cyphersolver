# S2-03b RESULT v1.0, 23 Dec 2026 (internal; no key values in this file)

Task S2-03b, Code Breaking, P-CIPHER. Source: British Library Add MS 20620, DECODE R8090 to R8145, research use only, images kept in the workspace. Nothing sent, posted or published. This is batch 1: 14 of the 18 records asked for. R8107, R8092, R8091 and R8090 are not done.

## 1. Bottom line

1. [measured] Key v1.0 (frozen in S2-01, SHA-256 a7ba600e...1cc3b21, unchanged) gives sense in 14 more letters from 27 Sep to 17 Dec 1745 on one first pass. Per-unit figures of record run from 67.1% (R8111) to 80.4% (R8098). All 14 are above our 65% line, but none by much.
2. [measured] The strict whole-word count is far below the line for every letter: 15.7% to 38.9%. Under key v1.0 alone these letters do not meet our own 65% line on the harsher count. The cause is plain: 1,199 of the 6,207 units are groups key v1.0 does not hold, and five two-digit groups account for 664 of them (268 + 139 + 86 + 86 + 85 = 664).
3. [measured] Controls: for all 14 letters the true key ranks 1 of 5,001 at both seeds and the true ciphertext order ranks 1 of 2,001.
4. [measured] Held-out test of key v1.1 (proposed and stamped in S2-02 at 13:25 UTC, before any of these letters was transcribed): groups in key rise from 4,723 to 5,647 of 6,207 (76.1% to 91.0%), by 11.4 to 17.3 points in every one of the 14 letters. On the eye-judged strict count v1.1 gives per-unit 77.5% to 90.1% and whole-word 35.7% to 71.3%; 6 of 14 letters pass 65% on whole-word. v1.1 held up on letters it had never seen. v1.0 stays the figure of record.
5. [measured] The transcription was frozen and stamped (14:02:24 UTC, 4 of 4 services) before any key file was opened or any decoder run in this session.
6. This is a lead, not a find. Check tool: there is no project check tool for this folder; counts and controls were run by script and the commands are below.

## 2. What was transcribed

| Record | Date as read | Images | Units (v1.0 count) | Lone digits flagged |
|---|---|---|---|---|
| R8111 | 17 Dec 1745 | 2 | 599 | 34 |
| R8110 | 10 Dec 1745 | 2 | 497 | 27 |
| R8109 | 7 Dec 1745 | 1 | 261 | 16 |
| R8108 | 3 Dec 1745 | 2 | 499 | 15 |
| R8105 | 5 Nov 1745 | 2 | 445 | 0 |
| R8104 | 29 Oct 1745 (triage date) | 2 | 541 | 22 |
| R8103 | 22 Oct 1745 (triage date) | 2 | 454 | 18 |
| R8102 | 19 Oct 1745 (now the full page) | 1 | 300 | 7 |
| R8101 | 15 Oct 1745 | 2 | 531 | 13 |
| R8099 | 8 Oct 1745 | 2 | 602 | 21 |
| R8098 | 5 Oct 1745 | 1 | 281 | 4 |
| R8096 | 1 Oct 1745 | 2 | 357 | 21 |
| R8095 | 28 Sep 1745 | 2 | 395 | 22 |
| R8094 | 27 Sep 1745 (day unsure) | 2 | 445 | 15 |

1. [measured] Units: 599 + 497 + 261 + 499 + 445 + 541 + 454 + 300 + 531 + 602 + 281 + 357 + 395 + 445 = 6,207. Images: 2+2+1+2+2+2+2+1+2+2+1+2+2+2 = 25. Lone digits: 34+27+16+15+0+22+18+7+13+21+4+21+22+15 = 235.
2. [measured] Method: digits typed glyph by glyph from half-width image bands into raw files, then split into groups by the structure-only script tok.py. Bands were cut by a row-projection script (work_s2/s3b/lines.py). No decoder was run and no key file opened before the freeze.
3. [derived] Limit on blindness: I had read the S2-01 and S2-02 RESULT files and the S2-02 notes. Key-blind, not context-blind. A blind second reader is still owed for every letter.
4. [measured] Three triage dates in S2-01 are corrected from the page heads: R8110 is 10 Dec, R8109 is 7 Dec, R8108 is 3 Dec 1745.
5. R8102: the two lines held out in S2-01 are inside this full-page transcription. The full letter is not a fresh held-out item for v1.0 in those two lines (22 units).

## 3. First-pass figures with arithmetic (key v1.0, figure of record)

Unit = one cipher group (two-digit, or four-digit beginning with 9). Terminators, the two known stop marks and clear words are not units. A flagged lone digit and an illegible group each count as one N unit. S = group in the frozen key, in a word not judged nonsense. E = the word reads only if one group is taken differently. N = group not in the key, or any group of a word judged to give no sense, or a letter ending stuck on an unread stem. Whole-word S: every group of a word holding any N or E group counts not-S.

| Letter | Units | S | E | N | S + E + N | Per-unit S | Whole-word S |
|---|---|---|---|---|---|---|---|
| R8111 | 599 | 402 | 1 | 196 | 402 + 1 + 196 = 599 | 402/599 = 67.1% | 121/599 = 20.2% |
| R8110 | 497 | 363 | 0 | 134 | 363 + 0 + 134 = 497 | 363/497 = 73.0% | 135/497 = 27.2% |
| R8109 | 261 | 192 | 1 | 68 | 192 + 1 + 68 = 261 | 192/261 = 73.6% | 55/261 = 21.1% |
| R8108 | 499 | 394 | 1 | 104 | 394 + 1 + 104 = 499 | 394/499 = 79.0% | 194/499 = 38.9% |
| R8105 | 445 | 342 | 3 | 100 | 342 + 3 + 100 = 445 | 342/445 = 76.9% | 124/445 = 27.9% |
| R8104 | 541 | 399 | 2 | 140 | 399 + 2 + 140 = 541 | 399/541 = 73.8% | 136/541 = 25.1% |
| R8103 | 454 | 324 | 1 | 129 | 324 + 1 + 129 = 454 | 324/454 = 71.4% | 101/454 = 22.2% |
| R8102 | 300 | 226 | 0 | 74 | 226 + 0 + 74 = 300 | 226/300 = 75.3% | 77/300 = 25.7% |
| R8101 | 531 | 391 | 0 | 140 | 391 + 0 + 140 = 531 | 391/531 = 73.6% | 126/531 = 23.7% |
| R8099 | 602 | 429 | 3 | 170 | 429 + 3 + 170 = 602 | 429/602 = 71.3% | 97/602 = 16.1% |
| R8098 | 281 | 226 | 1 | 54 | 226 + 1 + 54 = 281 | 226/281 = 80.4% | 79/281 = 28.1% |
| R8096 | 357 | 254 | 3 | 100 | 254 + 3 + 100 = 357 | 254/357 = 71.1% | 56/357 = 15.7% |
| R8095 | 395 | 276 | 2 | 117 | 276 + 2 + 117 = 395 | 276/395 = 69.9% | 62/395 = 15.7% |
| R8094 | 445 | 328 | 3 | 114 | 328 + 3 + 114 = 445 | 328/445 = 73.7% | 94/445 = 21.1% |

1. [measured] Command: `python3 -I score_v1.0.py <key v1.0> <transcription v1.0>` in D1_decode; output in score_v1.0.txt.
2. [measured] Where N comes from, per letter: groups not in key (lone digits + illegible + other) + groups in words judged nonsense or endings on unread stems. R8111 180 (34+23+123) + 16 = 196. R8110 130 (27+1+102) + 4 = 134. R8109 66 (16+0+50) + 2 = 68. R8108 98 (15+1+82) + 6 = 104. R8105 85 (0+1+84) + 15 = 100. R8104 129 (22+2+105) + 11 = 140. R8103 101 (18+6+77) + 28 = 129. R8102 71 (7+0+64) + 3 = 74. R8101 124 (13+5+106) + 16 = 140. R8099 142 (21+1+120) + 28 = 170. R8098 51 (4+1+46) + 3 = 54. R8096 98 (21+3+74) + 2 = 100. R8095 99 (22+4+73) + 18 = 117. R8094 110 (15+3+92) + 4 = 114.
3. [derived] How the S and N word lists were made: every word whose groups are all in the key was looked up in a vocabulary built from the two Italian corpora in the Cyphersolver lang folder (206,549 forms, u and v folded). Words found were taken as S. Words not found were each judged by eye and are listed in score_v1.0.py. This is kinder than a full eye read: a short wrong word that happens to be an Italian form passes. It is one reader's judgment with no second opinion.
4. [derived] The per-unit figure is the kinder one. The whole-word figure is the strict floor. The pooled figures (4,546/6,207 = 73.2% per unit, 23.5% whole-word) are for completeness only; the per-letter figures bind.
5. [derived] The whole-word figure is pushed down by three things together: the groups missing from v1.0, the 235 lone digits (each breaks the word it ends), and the clerk running short words together without a terminator.

## 4. Controls (key v1.0)

Metric as in S2-01 and S2-02: mean log-probability per character under the shared Italian model `it-cinquecento`. [measured] Command: `python3 -I controls_v1.0.py <key> <transcription>`; output in controls_v1.0.json.

| Letter | True | Key shuffles, seed 20261112 (5,000): best, rank of true | Key shuffles, seed 7 (5,000): best, rank of true | Ciphertext shuffles (2,000): best, rank of true |
|---|---|---|---|---|
| R8111 | -2.68 | -3.50, rank 1 | -3.59, rank 1 | -3.68, rank 1 |
| R8110 | -2.40 | -3.52, rank 1 | -3.56, rank 1 | -3.73, rank 1 |
| R8109 | -2.70 | -3.48, rank 1 | -3.61, rank 1 | -3.60, rank 1 |
| R8108 | -2.42 | -3.64, rank 1 | -3.55, rank 1 | -3.82, rank 1 |
| R8105 | -2.64 | -3.61, rank 1 | -3.60, rank 1 | -3.88, rank 1 |
| R8104 | -2.78 | -3.56, rank 1 | -3.68, rank 1 | -3.81, rank 1 |
| R8103 | -2.64 | -3.61, rank 1 | -3.64, rank 1 | -3.72, rank 1 |
| R8102 | -2.63 | -3.60, rank 1 | -3.59, rank 1 | -3.86, rank 1 |
| R8101 | -2.55 | -3.62, rank 1 | -3.57, rank 1 | -3.85, rank 1 |
| R8099 | -2.95 | -3.77, rank 1 | -3.79, rank 1 | -4.02, rank 1 |
| R8098 | -2.45 | -3.70, rank 1 | -3.68, rank 1 | -3.85, rank 1 |
| R8096 | -3.06 | -3.60, rank 1 | -3.60, rank 1 | -3.72, rank 1 |
| R8095 | -2.83 | -3.79, rank 1 | -3.76, rank 1 | -3.86, rank 1 |
| R8094 | -2.81 | -3.68, rank 1 | -3.63, rank 1 | -3.88, rank 1 |

1. [derived] Held-out test: none of these letters was used to build key v1.0 (built on 1752 to 1753 letters), apart from the 22 units of R8102 used as a held-out fragment in S2-01.
2. [derived] The true scores here (-2.40 to -3.06) are worse than in S2-02 (-1.99 to -2.48). The 1745 letters are harder for v1.0. R8096 has the thinnest margin (-3.06 against a best shuffle of -3.60).
3. Not done: a matched solver run on shuffled ciphertext. The key came from hand reasoning, so there is no solver to re-run. Not done: the same controls under key v1.1.

## 5. Held-out test of key v1.1 (not a figure of record)

Key v1.1 proposal: SHA-256 24779a62...28251003, stamped in S2-02 at 13:25:04 UTC on 22 Dec, 37 minutes before this transcription was frozen and before any of these 14 letters had been read. It was applied once, unchanged.

5a. Like for like, same units, no eye judgment (groups found in the key):

| Letter | Units | In key v1.0 | In key v1.1 | Change |
|---|---|---|---|---|
| R8111 | 599 | 419/599 = 69.9% | 513/599 = 85.6% | +94 (+15.7 pts) |
| R8110 | 497 | 367/497 = 73.8% | 439/497 = 88.3% | +72 (+14.5 pts) |
| R8109 | 261 | 195/261 = 74.7% | 234/261 = 89.7% | +39 (+14.9 pts) |
| R8108 | 499 | 401/499 = 80.4% | 468/499 = 93.8% | +67 (+13.4 pts) |
| R8105 | 445 | 360/445 = 80.9% | 430/445 = 96.6% | +70 (+15.7 pts) |
| R8104 | 541 | 412/541 = 76.2% | 497/541 = 91.9% | +85 (+15.7 pts) |
| R8103 | 454 | 353/454 = 77.8% | 415/454 = 91.4% | +62 (+13.7 pts) |
| R8102 | 300 | 229/300 = 76.3% | 281/300 = 93.7% | +52 (+17.3 pts) |
| R8101 | 531 | 407/531 = 76.6% | 494/531 = 93.0% | +87 (+16.4 pts) |
| R8099 | 602 | 460/602 = 76.4% | 547/602 = 90.9% | +87 (+14.5 pts) |
| R8098 | 281 | 230/281 = 81.9% | 262/281 = 93.2% | +32 (+11.4 pts) |
| R8096 | 357 | 259/357 = 72.5% | 304/357 = 85.2% | +45 (+12.6 pts) |
| R8095 | 395 | 296/395 = 74.9% | 355/395 = 89.9% | +59 (+14.9 pts) |
| R8094 | 445 | 335/445 = 75.3% | 408/445 = 91.7% | +73 (+16.4 pts) |

[measured] Totals: 4,723 and 5,647 of 6,207; 5,647 - 4,723 = 924 more groups in key. Command: `python3 -I compare.py <key> <transcription> <out.json>` in D2_decode_v1.1_heldout.

5b. Eye-judged strict count under v1.1 with its lone-digit rule (a lone digit before a terminator is a mark, not a unit, so the unit totals drop by the lone-digit counts):

| Letter | Per-unit S v1.0 | Per-unit S v1.1 | Change (pts) | Whole-word S v1.0 | Whole-word S v1.1 | Change (pts) |
|---|---|---|---|---|---|---|
| R8111 | 402/599 = 67.1% | 447/565 = 79.1% | +12.0 | 121/599 = 20.2% | 265/565 = 46.9% | +26.7 |
| R8110 | 363/497 = 73.0% | 387/470 = 82.3% | +9.3 | 135/497 = 27.2% | 282/470 = 60.0% | +32.8 |
| R8109 | 192/261 = 73.6% | 220/245 = 89.8% | +16.2 | 55/261 = 21.1% | 132/245 = 53.9% | +32.8 |
| R8108 | 394/499 = 79.0% | 434/484 = 89.7% | +10.7 | 194/499 = 38.9% | 345/484 = 71.3% | +32.4 |
| R8105 | 342/445 = 76.9% | 401/445 = 90.1% | +13.3 | 124/445 = 27.9% | 303/445 = 68.1% | +40.2 |
| R8104 | 399/541 = 73.8% | 418/519 = 80.5% | +6.8 | 136/541 = 25.1% | 291/519 = 56.1% | +30.9 |
| R8103 | 324/454 = 71.4% | 377/436 = 86.5% | +15.1 | 101/454 = 22.2% | 289/436 = 66.3% | +44.0 |
| R8102 | 226/300 = 75.3% | 253/293 = 86.3% | +11.0 | 77/300 = 25.7% | 203/293 = 69.3% | +43.6 |
| R8101 | 391/531 = 73.6% | 438/519 = 84.4% | +10.8 | 126/531 = 23.7% | 343/519 = 66.1% | +42.4 |
| R8099 | 429/602 = 71.3% | 478/581 = 82.3% | +11.0 | 97/602 = 16.1% | 248/581 = 42.7% | +26.6 |
| R8098 | 226/281 = 80.4% | 246/277 = 88.8% | +8.4 | 79/281 = 28.1% | 184/277 = 66.4% | +38.3 |
| R8096 | 254/357 = 71.1% | 263/336 = 78.3% | +7.1 | 56/357 = 15.7% | 120/336 = 35.7% | +20.0 |
| R8095 | 276/395 = 69.9% | 289/373 = 77.5% | +7.6 | 62/395 = 15.7% | 187/373 = 50.1% | +34.4 |
| R8094 | 328/445 = 73.7% | 343/430 = 79.8% | +6.1 | 94/445 = 21.1% | 235/430 = 54.7% | +33.5 |

1. [measured] Command: `python3 -I score_v1.1.py <key v1.1> <transcription v1.0>`; output in score_v1.1.txt. The v1.1 nonsense and emendation word lists are in score_v1.1.py, made the same way as for v1.0.
2. [derived] The two columns do not share a denominator, because v1.1 treats lone digits as marks. Table 5a is the like-for-like comparison.
3. [derived] Whole-word S under v1.1 passes 65% for 6 letters (R8108, R8105, R8103, R8102, R8101, R8098) and fails for 8. The failures are the weakest transcriptions (R8111, R8096, R8095, R8094, R8099) and letters with many unread nomenclator groups.
4. [derived] Still outside key v1.1: 123 two-digit units over 22 different groups (the commonest is the pair 00 at 22, which is mostly a mis-split four-digit group or a misread), and 152 nomenclator units over 75 different four-digit groups. 23 + 1 + 0 + 1 + 1 + 2 + 6 + 0 + 5 + 1 + 1 + 3 + 4 + 3 = 51 groups are illegible.
5. [derived] The v1.1 lone-digit rule also held: lone digits fall before a terminator and mostly after a finished word. They were not used to change any digit.

## 6. Doubtful digits (flagged after the freeze, nothing changed)

1. [derived] The frozen transcription was not altered after decoding. Places where the v1.0 or v1.1 decode points to a likely misread are listed as E words in the two score scripts: 21 E units under v1.0, 64 under v1.1.
2. Not done: a per-digit frequency pass over rare groups to flag doubtful digits one by one. The rare two-digit groups (10, 11, 30, 36, 64, 69, 79, 85 and others, 1 to 12 uses each across the batch) are the obvious list for a second reader.

## 7. Leads (none is a find)

1. Key v1.0 now gives sense in 28 records (8 in S2-01, 6 in S2-02, 14 here) from Sep 1745 to Sep 1753, and key v1.1 passed its first held-out test. v1.1 looks ready to be frozen as a working key, with its own fresh held-out set drawn from the January to March 1746 records still untranscribed.
2. Content, from the gists in READINGS_INTERNAL ([unverified] against any history): the French ambassador at Naples seeking a Spanish grandeeship through the Duke of Salas; Rome's reserve over recognising the newly elected emperor; a hunt in Rome for the printer of a seditious sheet circulating in Naples; the Stuart prince near Edinburgh; the fall of Valenza and the blockade of a citadel in Lombardy.
3. The BL "decipherings" in the same volume remain the outside check. Asking the BL is an Outlook draft for the owner, not done here.

## 8. Failures and limits

1. Four records asked for are not done: R8107 (23 Nov 1745: heavy ink bleed on page 1; two bands were opened and judged unreadable at this resolution without per-digit crops), R8092, R8091 and R8090 (the hard hands; R8092 was opened only as a reduced overview). The per-digit-crop attempt the brief asked for was not made. They are batch 2.
2. R8111 was read first and worst: about 23 illegible groups and 34 lone digits. R8096 lines 1 and 2 are out of focus. R8095 and R8094 are by a clerk whose 1, 7 and 2 are alike; the verso of R8095 has a gap of a few digits per line where the two half-width bands did not overlap, and two blotted lines.
3. Under key v1.0 no letter reaches 65% on the whole-word count, and the per-unit figures sit only 2 to 15 points above the line.
4. The S, E and N judgments used a corpus vocabulary as a first filter and one reader's eye for the rest. No second opinion.
5. Gists were read from the v1.1 decode, not the first-pass v1.0 decode. Names and events are from memory and are unverified.
6. No fresh prior-art check was run in this task: S2-01 PRIOR_ART.md stands, with its NOT CHECKED list.
7. No blind second reader. No profile.json, NOTES.md or Cyphersolver write-up: internal lead, not asked for. LEAD-STATE not appended, as instructed.
8. Stamp times are the external services' (UTC). The file names carry the Brisbane date.

## 9. Files and stamps

| Folder | Label | Manifest SHA-256 | RFC 3161 verified |
|---|---|---|---|
| T1_transcription | transcription v1.0 freeze (14 records), before any decode | 80a39763c527173eb4d7cb8ce69f9dcb42f59b6bb048f409c53817d6cb2f73d8 | 4/4, 14:02:24 UTC |
| D1_decode (stamps_prev_1) | first-pass decode with key v1.0, before scoring | d1ddd58a4169fa385ddc6c9ae5f8777834b2a171dda6140d01334c9478ba361f | 4/4, 14:02:50 UTC |
| D1_decode | decode v1.0, strict count, controls | 458f6151f56e130053923bd1ce051055eee0ced3cedbe8efefd5845c144eee09 | 4/4, 14:06:35 UTC |
| D2_decode_v1.1_heldout (stamps_prev_1) | held-out decode with key v1.1, mechanical counts | 051e18dbf5dd070ed6a2181738b3ba3401a40e1af5061203e59192506eeae30c | 4/4, 14:04:51 UTC |
| D2_decode_v1.1_heldout | held-out test of v1.1: decode, strict count, change | c8f6d7e37dcfc83a2430afef6a5cb924d2dd5cb89416df6f92d9e786a3f99166 | 4/4, 14:06:40 UTC |

The stamp for this report folder as a whole is in out/S2_03b/stamps. OpenTimestamps proofs were submitted and are pending. The lead brief asked this worker to stamp, which overrides common rule 7 for this task.

AI-checked; no person has checked this by hand.
