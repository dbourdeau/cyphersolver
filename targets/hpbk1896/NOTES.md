# hpbk1896: Hilmi Pasha telegrams, palace to Yemen, 1896-1902 (Koc University HPBK)

Status: in progress (round-36 review, 10 Dec 2026): the System B reading stays read in part (1,091 of 1,662 words on the first pages, 65.6%), but nine of the telegrams (eight from gokalpselamet, PR #1776; 527 from Brice Dudout) have cipher on a second page that is not counted (only page 2 of 533 is transcribed, and split into words as "decoded, not read", 11 Dec 2026; see Remaining gaps). The page `docs/hpbk1896.html` stays up and says so.

Catalogue entries 2646 (system B), 2647 (system A), 2575 and 2577 (pooled, corrected). **System B: read in part (5 Dec 2026,
contributed by impossiblebearclaw with Gemini agents, PR #1317); system A: not read.** The section "System B, 5 Dec 2026" below
summarises the contribution; its files are in `impossiblebearclaw/` (NOTES.md, key.tsv, reading.md, word_audit.tsv, FreeTSA-stamped
`protocol/` and `verification/`). The rest of this file records the first session (14 Nov 2026): what the pages are, what was
tried, what stopped it. Brice Dudout's ten-sheet transcriptions and tests (PR #702) are in `dudout/`.

Sibling (round-31 split, 9 Dec 2026): HPBK 483 and 599 (System B, catalogue 2577), filed by impossiblebearclaw in PRs #1570 and #1613, are read in part in `targets/hpbk1901/` (same table, extended in `key_sysb.tsv`); 688 is a different cipher, written up as `targets/zebid1898/`.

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

## Second pages and a second reader (gokalpselamet, 10 Dec 2026)

`gokalpselamet/NOTES.md` reports two things.
- **Missing second pages.** Nine two-page telegrams have cipher on their second page, which `frames.tsv` and the
  transcription do not include: 495 (494, a full grid), 533 (532, a full grid), 1761 (1760), 498, 518, 524, 536, 623,
  and 483 in `hpbk1901`.
- **Page 2 of 533 transcribed.** 18 rows, 158 cells, in this folder's digit convention, with the clerk's letters and
  the unedited output of `impossiblebearclaw/key.tsv`.
Its second (machine) reading of the 13 front rows of 533 agrees in 105 of 115 cells, once our ٢ is taken as this
folder's ٣. Nothing here is changed.

## HPBK 533 page 2 split into words (gokalpselamet, 11 Dec 2026)

`gokalpselamet/reading_533_page2.md` splits the unedited key output of page 2 into words. It adds an English
translation and lists each doubtful spot. No key value is changed.
- **What it says.** The page continues page 1's last sentence (`… عل` + `هنه تحريك و تشويقه جالشدقلري`, "that they
  have been working to incite and urge … against …"). Agents coming for that purpose are to be stopped at once and
  by no means let in again (`زنهار ميدان`), even if they come with [the Sublime Porte's] permission
  (`مايذونيتيله كلمك … اولسه بيله`). The matter is to be laid before the Sublime Threshold (`عتبه‌ي عليانه`) for an
  exalted reply (`جواب عالي اعطا بيورلمس[ي]`).
- **Count:** 47 cipher words, 31 read, 16 holes (0.660). Every sentence keeps at least one hole, so the profile entry
  `hpbk-533-p2` is "decoded, not read" and is not in `fraction_read`. A reviewer may grade it otherwise.

Review (round 36, 10 Dec 2026): the row counts were checked against `transcription_v1.txt` (495, 533 and 1761 have 13, 13 and 28 rows, the rows of page 1 only), and the codes 122, 245, 456, 474, 478, 661 occur in no 495 line; `frames.tsv` names one image per item. `convert_533.py` reproduces 105 agreeing and 10 differing cells, and the clerk-against-key count of page 2 (106 of 128 single-letter cells, 158 cells) was reproduced here. One claim is wrong: 692 is in `key.tsv` (= لر, like 694), so L07 c2 gives the same suffix either way. Brice Dudout (comment on PR #1776, 10 Dec 2026) finds a tenth two-page item, HPBK 527 with its page 2 at Koç image 526, and his two passes also read ٢ where this folder reads ٣. The Koç images could not be opened from the review session, so no cell was checked on the scans. Page 2 of 533 is transcribed but not yet decoded into `reading.md` or counted.

## Remaining gaps

- 94 of 249 catalogued System B codes (166 occurrences) without a value - blocker: open-codes; seen once or twice, no clerk's gloss, no parallel clear text; the clear same-day sheets 725, 748, 726, 764 are a crib source not yet aligned
- HPBK 688 (cat. 2575), a separate rekeyed 2-digit table, 0 sure words - blocker: no-key-material; no gloss and no System B code on it, shifts and annealing gave no Ottoman
- the 25 transcriptions, none checked sign by sign by a person - blocker: illegible; pale pencil, riq'a 2, 3 and 4 close; checking needs a reader of the images
- holdout v1 (interlined) and v3 (siblings) not validated against their bars - blocker: open-codes; both beat 9,999 controls, the key was calibrated on riq'a shapes afterwards
- HPBK 599 and 483 (System B, cat. 2577) - moved: transcribed and read in part in the sibling folder `targets/hpbk1901` (round 31); 599 carries 3-digit codes not in this table, added there in `key_sysb.tsv` - blocker: open-codes; the open codes of those two sheets are listed in hpbk1901
- the second pages of eight two-page telegrams (Koç images 494 of 495, 532 of 533, 1760 of 1761, 497 of 498, 517 of 518, 523 of 524, 535 of 536, 622 of 623), and 526 of 527 (Brice Dudout, 10 Dec 2026), not in `frames.tsv`, the transcription or the counts - blocker: workable; the images are public on the Koç IIIF server (refused only to the review session); page 2 of 533 is transcribed in `gokalpselamet/transcription_533_page2.txt` (158 cells) with the unedited key output, and split into words in `gokalpselamet/reading_533_page2.md` (11 Dec 2026: 31 of 47 cipher words, 16 holes, every sentence with a hole, so "decoded, not read" and not counted; the holes are open codes 689, 248, 724, 429, 742, 445 and key values that do not construe here: 682 سي where the sense wants سه, 777/722, 711, 712, 714); 495 and 533 carry full grids (17 and 18 rows)
- System A (cat. 2647, 12 sheets of five-digit groups), a different cipher with its own entry, not attempted here; worked in mabeyn1901; not part of this reading - blocker: no-key-material; no table exists, black glosses on about a third of the groups

## Escalation

- [x] siblings: 533 (cat. 2575) and 576, 578 (cat. 2577) read with the same table (holdout v3); 688 tested and found a different table (now zebid1898); 599 and 483 read in part in hpbk1901; the second pages of nine telegrams found by gokalpselamet and Dudout (round 36), page 2 of 533 transcribed; the HPBK sheets are Koc records, not DECODE records
- [x] clear-pages: the clear same-day sheets 725, 748 (28 Apr 1901) and 726, 764 (5 Jun 1901) identified as cribs (catalogue 2577); only the date of 576 against 726 and 764 was compared, no line alignment yet
- [x] known-keys: Dudout's gloss tables v1 and v2 (PR #702) superseded by the PR #1317 table, which settles their '49' conflict; no other key of the series is known
- [x] print: known.py and web searches (14 Nov and 5 Dec 2026) found no edition, study or decipherment of these telegrams; Ben-Bassat (Turcica 46) and BOA HR.SFR / DH.SFR code books not searched
- [x] key-rebuild: letter table and 155 codes built from the clerk's interlined letters on 12 training sheets, refitted on all; annealing and additive shifts tried on 688 only
- [x] retry: key applied to the six bare telegrams and the siblings after freezing; unread groups not rerun with a further extended key, so the 94 open codes stand

## Transcription doubts

- riq'a 2, 3 and 4 numerals (39, 49, 33; HPBK 541, 652) - read: 39 = lam, 49 = sad, 33 = ya; checked: decode, image (3x crops by the contributor's AI agents only, no person); the split resolves Dudout's '49' conflict but is not confirmed by a reader
- 4 and 2, 6 and 7 in the pale pencil hand (all 25 sheets) - read: as arbitrated between two blind AI passes; checked: decode, image not compared by a person; two blind AI passes were arbitrated
- 684, 695, 946 and other 3-digit codes read once (HPBK 495) - read: as transcribed; checked: decode, image not compared by a person; unresolved
- one-digit slips inside words (bare telegrams 527, 546) - read: left as the decode gives, counted as holes, not repaired; checked: decode, image not compared; unresolved
- riq'a 2/3 (HPBK 533 front, 53 two-digit cells), second reader (gokalpselamet, 10 Dec 2026) - read: 2x where this folder reads 3x in 52 of 53 cells; checked: image (Koç 531 at native size), decode, transcription; the same shapes are read, so only the digit assigned differs; unresolved, which digit the clerk meant (`gokalpselamet/NOTES.md` section 3); round-36 review: decode not affected, because `key.tsv` is indexed in this folder's convention and `convert_533.py` maps the second reader's digits onto it, so the letters do not change; Brice Dudout's two passes (comment on PR #1776) also read ٢
- 10 cells of HPBK 533 front (L01 c1, L02 c1, L03 c2 and c5, L05 c4, L07 c2, L08 c3 and c4, L12 c6, L13 c6), second reader (gokalpselamet, 10 Dec 2026) - read: 557, 42, 622?, 41, 39?, 694, 188?, 445?, 226, 224 against this folder's 142, 36, 682, 40, 79, 692, 288, 245, 206, 206; checked: image, decode, transcription; decode (round-36 review): 692 and 694 are both لر in `key.tsv`; 36 = و against 42 = ق; 79 = تبليغ against 39 = ل; 245 = سه against 445 (no value); 40, 142, 206 and the alternatives 557, 622, 188, 226 have no value, 224 is open, 41 = ك; L12 c6 and L13 c6 carry different clerk words (`خلافت مظاهره`, `سلطنتسنه`), so one code 206 for both is doubtful; unresolved
- code 682 on HPBK 533 page 2 (L06 c4, L14 c3), reading (gokalpselamet, 11 Dec 2026) - read: as the key gives it, `سي`; checked: decode, image; the sense wants `سه` in both places (`وارسه`, `اولسه بيله`), while page 1 has 682 = `سي` (`واعضاسي`); marked `[سي>سه]`, unresolved
- 42 in `كيفيتله` (HPBK 533 page 2, L16 c4), reading (gokalpselamet, 11 Dec 2026) - read: 42, `ق` in the key; checked: decode, image; the word wants `ف`; the clerk's letter over 42 reads `ف` in all 5 cells of this page, where the key's `ق` gives the word in the other 4; marked `[ق>ف]`, unresolved
- `مايذونيتيله` (HPBK 533 page 2, L12–L13), reading (gokalpselamet, 11 Dec 2026) - read: as the key gives it, counted as read for `مأذونيتيله` with `ي` as the hamza seat; checked: decode, image; unusual spelling, unresolved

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
