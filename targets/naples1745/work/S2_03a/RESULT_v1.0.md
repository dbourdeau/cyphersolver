# S2-03a RESULT v1.0, 22 Dec 2026 (internal; no key values in this file)

Task S2-03a, Code Breaking, P-CIPHER. Source: British Library Add MS 20620, DECODE R8090 to R8145, research use only, images kept in the workspace. Nothing sent, posted or published. This is batch 1 only: 6 of the 17 records in the brief.

## 1. Bottom line

1. [measured] Key v1.0 (frozen in S2-01, SHA-256 a7ba600e...1cc3b21, unchanged) reads six more letters on a first pass. Per-unit figures of record: R8132 263/290 = 90.7%; R8133 200/263 = 76.0%; R8134 384/519 = 74.0%; R8136 146/204 = 71.6%; R8139 220/310 = 71.0%; R8138 328/463 = 70.8%. All six are above our 65% line on the per-unit count.
2. [measured] On the harsher whole-word count all six are below 65%: R8132 54.8%, R8133 50.6%, R8136 50.0%, R8134 49.5%, R8138 36.9%, R8139 27.7%.
3. [measured] Controls: for all six letters the true key ranks 1 of 5,001 at both seeds and the true ciphertext order ranks 1 of 2,001.
4. [measured] Held-out test of key v1.1 (frozen in S2-02 before these six letters were seen; not the figure of record): per-unit rises in every letter, by 4.6 to 15.9 points, and whole-word by 10.3 to 36.2 points. Three letters pass 65% on the whole-word count under v1.1 (R8132 91.0%, R8134 68.6%, R8138 66.6%); three do not (R8139 63.4%, R8133 60.9%, R8136 60.4%).
5. [measured] The transcription was frozen and stamped before any key file was opened or any decoder run in this session.
6. Not done: 11 of the 17 records (R8128, R8124, R8123, R8122, R8120, R8118, R8117, R8116, R8115, R8114, R8113). This is a lead, not a find. Check tool: there is no project check tool for this folder; counts and controls were run by script.

## 2. What was transcribed

| Record | Date as read | Folio | Images | Units (v1.0 count) | Clear words mixed in |
|---|---|---|---|---|---|
| R8133 | 22 Apr 1746 | 211 | 1 | 263 | yes |
| R8136 | 3 Jun 1746 | 248 (number unclear) | 1 | 204 | yes |
| R8139 | 9 Jun 1747 | 260 | 1 | 310 | yes |
| R8138 | Dec 1746 (day unclear, 12?) | 236r-v | 2 | 463 | one word |
| R8134 | 29 Apr 1746 | 213r-v | 2 | 519 | yes |
| R8132 | 16 Apr 1746 | 209r-v | 2 | 290 | yes |

1. [measured] Units total: 263 + 204 + 310 + 463 + 519 + 290 = 2,049. Images: 1 + 1 + 1 + 2 + 2 + 2 = 9.
2. [measured] Method: digits typed glyph by glyph from half-width image bands (thirds for R8138 page 2) into raw files, then split into groups by tok.py, byte-identical to the S2-02 copy. No decoder was run and no key file was opened until the freeze was stamped.
3. [derived] Limit on blindness: I had read the S2-02 RESULT (no key values) and the first lines of the S2-02 transcription. Key-blind, not context-blind. A blind second reader is still owed for each letter.
4. [measured] Flagged lone digits: R8133 6, R8136 3, R8139 5, R8138 10, R8134 16, R8132 0; total 40. Each counts as one N unit under v1.0.
5. R8139 and R8138 carry "Mons. Nunzio / Napoli" at the foot and are in a different clerk's hand from the 1746 letters.

## 3. First-pass figures with arithmetic (key v1.0, figure of record)

Unit and S, E, N rules are those of S2-02 section 3. A lone digit that fits no rule and an illegible group each count as one N unit.

| Letter | Units | S | E | N | S + E + N | Per-unit S | Whole-word S |
|---|---|---|---|---|---|---|---|
| R8133 | 263 | 200 | 2 | 61 | 263 | 200/263 = 76.0% | 133/263 = 50.6% |
| R8136 | 204 | 146 | 3 | 55 | 204 | 146/204 = 71.6% | 102/204 = 50.0% |
| R8139 | 310 | 220 | 3 | 87 | 310 | 220/310 = 71.0% | 86/310 = 27.7% |
| R8138 | 463 | 328 | 3 | 132 | 463 | 328/463 = 70.8% | 171/463 = 36.9% |
| R8134 | 519 | 384 | 2 | 133 | 519 | 384/519 = 74.0% | 257/519 = 49.5% |
| R8132 | 290 | 263 | 1 | 26 | 290 | 263/290 = 90.7% | 159/290 = 54.8% |

1. [measured] Command: `python3 -I score_v1.0.py <key v1.0> <transcription v1.0>` in D1_decode; output in score_v1.0.txt.
2. [measured] Where N comes from (groups not in key + other): R8133 35 + 26 = 61; R8136 24 + 31 = 55; R8139 65 + 22 = 87; R8138 91 + 41 = 132; R8134 73 + 60 = 133; R8132 24 + 2 = 26. "Other" is words judged nonsense plus endings on unread stems.
3. [measured] Groups not in key, all six: 35 + 24 + 65 + 91 + 73 + 24 = 312 of 2,049.
4. [derived] The pooled figure (1,541/2,049 = 75.2% per unit; 908/2,049 = 44.3% whole word) is for completeness only. The per-letter figures bind.
5. [derived] These figures are lower than S2-02's (77% to 94%). Likely causes: a harder batch to read (R8134 blotted, R8138 tiny), and two letters from a clerk who uses the groups that v1.0 lacks far more often.
6. The S, E and N word lists were judged by me by eye on the first-pass decode and are written into score_v1.0.py so they can be checked. One change from the S2-02 script: a record's page sections are added into one record.

## 4. Controls (key v1.0)

Metric as in S2-01 and S2-02: mean log-probability per character under the shared Italian model `it-cinquecento`. [measured] Command: `python3 -I controls_v1.0.py <key> <transcription> controls_v1.0.json`.

| Letter | True | Key shuffles, seed 20261112 (5,000): best, rank of true | Key shuffles, seed 7 (5,000): best, rank of true | Ciphertext shuffles (2,000): best, rank of true |
|---|---|---|---|---|
| R8133 | -2.12 | -3.63, rank 1 | -3.62, rank 1 | -3.76, rank 1 |
| R8136 | -2.24 | -3.44, rank 1 | -3.51, rank 1 | -3.51, rank 1 |
| R8139 | -2.61 | -3.56, rank 1 | -3.50, rank 1 | -3.83, rank 1 |
| R8138 | -2.25 | -3.62, rank 1 | -3.57, rank 1 | -3.86, rank 1 |
| R8134 | -2.24 | -3.54, rank 1 | -3.63, rank 1 | -3.75, rank 1 |
| R8132 | -1.96 | -3.47, rank 1 | -3.61, rank 1 | -3.70, rank 1 |

1. [derived] Held-out: none of these six letters was used to build key v1.0.
2. Not done: a matched solver run on shuffled ciphertext. The key came from hand reasoning, so there is no solver to re-run.

## 5. Held-out test of key v1.1 (NOT the figure of record)

Key v1.1 proposal: file SHA-256 24779a62...28251003, frozen and stamped in S2-02 (13:25:04 UTC) before any of these six letters was transcribed. Run after the v1.0 decode and count were stamped. The decoder differs from v1.0 in one rule taken from the proposal: a flagged lone 7, 4, 1, 5 or 0 standing directly before a terminator is a mark, not a unit. That removes 32 units (5 + 2 + 4 + 8 + 13 + 0), so the unit totals differ.

| Letter | v1.0 per-unit | v1.1 per-unit | Change | v1.0 whole-word | v1.1 whole-word | Change |
|---|---|---|---|---|---|---|
| R8133 | 200/263 = 76.0% | 208/258 = 80.6% | +4.6 | 133/263 = 50.6% | 157/258 = 60.9% | +10.3 |
| R8136 | 146/204 = 71.6% | 154/202 = 76.2% | +4.6 | 102/204 = 50.0% | 122/202 = 60.4% | +10.4 |
| R8139 | 220/310 = 71.0% | 266/306 = 86.9% | +15.9 | 86/310 = 27.7% | 194/306 = 63.4% | +35.7 |
| R8138 | 328/463 = 70.8% | 369/455 = 81.1% | +10.3 | 171/463 = 36.9% | 303/455 = 66.6% | +29.7 |
| R8134 | 384/519 = 74.0% | 407/506 = 80.4% | +6.4 | 257/519 = 49.5% | 347/506 = 68.6% | +19.1 |
| R8132 | 263/290 = 90.7% | 283/290 = 97.6% | +6.9 | 159/290 = 54.8% | 264/290 = 91.0% | +36.2 |

1. [measured] v1.1 S, E, N: R8133 208, 3, 47; R8136 154, 3, 45; R8139 266, 6, 34; R8138 369, 5, 81; R8134 407, 2, 97; R8132 283, 1, 6. Each row sums to its unit count (258, 202, 306, 455, 506, 290; total 2,017).
2. [measured] Groups not in key fall from 312 to 90 (14 + 8 + 9 + 25 + 29 + 5), counting the page sections of R8138 and R8134 together.
3. [measured] 190 units fall on groups that v1.1 adds: 97 on groups tagged firm, 86 likely, 7 tentative. 22 of the 39 proposed groups occur in these letters. 17 were not tested here.
4. [measured] Controls under v1.1: the true key ranks 1 of 5,001 at both seeds and the true ciphertext order ranks 1 of 2,001 for all six. The true score is better than under v1.0 for five letters and unchanged for R8133 (-2.12).
5. [derived] The v1.1 word lists were judged afresh on the v1.1 decode (lists_v1.1.json) and are slightly stricter: words that become fully readable with one wrong letter are counted E.
6. [derived] The mirror rule holds on new ground: the second clerk (R8139, R8138) writes several single letters almost always with the mirrored pair, and the words come out as Italian.
7. [derived] What v1.1 still does not fix: the garbled words in R8134 and R8138 page 1 are mostly reading errors of mine, not key gaps. "Other" N goes up under v1.1 (26 to 33, 31 to 37, 22 to 25, 41 to 56, 60 to 68) because words that held an unknown group are now fully in key but still make no sense.
8. v1.1 is supported by this test. It stays a proposal until the lead adopts it. v1.0 remains the figure of record.

## 6. Leads (none is a find)

1. Key v1.0 now reads 20 records (8 in S2-01, 6 in S2-02, 6 here).
2. Content, from the gists in READINGS_INTERNAL ([unverified] against any history): a suspected continuing thread of negotiation between France and Sardinia in April 1746; a loss at Guastalla put at under about 1,100 men; the abandonment of Parma; measures against "inconfidenti" clergy; the Duke of Salas passing through; in December 1746 talk of a landing in the Kingdom, a convoy, and burning ships; in June 1747 hopes of an "onesto accomodamento" with names of the negotiators.
3. Names that read in clear or in cipher are listed per letter in READINGS_INTERNAL, including those in letters below 65% on the whole-word count.

## 7. Failures and limits

1. Only 6 of 17 records done. The next in order, R8128 (29 Mar 1746, f.200r-v), is two pages of very small digits, about 2,200 of them by eye, and needs third-width crops.
2. R8138 page 1 was read at the limit of legibility. R8134 is heavily blotted. Both carry reading errors that no key will fix; a re-read at higher zoom would be a new transcription version.
3. Runs of the same glyph were miscounted at least once (seen on a zoom in R8136 and corrected before the freeze). Others likely remain.
4. In the second clerk's hand a small 0 with a tick may be another digit; "00" never occurs in the earlier 14 letters.
5. The S, E and N judgments are one reader's, with no second opinion. Proper names I could not confirm were counted N (for example one six-unit name in R8138 and one five-unit name in R8136).
6. Whole-word figure is below 65% for all six letters under v1.0.
7. No fresh prior-art check was run in this task: S2-01 PRIOR_ART.md stands, with its NOT CHECKED list.
8. No profile.json, NOTES.md or Cyphersolver write-up: internal lead, not asked for. LEAD-STATE not appended, as instructed.
9. Names and history in the gists are from memory and are not checked.

## 8. Files and stamps

| Folder | Label | Manifest SHA-256 | RFC 3161 verified |
|---|---|---|---|
| T1_transcription | transcription v1.0 freeze, before any decode | 8b9d42a5fcc6c68fcdb650b61fa9353416e7cca091a9586ee1ac17975df73d36 | 4/4, 13:45:18 UTC |
| D1_decode (stamps_prev_1) | first-pass decode v1.0, before scoring | b80e4350ce94d5fd2ece71802dbd9c2b93f7bec35f9ab6eb60c937727166292f | 4/4, 13:45:36 UTC |
| D1_decode | decode v1.0, strict count, controls | cc659efa0d935a0bae1241a9bacef7b654f4169c3a10e7a35143a37218ac4b4b | 4/4, 13:49:13 UTC |
| D2_decode_v1.1_heldout (stamps_prev_1) | held-out decode v1.1, before scoring | 164f21be6cb5325bcf4208291260fa5e52dfc33eaf8cb97656532476d68f8943 | 4/4, 13:49:34 UTC |
| D2_decode_v1.1_heldout | held-out v1.1: decode, count, controls | b08c1964c0229331ce8d07db0136b629eb6905f2f9d1258b4a658c39103a48e7 | 4/4, 13:50:46 UTC |

File SHA-256: transcription v1.0 3867637e...c455ae; first-pass decode v1.0 5fb292a5...3eddd2; score_v1.0.txt d06c0943...d3d3bc; controls_v1.0.json 82e962c4...32156f; held-out decode v1.1 bea106f7...971286; score_v1.1.txt 754f55c1...082ef7; controls_v1.1.json ce2d4758...6e00bb.

The stamp for this report folder as a whole is in out/S2_03a/stamps. OpenTimestamps proofs were submitted and are pending.

AI-checked; no person has checked this by hand.
