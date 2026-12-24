# S2-02 RESULT v1.0, 22 Dec 2026 (internal; no key values in this file)

Task S2-02, Code Breaking, P-CIPHER. Source: British Library Add MS 20620, DECODE R8090 to R8145, research use only, images kept in the workspace. Nothing sent, posted or published. This is batch 1 only: 6 of the remaining system-A records.

## 1. Bottom line

1. [measured] Key v1.0 (frozen in S2-01, unchanged) reads six more letters from March to May 1746 on a first pass. Per-unit figures of record: R8135 406/433 = 93.8%; R8129 825/946 = 87.2%; R8125 552/637 = 86.7%; R8127 788/909 = 86.7%; R8131 291/353 = 82.4%; R8119 633/818 = 77.4%. All six are above our 65% line.
2. [measured] The harsher whole-word count (a word with any unread group counts as wholly unread) is far lower: 69.5%, 49.2%, 49.1%, 49.5%, 49.0% and 36.2% in the same order. Five of the six fall below 65% on that count. The main cause is one very common letter group that key v1.0 does not hold.
3. [measured] Controls: for all six letters the true key ranks 1 of 5,001 at both seeds and the true ciphertext order ranks 1 of 2,001.
4. [measured] The transcription was frozen and stamped before the key file was opened or any decoder run in this session.
5. [derived] A key v1.1 is proposed (11 two-digit groups, 28 nomenclator values, two structural rules) and frozen separately. It was NOT applied to any figure here.
6. Not done: 34 system-A records remain untranscribed (48 - 8 from S2-01 - 6 here = 34), including R8091. This is a lead, not a find. Check tool: there is no project check tool for this folder; counts and controls were run by script.

## 2. What was transcribed

| Record | Date as read | Folios | Images | Units | Clear words mixed in |
|---|---|---|---|---|---|
| R8119 | 1 Mar 1746 | 181r-v, 182r | 3 | 818 | no |
| R8125 | 22 Mar 1746 | 193r-v, 194r | 3 | 637 | yes |
| R8127 | 25 Mar 1746 | 197r-v, 198r | 3 | 909 | no |
| R8129 | 5 Apr 1746 | 202r-v, 203r | 3 | 946 | yes |
| R8135 | May 1746 (day unclear) | 245r-v, 246r | 3 | 433 | yes |
| R8131 | 12 Apr 1746 | 207 | 1 | 353 | no |

1. [measured] Units total: 818 + 637 + 909 + 946 + 433 + 353 = 4,096. Images: 3 + 3 + 3 + 3 + 3 + 1 = 16.
2. [measured] Method: digits typed glyph by glyph from half-width image bands into raw files, then split into groups by a structure-only script (tok.py). No decoder was run and the key file was not opened until the freeze was stamped.
3. [derived] Limit on blindness: I had read the S2-01 RESULT and READINGS files (decoded text of eight other letters) and the S2-01 held-out digit transcription. So the reading is key-blind but not context-blind. A blind second reader is still owed for each letter.
4. Image order: in R8125, R8129 and R8135 the DECODE page order is not the reading order (recto, verso, then the next recto). The reading order used is given in each record header.

## 3. First-pass figures with arithmetic

Unit = one cipher group (two-digit, or four-digit beginning with 9). Terminators, stop marks and clear words are not units. A lone digit that fits no rule and an illegible group each count as one N unit (harsher than leaving them out). S = group in the frozen key, inside a word that reads as Italian. E = the word reads only if one group is taken differently. N = group not in the key, or any group of a word judged to give no sense, or a letter ending stuck on an unread stem.

| Letter | Units | S | E | N | S + E + N | Per-unit S | Whole-word S |
|---|---|---|---|---|---|---|---|
| R8119 | 818 | 633 | 0 | 185 | 818 | 633/818 = 77.4% | 296/818 = 36.2% |
| R8125 | 637 | 552 | 6 | 79 | 637 | 552/637 = 86.7% | 313/637 = 49.1% |
| R8127 | 909 | 788 | 5 | 116 | 909 | 788/909 = 86.7% | 450/909 = 49.5% |
| R8129 | 946 | 825 | 11 | 110 | 946 | 825/946 = 87.2% | 465/946 = 49.2% |
| R8135 | 433 | 406 | 3 | 24 | 433 | 406/433 = 93.8% | 301/433 = 69.5% |
| R8131 | 353 | 291 | 1 | 61 | 353 | 291/353 = 82.4% | 173/353 = 49.0% |

1. [measured] Command: `python3 -I score_v1.0.py <key v1.0> <transcription v1.0>` in D1_decode; output in score_v1.0.txt. Key file SHA-256 a7ba600e...1cc3b21, the S2-01 frozen file, unchanged.
2. [measured] Where N comes from (groups not in key + other): R8119 161 + 24 = 185; R8125 65 + 14 = 79; R8127 91 + 25 = 116; R8129 81 + 29 = 110; R8135 21 + 3 = 24; R8131 41 + 20 = 61. "Other" is words judged nonsense plus endings on unread stems.
3. [measured] Groups not in key, all six letters: 460 of 4,096. Of these, 108 are one two-digit group and 52 another (both already proposed in S2-01), 55 are flagged lone digits (30 + 11 + 5 + 5 + 3 + 1) and 22 are illegible groups. 108 + 52 + 55 + 22 = 237; the other 460 - 237 = 223 are rarer two-digit groups and nomenclator groups.
4. [derived] The per-unit figure is the kinder one: a known group inside a word that also holds an unknown group still counts S. The whole-word figure is the strict floor. Both are given so neither flatters.
5. [derived] The pooled figure (3,495/4,096 = 85.3%) is for completeness only. The per-letter figures bind.
6. The S, E and N word lists were judged by me by eye on the first-pass decode and are written into score_v1.0.py so they can be checked.

## 4. Controls

Metric as in S2-01: mean log-probability per character under the shared Italian model `it-cinquecento`. [measured] Command: `python3 -I controls_v1.0.py <key> <transcription>`; output in controls_v1.0.json.

| Letter | True | Key shuffles, seed 20261112 (5,000): best, rank of true | Key shuffles, seed 7 (5,000): best, rank of true | Ciphertext shuffles (2,000): best, rank of true |
|---|---|---|---|---|
| R8119 | -2.48 | -3.57, rank 1 | -3.66, rank 1 | -3.92, rank 1 |
| R8125 | -1.99 | -3.59, rank 1 | -3.57, rank 1 | -3.87, rank 1 |
| R8127 | -2.16 | -3.67, rank 1 | -3.69, rank 1 | -3.89, rank 1 |
| R8129 | -2.03 | -3.73, rank 1 | -3.72, rank 1 | -4.01, rank 1 |
| R8135 | -1.99 | -3.61, rank 1 | -3.66, rank 1 | -3.78, rank 1 |
| R8131 | -2.21 | -3.59, rank 1 | -3.53, rank 1 | -3.73, rank 1 |

1. [derived] Held-out test: none of these six letters was used to build key v1.0 (built on 1752 to 1753 letters).
2. Not done: a matched solver run on shuffled ciphertext. As in S2-01 the key came from hand reasoning, so there is no solver to re-run.

## 5. Key v1.1 proposal (structure only here; values are in K2_key_v1.1_proposal)

1. [derived] 11 two-digit groups and 28 nomenclator values are proposed, each with an evidence line and a confidence tag (firm 3, likely 20, tentative 16; 3 + 20 + 16 = 39).
2. [derived] Mirror rule: for eight single letters the digit-reversed pair of a known group seems to be a second group for the same letter. Seen for eight letters; not tested on the rest.
3. [derived] Lone digits before a terminator look like punctuation or nulls, not misreads. Besides the two stop marks known from S2-01, a third lone digit occurs 30 times and a fourth 11 times. If so, most of the 55 flagged lone digits are real marks and the transcription is better than the flags suggest.
4. [derived] The nomenclator looks alphabetical: proposed values for neighbouring numbers fall in alphabetical order, which gives a way to bracket unread groups.
5. [derived] Three v1.0 values look suspect and are listed in the proposal file. None was changed.
6. v1.1 needs its own fresh held-out letters before it carries any figure.

## 6. Leads (none is a find)

1. Key v1.0 now reads 14 records (8 in S2-01, 6 here) from Oct 1745 to Sep 1753. The 34 untranscribed system-A records are the plain next step. The 1746 hand of R8125, R8129 and R8135 is the easiest; R8131, R8133, R8136 and R8139 are full one-page letters in that period.
2. Content, from the gists in READINGS_INTERNAL ([unverified] against any history): the Asti surprise and the French minister in Turin, March 1746; the change of first minister at Naples and a caution about Tanucci; refugees and deserters at Ascoli; Austrian troops and the port of Goro.
3. The BL "decipherings" in the same volume remain the outside check. Asking the BL is an Outlook draft for the owner, not done here.

## 7. Failures and limits

1. Only 6 records done. R8091, the first on the list, was opened and set aside: its hand writes 2 and 7 almost alike, the same trouble S2-01 had with R8090. R8090, R8091 and R8092 (early 1745) likely need a different approach or a human reader.
2. R8119 was read first and badly: its clerk's 1 and 7, and 0 and 6, look alike, and 67 of its 837 two-digit groups never occur in the S2-01 transcriptions. It was not re-read before the freeze. About a third of it does not read.
3. R8127 is heavily blotted. R8131 has runs of the same digit that are hard to count; one high zoom was used on three lines before the freeze.
4. First attempt at full-width image bands was too small to read and was dropped; half-width bands were used throughout.
5. The S, E and N judgments are one reader's, with no second opinion.
6. The whole-word figure is below 65% for five letters under key v1.0.
7. Gists were read with the v1.1 proposal in mind and are not first-pass output. Names and context are from memory.
8. No fresh prior-art check was run in this task: S2-01 PRIOR_ART.md stands, with its NOT CHECKED list.
9. No profile.json, NOTES.md or Cyphersolver write-up: internal lead, not asked for. LEAD-STATE not appended, as instructed.
10. Hands B and C not attempted, as instructed: R8093, R8097, R8100, R8106, R8112, R8121, R8126, R8141.

## 8. Still to transcribe (system A by look, 34 records)

R8090, R8091, R8092, R8094, R8095, R8096, R8098, R8099, R8101, R8103, R8104, R8105, R8107, R8108, R8109, R8110, R8111, R8113, R8114, R8115, R8116, R8117, R8118, R8120, R8122, R8123, R8124, R8128, R8132, R8133, R8134, R8136, R8138, R8139. R8102 is only two lines done.

## 9. Files and stamps

| Folder | Label | Manifest SHA-256 | RFC 3161 verified |
|---|---|---|---|
| T1_transcription | transcription v1.0 freeze, before any decode | a060ea96d09940f92eb2b8eeeb647d49741d469f7c7c07fbf0d16a4eedcdb0a8 | 4/4, 13:20:28 UTC |
| D1_decode (stamps_prev_1) | first-pass decode, before scoring | 850981ebac8f492aaaf1832ce42f57dd6d907a05b9d61d9664639cf0da669c4c | 4/4, 13:20:54 UTC |
| D1_decode | decode, strict count, controls | d12dc29c063300c83e910ae5335a96c3fc319f8407e6bc8ae8f489cf4fda3cff | 4/4, 13:24:11 UTC |
| K2_key_v1.1_proposal | key v1.1 proposal, not applied | 3efc3ba14834e1321ef70ea363b94816fab3cf21ffc946ec215a4b0c409c70de | 4/4, 13:25:04 UTC |

The stamp for this report folder as a whole is in out/S2_02/stamps. OpenTimestamps proofs were submitted and are pending. The lead brief asked this worker to stamp, which overrides common rule 7 for this task.

AI-checked; no person has checked this by hand.
