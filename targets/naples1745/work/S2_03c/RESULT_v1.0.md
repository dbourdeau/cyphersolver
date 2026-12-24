# S2-03c RESULT v1.0, 23 Dec 2026 (internal; no key values in this file)

Task S2-03c, Code Breaking, P-CIPHER. Source: British Library Add MS 20620, DECODE R8090 to R8145, research use only, images kept in the workspace. Nothing sent, posted or published. No outside AI. All 11 records of the brief are done: R8128, R8124, R8123, R8122, R8120, R8118, R8117, R8116, R8115, R8114, R8113.

## 1. Bottom line

1. [measured] Key v1.1 (SHA-256 24779a62...28251003, unchanged, figure of record for letters not yet transcribed) reads all eleven letters on a single first pass. Per-unit figures of record: R8124 449/474 = 94.7%; R8122 316/338 = 93.5%; R8128 561/609 = 92.1%; R8116 248/273 = 90.8%; R8123 422/475 = 88.8%; R8117 304/344 = 88.4%; R8115 215/250 = 86.0%; R8118 191/228 = 83.8%; R8114 301/361 = 83.4%; R8120 413/500 = 82.6%; R8113 209/272 = 76.8%. All eleven are above our 65% line on the per-unit count.
2. [measured] On the harsher whole-word count seven letters pass 65% and four do not: R8124 84.6%, R8116 83.5%, R8122 83.1%, R8128 80.3%, R8123 78.1%, R8117 73.0%, R8113 66.9%; below the line R8115 64.0%, R8114 61.5%, R8120 61.4%, R8118 61.0%.
3. [measured] Controls: for all eleven letters the true key ranks 1 of 5,001 at both seeds (20261112 and 7) and the true ciphertext order ranks 1 of 2,001.
4. [measured] Both transcriptions were frozen and stamped before any key file was opened or any decoder run in this session (ten records at 14:28:11 UTC, R8128 at 14:32:37 UTC, 22 Dec 2026 UTC; first decode stamped 14:33:07 UTC).
5. [measured] Key v1.0, for comparison only: fewer groups are in the key in every letter (78.5% to 91.9% under v1.0 against 94.0% to 99.1% under v1.1). No by-eye S, E, N count was made for v1.0.
6. [derived] Content, from READINGS_INTERNAL, none of it checked against any history: the letters run from 11 January to 29 March 1746 and carry a dated thread on the Franco-Sardinian treaty, including on 11 March the statement that it "is concluded, not merely advanced".
7. This is a lead, not a find. Check tool: there is no project check tool for this folder; counts and controls were run by script. A blind second reader is still owed for every letter.

## 2. What was transcribed

| Record | Date as read | Folio | Images | Lines | Units (v1.1 count) | Flagged lone digits | Clear words mixed in |
|---|---|---|---|---|---|---|---|
| R8113 | 11 Jan 1746 | 167 | 2 | 19 | 272 | 6 | no |
| R8114 | 14 Jan 1746 | 169 | 2 | 25 | 361 | 9 | no |
| R8115 | 21 Jan 1746 | 171 | 2 | 22 | 250 | 5 | yes |
| R8116 | 25 Jan 1746 | 173 | 1 | 16 | 273 | 2 | no |
| R8117 | 4 Feb 1746 | 175 | 1 | 21 | 344 | 3 | no |
| R8118 | 8 Feb 1746 | 177 | 1 | 16 | 228 | 1 | no |
| R8120 | 4 Mar 1746 | 184 | 2 | 30 | 500 | 15 | no |
| R8122 | 8 Mar 1746 | 187 | 1 | 20 | 338 | 2 | yes |
| R8123 | 11 Mar 1746 | 189 (unclear) | 2 | 36 | 475 | 8 | no |
| R8124 | 15 Mar 1746 | 191 | 1 | 23 | 474 | 4 | no |
| R8128 | 29 Mar 1746 | 200r-v | 2 | 37 | 609 | 5 | two words |

1. [measured] Units: 272 + 361 + 250 + 273 + 344 + 228 + 500 + 338 + 475 + 474 + 609 = 4,124. Images: 2 + 2 + 2 + 1 + 1 + 1 + 2 + 1 + 2 + 1 + 2 = 17. Flagged lone digits: 6 + 9 + 5 + 2 + 3 + 1 + 15 + 2 + 8 + 4 + 5 = 60.
2. [measured] Method: digits typed glyph by glyph from half-width image bands at native resolution into raw files, then split into groups by tok.py, byte-identical to the S2-02 and S2-03a copy (`cmp` clean). No decoder was run and no key file was opened until both freezes were stamped.
3. [derived] R8128 did not need third-width crops. Its digits are about 37 px wide in the image, about 56 to a line; half-width bands were enough. Thirds were tried first and showed too little of each line.
4. [derived] Limits on blindness: the reader had read the S2-02 and S2-03a RESULT files (no key values), their transcription notes and the first lines of two earlier digit transcriptions. Key-blind, not context-blind.
5. [derived] Session break: the session stopped while R8114 was being read and was resumed. Lines 2 to 18 of R8114 page 1 were typed from readings already made before the break; the rest was read again. Recorded in the notes before the freeze.
6. [derived] Two late corrections were made before the freeze, from a page-head crop cut to check the dates: the first group of R8117 and one extra digit in its first line. Both carry "?". The opening of R8117 is the same formula as the opening of R8114, which had just been read, so this correction is not independent of R8114.
7. Structure-only choices that are flagged in the notes: three carets with a small "2" written above the line in R8128 were typed as an inserted terminator; one chevron count in R8128 page 1 line 10 was taken so that the pairs stay aligned.

## 3. First-pass figures with arithmetic (key v1.1, figure of record)

Unit and S, E, N rules as in S2-02 section 3 and S2-03a section 5. Under the v1.1 decoder a flagged lone 7, 4, 1, 5 or 0 standing directly before a terminator is a mark, not a unit; any other flagged lone digit and any illegible group count as one N unit. A word that needs two groups read differently is counted N, not E.

| Letter | Units | S | E | N | S + E + N | Per-unit S | Whole-word S |
|---|---|---|---|---|---|---|---|
| R8113 | 272 | 209 | 3 | 60 | 272 | 209/272 = 76.8% | 182/272 = 66.9% |
| R8114 | 361 | 301 | 4 | 56 | 361 | 301/361 = 83.4% | 222/361 = 61.5% |
| R8115 | 250 | 215 | 3 | 32 | 250 | 215/250 = 86.0% | 160/250 = 64.0% |
| R8116 | 273 | 248 | 3 | 22 | 273 | 248/273 = 90.8% | 228/273 = 83.5% |
| R8117 | 344 | 304 | 2 | 38 | 344 | 304/344 = 88.4% | 251/344 = 73.0% |
| R8118 | 228 | 191 | 3 | 34 | 228 | 191/228 = 83.8% | 139/228 = 61.0% |
| R8120 | 500 | 413 | 8 | 79 | 500 | 413/500 = 82.6% | 307/500 = 61.4% |
| R8122 | 338 | 316 | 4 | 18 | 338 | 316/338 = 93.5% | 281/338 = 83.1% |
| R8123 | 475 | 422 | 6 | 47 | 475 | 422/475 = 88.8% | 371/475 = 78.1% |
| R8124 | 474 | 449 | 1 | 24 | 474 | 449/474 = 94.7% | 401/474 = 84.6% |
| R8128 | 609 | 561 | 2 | 46 | 609 | 561/609 = 92.1% | 489/609 = 80.3% |

1. [measured] Command: `python3 -I score_v1.1.py <key v1.1> input_T1_plus_T2_concatenated.txt lists_v1.1.json` in D1_decode_v1.1; output in score_v1.1.txt. The input file is the two frozen transcription files joined end to end (SHA-256 aaf236a7...639a3078). score_v1.1.py and decode_v1.1.py are the S2-03a files unchanged.
2. [measured] Where N comes from (groups not in key + other): R8113 7 + 53 = 60; R8114 13 + 43 = 56; R8115 15 + 17 = 32; R8116 6 + 16 = 22; R8117 19 + 19 = 38; R8118 11 + 23 = 34; R8120 21 + 58 = 79; R8122 3 + 15 = 18; R8123 9 + 38 = 47; R8124 14 + 10 = 24; R8128 18 + 28 = 46. "Other" is words judged nonsense plus endings on unread stems.
3. [measured] Groups not in key, all eleven: 7 + 13 + 15 + 6 + 19 + 11 + 21 + 3 + 9 + 14 + 18 = 136 of 4,124.
4. [derived] Pooled, for completeness only: 3,629/4,124 = 88.0% per unit; 3,031/4,124 = 73.5% whole word. The per-letter figures bind.
5. [derived] Most N units are now "other", not "not in key": words whose groups are all in the key but which give no sense. That points to transcription errors (miscounted runs of 7 and 2, 1 and 7 confused) more than to gaps in the key. R8120 and R8113 show it most.
6. The S, E and N word lists were judged by the AI reader by eye on the first-pass decode after it was stamped, and are written out in mk_lists.py and lists_v1.1.json so they can be checked. Every list entry was checked by script to occur in the decode. One reader, no second opinion.
7. Judgement calls that move the figures: proper names that read with one group off were counted E (one in R8115); a name split by a lone-digit mark was counted S where both halves read (one in R8122); word fragments on either side of a struck passage or a clear word were counted S where they join into a word.

## 4. Controls (key v1.1)

Metric as in S2-01 to S2-03a: mean log-probability per character under the shared Italian model `it-cinquecento`. [measured] Command: `python3 -I controls_v1.1.py <key v1.1> input_T1_plus_T2_concatenated.txt controls_v1.1.json`; 59 seconds.

| Letter | True | Key shuffles, seed 20261112 (5,000): best, rank of true | Key shuffles, seed 7 (5,000): best, rank of true | Ciphertext shuffles (2,000): best, rank of true |
|---|---|---|---|---|
| R8113 | -2.38 | -3.25, rank 1 | -3.28, rank 1 | -3.84, rank 1 |
| R8114 | -2.23 | -3.33, rank 1 | -3.32, rank 1 | -3.89, rank 1 |
| R8115 | -2.13 | -3.23, rank 1 | -3.17, rank 1 | -3.63, rank 1 |
| R8116 | -2.05 | -3.27, rank 1 | -3.23, rank 1 | -3.67, rank 1 |
| R8117 | -2.15 | -3.19, rank 1 | -3.19, rank 1 | -3.68, rank 1 |
| R8118 | -2.54 | -3.25, rank 1 | -3.26, rank 1 | -3.75, rank 1 |
| R8120 | -2.36 | -3.39, rank 1 | -3.41, rank 1 | -3.78, rank 1 |
| R8122 | -1.85 | -3.19, rank 1 | -3.21, rank 1 | -3.95, rank 1 |
| R8123 | -1.91 | -3.26, rank 1 | -3.20, rank 1 | -4.02, rank 1 |
| R8124 | -1.79 | -3.28, rank 1 | -3.22, rank 1 | -3.90, rank 1 |
| R8128 | -2.06 | -3.25, rank 1 | -3.23, rank 1 | -3.78, rank 1 |

1. [derived] Held-out: none of these eleven letters was used to build key v1.0 or key v1.1. Both keys were frozen before any of them was transcribed.
2. Not done: a matched solver run on shuffled ciphertext. The key came from hand reasoning in S2-01 and S2-02, so there is no solver to re-run.

## 5. Key v1.0 for comparison (NOT the figure of record)

Same frozen transcription, decoded with key v1.0 (SHA-256 a7ba600e...1cc3b21) and the S2-03a decode_v1.0.py unchanged. This table is automatic: it counts only whether each group is in the key. "In key" is an upper bound on S, because a group in the key inside a nonsense word still counts here. The unit totals differ because v1.0 counts every flagged lone digit as a unit.

| Letter | v1.0 units | v1.0 groups in key | v1.0 whole words in key | v1.1 units | v1.1 groups in key | v1.1 whole words in key |
|---|---|---|---|---|---|---|
| R8113 | 278 | 228/278 = 82.0% | 126/278 = 45.3% | 272 | 265/272 = 97.4% | 238/272 = 87.5% |
| R8114 | 368 | 308/368 = 83.7% | 135/368 = 36.7% | 361 | 348/361 = 96.4% | 275/361 = 76.2% |
| R8115 | 255 | 215/255 = 84.3% | 118/255 = 46.3% | 250 | 235/250 = 94.0% | 181/250 = 72.4% |
| R8116 | 275 | 216/275 = 78.5% | 105/275 = 38.2% | 273 | 267/273 = 97.8% | 243/273 = 89.0% |
| R8117 | 347 | 277/347 = 79.8% | 116/347 = 33.4% | 344 | 325/344 = 94.5% | 274/344 = 79.7% |
| R8118 | 229 | 189/229 = 82.5% | 70/229 = 30.6% | 228 | 217/228 = 95.2% | 164/228 = 71.9% |
| R8120 | 515 | 410/515 = 79.6% | 188/515 = 36.5% | 500 | 479/500 = 95.8% | 386/500 = 77.2% |
| R8122 | 340 | 294/340 = 86.5% | 159/340 = 46.8% | 338 | 335/338 = 99.1% | 328/338 = 97.0% |
| R8123 | 482 | 443/482 = 91.9% | 321/482 = 66.6% | 475 | 466/475 = 98.1% | 439/475 = 92.4% |
| R8124 | 477 | 436/477 = 91.4% | 289/477 = 60.6% | 474 | 460/474 = 97.0% | 410/474 = 86.5% |
| R8128 | 614 | 546/614 = 88.9% | 354/614 = 57.7% | 609 | 591/609 = 97.0% | 516/609 = 84.7% |

1. [measured] Command: `python3 -I auto_compare.py <key v1.0> <key v1.1> input_T1_plus_T2_concatenated.txt` in D2_decode_v1.0_compare; output in auto_compare_v1.0_v1.1.txt.
2. [measured] Controls under v1.0: the true key ranks 1 of 5,001 at both seeds and the true ciphertext order ranks 1 of 2,001 for all eleven. The true score is better under v1.1 than under v1.0 for ten letters; for R8128 it is slightly worse (-2.06 against -1.98).
3. [derived] The R8128 score under v1.1 is worse on the language-model metric although more of it reads. A likely cause is that v1.1 adds long nomenclator values that the model scores as unusual strings. Not tested.
4. Not done: a by-eye S, E, N count for v1.0. The v1.1 count is the figure of record; a v1.0 count would need a second set of judged word lists.

## 6. Leads (none is a find)

1. [derived] Key v1.1 has now been run on 17 letters it was not built from (6 in S2-03a, 11 here). It reads 31 records in all, counting the 14 from S2-01 and S2-02 that it was built on.
2. Content, from the gists in READINGS_INTERNAL ([unverified] against any history): the Franco-Sardinian treaty reported on 4, 8, 11, 15 and 29 March 1746, with the terms the writer had heard for Parma, Piacenza and the Infante; the change of ministry at Naples; fear of an Austrian landing in Abruzzo or Puglia and an embarkation of Croats at Trieste; a French convoy that has not sailed; the Prince of Wales; the Prussian peace.
3. Names that read are listed per letter in READINGS_INTERNAL, including those in the four letters below 65% on the whole-word count. They are not repeated here because several are nomenclator values.
4. [derived] Proposals, not applied: a v1.2 key could add the groups that recur unread here, and one v1.1 value looks wrong in these letters (it gives a negative where a vowel is wanted in at least six words across four letters). Both are for a separate task with its own held-out letters. Key v1.1 was not edited.

## 7. Failures and limits

1. Four letters are below 65% on the whole-word count (R8115, R8114, R8120, R8118).
2. R8120 is the weakest transcription: about 60 small digits a line, 15 flagged lone digits, several blots. A re-read at higher zoom would be a new transcription version.
3. R8114 page 2 and R8113 carry runs that are fully in the key but give no sense. Those are most likely my miscounts in the large loose hand where a small chevron can be a 7 or a 2.
4. The S, E and N judgements are one reader's. Two changes to a word were counted N even where the word is plain to a reader (for example a verb in R8114 line 1), so the figures lean low there; one-group slips were counted E, not S.
5. Dates and folios were read from the page heads; R8123's folio is unclear. Clear-text words were read quickly, not letter by letter.
6. The stamp times are 22 Dec 2026 UTC; file names carry 23 Dec 2026, the Brisbane date.
7. No fresh prior-art check was run in this task: S2-01 PRIOR_ART.md stands, with its NOT CHECKED list.
8. No profile.json, NOTES.md or Cyphersolver write-up: internal lead, not asked for. LEAD-STATE not appended, as instructed.
9. Names and history in the gists are from memory and are not checked.
10. First attempts that failed and were redone: third-width crops of R8128 (too little of each line); two wrong band ranges on R8120 page 2 (lines missed, then re-cut); an extra digit and a wrong first group in R8117 line 1 (corrected before the freeze, see section 2).

## 8. Files and stamps

| Folder | Label | Manifest SHA-256 | RFC 3161 verified |
|---|---|---|---|
| T1_transcription | transcription v1.0 freeze, 10 records, before any decode | bbb14d5b73d516a0f4d451a862c64ea9fb0ae94f2a71fc6d62d92a55db827592 | 4/4, 14:28:11 UTC |
| T2_transcription_R8128 | transcription v1.0 freeze, R8128, before any decode | 636b3f8b0616f51d50b0dd6dc583cd59a67865bb7dd5c2e610a4995b115cbb74 | 4/4, 14:32:37 UTC |
| D1_decode_v1.1 (stamps_prev_1) | first-pass decode v1.1, before scoring | 3c4e9552b7c0996ed66087d0d258b9518811c40dde607a80aad2b6f8fa256e65 | 4/4, 14:33:07 UTC |
| D1_decode_v1.1 | decode v1.1, strict count, lists, controls | 9481eb1f280f521202351a9d7d601d49681e5de2f2ef1a1af9752b70958c6b24 | 4/4, 14:36:11 UTC |
| D2_decode_v1.0_compare | comparison decode v1.0, automatic comparison, controls | efb9e248e43be0be94f19fa7520e6f2ce86499f6a1429abb1d7b66a7688e8915 | 4/4, 14:37:24 UTC |

All stamp times are 22 Dec 2026 UTC. File SHA-256: transcription v1.0 (10 records) 69711ba5...780f6e12; transcription R8128 v1.0 083f2643...089800b7; first-pass decode v1.1 9cf4a620...17f661d6; score_v1.1.txt e314fd13...0ca8939e; lists_v1.1.json 8593d8f8...1ea31b5; controls_v1.1.json 375bdb64...c448851; comparison decode v1.0 fbcb4aec...5cbc013; auto_compare a9e76995...1f90f1; controls_v1.0.json 4de99323...83fb8da.

The stamp for this report folder as a whole is in out/S2_03c/stamps. OpenTimestamps proofs were submitted and are pending.

AI-checked; no person has checked this by hand.
