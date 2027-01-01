# chemnitz1631: notes

Status: in progress, **81 of 89 cipher words (91.0%)** since 27 Dec 2026: our blind plate of 14 Dec contradicted three words counted as sure (*geschehen*, *wo*, *gewohnet*); see "Blind shape plate 14 Dec 2026". Before that (maintainer review of 10 Dec 2026, round 33, PR #1679: Viktor Kvant's key table and reading give 84 of 89 cipher words (94.4%) with values from the row structure, 76 of 89 (85.4%) on glossed values alone (13 Dec 2026 update, PR #2174; 83 and 75 if sein on 00056 L2 stays siin as in the blind plate); under the bar either way, and his 18 relabels of the blind transcription are not yet checked on the images here, except the three signs on 00058L L3 checked on 13 Dec. Catalogue lead 2570 stays open.)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Contributor's status: partial reading** (the outcome class in profile.json says the same). 89 cipher words in the two bare passages of images 55
and 56: 68 sure, 11 probable, 10 on values restored from the sense. Sure + probable = 79/89 = 88.8 %, under the
95 % bar, so the entry is not marked "read". Image 55: 37/40 (92.5 %); image 56: 42/49 (85.7 %). (These are the 13 Nov figures; after the plate of 27 Nov: 72 sure, 7 probable, 10 restored.)

## Key and its test
- The key (key.tsv, 79 values) comes only from the **contemporary interlinear decipherment** written at the time over
  the letter of image 57 (same writer, same file): 124 glossed words, 598 letter-group pairs (gloss57_pairs.txt).
  Credit: `contemporary`, role "key or decipherment used".
- Protocol and key frozen by SHA-256 (PREREG-3) before the held-out page was transcribed; one run (validation.txt).
- Held-out portion: image 58 left (another Chemnitz letter, 5 Nov 1631), the only Chemnitz page left in the
  volume. Images 55 and 56 were not used for testing: an earlier 23-value table had been tried on them and failed
  (coverage 59 %).
- **Measure A (frequency): indicative only.** S = 0.969 vs 0.869 for the best of 200 permuted keys, coverage 97 %,
  but on **144 groups, fewer than the 150 asked**. It is reported, not counted as a pass.
- **Measure B (glosses of 58): pass.** Agreement 95.6 % on 91 letters vs 34.1 % for the best control (threshold
  fixed in advance: at least 0.30 above the best control).
- **Two values added 13 Dec 2026 (PR #2174).** `t = i` and `z = d`, both witnessed on 00058L L3 *mündlich* (`2 9 m z 19 t y 5`, checked on the image by the reviewer); `y 5` is the c-h of the same word. `t = i` makes *feind* (00056 L3) a sure word. `d = w` stays a hole (never glossed). Image 58 left is no longer held out for any later test, since its glosses now extend the key.
- The restored values (46=w, 29=b, 51=r, ligatures Sd=w and Sf=t, 10=c) are not in the 57 glosses; they are marked
  in key.tsv and in reading.md. 51=r also fits the near-cycle of 24 in the numbering (3, 27 = r).

## Prior work checked
- *Arkiv till upplysning om svenska krigens historia* I and II (1854-1861, archive.org OCR): no Chemnitz letter of
  1631. A web search found no edition. Not on DECODE.
- Riksarkivet "Agenten Chemnitz brev till Kungl. Maj:t" (Diplomatica Germanica, SE/RA/2106/F/XI/1392, 1631-1632)
  is not digitised and was not seen: it may hold more letters in the same system, or a key.

## Limits
- Transcription by an AI model from the full-resolution IIIF images; no human palaeographer checked it.
  Doubtful figures: 4/7, 24/27, 14, 58, 21 (listed in reading.md).
- reading_review grade B by the model; `_check_reading` scores 73 % of sentences clean (unspaced text), and
  the weak sentences were the ones read again for the review.
- The date of image 55 is not established.
- Images are not reproduced (Riksarkivet IIIF, Public Domain Mark; cited by image number).

## Integration check (13 Nov 2026)

Verified for the maintainer before merging PR #539 (Brice Dudout). The PR carries no scripts; the checks were made with
a decoder written for the check.

- **Key from the glosses.** Rebuilding the key from gloss57_pairs.txt (majority letter per group) gives 598 pairs and
  79 values, as stated. key.tsv agrees with it except where it should: 45 (the glosses give ß 2, s 1; key.tsv s),
  47 (v/u) and the five values marked restored (46 w, 29 b, 51 r, Sd w, Sf t), which the glosses do not give. Twelve
  groups carry more than one letter in the glosses (9: u 15, v 6, s 4, ü 1; 68: s 4, l 1; 49: f 2, n 1; and others).
- **Decryption.** Decoding transcription.txt with the rebuilt key reproduces decryption.txt (up to ß/s and u/v). The
  raw decode shows where the probable words come from: gewaltib, unterseilen, deusewohn·, anspag, wibd, fe·nd,
  hifweck, begierung, dtm: in each, one group gives a letter the sense rejects.
- **Held-out page 58.** 144 groups, 140 with a value (97%), as stated. The decode reads in part as German (das ... die
  stat auch nur durch ... animiren ... referiren das ich nicht von hinnen verreise ... grossen nachtheil). Measure A
  did not meet its own declared condition (150 groups); it is reported, not counted. Measure B (95.6% of 91 letters
  against 34.1%) could not be re-run: the alignment of page 58's glosses is not in the PR, and the PREREG-3 hashes
  are not in the files either, so Measure B and the order of events are by the contributor's record.
- **Earlier attempt.** An earlier 23-value table tried on images 55 and 56 failed (coverage 59%), by the
  contributor's record; this is why 55-56 were not used as the test.
- **Images.** Riksarkivet IIIF (lbiiif.riksarkivet.se/arkis!R0000624_000NN/full/max/0/default.jpg) answered 200 with
  curl for images 55 and 57. Image 55, lines 3-6 of the cipher passage: 68 groups compared, 67 agree with
  transcription.txt; the group transcribed S2 in line 6 (in "deusewohn·") looks on the image like the ligature
  transcribed Sf elsewhere (restored t), which would give ...gewohnt if 9 is also misread. Image 57: the glosses
  over the first two lines (auf, anhalten, eines, weil, allem, einkommenem) agree with gloss57_pairs.txt.
- **Count, strict rule.** Probable words (a group read against the key, or a doubtful figure) and restored words
  (values not in the glosses, supplied from the sense) are holes. Image 55: 34/40; image 56: 34/49; together 68/89 =
  76.4%. The contributor's figure, counting probable words, is 79/89 = 88.8%.
- **Why in progress.** The gaps are workable with what is in hand: the restored values (46, 29, 51, Sd, Sf) can be
  tested on their other occurrences in images 55-58; the probable words rest on figures that can be re-read on the
  images (4/7, 24/27, 14, 58, 21, and the S2/Sf group above); the volume may hold more Chemnitz leaves (only a top-64
  window sheet screened it). Only the Riksarkivet volume "Agenten Chemnitz brev" (SE/RA/2106/F/XI/1392, not
  digitised) needs an outside step.
- **Prior art.** Not on DECODE; no edition found by the contributor (Arkiv till upplysning om svenska krigens
  historia I-II); not re-searched here. Images 55 and 56 were used in the contributor's earlier failed attempt.
- **Writer.** "Martin Chemnitz (1596-1645)" is the contributor's identification from the signature and the
  literature; not checked here.

## Blind shape plate 27 Nov 2026 (sign_check_2711/, PR #1028)

Integration review of PR #1028 (AI agent, for the maintainers). Brice Dudout answered the plate; AI agents built and
scored it. Asked for in the reviews of PR #770 (17 and 18 Nov).

- **Rule.** `sign_check_2711/REGLE-SELECTION.md`, sha256 a36cbe8c...3f43 on the raw blob, as stated; the answers file
  hashes to a2ef09dd...e061, as stated. `REGLE-SELECTION.sha256` also lists `scripts/items.py` and
  `scripts/planche_core.py`, which are not in the PR, so the question and option order could not be checked against
  the seeds. The order of events inside one commit rests on the contributor's record.
- **Controls 3/3**: the closed 4 (56 l.2), the open 7 of "88 7 68" (56 l.1), the 9 (56 l.2). Rescored here from
  `key-revealed-cle-PRIVEE.json` and the answers: same as `results.tsv`.
- **Four changes**, all to the open 7: 55 l.2 48 -> 78 (gewaltig), 56 l.3 24 -> 27 (wird) and 49 -> 79 (hinweck),
  56 l.6 24 -> 27 (regierung). These four words move from probable to sure. transcription.txt decoded with key.tsv
  gives decryption.txt letter for letter on both pages.
- **T1 (55 l.2).** In the thread of #770 the maintainer saw a closed 4 here twice (at 2x and at 3-4x). The blind
  answer is the open 7. Under the 25 Nov rule a blind call with passed controls stands over an open look, so the blind
  answer is taken.
- **T5 (56 l.4 'aber') held.** Answer 4 (24 = b), which by the frozen rule would make the word sure, but with the
  remark "with a bar above". The word stays restored until the remark is settled. This is the safe direction.
- **T6 (56 l.2 'sein') negative.** Answer 4 (14, "siin"), not 8: the word stays probable.
- **T7 (57 l.11 gloss 'dem').** Open 7, 73 = m: the gloss no longer contradicts the key; no cipher word changes.
- **Seven targets**, under the schema minimum of 8: no `outcome.sign_check` record. The plate is recorded here and in
  a solution step only.
- **Counts before and after**, README rule: image 55 34 -> 35 of 40; image 56 34 -> 37 of 49; together 68 -> 72 of 89
  (76.4% -> 80.9%). Recounted from reading.md. Sure + probable stays 79/89. Small points in reading.md, image 55:
  {den} is braced but counted as sure, and newe is unmarked but counted as restored; the total of 35 is right.
- **The reader** is the author of #770, who argued for 7 in these places. The values were hidden and the controls
  passed; the answers against the gain on T5 and T6 count for the plate. He knew which places were at issue.
- **Not checked** in this review: the boxes against the Riksarkivet images.

## Round 33 (10 Dec 2026): Viktor Kvant's key table and reading (PR #1679, issue #1680)

Files: `key_chemnitz_1631.tsv` (the table in four rows, strides +24/+24/+23), `reading_00055_00056.tsv` (one row per cipher
word with groups, key output, reading, provenance W / W+S / I / slip), `verify_replay.py`, `relabel_checks.md`,
`README.md`, `decryption.txt` (replaced: his edition of the clear text with the cipher readings), and two frozen held-out
tests in `verification/` (RFC 3161).

- **Replay.** `verify_replay.py`: the table applied to the groups of the reading file gives the key output on all 89
  words, 0 mismatches.
- **Held-out tests.** `tools/holdout/check.py` on `verification/`: valid. v1 (key from 00057R, scored on the glossed 00058L,
  char): 0.8042 against best control 0.3007, under its own 0.85 bar, kept as failed. v2 (key from 00057R and 00058L plus the
  structural cells predicted from the strides, scored on the blind transcription of 00055-00056, lex): 0.7770 against best
  control 0.2252, passed. The cells were frozen before the bare passages were scored.
- **Count** (README rule; probable, inferred and slip words are holes). Provenance in his file: 75 W (glossed values), 8 W+S
  (one value from the row structure, tested in v2), 3 I (inferred: *d* = w twice, the *i* stroke in *fe{i}nd*), 3 slips of the
  writer (*unter{w}eilen*, *da{s}*, *d{e}m*). With the structural values: **83 of 89 (93.3%)**; image 55 39 of 40, image 56
  44 of 49. On glossed values alone: 75 of 89 (84.3%). Either way under the bar: read in part.
  Update of 13 Dec 2026 (PR #2174): two inferred signs now have a witness on 00058L L3 (*mündlich*), so *fe{i}nd* moves from I to W+S: **84 of 89 (94.4%)** with the structural values (image 56 45 of 49), **76 of 89 (85.4%)** on glossed values alone, holes 6 to 5. The count used in the profile is the 84 of 89. Still under the bar: read in part, status in progress.
- **Relabels.** His `relabel_checks.md` lists 18 places where the reading departs from blind reader B (48 to 78, 24 to 27,
  21 to 31, the double-legged *p* and others), each with his description of a 6x crop. These are not checked on the
  Riksarkivet images here, and several change a word from nonsense to sense; by the round-32 precedent (philip1559) they are
  counted as read only once a reviewer has seen them on the image. Until then the count above is his, not adopted.
- **Against the earlier reading** (Brice Dudout, PR #539/#1028, 72 of 89 after the plate of 27 Nov): Kvant's file was made
  with that reading in the repository; his new words are the structural values (newe, trauaillirens, rathen, noch, wo,
  uorkombt, gewalt, zweifel) and the slips and inferred letters he marks as holes.
- **Credits.** Kvant (with AI agents): key table, reading file, held-out tests, relabel list. The earlier transcription and
  reading are Brice Dudout's.

## Blind shape plate 14 Dec 2026 (sign_check_1412/), reported 27 Dec 2026

Brice Dudout answered a second blind plate on 14 Dec 2026; AI agents built and scored it. We did not report the result at the
time, although it lowers the count. This section corrects that.

- **Rule.** `REGLE-1412.md`, hashed before any thumbnail was cut (`MANIFEST-1412.sha256`; local record, no outside timestamp).
  Ten figures, three hidden controls, values never shown. The rule says that each contradiction lowers the count by one word.
- **Controls 3/3.** Rescored on 27 Dec from the raw letters and `POSITIONS-CH1412-1412.json`: `results.tsv`.
- **Seven confirmed:** sein (18), wil (85), uerhanden (17), aufschlagen (78), uorath (36), aber on 56 L4 (24), nehmen (56).
- **Three contradicted:**

| word | place | reading file | blind answer | with that figure |
|---|---|---|---|---|
| gewohnet | 00055 L6 | 31 = g | 21 | s: the word breaks |
| wo | 00056 L4 | 84 = o | 14 | i: the word breaks |
| geschehen | 00056 L5 | 30 = c | 20 | q: the word breaks |

  In all three places the blind transcription behind `holdout_v2.txt` had also given the contradicting figure, alone or as its first choice
  (`relabel_checks.md`). The words may still be right in sense, with a slip of the writer or a blot; they are holes for the count.
- **Count.** 84 - 3 = **81 of 89 = 91.0%** (image 55 38 of 40, image 56 43 of 49); **74 of 89 (83.1%)** on glossed values alone. Holes 5 to 8.
- **Limits.** One reader. *sein* was read 14 on the plate of 27 Nov and 18 on this one, by the same reader; the rule of 14 Dec takes the
  second answer. If *sein* is held as a hole, the count is 80 of 89 (89.9%). `build_1412.py` and `planche_lib.py`, also in the manifest, are
  not included, nor are the images.
- Viktor Kvant's files (`reading_00055_00056.tsv`, `relabel_checks.md`, `README.md`, `decryption.txt`) are his and are left as they are: they
  still mark the three words as sure. The key and the held-out tests are not affected.

## Remaining gaps

- image 55 L6 gewohnet, image 56 L4 wo and L5 geschehen: contradicted by the blind plate of 14 Dec 2026 - blocker: illegible; one figure in each
- image 55 and 56: of the 18 relabels of the blind transcription (relabel_checks.md), those not covered by the plates of 27 Nov and 14 Dec are not checked on the images here - blocker: workable; Riksarkivet IIIF R0000624_00055, 00056 at full size
- image 56: ge{w}ehr, ungetre{w}e (the sign d for w, never glossed) - blocker: no-key-material; the sign is not glossed on 00057R or 00058L (fe{i}nd is sure since 13 Dec: t = i on 00058L L3)
- unter{w}eilen (55), da{s}, d{e}m (56): the writer's slips, read as written - blocker: illegible
- further Chemnitz letters in SE/RA/2106/F/XI/1392 - blocker: needs-physical-access; not digitised

## Escalation

- [ ] siblings: the rest of R0000624 not paged beyond images 54-59 at full size
- [x] clear-pages: image 57's gloss is the key source; image 58's glosses used as the test
- [ ] known-keys: no other Swedish agents' keys of 1631 tried
- [x] print: Arkiv till upplysning om svenska krigens historia I-II (contributor): nothing
- [x] key-rebuild: the row structure (+24/+24/+23) gives the unglossed cells, frozen and tested blind (holdout v2, round 33)
- [ ] retry: the 18 relabels to be checked on the images by a reviewer
