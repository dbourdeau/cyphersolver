# Karl XI to Bengt Oxenstierna, Stockholm, 21 and 30 October, 18 November and 2 December 1674: cipher numbers with period glosses (Riksarkivet, Ericsbergsarkivet vol. 289, A0040370)

Status: read from existing decipherment (the interlinear one of 1674; key partial; transcription of the numbers of four letters by two readers; the period interlinear decipherment re-read as running Swedish on 22 Dec 2026; number table version 1 tested once on the held-out glosses of 18 Nov and version 2 once on those of 2 Dec; version 3, set from the corrected glosses, not measured; no decipherment of our own claimed)

30 December 2026: the letters of 21 and 30 October and 18 November 1674 set to read: after a new look at the doubtful words of the decipherment of 1674, 108 of 111, 86 of 89 and 157 of 164 are made out; all four letters 370 of 383 (96.6%). The class stays already solved.

Stockholm, Riksarkivet, Ericsbergsarkivet, *Svenska kungliga autografer, kronologiskt*, SE/RA/720266/01/Vol. 282-302/289 (IIIF `https://lbiiif.riksarkivet.se/arkis!A0040370/manifest`, 408 images, caption *Karl XI:s brev till Bengt Oxenstierna*). The letters are from King Karl XI at Stockholm to his extraordinary legate Bengt Oxenstierna at Vienna. Cipher numbers are on images 109, 111, 112 (letter of 21 Oct 1674), 123, 126, 127 (30 Oct 1674), 128-132 (18 Nov 1674) and 135 (2 Dec 1674; images 133, 134 and 136 hold the clear text of that letter, and a folded flap on 134 shows the left ends of the number lines of 135). An arrival note on the letter of 30 Oct (images 124-125, seen at low resolution in a triage, not transcribed here) gives its presentation at Vienna on 26 Nov 1674. No image is reproduced or copied into this folder.

## What is claimed, and what is not

Claimed (all measured, see below): a transcription of the numbers and glosses by two readers; a list of where they differ; a table of 123 numbers (version 1) whose learned values predicted the held-out glosses of 18 Nov better than controls, and a table of 151 numbers (version 2, learned on 21 Oct, 30 Oct and 18 Nov) whose values predicted the held-out glosses of 2 Dec better than controls.

Added on 22 Dec 2026: the period decipherment written between the lines, re-read as running Swedish (`glosses_corrected.tsv`), and a table set from it (`key_v3_from_corrected_glosses.tsv`); see the section "The glosses are a running decipherment".

Not claimed: a first reading of the letters (a contemporary had deciphered them between the lines), a complete key, or a measured accuracy for table version 3. The deciphering hand is not identified, and it can itself be wrong in places.

Outcome (22 Dec 2026): **read from existing decipherment**, key state partial. The text comes from the interlinear decipherment of 1674, which covers every enciphered word we can make out. Of its 383 words, 331 (86.4%) are read with no doubtful letter: 98 of 111 (21 Oct), 77 of 89 (30 Oct), 137 of 164 (18 Nov) and 19 of 19 (2 Dec). The number table was recovered from that decipherment and adds no word to the text.

## Prior art

Checked read-only on 21 Dec 2026 against `origin/main` at 7f09f26b126: `catalogue.json`, `research/leads.json`, `unsolved.htm`, `targets/*`, `docs`, `research`. The cipher A0040370 appears only as one row of the series-level Riksarkivet paging units (`research/sweep_2026-11-11_riksarkivet_paging/units.json`, no lead). No target, lead or catalogue entry for this volume or these letters; `targets/bender1712` is the same fonds, volume 292 (A0040373), another reign. Pull requests (GitHub search of all states for "Ericsberg", the shelfmark and "Karl XI") returned only #1563 and #2516, both Karl XI 1677-78 material.

Completed on the same day, in a read-only pass without download or account: DECODE (de-crypt.org record lists): "Ericsberg", "Ericsbergs", "A0040370" and "Bengt" return no record; "Riksarkivet" returns 172 records, all read, none dated 1674 and none from Ericsbergsarkivet or Karl XI (Oxenstierna family papers of 1628-1646, Erik Brahe's diary, a series of cipher-key sheets dated 1600-1699 without a 1674 identification); "1674" returns 36 records, none Swedish from the Riksarkivet (the nearest, R-1012 to R-1015, are Spanish letters from the Spanish ambassador in Sweden, Dec 1674, another chancery); "Karl XI" returns one unrelated record (1795-99). Cryptiana: the index has no entry for Sweden, Karl XI, Oxenstierna or Ericsberg; the page on German ciphers 1540-1815 mentions Sweden only for Charles XII; a domain-restricted web search returns nothing. Web searches for the letters, their recipient and a key return nothing specific. What was **not** asked: in DECODE the exact forms "Carl XI", "Kungl. Maj:t", "Magnus Gabriel De la Gardie", "Sweden" (list too long, not read) and page 2 of "Oxenstierna", with no filter by country or language; in Cryptiana only the index and the German page were read (not the Danish page, the nomenclator page or the article PDFs) and the site has no full-text search; no Swedish edition database was queried directly; Alvin, Zenodo and printed editions were not searched on that day (printed editions: see "Prior art for the letters themselves", 22 Dec). The absence of a result is not proof that no earlier work exists; DECODE searches the records, not the contents of the images.

## The transcription

Two Claude agent readers (A and B), in separate sessions, read the full-resolution images of the Riksarkivet and wrote each their own file. Neither saw the other's file, the other's notes, any key, or any prior analysis (stated in B's notes; A's notes state no outside file consulted). The files are given as written, in `transcription_*.txt`, with the groups of numbers, the gloss above each, whether an arc is drawn under the group, and the reader's own note (French, verbatim). The readers' passes: A made two passes on the letter of 21 Oct, a second pass mostly on images 123 and 126 for 30 Oct and no systematic second pass for 18 Nov; B made one pass with checks for 30 Oct and two passes for 18 Nov. One person has checked 27 positions against image crops, 7 of them controls where the two readers agree; nothing else in the transcriptions has been checked by a person. The 20 other positions are numbers on which A and B differ (`human_check_211.tsv`, rule in `human_check_211_rule.md`); the transcription files are left as the readers wrote them.

Group boundaries differ between A and B in places (A has 162 groups against B's 144 on 21 Oct, for example); the numbers themselves are compared as streams.

| Letter | Numbers (A = B) | Agree on a clean number | Positions that differ |
|---|---:|---:|---:|
| 21 Oct 1674 (109, 111, 112) | 535 | 512 (95.7%) | 23, in 21 rows |
| 30 Oct 1674 (123, 126, 127) | 397 | 387 (97.5%) | 11, in 11 rows |
| 18 Nov 1674 (128-132) | 757 | 738 (97.5%) | 19, in 19 rows |
| 2 Dec 1674 (135) | 72 | 61 (84.7%) | 10 numbers in 9 rows, plus 1 row where both wrote the same doubtful string |

The two readers also counted the same number of numbers per image (A and B, 535, 397, 757 and 72, with the same 22 groups on image 135). On 30 Oct the 11 positions are 10 numbers: one 253 on image 123 is placed at different points by the two readers and counts twice. The letter of 2 Dec has the lowest agreement (61 of 72): the readers differ on 10 numbers (two of them in one position), including 88 against {88|85}, 1?289 against 289, 28 against {28|128}, 57 against {57|157}, 2{9|4}98 against 2998, and the last digits of 28{0|3}; the opening hook of an arc, which reader A writes as "(", is a source of the doubtful 1 before 28, 57 and 289. Reader B's second pass on image 135 was partial (a re-check of the doubtful digits only), reader A made two full passes. Agreement between readers is not accuracy: a shared misreading of a faint digit would not show. The disagreements are in `disagreements.tsv`; "agreed" means the two readers wrote the same string with no `?` or `{a|b}` in it (none of the identical strings was doubtful).

The triage at low resolution warned that 1/7, 3/5/8, 4/9 and 0/6 are easily confused. The readers' notes mention ink blots, overwriting and arc hooks touching digits (for example on images 112, 130 and 132). There are 34 distinct four-digit numbers among the clean strings (such as 1281, 1289, 1495, 1636, 2998, 3525).

## Transcription doubts

All doubtful signs are in `disagreements.tsv` (61 rows: 53 positions in 51 rows for the first three letters, then 10 rows for 2 Dec of which one is a string written identically by both readers but doubtful in both, 3{5|8}{3|0}). On 22 Dec 2026 one person re-read 20 of them (30 Oct and 18 Nov): 18 now have a probable number and 2 remain doubtful (`human_check_211.tsv`). The others have not been settled against a third reading or by a person, and `disagreements.tsv` is left as it was. Entries still open: every row with `?` or `{a|b}`, for example 1?8 on image 109 (four occurrences, centre digit 0, 3 or 9), 25'81 on image 130 (a mark between 5 and 8), 2998 against 299{8|5} on image 131, 308 against 308? on image 129, 2{9|4}98 against 2998 on image 135. These stay marked and none was used to drive a conclusion; the learned table was built from groups as each reader wrote them, so a misreading is a source of noise, not a hidden input.

## The table, version 1 (`key_v1_used_for_D.tsv`)

This is the table as it stood for the measurement of 18 November; `key.tsv` now holds version 2 (see "The table, version 2" below).

Method. Each number is given a value of nothing (null), one letter, two to four letters or a longer string (a word or fragment); each glossed group is aligned, in order and contiguously, to its gloss; the values are learned by expectation-maximisation (30 iterations, smoothing 1). Gloss normalisation: case ignored, ß to ss, å ä to a, ö to o, w to v, fragments joined; glosses marked doubtful (a `?`, braces, a bar or parentheses) count at weight 0.5; glosses marked struck, unreadable, a blot or quoted are left out. A number counts as known when its majority value has an expected count of at least 1 and a share of at least 0.5. Training: images 109, 111, 112, 123, 126, 127, both readers (337 glossed groups; A and B read many of the same groups, so about half are repeats).

Result. 123 known numbers: 18 null, 73 single letters (for example 11, 117, 187, 224 = a; 88 = e; 103 = o; 107 = r; 294 = t), 11 two-letter values (25 = ss, 134 = ck, 265 = ll, 366 = tt) and 21 longer values (777 alliance, 1281 efter, 1495 den, 1636 engagement). Many entries rest on very few occurrences: the counts are in `key_v1_used_for_D.tsv`, and 17 of the 123 have an expected total below 2.

One design change was made before the held-out measurement and is recorded in `measurement_D/LOG.md`: an initial version (v1, learned prior over value length) pulled number 32 (read as "e" in several glosses) to null; the second version fixed the length prior and initialised from letter-for-letter groups. No other variant was tried.

Observation, not a test: of the 73 single-letter numbers, 30 fall in the range 1-128 of `targets/ascheberg1677/key.tsv` (Karl XI, 1677-78); 27 have a letter there and the same letter in one case only (28 = d); 11, 21 and 22 are nulls there and a, b and c here. The 1674 numbers do not follow that table.

## Held-out measurement on the letter of 18 November (`measurement_D/`)

Protocol (`measurement_D/PREREG.md`, SHA-256 `42f333166eed6e418aa05d27c11fb4a8f640fe7a75b9ec06b4fa09e641b01b36`, written before the glosses of images 128-132 were loaded). Portion: for each reader, every glossed group (not struck, not blotted) whose numbers are all clean digit strings and appear identically, in order, in the other reader's stream for that image; the 19 positions where the readers differ are excluded. The gloss scored is that reader's own. The score: each number of a group covers a contiguous segment (0 to 4 letters for a short value, unbounded for a number of 1000 or more or a long value) of the gloss in order; the alignment with most correct numbers is kept; a known number is correct when its segment equals its learned value; agreement = correct / known. Controls: 200 permutations of the table's values among the known non-null numbers (same coverage), seed 20261221, and a frequency control that predicts the letter "a" for every known number. Criterion, per reader, all three: agreement of at least 0.50; agreement at least the better of the best permuted control and the frequency control plus 0.15; at least 80 known numbers measured. If both readers meet it, the class is "table partially validated against glosses"; if not, "not conclusive". One run, no change afterwards.

Cross-validation before the measurement (same portion rule and scoring): 21 Oct to 30 Oct, A 0.670 and B 0.650 (best control, permuted or frequency, at most 0.279); 30 Oct to 21 Oct, A 0.735 and B 0.727 (best control at most 0.258); pooled 546 of 784 = 0.696, permuted controls at most 0.204, frequency control 0.264.

Result (one run, `measurement_D/sortie/mesure_D_brut.txt`):

| Reader | Groups | Numbers | Known (coverage) | Correct | Agreement | Best permuted control / frequency control | Controls at or above | Criterion |
|---|---:|---:|---:|---:|---:|---|---|---|
| A | 146 | 602 | 380 (0.63) | 239 | **0.629** | 0.184 / 0.208 | 0 of 200 | met |
| B | 143 | 595 | 375 (0.63) | 218 | **0.581** | 0.184 / 0.219 | 0 of 200 | met |

By type of group (A, B): letter-for-letter groups 0.70, 0.64; mixed groups 0.62, 0.57; single numbers over a word (5 known each) 0 of 5 and 1 of 5. By gloss quality: confident glosses 0.77 and 0.74, doubtful glosses 0.57 and 0.51. Doubtful glosses make up about two thirds of the groups measured (98 of 146 for A). With strict scoring (every number must be one letter, no tolerance), for reference only: A 49 of 380, B 42 of 375.

Class of this measurement: **table partially validated against the contemporary glosses.** The measurement reads no text; the text of the letters is read from the decipherment of 1674.

Deviations reported without changing the verdict:

- Reader B wrote "barré(e)", "illisible" or "mot raturé illisible" in the gloss field. The exclusion rule named only "biffé". Twelve groups of B (29 known numbers, 13 correct) were therefore scored. Without them B is 205 of 346 = 0.592 (post hoc). No such case for A.
- Agreement on 18 Nov (0.58-0.63) is below the cross-validation (0.65-0.74). This is consistent with the larger share of doubtful glosses, which was not measured separately.
- The scoring rule of this protocol is more tolerant than the one used on image 112 (next section). It was written after that failure, before the glosses of 18 Nov were loaded. Because each number may cover 0 to 4 letters, the scoring is generous; the permuted controls use the same scoring and are the calibration, and they stay at most 0.22.
- Disclosure: before the protocol was written, the coordinating agent had seen some glosses of 18 Nov quoted in the readers' summaries (for example armee on 1009, resolution on 2998, Churfürsten on 1289). They are not in the training files; the table was produced by `apprendre_cv.py` from the frozen training files only. The table has 1289 = efterforst and no entry for 1009 or 2998.
- The glosses of 18 Nov have now been used for a measurement and cannot serve as held-out data again.

## The earlier measurement on image 112: not conclusive (`measurement_P112_inconclusive/`)

An earlier protocol learned a table from images 109 and 111 only (21 agreed groups, 4 one-number words and 43 numbers with a letter) and measured it on image 112. Criterion fixed beforehand: agreement at least 0.45, at least the best of 200 controls plus 0.15, at least 10 known numbers. Portion: 4 groups of 28 (20 numbers, 14 known). Result: 2 of 14 = 0.143; best control 0.143, 2 of 200 controls at or above. **Criterion not met; class not conclusive.** The table was neither validated nor refuted. Three of the four groups had a different number of numbers and letters, which the strict scoring counted as wrong; the post hoc suggestion that these are mixed groups (letters plus multi-letter signs) is not a measurement. The portion was very small because the filter asked A and B to agree on both the gloss and the grouping.

## The table, version 2 (`key.tsv`)

After the measurement of 18 November the letter of 18 Nov was no longer held out, so it was added to the training data. Same method as version 1 (`measurement_E/lib.py`, derived from `measurement_D/lib.py`): EM alignment, 30 iterations, smoothing 1, fixed length prior, doubtful glosses at weight 0.5; training on images 109, 111, 112, 123, 126, 127 and 128-132, both readers (648 glossed groups, 276 confident and 372 doubtful; A and B read many of the same groups). Two changes of rule, both marked in `lib.py` and written in `measurement_E/PREREG.md` before the glosses of image 135 were loaded: the opening hook "(" that reader A writes at the head of an arc is removed from the number (no case in the training files, so no effect on the table), and glosses that the reader marks "barré", "raturé" or "illisible" are excluded, as well as the ones already excluded (13 groups of reader B on 18 Nov are now left out, where the measurement of 18 Nov had scored 12 groups of this kind; no effect on 21 and 30 Oct). Check: leaving 18 Nov out gives back the version 1 table (123 numbers) and its agreement on 18 Nov (A 0.629, B 0.592 without the struck glosses).

Result: **151 known numbers**: 22 null, 83 single letters, 19 two-letter values, 7 of three or four letters, 20 of five letters or more (for example 1009 armee, 967 ambassade, 2869 province). Against version 1: 103 entries identical, 7 changed, 41 added, 13 removed (list in `measurement_E/sortie/apprentissage_CV.txt`). `key_v1_used_for_D.tsv` is kept unchanged so that the measurement of 18 Nov can be replayed.

Cross-validation, leave one letter out, with the portion rule and the scoring of the measurement of 2 Dec (every glossed, non-excluded group of the reader; no agreement between readers required), three rounds:

| Held out | A | B | Best control |
|---|---:|---:|---|
| 21 Oct | 0.726 | 0.752 | at most 0.238 |
| 30 Oct | 0.673 | 0.647 | at most 0.270 |
| 18 Nov | 0.624 | 0.589 | at most 0.220 |

Pooled: 1195 of 1804 = 0.662, against at most 0.174 for the permuted controls and 0.231 for the frequency control.

## Held-out measurement on the letter of 2 December (`measurement_E/`)

Images 133-136 (letter of 2 Dec 1674) were read blind by the two readers after the table was fixed; only image 135 carries numbers (22 groups, 72 numbers for each reader, 20 or 21 of the groups glossed). The reader files were not opened for the glosses until the protocol was frozen: the numbers alone, with glosses and remarks filtered out, were used to size the portion.

Protocol (`measurement_E/PREREG.md`, SHA-256 `d3b41e0837f611e6475276d5b5f81e15d76bab3208d4c89d8bbb1c990e146955`, written before the glosses of image 135 were loaded; the order of events is in `measurement_E/LOG.md`). Portion, for each reader: every group of that reader that carries a confident or doubtful gloss and is not excluded (struck, blotted, unreadable); the reader's own gloss and numbers; a doubtful number (`?`, `{a|b}`) is unknown and not scored. Scoring, controls (200 permutations of the table values, seed 20261221, and a frequency control predicting "a") and the "known" rule are those of the 18 Nov measurement. Size: with the numbers alone, image 135 gives at most 43 (A) and 40 (B) known numbers; a simulation on the cross-validation portions (rule for the choice of criterion written in the log before the simulation) gave, at 30 known numbers, a median agreement of 0.667 for the real table, a 99th percentile of 0.400 for the best of 200 controls, a power of 0.95 and no false positive in 12,000 draws. Criterion, per reader, all three: agreement of at least 0.50; agreement at least the better of the best permuted control and the frequency control plus 0.15; at least 30 known numbers measured (80 on 18 Nov; not reachable on one page). If both readers meet it the class is "glosses predicted: table partially validated against the contemporary glosses"; otherwise "not conclusive". One run, no change afterwards.

Result (one run, `measurement_E/sortie/mesure_E_brut.txt`):

| Reader | Groups | Numbers | Known (coverage) | Correct | Agreement | Best permuted control / frequency control | Controls at or above | Criterion |
|---|---:|---:|---|---:|---:|---|---|---|
| A | 18 | 64 | 37 (0.58) | 24 | **0.649** | 0.216 / 0.108 | 0 of 200 | met |
| B | 18 | 62 | 33 (0.53) | 22 | **0.667** | 0.273 / 0.091 | 0 of 200 | met |

Class of this measurement: **glosses predicted: table partially validated against the contemporary glosses.** The measurement reads no text; the text of the letters is read from the decipherment of 1674.

Detail (A, B; descriptive, not part of the criterion): confident glosses 0.85 and 0.80, doubtful glosses 0.54 and 0.61 (about two thirds of the groups measured have a doubtful gloss: 11 of 18 for A, 12 of 18 for B); letter-for-letter groups 13 of 15 and 10 of 10 known numbers correct; mixed groups 0.52 and 0.55; whole-word groups: one known number in the 2 groups of each reader, 0 correct. With strict scoring, for reference only: A 13 of 37, B 10 of 33.

Attachment of the glosses (descriptive). The glosses are written between two lines of numbers; both readers attach each to the group just below, and reader B notes that some can be read as belonging to the group above. If the gloss of a group is scored against the numbers of the group before or after, agreement falls to 0.081 and 0.114 (A, before and after) and 0.114 and 0.161 (B), below the controls (up to 0.216 to 0.258). On this page the attachment to the group below is the only one consistent with the table. Restricted to the numbers that the other reader also wrote identically (the rule of the 18 Nov measurement), A is 14 of 22 = 0.636 and B 15 of 22 = 0.682.

Deviations and sensitivity, reported without changing the verdict:

- Without group 18 (1009 = armee, a mapping learned on the letter of 18 Nov, where it had been among the glosses seen before that protocol), A is 22 of 35 = 0.629 and B 20 of 31 = 0.645 (post hoc; at least 30 known numbers still holds).
- Reader B's gloss field of group 20 holds a remark ("suite à cheval") that was normalised into letters; the group has no known number, so the effect on the agreement is nil.
- The run was made once; nothing was adjusted afterwards. The manual timestamps of two early log entries were corrected in the log itself.
- Disclosure: the coordinating agent had seen several glosses of 2 Dec (till, Churförsten, exprimera, resolve, armeén, land, i Churbrandenburg) in the readers' summaries before the protocol was written, and the instruction given to the measuring agent quoted them. They were not used for learning: the table comes from the frozen training files by script, with no manual entry. The table does hold 1009 = armee, learned on 18 Nov.
- The letter of 2 Dec is now used up as held-out data.

## The glosses are a running decipherment (22 Dec 2026)

The maintainer read the glosses of image 135 in order and found running Swedish, not isolated words (comment on pull request 2974, drafted by an AI model for the maintainers). We checked this on the image, word by word, and it is right. With the clear words of the letter in brackets, image 135 reads:

> uthi brefwet till Churförsten [widare] exprimera de(r) orsaker skull hafwe(r) resolverat att låta [om det icke alreda skedt ähr] feltherren gåå med armeen i Churbrandenburgs land

The numbers spell *de* and *hafwe*; the gloss seems to end both words with one more stroke, which the maintainer also reads as r. One number was misread by both readers: the last line has 1283.71, *Churbrandenburg* + s, not 283 (reader A) or 283 or 289 (reader B); the 1 had been taken for the hook of the arc. 1283 is the number the person read on image 123, where A has 1280 and B 1288, and there too the gloss is *Ch. Brandeburg*.

The other eleven images were then re-read the same way. **Every enciphered word we can make out carries a gloss.** Per letter:

| Letter | Numbers | Under a word of the period decipherment | Words | Nulls | Repeated catchword | Not explained |
|---|---:|---:|---:|---:|---:|---:|
| 21 Oct 1674 | 535 | 496 | 111 | 38 | 0 | 1 |
| 30 Oct 1674 | 397 | 375 | 89 | 20 | 1 | 1 |
| 18 Nov 1674 | 757 | 730 | 164 | 25 | 1 | 1 |
| 2 Dec 1674 | 72 | 68 | 19 | 4 | 0 | 0 |
| Total | 1761 | 1669 | 383 | 87 | 2 | 3 |

(On image 135 the clear words are not counted. Numbers with no gloss of their own in the transcriptions are mostly the rest of a glossed word, or nulls.)

**What was already readable, and what the table adds.** The recipient's side could read all 383 words in 1674. The table adds no word to that text. It adds: the value of each number; the nulls (all 87 are multiples of 10, 35 different numbers); the spelling under the gloss where the two differ (41 words, for example *slutne* under the gloss slutna); help with 52 words whose gloss letters are unclear to us on the image (marked ? in the list); and 44 numbers settled or corrected (12 agree with the person's check, 5 are seen on the image, 27 rest on the word alone). Of the 383 words, 342 are spelled by the numbers as the gloss has them, small spelling variants set aside. That figure is not a validation: the same agent read the glosses with the numbers and the table in view.

**What was wrong before.** Only 144 (reader A) and 140 (reader B) of the 383 words stand in the transcriptions in the form read now. Some misreadings went into the tables: 1281 is *Chur*, not efter; 1289 is *Churförst*, not efterforst; 3468 is *wapen*; 3285 is *Tyskland*; 94, 44 and 257, which version 2 has as nulls, are h. Of the 151 entries of version 2, 111 have the same value in version 3 and 40 do not (two of these, 1280 and 1288, are misreadings of 1283).

**Table version 3** (`key_v3_from_corrected_glosses.tsv`): 219 numbers with one value each and 35 nulls, of 260 different numbers; 82 values rest on one use. It was set by hand from all four letters, so no held-out portion is left and **it has not been measured**. `key.tsv` stays the measured table.

**Do the measurements still stand?** Yes, for what they measured: values learned on some letters predict the gloss strings of the next letter, as the two readers wrote them, better than shuffled values. The scripts, tables, inputs and results are unchanged, and the maintainer re-ran them with identical output. Three limits: the reference strings were often misread, so 0.58-0.67 is agreement with those strings and not the accuracy of the table; the coordinating agent had seen some glosses of 18 Nov and of 2 Dec before the protocols were frozen (disclosed below each measurement; the tables were learned by script from the training files only); and the corrected list was made after both measurements and with the table in view, so re-scoring against it would be no held-out test. For the record only: on 2 Dec, 46 of the 68 numbers under words are in version 2, and 44 of the 46 have the same value in version 3.

## Running text, second reading of the glosses and translations (22 Dec 2026)

`text_running_swedish.md` gives the four letters as running text, keeping the period clear text, the period decipherment (the glosses, in brackets) and the lacunae apart. The beginning of the letter of 21 October is missing: it is before image 108. A second reading of the glosses (`SECOND_READING.md`) agrees with `glosses_corrected.tsv` on 342 of 389 word positions (87.9%); the differences are listed and not settled. That reader saw the numbers on the images, but not the table or the corrected list before its list was frozen. `translation_EN.md` and `translation_FR.md` were prepared by a model and are not reviewed. No historical conclusion is drawn here.

Passages that most need a reader of 17th-century Swedish: image 135 (2 December), and image 131 (18 November), "uthi någre fåå weckor Churbrandeb: eller och Dennemarck", whose construction is unclear.

## Prior art for the letters themselves (searched 22 Dec 2026)

The question here is whether the **text** of these four letters was printed or quoted; this is a limited search and its silence proves nothing.

**Searched and opened.**

- S. Loenbom, *Handlingar til konung Carl XI:tes historia* (1763-74). Svenskt biografiskt lexikon (art. Karl XI) records ten letters to B. Oxenstierna printed in the first collection. That section (Första samlingen VI; OCR of the Bavarian State Library copy, bsb10920397) was read: the letters seen are dated 1681-1687, none 1674. Andra samlingen (Internet Archive `handlingartilko00loengoog`, OCR) also has letters of Karl XI to B. Oxenstierna of the 1680s; "1674" occurs once in that file, in an unrelated passage. Of the other collections, only the contents page of the ninth was found and read; the rest were **not** checked.
- F. F. Carlson, *Sveriges historia under konungarne af pfalziska huset*, vol. 2, first part (bsb10451497): keyword search of the OCR of canvases 315-495 (Oxenstierna, Wien, Brandenburg): no passage found that quotes or cites these letters. The rest of that volume and the other volumes were not read; OCR can miss words.
- Svenskt biografiskt lexikon, articles Karl XI and Bengt Oxenstierna (the latter gives the Vienna embassy as 17 June 1674 to March 1675; its "Tryckta arbeten", as extracted, show no edition of these letters).
- Web searches in Swedish, German and French for an edition of the correspondence, the Vienna embassy, Pufendorf's reports and histories of the 1674-75 war: no edition or quotation of these letters found.

**Could not be opened, or not searched.** HathiTrust full text of Loenbom vols. 1-3 (HTTP 403); Alvin (no answer); the literature listed in the lexicon article on Bengt Oxenstierna (Fahlborg, Landberg, Rudelius, Stille and others); *Handlingar rörande Skandinaviens historia* and *Historiska handlingar*; DiVA; the drafts in Riksregistraturet and Oxenstierna's papers (manuscripts, not consulted); printed collections of acts on Brandenburg.

## Limits

- The glosses are a period decipherment, by a hand that is not identified. The measurements used them as the two readers first wrote them, with many misreadings (see the section just above).
- Glosses are doubtful for about half of the training groups and about two thirds of the groups measured, on 18 Nov and on 2 Dec.
- The scoring is tolerant, and the controls share it. It was changed after the earlier measurement failed.
- The portion of 2 Dec is very small: 18 groups and 33 to 37 known numbers per reader. In the simulation at 30 known numbers the 5th percentile of the real agreement is 0.49 for a median of 0.67, so the uncertainty is wide.
- Readers A and B read the same groups of the same image: the replication is of the reading, not of independent data.
- Whole words are still poorly covered: of the two word-like groups of 2 Dec each reader has one known number, and it is wrong.
- The agreement is not an accuracy of reading; without the number 1009 it is 0.63 to 0.65 (post hoc), and with the gloss attached to a neighbouring group it falls to the level of the controls.
- Single numbers over a whole word are almost never predicted (1 of 10 known in the measurement); 1009, 1283 and 1777 are not in the table. The table covers 0.63 of the numbers of the letter of 18 Nov and only a part of the four-digit numbers.
- The table was learned from 337 groups, half of them repeated by the second reader; counts per number are small.
- Group boundaries differ between the readers.
- The two readers are AI agents. One person has checked 27 positions against image crops, 7 of them controls where the two readers agree; nothing else in the transcriptions has been checked by a person.
- The measurements do not show that the numbers encode Swedish letters in a regular scheme; they show that values learned on two or three letters predict the glosses of the next letter better than shuffled values do.

## Remaining gaps

- The 63 differing positions and the one doubtful string (61 rows of `disagreements.tsv`) are still to be settled at full resolution (20 of them were re-read by a person on 22 Dec, 18 with a probable number, not applied to the files); nothing else has been checked by a person - blocker: workable. The 10 rows of 2 Dec in particular await a third reading.
- A further held-out measurement: no untouched piece with glosses is left in images 108-136. It needs a new, longer piece read blind and measured with table version 2 frozen as it is - blocker: not-attempted.
- Numbers outside the table (about a third of those in the letter of 18 Nov) and most four-digit numbers - blocker: no-key-material.
- The running text (`text_running_swedish.md`) has not been checked by a person; the beginning of the letter of 21 Oct (before image 108) and the countersignatures are not read - blocker: workable.
- Six numbers have no value in table version 3 (8, 173, 315, 393, 394, 1036), and 82 of its values rest on one use - blocker: workable for the readings, no-key-material for the single uses.
- Another letter of 1678 (vol. 290, A0040371, image 269, Karl XI, April 1678) has numbers 14-131 and no glosses. It is in the table of the Sperling letters of 1677-1678, not in this one: see `../hard1678/` (Viktor Kvant, PR #3972, 26 Dec 2026).

## Escalation

- [x] siblings: `ascheberg1677` and `sperling1677` (Karl XI 1677-78): the observation above; the tables differ.
- [x] clear-pages: no clear copy of the four letters found in images 108-136 (triage at low resolution, then reading of 133-136).
- [ ] known keys: `bonde1676` (Carl Bonde to Karl XI, 1674-78, numbers 10-997) not compared.
- [x] print, in part: DECODE and Cryptiana searched on 21 Dec 2026, nothing found (see Prior art for what was not asked); Loenbom (in part) and Carlson vol. 2 (in part) searched on 22 Dec 2026 (see "Prior art for the letters themselves"); Zenodo not searched, Alvin did not answer.
- [x] key rebuild from the period decipherment: table version 3, from the interlinear decipherment (22 Dec 2026); no separate clear copy is known to us.
- [ ] retry: image 112 and the 63 differing positions (and the one doubtful string) not re-read.

## Credits

Images: Riksarkivet, Stockholm (Ericsbergsarkivet). Period decipherment: the unidentified contemporary hand between the lines. The reading of the glosses of image 135 as a running decipherment: the cyphersolver maintainers (comment on pull request 2974, 22 Dec 2026). Letters brought in, protocol and decisions: Brice Dudout. Readers, learning, measurement and write-up: Claude agents.

Prepared with Claude agents, for Brice Dudout.

HCPortal AI Decipherment Register, local copy searched on 22 Dec 2026 while the page was written: no record of this material.
