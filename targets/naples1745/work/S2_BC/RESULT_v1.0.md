# S2-BC RESULT v1.0, 23 Dec 2026 (internal; no key values in this file)

Task S2-BC, Code Breaking, P-CIPHER. Source: British Library Add MS 20620, DECODE records R8093, R8097, R8100, R8106, R8112, R8121, R8126, R8141 (14 images), research use only, images kept in the workspace. Nothing sent, posted or published. This is a lead, not a find.

## 1. Bottom line

1. [measured] Hands B and C are one cipher, and it is not system A. Key A v1.1 (unchanged) gives no sense on any of the 8 records: against 5,000 key shuffles its rank is between 301 and 4,359 of 5,001.
2. [measured] The second cipher gave way to a ciphertext-only attack. A key of 110 groups (61 two-digit, 49 four-digit) was built on five records (R8093 pages 1 and 3, R8097, R8100, R8106, R8112), frozen and stamped, then applied once to three held-out letters.
3. [measured] First-pass held-out figures (figure of record, per letter, per unit): R8121 328/353 = 92.9%; R8141 490/526 = 93.2%; R8126 336/357 = 94.1%. All three are above our 65% line. The harsher whole-word count gives 85.8%, 75.7% and 79.0%, also above the line.
4. [measured] Controls: the true key ranks 1 of 5,001 at both seeds and the true ciphertext order ranks 1 of 2,001 for each held-out letter. The same solver run on shuffled training text (7 runs) never came near the true text (best -3.61 against -2.84 to -2.86).
5. [derived] The held-out set covers both hands and a letter four years later (8 May 1750), so one key served this file from Sep 1745 to May 1750.
6. [derived] Content: all 8 letters are one file of business with the court of Naples: a joint commission to settle the border (Norcia first) and the Pope's abolition of the "patenti" of foreign ministers in Rome. Gists are in READINGS_INTERNAL_v1.0.md.
7. Check tool: there is no project check tool for this folder. Counts and controls were run by script and the commands are given below.
8. Limits that matter: the transcription was made by me alone with no blind second reader; the S, E and N judgments are mine; one first solver attempt failed and is recorded; no fresh prior-art check was run (S2-01 PRIOR_ART.md stands, with its NOT CHECKED list, and the BL catalogue says the volume holds "decipherings" that I have not seen).

## 2. What was transcribed (step 1)

| Record | Date as read | Folio | Hand | Images | Digits | Role |
|---|---|---|---|---|---|---|
| R8093 | 24 Sep 1745 | 124r, 124v, 125r | C | 3 | 2,109 | training (page 2 left out: gutter damage) |
| R8097 | 5 Oct 1745 | 134 | C | 1 | 760 | training |
| R8100 | 12 Oct 1745 | 139 | B | 1 | 859 | training |
| R8106 | 12 Nov 1745, "con un foglio" | 151r to 152v | B | 4 | 2,623 | training |
| R8112 | 28 Dec 1745 | 165 | B | 1 | 868 | training |
| R8121 | 8 Mar 1746 | 186 | B | 1 | 865 | held out |
| R8126 | 22 Mar 1746 | 195 | C | 1 | 869 | held out |
| R8141 | 8 May 1750 | 292r, 292v | B | 2 | 1,275 | held out |

1. [measured] Digits total: 2,109 + 760 + 859 + 2,623 + 868 + 865 + 869 + 1,275 = 10,228. Images: 3 + 1 + 1 + 4 + 1 + 1 + 1 + 2 = 14. Command: `python3 -I stats.py raw` in T1_transcription.
2. [measured] Method: digits typed glyph by glyph from half-width image bands (plus edge strips where a band cut a line) into one raw file per record. The freeze was stamped at 15:06:48 UTC on 22 Dec (01:06 Brisbane, 23 Dec) before any decode, structure script or key file was touched.
3. [derived] Blindness: key-blind, not context-blind (I had read the S2-01 and S2-02 RESULT files). A blind second reader is still owed for every record.
4. [derived] Weak spots: R8093 page 2 (f.124v) loses 1 to 4 digits at the end of each of its 21 lines in the gutter; R8106 page 2 has about 9 doubtful line ends; R8126 has 7 blotted line starts. Dates and folios are read from the page headings and are [unverified].
5. Folio numbers for R8106 and R8141 pages are my inference from the DECODE image order and the catchword, not read from the leaves.

## 3. Test 1: is it system A in another hand? (step 2)

1. [measured] Tokenised with system A's rules and decoded with key v1.1 (file SHA-256 24779a62...28251003, unchanged), the text is gibberish. In-key share is 70% to 78% only because most two-digit numbers exist in key A.
2. [measured] Flagged lone digits under A's rules: 69, 27, 34, 84, 21, 29, 34, 53 for the 8 records (total 351 in 4,155 units = 8.4%), against about 1.3% in the system-A letters of S2-02 (55 in 4,096). The structure does not fit.
3. [measured] Control, same metric as S2-01 (mean log-probability per character, model `it-cinquecento`), 5,000 key shuffles at each seed:

| Record | True | Seed 20261112: best, rank of true | Seed 7: best, rank of true |
|---|---|---|---|
| R8093 | -4.47 | -4.22, rank 301 | -4.14, rank 381 |
| R8097 | -4.47 | -3.99, rank 1,316 | -3.89, rank 1,328 |
| R8100 | -4.46 | -3.91, rank 892 | -4.02, rank 968 |
| R8106 | -4.47 | -4.17, rank 829 | -4.13, rank 911 |
| R8112 | -4.65 | -3.98, rank 3,169 | -4.02, rank 3,152 |
| R8121 | -5.00 | -4.14, rank 4,336 | -4.11, rank 4,359 |
| R8126 | -4.54 | -3.98, rank 1,875 | -4.04, rank 1,941 |
| R8141 | -4.55 | -4.17, rank 1,193 | -4.19, rank 1,183 |

4. [derived] Verdict: not the same system. Commands: `python3 -I test_keyA.py <key v1.1> <raw>` and `python3 -I controls_keyA.py <key v1.1> <raw>` in D1_test_keyA. No ciphertext-shuffle control was run for this negative test.

## 4. Structure of system B/C (step 3, structure only)

1. [measured] One digit is the word terminator, and it is a different digit from system A's. Tested for every digit: the share of "lone digit left before the terminator" is 6% (hand B) and 11% (hand C) for that digit and 42% to 58% for the other nine (struct1.txt).
2. [measured] Hands B and C share the same terminator, the same six most frequent groups and the same repeated words, so they are one system (struct2.txt).
3. [measured] It is not a digit relabelling of system A: over all 362,880 relabellings that carry A's terminator to this one, the best cosine between group-frequency profiles is 0.72 (a true relabelling would be near 1) (struct3.txt).
4. [derived] Found while reading: one leading digit marks a four-digit nomenclator group (any digits may follow, the terminator digit included). With that rule the lone digits in the five training records fall from 53 to 33 in about 2,635 groups, and the three held-out letters show 1, 5 and 2.
5. [derived] Two-digit groups are single letters (vowels and common consonants have two or three groups), syllables and short words. 73 distinct two-digit groups occur in training; 97 distinct four-digit groups.
6. [derived] The four-digit groups are an alphabetical nomenclator over most of their range: proposed values run G, M, N, P, R, S, T, V as the number rises. This gave a bracket for unread groups and is itself a check on the reading.
7. [derived] A lone digit before a terminator is a mark: one digit is a full stop (13 uses in training), another a comma-like mark (6); the rest are not understood and several sit in damaged runs.

## 5. Key building and order of events (all stamped)

1. Solver pass 1 FAILED and is kept on file: annealing with letters and syllables, scored by language model alone, converged on runs of one letter for the true text and for shuffled text alike (scores -1.88 and -1.88). Cause: no constraint on letter frequencies, and an empty value was allowed.
2. Solver pass 2: letters only, language model plus a penalty for departing from Italian letter frequencies. True training text reached -2.85 per character and readable Italian; the shuffled control reached -3.67. Stamped at 15:37:45 UTC before any refinement.
3. [measured] Three true-text runs (seeds 1, 2, 3) agree with the frozen key on the single-letter groups for 98.2%, 97.0% and 98.9% of uses (29, 27 and 30 of 32 groups).
4. Refinement by repeats in context: syllables, short words, the four-digit rule and 49 nomenclator values, each from repeated use in the training text. 29 of the 110 values are marked tentative in the key file.
5. Key v1.0 frozen and stamped at 15:42:47 UTC (file SHA-256 552b06a6...868284e0).
6. One scripted decode of the three held-out letters, stamped at 15:43:13 UTC before scoring. Then the strict count and the controls, stamped at 15:56:49 UTC.
7. Not disclosed here: no key values appear in this file.

## 6. Held-out figures with arithmetic (figure of record)

Unit = one cipher group (two-digit or four-digit). Terminators and lone-digit marks are not units. S = group in the frozen key, inside a word that reads as Italian in context. E = every key group of a word that reads only if one group is taken differently. N = group not in the key; or a key group in a word that gives no sense; or a key group whose value does not fit there; or letters stuck on an unread stem.

| Letter | Hand | Units | S | E | N | S + E + N | Per-unit S | Whole-word S | Not in key |
|---|---|---|---|---|---|---|---|---|---|
| R8121 (8 Mar 1746) | B | 353 | 328 | 10 | 15 | 353 | 328/353 = 92.9% | 303/353 = 85.8% | 8 |
| R8141 (8 May 1750) | B | 526 | 490 | 2 | 34 | 526 | 490/526 = 93.2% | 398/526 = 75.7% | 14 |
| R8126 (22 Mar 1746) | C | 357 | 336 | 7 | 14 | 357 | 336/357 = 94.1% | 282/357 = 79.0% | 9 |

1. [measured] Command: `python3 -I score_v1.0.py <key v1.0>` in D2_decode; output score_v1.0.txt. The S, E and N word lists, with a reason for each, are written into score_v1.0.py so they can be checked.
2. [measured] Where N comes from. R8121: 8 groups not in key + 4 groups of one nonsense word + 1 value that does not fit + 2 endings on unread stems = 15. R8141: 14 not in key + 5 groups of one nonsense word + 1 value that does not fit + 14 letters stuck on unread stems (2 + 3 + 1 + 4 + 4) = 34. R8126: 9 not in key + 5 letters stuck on unread stems (3 + 2) = 14.
3. [measured] Where E comes from. R8121: one word with a doubled group (10 groups). R8141: one two-group word that is one group off. R8126: one four-group word that is one group off, plus three groups after a name (4 + 3 = 7).
4. [derived] The pooled figure (1,154/1,236 = 93.4%) is for completeness only. The per-letter figures bind.
5. [measured] Training set, for information only (circular, the key was built on it): groups in key R8106 1,045/1,076; R8100 340/348; R8112 347/353; R8097 301/305; R8093 840/859 (all three pages).

## 7. Controls

Metric: mean log-probability per character of the decoded words under `it-cinquecento`. [measured] Command: `python3 -I controls_v1.0.py <key v1.0>` in D2_decode; output controls_v1.0.json.

| Letter | True | Key shuffles, seed 20261112 (5,000): best, rank of true | Key shuffles, seed 7 (5,000): best, rank of true | Ciphertext shuffles (2,000): best, rank of true |
|---|---|---|---|---|
| R8121 | -2.11 | -3.69, rank 1 | -3.68, rank 1 | -3.66, rank 1 |
| R8141 | -2.15 | -3.89, rank 1 | -3.82, rank 1 | -3.86, rank 1 |
| R8126 | -2.24 | -3.73, rank 1 | -3.64, rank 1 | -3.82, rank 1 |

1. [measured] Solver on shuffled ciphertext (the same solve2.py, unchanged, on the training text with its groups shuffled): seeds 20261112, 7, 101, 102, 103, 104, 105 gave -3.67, -3.64, -3.64, -3.62, -3.68, -3.67, -3.61. True text, seeds 1, 2, 3: -2.85, -2.86, -2.84. The worst true run ranks 1 of 8 against the 7 shuffled runs. Seven shuffles is a small sample; it shows the solver does not make Italian out of noise, not a p-value.
2. [derived] Held-out test: the three letters were not used to build the key; they include both hands and a letter of 1750 written by a later clerk.
3. Not done: a held-out test of the key v1.1 proposal. No untouched text is left in this system.

## 8. Key v1.1 proposal (not applied)

1. [derived] Five v1.0 nomenclator values look wrong in the light of the held-out letters and the alphabetical order, and 18 new values or unresolved notes are listed, each with its evidence, in K3_key_v1.1_proposal. None was applied to any figure.
2. [measured] In the training text 48 of the 97 distinct four-digit groups have no value in key v1.0 (53 uses, so nearly all occur once). [derived] Seven of them are in the 67xx and 68xx range, which looks like dates or numerals.

## 9. Leads (none is a find)

1. The volume holds two ciphers used side by side by the same office for the same nuncio: system A for general despatches (48 records by look) and system B/C for one negotiation (8 records). S2-01 guessed that hand B was for enclosures; the readings point instead to a subject-specific cipher. [derived]
2. Content leads, all [unverified]: the 1745 abolition of the patenti and the naming of Cardinals Alessandro [Albani] and Acquaviva as the offenders; the Norcia border commission of 1745 to 1746 and its stalling in 1750 over the Neapolitan commissioner Don Angelo Cavalcanti.
3. The enclosed "foglio" of 12 Nov 1745 (the draft preliminaries) is not in these images. If it survives it would be an outside check on R8106.
4. The BL "decipherings" in the same volume remain the plain outside check for both systems. Asking the BL is an Outlook draft for the owner, not done here.

## 10. Failures and limits

1. Solver pass 1 failed as described in section 5.
2. The transcription is one reader's, unverified; R8093 page 2 is damaged and reads only in pieces; it was kept out of training and out of every figure.
3. Runs that do not read in training: about 6 stretches in R8106 (mostly lines whose ends touch the gutter on f.151v) and R8093 page 1 lines 18 to 20. They are most likely digit slips in my transcription and were not re-read.
4. S, E and N are one reader's judgment. The gists carry bracketed guesses that are not part of any figure.
5. Folios of multi-page records and all dates are [unverified].
6. No fresh prior-art check; no blind second reader; no profile.json, NOTES.md or Cyphersolver write-up (internal lead, not asked for). LEAD-STATE not appended, as instructed.
7. No permission prompt blocked the work, so nothing was added to the overnight allow list.

## 11. Files and stamps (out/S2_BC)

| Folder | Label | Manifest SHA-256 | RFC 3161 verified |
|---|---|---|---|
| T1_transcription | transcription v1.0 freeze, before any decode | e838116795d63af5337bbf2c4a3e8ed957634971103078e0ea30b0687b594ebb | 4/4, 15:06:48 UTC |
| K1_key_build (stamps_prev_1) | solver pass 2 raw output, before refinement | 1f391788dbc609bd06f9e20a85b614dd5c4f79875718cf415421c2336005c81c | 4/4, 15:37:45 UTC |
| K2_key_frozen | key v1.0 freeze, before held-out decode | eed7a9a5febdf7eea4ab4da5ed8613def5b0eaf3e5087871dbf163851335a632 | 4/4, 15:42:47 UTC |
| K1_key_build | working files at key freeze | 7db755f768faca1bad754992d0ead67728bfbc3cee8bfb502dc8aea268b778f5 | 4/4, 15:42:52 UTC |
| D2_decode (stamps_prev_1) | first-pass held-out decode, before scoring | 18841af4dbfebe0f80b11c1f11a1b0a66d27a72a074b9c631252b32d482872b6 | 4/4, 15:43:13 UTC |
| A1_structure | structure analysis | 0c4cf213a62ae603d222550731f1969b52d83f9f1ae4389dd06bd5394a4b0f00 | 4/4, 15:56:39 UTC |
| D1_test_keyA | key A test and controls | 5abc5e5a50a26ceaf6ee4bfc3d5a45ff4c87a031fd20a5ef3c50482e88d28615 | 4/4, 15:56:43 UTC |
| C1_solver_control | solver on true and shuffled text | bd8163e1ed471b037f011c95ddcaa8e36acc1238b7d4411d304513b31eba8aa4 | 4/4, 15:56:46 UTC |
| D2_decode | decode, strict count, controls | a027fb6929a4e98b907bc2175468516e670d143381108f851ee044676d69e861 | 4/4, 15:56:49 UTC |
| K3_key_v1.1_proposal | key v1.1 proposal, not applied | 0e82f713d77a01df315d508742140fcba4c1c6fd1af26fe5388a1cc6df6908e0 | 4/4, 15:56:52 UTC |

All times are 22 Dec 2026 UTC (23 Dec Brisbane). The stamp for this report folder as a whole is in out/S2_BC/stamps. OpenTimestamps proofs were submitted and are pending. The lead brief asked this worker to stamp, which overrides common rule 7 for this task.

AI-checked; no person has checked this by hand.
