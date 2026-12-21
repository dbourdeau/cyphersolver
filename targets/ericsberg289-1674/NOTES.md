# Karl XI to Bengt Oxenstierna, Stockholm, 21 and 30 October and 18 November 1674: cipher numbers with period glosses (Riksarkivet, Ericsbergsarkivet vol. 289, A0040370)

Status: in progress (transcription of the numbers and glosses of three letters by two readers; a partial number-to-value table learned from the period glosses and validated once against held-out glosses; no clear text known; the cipher is not read; no write-up)

Stockholm, Riksarkivet, Ericsbergsarkivet, *Svenska kungliga autografer, kronologiskt*, SE/RA/720266/01/Vol. 282-302/289 (IIIF `https://lbiiif.riksarkivet.se/arkis!A0040370/manifest`, 408 images, caption *Karl XI:s brev till Bengt Oxenstierna*). The letters are from King Karl XI at Stockholm to his extraordinary legate Bengt Oxenstierna at Vienna. Cipher numbers are on images 109, 111, 112 (letter of 21 Oct 1674), 123, 126, 127 (30 Oct 1674) and 128-132 (18 Nov 1674). An arrival note on the letter of 30 Oct (images 124-125, seen at low resolution in a triage, not transcribed here) gives its presentation at Vienna on 26 Nov 1674. No image is reproduced or copied into this folder.

## What is claimed, and what is not

Claimed (all measured, see below): a transcription of the numbers and glosses by two readers; a list of where they differ; a table of 123 numbers whose learned values predict held-out glosses better than controls.

Not claimed: any decipherment or reading of the letters, any recovered key, any value for a number outside the table. There is no known clear text of these letters. A period gloss is a word or fragment written over a group of numbers by a hand that has not been identified; it can itself be wrong, and it is not a clear text.

## Prior art

Checked read-only on 21 Dec 2026 against `origin/main` at 7f09f26b126: `catalogue.json`, `research/leads.json`, `unsolved.htm`, `targets/*`, `docs`, `research`. The cipher A0040370 appears only as one row of the series-level Riksarkivet paging units (`research/sweep_2026-11-11_riksarkivet_paging/units.json`, no lead). No target, lead or catalogue entry for this volume or these letters; `targets/bender1712` is the same fonds, volume 292 (A0040373), another reign. Pull requests (GitHub search of all states for "Ericsberg", the shelfmark and "Karl XI") returned only #1563 and #2516, both Karl XI 1677-78 material. Web searches (keys of Karl XI, nomenclator of Karl XI and Bengt Oxenstierna 1674, Cryptiana, DECODE) found nothing relevant. DECODE, Alvin, Zenodo, Cryptiana pages and printed editions were not searched directly. The absence of a result is not proof that no earlier work exists.

## The transcription

Two Claude agent readers (A and B), in separate sessions, read the full-resolution images of the Riksarkivet and wrote each their own file. Neither saw the other's file, the other's notes, any key, or any prior analysis (stated in B's notes; A's notes state no outside file consulted). The files are given as written, in `transcription_*.txt`, with the groups of numbers, the gloss above each, whether an arc is drawn under the group, and the reader's own note (French, verbatim). The readers' passes: A made two passes on the letter of 21 Oct, a second pass mostly on images 123 and 126 for 30 Oct and no systematic second pass for 18 Nov; B made one pass with checks for 30 Oct and two passes for 18 Nov. No person has checked either transcription against the images.

Group boundaries differ between A and B in places (A has 162 groups against B's 144 on 21 Oct, for example); the numbers themselves are compared as streams.

| Letter | Numbers (A = B) | Agree on a clean number | Positions that differ |
|---|---:|---:|---:|
| 21 Oct 1674 (109, 111, 112) | 535 | 512 (95.7%) | 23, in 21 rows |
| 30 Oct 1674 (123, 126, 127) | 397 | 387 (97.5%) | 11, in 11 rows |
| 18 Nov 1674 (128-132) | 757 | 738 (97.5%) | 19, in 19 rows |

The two readers also counted the same number of numbers per image (A and B, 535, 397, 757). On 30 Oct the 11 positions are 10 numbers: one 253 on image 123 is placed at different points by the two readers and counts twice. Agreement between readers is not accuracy: a shared misreading of a faint digit would not show. The disagreements are in `disagreements.tsv`; "agreed" means the two readers wrote the same string with no `?` or `{a|b}` in it (none of the identical strings was doubtful).

The triage at low resolution warned that 1/7, 3/5/8, 4/9 and 0/6 are easily confused. The readers' notes mention ink blots, overwriting and arc hooks touching digits (for example on images 112, 130 and 132). There are 34 distinct four-digit numbers among the clean strings (such as 1281, 1289, 1495, 1636, 2998, 3525).

## Transcription doubts

All doubtful signs are in `disagreements.tsv` (51 rows). None has been settled against a third reading or by a person. Entries still open: every row with `?` or `{a|b}`, for example 1?8 on image 109 (four occurrences, centre digit 0, 3 or 9), 25'81 on image 130 (a mark between 5 and 8), 2998 against 299{8|5} on image 131, 308 against 308? on image 129. These stay marked and none was used to drive a conclusion; the learned table was built from groups as each reader wrote them, so a misreading is a source of noise, not a hidden input.

## The table (`key.tsv`)

Method. Each number is given a value of nothing (null), one letter, two to four letters or a longer string (a word or fragment); each glossed group is aligned, in order and contiguously, to its gloss; the values are learned by expectation-maximisation (30 iterations, smoothing 1). Gloss normalisation: case ignored, ß to ss, å ä to a, ö to o, w to v, fragments joined; glosses marked doubtful (a `?`, braces, a bar or parentheses) count at weight 0.5; glosses marked struck, unreadable, a blot or quoted are left out. A number counts as known when its majority value has an expected count of at least 1 and a share of at least 0.5. Training: images 109, 111, 112, 123, 126, 127, both readers (337 glossed groups; A and B read many of the same groups, so about half are repeats).

Result. 123 known numbers: 18 null, 73 single letters (for example 11, 117, 187, 224 = a; 88 = e; 103 = o; 107 = r; 294 = t), 11 two-letter values (25 = ss, 134 = ck, 265 = ll, 366 = tt) and 21 longer values (777 alliance, 1281 efter, 1495 den, 1636 engagement). Many entries rest on very few occurrences: the counts are in `key.tsv`, and 17 of the 123 have an expected total below 2.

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

Class: **table partially validated against the contemporary glosses.** Not read, not deciphered.

Deviations reported without changing the verdict:

- Reader B wrote "barré(e)", "illisible" or "mot raturé illisible" in the gloss field. The exclusion rule named only "biffé". Twelve groups of B (29 known numbers, 13 correct) were therefore scored. Without them B is 205 of 346 = 0.592 (post hoc). No such case for A.
- Agreement on 18 Nov (0.58-0.63) is below the cross-validation (0.65-0.74). This is consistent with the larger share of doubtful glosses, which was not measured separately.
- The scoring rule of this protocol is more tolerant than the one used on image 112 (next section). It was written after that failure, before the glosses of 18 Nov were loaded. Because each number may cover 0 to 4 letters, the scoring is generous; the permuted controls use the same scoring and are the calibration, and they stay at most 0.22.
- Disclosure: before the protocol was written, the coordinating agent had seen some glosses of 18 Nov quoted in the readers' summaries (for example armee on 1009, resolution on 2998, Churfürsten on 1289). They are not in the training files; the table was produced by `apprendre_cv.py` from the frozen training files only. The table has 1289 = efterforst and no entry for 1009 or 2998.
- The glosses of 18 Nov have now been used for a measurement and cannot serve as held-out data again.

## The earlier measurement on image 112: not conclusive (`measurement_P112_inconclusive/`)

An earlier protocol learned a table from images 109 and 111 only (21 agreed groups, 4 one-number words and 43 numbers with a letter) and measured it on image 112. Criterion fixed beforehand: agreement at least 0.45, at least the best of 200 controls plus 0.15, at least 10 known numbers. Portion: 4 groups of 28 (20 numbers, 14 known). Result: 2 of 14 = 0.143; best control 0.143, 2 of 200 controls at or above. **Criterion not met; class not conclusive.** The table was neither validated nor refuted. Three of the four groups had a different number of numbers and letters, which the strict scoring counted as wrong; the post hoc suggestion that these are mixed groups (letters plus multi-letter signs) is not a measurement. The portion was very small because the filter asked A and B to agree on both the gloss and the grouping.

## Limits

- A gloss is not a clear text. Its hand is not identified; it may be the decipherer's, but that is not established.
- Glosses are doubtful for about half of the training groups and about two thirds of the groups measured.
- The scoring is tolerant, and the controls share it. It was changed after the earlier measurement failed.
- Single numbers over a whole word are almost never predicted (1 of 10 known in the measurement); 1009, 1283 and 1777 are not in the table. The table covers 0.63 of the numbers of the letter of 18 Nov and only a part of the four-digit numbers.
- The table was learned from 337 groups, half of them repeated by the second reader; counts per number are small.
- Group boundaries differ between the readers.
- The two readers are AI agents; no person has checked the transcriptions against the images.
- The measurement does not show that the numbers encode Swedish letters in a regular scheme; it shows that values learned on two letters predict the glosses of a third better than shuffled values do.

## Remaining gaps

- The 53 differing positions (51 rows): needs a re-reading of the images at full resolution - blocker: workable.
- Images 133-136 (letter of 2 Dec 1674, cipher at the foot of 135, about 85 numbers by a rough count at low resolution) were not read; they could serve as a new held-out portion with the table frozen as it is - blocker: workable.
- Numbers outside the table (about a third of those in the letter of 18 Nov) and most four-digit numbers - blocker: no-key-material.
- No clear text of any of the three letters is known; images 108-136 hold clear letters of other dates (21, 24 Oct, 2 Dec 1674) and clear text between the cipher groups - blocker: no-key-material.
- Another letter of 1678 (vol. 290, A0040371, image 269, Karl XI, April 1678) has numbers 14-131 and no glosses; whether it shares a table with this one is not tested.

## Escalation

- [x] siblings: `ascheberg1677` and `sperling1677` (Karl XI 1677-78): the observation above; the tables differ.
- [x] clear-pages: no clear copy of the three letters found in images 108-136 (triage at low resolution).
- [ ] known keys: `bonde1676` (Carl Bonde to Karl XI, 1674-78, numbers 10-997) not compared.
- [ ] print: DECODE, Alvin, Zenodo, Cryptiana and printed editions not searched.
- [ ] key rebuild from a clear copy: none exists to our knowledge.
- [ ] retry: image 112 and the 53 differing positions not re-read.

## Credits

Images: Riksarkivet, Stockholm (Ericsbergsarkivet). Protocol and decisions: Brice Dudout. Readers, learning, measurement and write-up: Claude agents.

Prepared with Claude agents, for Brice Dudout.
