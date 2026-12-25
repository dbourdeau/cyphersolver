# S2-04 RESULT v1.0, 23 Dec 2026 (internal; no key values in this file)

Task S2-04, Code Breaking, P-CIPHER. Source: British Library Add MS 20620, DECODE R8090 to R8145, research use only, images kept in the workspace. Nothing sent, posted or published. LEAD-STATE not appended, as instructed.

## 1. Bottom line

1. [measured] Key v1.1 (S2-02 proposal, SHA-256 24779a62...28251003, unchanged, not edited) was applied once to four new letters frozen before any decode. Per-unit figures of record: R8090 73/77 = 94.8%; R8107 159/216 = 73.6%; R8091 405/578 = 70.1%; R8092 105/201 = 52.2%.
2. [measured] Whole-word figures (strict floor): R8090 70/77 = 90.9%; R8107 126/216 = 58.3%; R8091 312/578 = 54.0%; R8092 80/201 = 39.8%.
3. [derived] Against our own 65% line: R8090 passes on both counts. R8107 and R8091 pass per unit and fail whole-word. R8092 fails both and is reported as attempted, half transcribed and not read.
4. [measured] Controls: for all four letters the true key ranks 1 of 5,001 at both seeds and the true ciphertext order ranks 1 of 2,001. That includes R8092: the key fits it, the transcription is what fails.
5. [derived] The "hard hand" of early 1745 (R8090, R8091, R8092) is the same system A. Its 2 and 7 are different glyphs at full size; the earlier reader had them swapped. R8090, which S2-01 could not parse at all, now reads almost whole.
6. [measured] Re-reads: R8111 v1.1 changed 3 places and moved per-unit S from 447/565 = 79.1% to 451/565 = 79.8% (+0.7 points) under key v1.1; whole-word is unchanged at 265/565 = 46.9%. R8096 v1.1 changed no digit, so its figures cannot move. v1.0 stays the figure of record for both.
7. [measured] R8101 name group: no evidence came from the four new letters. A re-look at the R8101 image re-read the ten digits after "del Principe di", and under key v1.1 unchanged they give "Galles". A lead, not blind, stamped separately.
8. Check tool: there is no project check tool for this folder. Counts and controls were run by script; commands are below.

## 2. What was transcribed

| Record | Date as read | Images read | Lines | Units | Illegible groups | Lone-digit marks |
|---|---|---|---|---|---|---|
| R8107 | 23 Nov 1745 (triage date) | 1 of 2 (verso blank) | 16 | 216 | 5 | 14 |
| R8092 | 6? Feb 1745 | 1 of 2 (recto only) | 16 | 201 | 5 | 22 |
| R8091 | 6 Feb 1745 (day unsure) | 4 of 4 | 54 | 578 | 8 | 25 |
| R8090 | 29 Jan 1745 as read (triage had 19) | 1 of 1 | 7 | 77 | 0 | 1 |

1. [measured] Units: 216 + 201 + 578 + 77 = 1,072. Lines: 16 + 16 + 54 + 7 = 93. Illegible groups: 5 + 5 + 8 + 0 = 18. Lone-digit marks: 14 + 22 + 25 + 1 = 62. Command: `python3 -I tok.py raw/R8107.txt raw/R8092.txt raw/R8091.txt raw/R8090.txt` (flags.log) and `python3 -I compare.py <key> <transcription> compare_v1.1.json decode_v1.1.py` (compare_v1.1.txt).
2. [measured] Method: pages deskewed, each line cut into three to five strips at full resolution, extra single-stretch zooms on doubtful runs, digits typed glyph by glyph, groups split by the structure-only tok.py. For R8107 a halo-suppressed greyscale cut and the mirrored verso were also tried on the bled lines.
3. [measured] Blindness: no key file was opened and no decoder run before the freeze (stamped 15:01:08 UTC; first decode stamped 15:01:37 UTC). The reader had read earlier RESULT files and a structure-only group frequency count. Key-blind, not context-blind.
4. Doubtful digits with alternatives are listed line by line in the transcription notes (T1_transcription) and marked "?" or "x" in the raw files.
5. R8092 verso was not transcribed: soft focus, bleed and gutter curve together. R8092 is about half a letter.
6. Unit rule: key v1.1 treats a lone digit before a terminator as a mark, not a unit. The unit totals above follow that rule. One lone illegible digit in R8091 is counted as an N unit.

## 3. First-pass figures with arithmetic (key v1.1, one decode)

S = group in the key, in a word not judged nonsense. E = one unit per word that reads only if one group is taken differently. N = group not in the key, every group of a word judged to give no sense, or an ending stuck on an unread nomenclator stem. Whole-word S: every group of a word holding any N or E counts not-S.

| Letter | Units | S | E | N | S + E + N | Per-unit S | Whole-word S |
|---|---|---|---|---|---|---|---|
| R8107 | 216 | 159 | 4 | 53 | 159 + 4 + 53 = 216 | 159/216 = 73.6% | 126/216 = 58.3% |
| R8092 | 201 | 105 | 3 | 93 | 105 + 3 + 93 = 201 | 105/201 = 52.2% | 80/201 = 39.8% |
| R8091 | 578 | 405 | 6 | 167 | 405 + 6 + 167 = 578 | 405/578 = 70.1% | 312/578 = 54.0% |
| R8090 | 77 | 73 | 0 | 4 | 73 + 0 + 4 = 77 | 73/77 = 94.8% | 70/77 = 90.9% |

1. [measured] Command: `python3 -I score_v1.1.py <key v1.1> <transcription v1.0>` in D1_decode; output score_v1.1.txt. The nonsense and emendation word lists are written into the script.
2. [measured] Groups found in the key, no eye judgment: R8107 198/216 = 91.7%; R8092 185/201 = 92.0%; R8091 538/578 = 93.1%; R8090 75/77 = 97.4%. Total 198 + 185 + 538 + 75 = 996 of 1,072.
3. [derived] The gap between "in key" and S is the transcription. R8092: 185 groups are in the key but only 105 sit in words that give sense. The same holds for R8107 lines 1 to 6 and for R8091 page 1 lines 5 to 7 and the right edge of page 4.
4. [derived] This count is harsher than S2-03b's: every fully-in-key word was judged by eye here, lone consonants and split words included, without the corpus vocabulary as a first pass. One reader, no second opinion.
5. [derived] The pooled figures (742/1,072 = 69.2% per unit, 588/1,072 = 54.9% whole-word; 126 + 80 + 312 + 70 = 588) are for completeness only. The per-letter figures bind.

## 4. Controls (key v1.1)

Metric as before: mean log-probability per character under the shared Italian model `it-cinquecento`. [measured] Command: `python3 controls_v1.1.py <key> <transcription>`; outputs controls_v1.1.json and controls_v1.1.log.

| Letter | True | Key shuffles, seed 20261112 (5,000): best, rank of true | Key shuffles, seed 7 (5,000): best, rank of true | Ciphertext shuffles (2,000): best, rank of true |
|---|---|---|---|---|
| R8107 | -2.32 | -3.20, rank 1 | -3.23, rank 1 | -3.48, rank 1 |
| R8092 | -3.03 | -3.32, rank 1 | -3.29, rank 1 | -3.67, rank 1 |
| R8091 | -2.54 | -3.40, rank 1 | -3.34, rank 1 | -3.94, rank 1 |
| R8090 | -1.94 | -3.20, rank 1 | -3.18, rank 1 | -3.73, rank 1 |

1. [derived] Held-out: none of these letters was used to build key v1.0 or the v1.1 proposal, and v1.1 was stamped at 13:25 UTC on 22 Dec before any of them was transcribed.
2. [derived] R8092 has the thinnest margin of any letter so far (-3.03 against a best shuffle of -3.29).
3. Not done: a matched solver run on shuffled ciphertext. The key came from hand reasoning, so there is no solver to re-run. This control has been absent since S2-01.
4. The controls script was run without `-I` because it imports the shared `lang` package from the Cyphersolver checkout by path; it reads no downloaded file.

## 5. Re-reads as transcription v1.1 (v1.0 stays figure of record)

| Letter | Digit places changed | In key, v1.0 text | In key, v1.1 text | Per-unit S v1.0 | Per-unit S v1.1 | Whole-word S v1.0 | Whole-word S v1.1 |
|---|---|---|---|---|---|---|---|
| R8111 | 3 | 513/565 = 90.8% | 514/565 = 91.0% | 447/565 = 79.1% | 451/565 = 79.8% | 265/565 = 46.9% | 265/565 = 46.9% |
| R8096 | 0 | 304/336 = 90.5% | 304/336 = 90.5% | 263/336 = 78.3% | 263/336 = 78.3% | 120/336 = 35.7% | 120/336 = 35.7% |

1. [measured] Both columns are under key v1.1 with the S2-03b word lists; for R8111 v1.1 two list entries were edited to fit the changed words (one word left the nonsense list, two joined the emendation list). Commands: `python3 -I score_v1.1_S2_03b_lists.py <key> <S2-03b transcription>` and `python3 -I score_v1.1_reread_lists.py <key> <v1.1 transcription>` in D2_reread_decode. The v1.0 row reproduces S2-03b table 5b exactly.
2. [measured] R8111 change: S 447 to 451 (+4), E 4 to 6 (+2), N 114 to 108 (-6); 451 + 6 + 108 = 565.
3. Every change, R8111 (3): page 1 line 8, a blot now counted as two digit places not one; page 1 line 13, one doubted 0 read as 2; page 2 line 6, one 3 read as 5 (doubtful). All three give better words after decoding; the words are in READINGS. Full list in T2_reread_v1.1 notes.
4. [measured] Coverage: R8111 page 1 lines 1 to 20 and page 2 lines 1 to 9 re-read; page 2 lines 10 to 12 not re-read. R8096 page 1 lines 1 to 9 re-read; lines 10 to 20 and page 2 not re-read.
5. [derived] Why so little moved: the weak places in both letters are blots and, for R8096 lines 1 to 3, blur in the photograph itself. Full-resolution strips show the same blot or blur. The v1.0 lines were also on screen, so this was a check pass, not an independent reading. Better figures for these two need a better image or a blind second reader, not more zoom.
6. [measured] Controls on the v1.1 re-read under key v1.1: R8111 true -2.64, R8096 true -2.89; rank 1 of 5,001 at both seeds and rank 1 of 2,001 for both.

## 6. R8101 (15 Oct 1745) name group

1. [measured] String search: none of the four new letters or the two re-reads holds the name group in either form. No new evidence from these letters.
2. [measured] The R8101 image was re-opened at that line. The ten digits after "del Principe di" re-read differently from v1.0 (the first reader took a tall digit with the next one hooked to its flag as three digits). With key v1.1 unchanged the re-read groups give "Galles": "del Principe di Galles ... si hanno ... riscontri più che mai. Egli era poco distante dalla capitale di Scozia con gran applauso."
3. [derived] Limits: not blind (the reader knew what kind of name was wanted); one line re-read, not the letter; R8101 not re-scored. The two readings differ in digit count, which a second reader can settle from the image without the key. R8101 v1.0 stays frozen; this is a listed change for a v1.1. Stamped at 15:06:32 UTC in N1_R8101_name_group.

## 7. Gists (full text in READINGS_INTERNAL; names and events [unverified], from memory)

1. R8090 (Jan 1745, 7 lines): on a matter concerning Salas the writer has already said how the nuncio should bear himself and, answering the nuncio's cipher, confirms the same. Name: Salas.
2. R8091 (early Feb 1745): Acquaviva to leave on Friday for a meeting; no time to lose "after the death of" a ruler named by an unread group, twice; be ready for anything; better to add to Gages from "these troops"; talks at Turin with Pallavicini before that death showed little agreement; the nuncio to use the Duke of Sora so that a step is not taken amiss. Names: Acquaviva, Gages, Torino, Pallavicini, Sora.
3. R8092 (early Feb 1745, recto only, not read): something understood from a cipher; a name not to be read in public; the nuncio rightly more careful; the Spaniards dug in. Name: Spagnoli.
4. R8107 (23 Nov 1745): lines 1 to 3 lost to ink bleed; the nuncio should not believe too easily that anyone in Spain is flattering over a matter of Acquaviva's; "we know for certain" the design of [a power] and France on a place named by an unread group. Names: Spagna, Acquaviva, Francia.
5. [derived] Eight nomenclator values are proposed from these letters for a later key (3 likely, 4 tentative, 1 open; 3 + 4 + 1 = 8). Values are in READINGS only. None was applied. Each proposed word falls in alphabetical order between its known neighbours, as S2-02 predicted.

## 8. Failures and limits

1. R8092 is not read: 52.2% per unit, 39.8% whole-word, verso not transcribed.
2. No letter but R8090 reaches 65% on the whole-word count.
3. R8107 lines 1 to 6 are mostly guesses. Per-digit crops, a halo-suppressed cut and the mirrored verso did not recover them. Faint marginal glyphs before lines 3 to 5 were left out.
4. R8091: right-edge digits lost on four lines of page 4; one deleted group; the last lines of page 2 are show-through only.
5. The 2-and-7 glyph rule for the hard hand was fixed before the freeze from glyph shape and structure only. It is supported after the fact by the decode, but one reader set it.
6. Dates: R8091 and R8092 heads were read at overview size only. R8090 reads 29 Jan 1745 against the triage's 19; its Salas subject matches the autumn 1745 letters, so the year wants a second look.
7. The S, E and N judgments are one reader's. No blind second reader for any transcription here.
8. The re-reads were check passes with v1.0 on screen and did not cover every line.
9. No fresh prior-art check was run in this task: S2-01 PRIOR_ART.md stands, with its NOT CHECKED list.
10. No profile.json, NOTES.md or Cyphersolver write-up: internal lead, not asked for.
11. Stamp times are the external services' (UTC, 22 Dec 2026). File names carry the Brisbane date.
12. My error, recorded: after the 15:04 stamps I deleted the Python bytecode cache folders in D1_decode and D2_reread_decode. Those two manifests each list two cache files that no longer exist, and the caches could not be rebuilt byte for byte. Every result file (decode, scores, controls, scripts) still matches the 15:04 manifests [measured: diff of the manifests with the cache lines left out shows only the added stamp files]. Both folders were re-stamped at 15:09 and the earlier stamps are kept beside them. The first compare run in each folder also failed on a missing import and left an empty compare_v1.1.txt in the 15:01 stamp; it was re-run before scoring.

## 9. Files and stamps

| Folder | Label | Manifest SHA-256 | RFC 3161 verified |
|---|---|---|---|
| T1_transcription | transcription v1.0 freeze, 4 new letters, before any decode | 0af9d1700d2790d58ad26c0fda60ab6d425099b15ce7bdbcb3634c17b0b39e19 | 4/4, 15:01:08 UTC |
| T2_reread_v1.1 | re-read transcription v1.1 freeze (R8111, R8096), before any decode | 6e938a377720c818ac7e4478aff4b4548b54986703d1df5e67fa443cbb3aca27 | 4/4, 15:01:13 UTC |
| D1_decode (stamps_prev_1) | first-pass decode with key v1.1, before scoring | 38372a4c92816bb976b0af1a46557803ae8d36f178bef730df7e8a92172232a5 | 4/4, 15:01:37 UTC |
| D1_decode (stamps_prev_2) | decode v1.1, strict count, controls | 2f50a8c1126bdbe8a7b23c9b13f10ac3d4f9679c17b35930b5073896db385cb2 | 4/4, 15:04:06 UTC |
| D1_decode | same result files, re-stamped after two bytecode cache files were removed | 84101c933584ed9565024464aa853db744bb98b3fb8a80350bd69c9bddc6fadc | 4/4, 15:09:48 UTC |
| D2_reread_decode (stamps_prev_1) | decode of the re-read with key v1.1, before scoring | fd8f8b3cec82bee3b10fbb849c8a5248dfebc5725fc97fd99171723fa1070d63 | 4/4, 15:01:40 UTC |
| D2_reread_decode (stamps_prev_2) | re-read: comparison with v1.0, strict count, controls | f8c99d4bf96c3455ab5f9bb32f892d50cf294dcc0ff7c696d335e01be66c0485 | 4/4, 15:04:46 UTC |
| D2_reread_decode | same result files, re-stamped after two bytecode cache files were removed | b22463c7442a1e4b010186c27c11433b792e563a03414788c1b68999570b9cd3 | 4/4, 15:09:52 UTC |
| N1_R8101_name_group | R8101 name group re-read from the image (internal) | a44340d8bedc07b91baabe8c207fe78db7563a747826b6b42956cbe9f79da0e4 | 4/4, 15:06:32 UTC |

1. Transcription file SHA-256: new letters a86c2291...eb40fe52; re-read 3d4deac0...fb81b32b.
2. The stamp for this report folder as a whole is in out/S2_04/stamps. OpenTimestamps proofs were submitted and are pending.
3. The lead brief asked this worker to stamp, which overrides common rule 7 for this task.

AI-checked; no person has checked this by hand.
