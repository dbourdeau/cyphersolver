# hpbk1896: Hilmi Pasha telegrams, palace to Yemen, 1896-1902 (Koc University HPBK)

Catalogue entries 2646 (system B), 2647 (system A), 2575 and 2577 (pooled, corrected). **System B: read in part (5 Dec 2026,
contributed by impossiblebearclaw with Gemini agents, PR #1317); system A: not read.** The section "System B, 5 Dec 2026" below
summarises the contribution; its files are in `impossiblebearclaw/` (NOTES.md, key.tsv, reading.md, word_audit.tsv, FreeTSA-stamped
`protocol/` and `verification/`). The rest of this file records the first session (14 Nov 2026): what the pages are, what was
tried, what stopped it. Brice Dudout's ten-sheet transcriptions and tests (PR #702) are in `dudout/`.

## System B, 5 Dec 2026 (PR #1317, impossiblebearclaw)

* Key: zero-free reverse-alphabetical letter table, 67 = alif down to 33 = ya (skipping 60, 50, 40; 77 and 87 also alif, 16 and
  17 also dal), plus 2- and 3-digit codes for words and suffixes (668 -de, 669 -den, 671 -nin ...): 155 of 249 codes anchored,
  94 open (166 occurrences). It settles Dudout's "49" conflict by separating riq'a 2, 3 and 4 (39 = lam, 49 = sad, 33 = ya).
  The same table reads 21 sheets of catalogue 2646 and the siblings 533 (2575), 576 and 578 (2577). HPBK 688 (2575) is a different
  rekeyed 2-digit table and stays unread; the 3-digit codes of 599 are not part of this work.
* Words (19 Nov rule, word_audit.tsv, recounted here): 1,011 sure, 538 holes, 166 clear on the 21 sheets of 2646 (65.3%); six bare
  telegrams 259 of 414 (62.6%); siblings 80 of 113 (70.8%); 24 sheets 1,091 of 1,662 (65.6%). Under the 95% bar: read in part. The
  interlined sheets are partly in-sample (the key was built on them), the bare telegrams are not.
* Holdout (tools/holdout, FreeTSA stamps, `check.py` valid): v1 interlined 495, 536, 623: 0.6317 against 0.2165, not validated against
  the 0.70 bar; v2 bare telegrams, independent lexicon: 0.4427 against 0.2665, validated; v3 siblings: 0.4511 against 0.2303, not
  validated against the group bar. All three beat 9,999 controls.
* All transcription, key work and readings are by AI agents (Gemini); no person has checked the signs against the images.

## Material

Koc University, Hilmi Pasa Belgeleri Koleksiyonu (HPBK), CC BY-NC-ND 3.0. Telegram forms received at Yemen, with the cipher
text copied onto the form by the receiving clerk. Two systems, both in Eastern Arabic digits:

* **System A** (2647: 542, 551, 560, 563, 565, 568, 569, 579, 581, 600, 656, 660; also 772 of 1898): five-digit groups, bold
  purple ink on 600. Clear Ottoman words are mixed in among the groups in the same ink (600: bulunan, esbab, Cibla ...). Over
  about a third of the groups a black-ink word or fragment (mecmua, kasde, ...) is written by the decoding clerk.
* **System B** (2646: 495, 498, 518, 524, 527, 536, 541, 546, 562, 575, 577, 580, 583, 585, 587, 602, 623, 644, 652, 675,
  1761; also 533, 688, 576, 578, 599, 483): pale pencil numerals, mostly two digits made of 4-9 (44-49, 55-59, 64-71 per the
  earlier sweep), with a dark-ink Arabic letter over most of them (599, 578), and in places a dark word over a three-digit
  numeral. 587 is a different state: dark numerals with no clerk's letters, a few clear words between.

## What was done

* **Image route corrected.** `libdigitalcollections.ku.edu.tr/iiif/2/HPBK:<item id>/full/full/0/default.jpg` (the item id
  itself, not item id minus 2; checked by pixel comparison of 587 against the CONTENTdm copy: mean difference 4.4 against
  12.0 for id-2) gives 2000-px pages for 587, 602, 576, 578, 599, 600, 725. 483 does not load under its own id. The sweep's
  `img/` copies are 764 px wide and too small to read digits.
* **System B, 599 and 578, read as far as legibility allowed (not a transcription).** The clerk's layer is two-level: a dark
  Arabic letter or word over a pale numeral. At the top of 599, read right to left: a word over each numeral group:
  Yemen, vilayet, -nde (numerals 695?, 442?, 668), then isabe (717?), then the letters n (over 41) and m (over 28). The
  numeral 668 appears twice on 599 with the same suffix (nde) over it, and again in 578. So system B appears to mix
  **three-digit numerals standing for words or suffixes** with **two-digit numerals standing for single letters**: a
  nomenclator, not a pure substitution. This rests on a few groups, not on a table.
* **System A, 600, first two lines.** `tr/hpbk600_sample.txt`: 6 five-digit groups read approximately, with the black glosses.
  The five-digit groups use mostly the digits 4, 6, 7 (like system B's common numerals 44, 66, 67), but a six-letter word
  (mecmua) sits over a five-digit group, so system A is not system B regrouped into fives.

## Why it stopped

Transcription is the blocker, not the cryptanalysis. Pale pencil numerals on 578/599 are ambiguous in digit shape (4 and 2, 6
and 7 look alike in this hand), the dark letters sit over a neighbouring numeral as often as over their own, and lines are
slanted and overlap. A colour-layer separation (dark ink below grey 105, pale ink below 165) did not isolate the pencil; it
is too close to the paper tone. About 250 numerals per sheet make hand reading error-prone: no table was built, and no table
is claimed. The held-out test of 587 and 602 was not run (no table to test). The same-day clear sheets (725, 748, 726, 764,
1070, 732, 766, 727) were not transcribed. Percent read: system A 0%, system B 0% (the clerk's partial reading on the
page is not counted as ours).

## Remaining gaps

* System B, after PR #1317: 94 open codes (open-codes); HPBK 688 separate table (no-key-material); the 25 transcriptions unchecked by a
  person (illegible: pale pencil); holdout v1 and v3 below their bars. Same-day clear sheets 725, 748, 726, 764 are cribs not yet aligned.
* System A (12 sheets): see below, untouched by PR #1317.

* System B numeral-to-letter and numeral-to-word table: not built; open-codes. Needs a careful hand transcription of 578
  against the clear 725/748 of the same day, then 599, 546, 562, 575, 577, 580, 585.
* System A group-to-word table: not built; open-codes, 12 sheets, black glosses on about a third of the groups.
* Sheets 483, 495, 498, 518, 524, 527, 533, 536, 620, 688, 1761, 1791 did not load in the sweep; retry under the item id.
* 587 and 602 (B) and the clear same-day crib sheets (725/748, 726/764, 1070, 732, 766, 727) untouched.

## Escalation

PR #1317 tried: native-resolution transcription, quarantined holdouts with FreeTSA stamps, key from the clerk's letters, riq'a digit
separation, additive shifts and annealing on 688. Not tried: a human check of the signs; aligning the clear sheets 725/748/726/764
line by line; system A; the 3-digit codes of 599 against the new table; BOA code books.

Tried: image route, hand reading of 599/578 (B) and 600 (A), layer separation (failed). Not tried: a per-line hand
transcription of 578 against 725/748; clustering numeral glyphs; the cipher book HPBK 1791 (needs a re-fetch); Ben-Bassat,
Turcica 46 (2015), and BOA HR.SFR / DH.SFR for the Yildiz-Yemen code books; asking Koc whether 1791 is a code book.

## Contribution: dudout/ (15 Nov 2026), partial

Two blind transcriptions of ten system B sheets (541, 585, 562, 575, 577, 587, 602, 644, 652, 675) with the clerk's glosses,
two gloss tables and two preregistered tests, see `dudout/NOTES.md`. Test 1: 0.787 (best control 0.420), partial; test 2:
0.5625 (best control 0.450), failed. One table does not hold across all sheets; offered as a starting table only.

## Integration check (16 Nov 2026), PR #702

Checked for the maintainers before merging PR #702 (Brice Dudout), by an AI agent; no person has checked these steps.

- **Hashes and scores reproduced.** Every file in `dudout/prereg/SHA256SUMS.txt`, `dudout/prereg2/SHA256SUMS.txt` and
  `SHA256SUMS-heldout.txt` hashes as listed. `scripts/score.py` gives test 1 0.7874 (174 tokens, best of 200 controls
  0.4195) and test 2 0.5625 (160 tokens, best control 0.450), as stated: one partial, one failed, both kept as such.
  `scripts/build_key2.py` rebuilds `key_systemB_v2.json` byte for byte (sha256 33e491fa...) and `key_v2_evidence.tsv`.
  That the held-out passes were made after the freeze rests on the contributor's record.
- **What the agreement figures count.** The A/B "numeral agreement" in `dudout/NOTES.md` counts every aligned row,
  clear words included. Over numeral rows alone: 541 107/109, 585 156/185, 562 274/323, 575 169/176, 577 29/29,
  587 122/195, 602 208/247, 644 114/127, 652 150/193, 675 56/93.
- **Images.** HPBK 575 fetched from the Koc IIIF route (`libdigitalcollections.ku.edu.tr/iiif/2/HPBK:575/...`): the
  first three columns from the right (about 40 numerals, 62 67 48 29 57 22 27 41 29 64 27 45 ...) agree with
  `merged_575.tsv`, and so do the glosses where both passes agree. No other sheet was sampled.
- **No reading.** 541 has a few words from the clerk's glosses, written out in `dudout/NOTES.md`, but no reading file;
  the target stays "not read" and system B at 0%. 1070 is not matched to 575.
- **Transcriptions.** Both passes are by separate AI agents working from the images; the files record no human check.
