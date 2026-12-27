# malcolm1810: Malcolm to the Secret Committee, near Tabreez, 15 July 1810 (BL IOR/L/PS/9/67/88)

Status: read (26 Dec 2026). 836 of 855 cipher words (97.8%) come from the key letter for letter; the other 19 carry a slip of the copyist. Method: read after matching with key from external sources. First reading, transcriptions and base key: Brice Dudout (PR #3020). Rule of the blind digits: Jacob Houtrouw (#3659, `../malcolm1800`). Reading to the end, dots, corrected key and clear copy: Joshua Farrow with Claude (#4218, CC BY 4.0). No person has checked the reading.

## The reading of 26 December 2026

Files: `transcription_farrow.txt` (figures and dots), `key.tsv`, `decode.py`, `decryption.txt`, `reading.md`. They replace key K2 and the first reading as the current state. `key_K2.tsv`, `decryption_A.txt`, `decryption_B.txt`, `disagreements_AB.tsv`, `word_changes.tsv` and `verification/` are the record of 21-22 Dec 2026.

**Key.** The digits 1 and 2 are blinds, also inside a number (2189 = 89, 15 = 5). A number with nothing left, or 0, is empty. A dot above a figure doubles its letter. 7 = q (not t). 8674 = Persia, 4087 = English. The values 10, 41, 52, 71 and 27 of K2 are gone: 10 is empty; on the image the contributor reads 46 and 40 for 41, 50 for 52, 70 for 71 and 87 for 27.

**Where the key comes from.** Three letters of the same bundle have the clerk's words above the struck-out figures: IOR/L/PS/9/67/75 (6 May 1810), 67/77 (10 May 1810) and 67/91 (23 March 1810). In 775 words copied from them the table gives 700 letter for letter (90.3%), and 749 (96.6%) if a double letter written once is allowed; K2 gives 495 (63.9%). The best of 200 shuffled keys gives 1.4%. These counts are the contributor's; the copies of the three letters were not sent.

**Clear copy.** IOR/L/PS/9/68/57 is the same letter to Sir Harford Jones, all in clear. The contributor finds 804 of the 855 words in the same place; the other 51 are the 19 slips, spellings and small differences between the two letters.

**The dots.** 108 dots; 107 double a letter that the word needs. The test of 22 Dec 2026 below failed its bar. The clerk's words in 67/77 (18 of 19 dots stand on a letter that is double) and the clear copy now settle the point.

**Checked at review (AI agent for the maintainers).** `decode.py` gives the contributor's text line by line: 855 words, 3,842 figures, 108 dots. The figures agree with the two blind copies of Brice Dudout's agents in 98.4% (A, with its first alternatives) and 98.4% (B). The reading joins the clear words on every page. Not checked: the images, 68/57 and the three sister letters, because the library's site stops scripts.

## Sister letters (issue #4258, 26 December 2026)

Joshua Farrow, with Claude, tested the table on five more letters of the bundle IOR/L/PS/9/67.

**67/74, 22 May 1810, images 1 to 3.** Ninety-one words in figures have no clerk's words over them. Files: `transcription_67-74.txt`, `decryption_67-74.txt`, `reading_67-74.md`. The table gives 84 of the 91 (92%) letter for letter. Six have one wrong figure, one has a smudged figure; the sense gives the word. Malcolm reports how his man Jukes was received at Teheran, and that a Persian minister complained of the temper and conduct of Sir Harford Jones. The passage is not counted in the figures of this folder, which are those of 67/88.

**Letters with the clerk's words (contributor's counts).** The copies came on 27 December 2026 and are in [`sister_letters/`](sister_letters/README.md), with a script that repeats the comparison: 1,452 of 1,646 words equal, 1,572 (95.5%) with single doubles and short forms. The small difference comes from the code words and the cutting of words. All four letters were deciphered by a clerk in 1810, so they have no folder of their own.

| letter | words compared | equal | a double written once | short form | other |
|---|---|---|---|---|---|
| 67/74, images 3 to 11 | 352 | 331 | 1 | 1 | 19 |
| 67/89, 2 July 1810 | 153 | 125 | 11 | 6 | 11 |
| 67/90, 27 June 1810 | 749 | 661 | 56 | 3 | 29 |
| 67/92, 19 February 1810 | 394 | 346 | 35 | 7 | 6 |
| all | 1,648 | 1,463 | 103 | 17 | 65 |

That is 88.8% equal, and 96.1% with single doubles and short forms. The best of 200 shuffled tables gives 2.9%.

- No value of the table changes. 38 = q now also stands under the clerk's word "consequence" (67/90, image 5).
- New code words from 67/89: 3480 = Company, 4965 = India (once), 4990 = Indian; in 67/92 it is India.
- In 67/90 all 21 dotted figures stand on a letter that is double in the word.
- 67/41 (16 June 1800) has single words in the same figures: 16 of 19 agree with the table. This supports `../malcolm1800`, where the whole letter now is (`transcription_67-41.txt`).
- 67/71 is the clear copy of 67/92 (contributor, 27 Dec 2026: all 1,133 words agree). On image 4 the contributor now reads 4087, England, where the clerk and 67/71 have "King of Persia".

**Checked at review (AI agent for the maintainers).** `decode.py` gives the contributor's text of 67/74 line by line (43 lines, 602 figures). The sums of the table above are right. Not checked: the images. The copies of 67/74, 67/89, 67/90, 67/92 and 67/41 were decoded and counted again on 27 December 2026.

## Document

- British Library, India Office Records, Political and Secret, IOR/L/PS/9/67/88: Colonel John Malcolm, Royal Camp near Tabreez, 15 July 1810, to the Secret Committee (private letter on the definitive treaty with Persia); 6 folios, 12 images on the Qatar Digital Library. Notice: <https://searcharchives.bl.uk/catalog/041-003356385> ("Part of the letter is written in code and has not been deciphered"). The notice gives two dates (14 February and 15 July 1810); the letter itself is dated 15th July 1810 (image 0012).
- Images 0001 and 0012 are in clear; images 0002-0011 mix clear words with figures. Same bundle (IOR/L/PS/9/67) as Morier 1808 (/18-21). Copy certified "A true copy", Andw Jukes.
- Images are not in this repository. Conditions: photographs British Library / Qatar Digital Library, Open Government Licence; Brice Dudout keeps the images locally and the repository carries only the shelfmark and the notice link. The two readers worked from the images and nothing else (no key, no decoding).

## Prior art (searched 21 Dec 2026, clone at origin/main 38c9790)

- Nothing on this item in catalogue.json, research/leads.json, targets/*/NOTES.md, research/qdl; gh search of PRs and issues for "Malcolm", "67/88", "IOR/L/PS/9/67" returns only Morier 1808 (#705, #815, #1014) and unrelated hits.
- BL notice: not deciphered. Neighbouring 67/75 (6 May 1810) and 67/91 (23 Mar 1810) carry the same remark; not worked here.
- Not searched: Cryptiana, DECODE, Kaye's Life and Correspondence of Malcolm (1856), the Malcolm papers in the British Library (Mss Eur). A reading elsewhere cannot be excluded.

## The system as first described (22 Dec 2026, replaced above)

Same as `targets/morier1808`: letters as figures 2-99, several figures per letter, u/v and i/j merged, a point ends a word, a comma joins figures inside a word, clear words in between, code words 8674 = Persia and 4087 (probably "English" or "British", not established; "commanded by 4087 Officer", "the 4087 government"). The copyist cuts and joins words, writes single letters for doubles (suport, sucesion, arangement).

Key K2 (`key_K2.tsv`), over the 78 figures that occur: 59 identical to Morier's and attested; 2 changed (6 = k instead of e, 8 occurrences; 38 = q instead of m, 4); 17 new: 10 = t, 11/12/20/22 = nulls, 13 = c, 14 = m, 15 = h, 18 = e, 19 = a, 27 = i, 41 = e, 52 = t, 71 = g, 81 = e, 88 = z, 94 = q (fixed by hand on "conquer" and "questions"). Figures 10, 13, 14, 22, 27, 41, 52, 71, 88, 94 occur 1-8 times and are weak; 15 = h (34 occurrences) is not settled between h and w. Morier's 2 = e does not occur here.

K2 is not the key that was measured. K1 (Morier key + figures estimated on the learning pages only) was measured; it differs from K2 on 13 (m in K1, c in K2), 71 (null in K1, g in K2), 94 (d in K1, q in K2) and lacks 6 = k and 38 = q (K1 keeps Morier's values there). K2 was refitted on every page after both tests.

## Dots above figures: the tests of 22 Dec 2026 (settled since, see above)

The copyist puts an ink dot above some figures. The transcriptions do not record them (reader B notes that they exist). Hypothesis: a dot doubles the letter of its figure, so 77,43,47•,55,97 would be troops and not trops. **It failed its second test, and the reading does not use it.**

| test | list of dots | words | dotted letter doubled gives a listed word | another letter of the same word doubled | bar 0.70 |
|---|---|---|---|---|---|
| 1 | images 0007-0009, blind reader | 28 | 20, 0.714 | 0.034 | met, only just |
| 2 | images 0003, 0006, 0010, 0011, a new blind reader | 21 | 13, 0.619 | 0.020 | **not met** |

- Both bars were written down before the count (local record, no outside stamp). Each test also asked for 0.40 over the control, which both reach. The bar needed both conditions, so test 2 is a failure.
- Test 1 is weak: the hypothesis came from image 0002, seen by an agent who knew the key, and about 12 dots of the blind list (images 0004 and 0005, one of 0007) had been matched with words by eye before the bar was written. With 5 more dots whose place is ambiguous it is 23 of 33 (0.697).
- In test 2, 9 doubtful dots were left out as planned and 1 could not be placed. Four of the 13 successes were already listed words without the doubling. The 8 failures include Meerza, a name that is not in the word list.
- **Evidence against, from Morier 1808.** `../morier1808` has the same cipher and the same base key, and there double letters are written with two figures (addressed, following, commands): 70 of the 70 double letters that could be aligned with its reading. That count is descriptive.
- No third test with a lower bar will be run. If the hypothesis held, the count would be 806 of 849 (94.9 %), still under the 95 % bar; that figure rests on an unconfirmed rule and is not a result.

## Held-out tests (verification/)

Both are pre-registered and frozen locally: the PREREG hashed, then K1, word list, language-model text and scripts hashed (`MANIFEST_freeze.sha256` in each folder lists the frozen files by path; `GEL.sha256` and `PREREG.sha256` are the originals, with their absolute paths of the author's machine; `GEL.horodatage` is the clock time, UTC). The times come from the author's computer clock; there is no RFC 3161 stamp, no issue comment and no commit before the result, so the order is the author's record, not proof (`tools/holdout/check.py` does not apply to these folders). One run each, guarded by `MESURE_DONE`. Metric S_words: share of decoded words of 3+ letters found in a frozen word list; bar for each reader: S >= 0.65 and S >= best of 400 controls + 0.30 (200 keys with permuted letters, 200 shuffled strings). Scripts keep the absolute paths of the author's machine and need the Gutenberg texts listed below to rerun.

| test | page | key | word list | reader A | reader B | best control A / B | bar |
|---|---|---|---|---|---|---|---|
| 1 (`p0010/`) | image 0010 | K1, learned on the other 9 pages | 24,135 entries, from the corpus and from the repository's English lexicon (`lang/lexicons/en.json.gz`, 5+ occurrences) | 0.729 | 0.734 | 0.125 / 0.128 | met, both readers |
| 2 (`p0007/`) | image 0007 | K1', learned without image 0007 (image 0010 included) | 11,083 entries, no lexicon of the repository, explicit exclusion list | 0.583 | 0.680 | 0.083 / 0.068 | not met: A under 0.65, B over |

What they show: the Morier key, extended, deciphers pages that were not used to fit it, at 0.58-0.73 against controls of at most 0.13. What they do not show: a pass at the 0.65 bar for both readers on a clean word list.

- **Test 1 is fragile.** The word list held fragments from the repository's lexicon that are not words of the letter (ure, tould, hould, dis, disc, ily, prin, ful, tothe). Counting without those hits gives about 0.65 (A) and 0.61 (B). That is a remark made after the fact, not a recalculation and not decisive; the reported scores are the ones above.
- **Test 2 shows the same sensitivity:** with the old word list the same page scores 0.676 / 0.728 (after the fact, `p0007/sorties/posthoc.out`). The decision depends on the word list, not on the key. The failures of image 0007 are copyist cuts (chara cter, regar ding), period spellings (wil, litle, unsetled, opresed) and a few likely misread figures.
- Declared deviations: before test 1, the opening lines of image 0010 were displayed once and read mentally with the Morier key (declared in its PREREG section 0; it fixed no value). Before test 2, the score of image 0007 with the Morier key alone (0.657 / 0.709, published by test 1's agent) had been seen; an initial `phase0_check.py` run used the old library (kept as `p0007/sorties/INCIDENT_phase0_check_ancienne_mlib.out`). Image 0010 was part of the learning in test 2 although measured in test 1. The PREREG, RESULTAT and logs are in French, as written; the numbers are the ones above.
- English text used for the language model and word lists: Project Gutenberg #52189 (Malcolm, Sketches of Persia, 1827), #51819 (Morier, A Journey through Persia, Armenia, and Asia Minor, 1812 edition) and the "Reading" sections of Morier 1808; for the clean word list also #1342, #158, #521, #5998, #1404 and #15679. `verification/lm_corpus.txt` is the derived text (1.5 million letters), shared by both tests.

## First reading (22 Dec 2026, replaced)

The first `reading.md` (in the git history): the letter as sentences with marks (sure, probable, restored, unresolved), built from the consensus of readers A and B on images 0002-0011, with figures and separators corrected on the images. `word_changes.tsv` lists each changed word with its figures before and after; no change rests on a dot.

| count | sure | probable | restored | unresolved | total | read as sense |
|---|---|---|---|---|---|---|
| as first published | 527 | 178 | 64 | 82 | 851 | 705, 82.8 % |
| figures and separators re-read on the images | 554 | 176 | 54 | 64 | 848 | 730, 86.1 % |

Read as sense = sure + probable; restored words are not counted. By the strict rule of the README Conventions a probable word is a hole, so the read share is the sure words only: 554 of 848, 65.3 %. The key and the sorting script are the same in both rows, and the figure changes were fixed before the sorting was run. The re-reader was not blind.

**Restored words.** All of them are doubtful, in the first version and in this one. The 90.4 % given with them in the first version is withdrawn.

- Wrong in the first version, and corrected from the figures alone: told (twice) is would; "monotheist a banishment" is "him on the establishment". Three more decode to a word as they stand, but stay in the restored class: graft (was grant), timid (was timed, image 0009), dependant as (was dependants).
- Printed as they decode since 22 Dec 2026 and moved to the unresolved class: suces (success, images 0005 and 0009), roten (rotten), cofers (coffers), poses (possess), horor (horror). The guesses first printed (sures, rote, covers, Posts, honor) contradicted the decryption; the clerk writes sucesion and suport the same way.
- Probably wrong, not corrected, marked `[word?]`: poles (possibly possess; the figures give pohes).

"Sure" means a word of under 6 letters present at least twice in the corpus and in the word list (cleaned of 11 fragment entries after the tests), or a word of 6+ letters in that list or in /usr/share/dict/web2, with both readers agreeing and no weak figure. That is a descriptive count by the authors, not an independent measure. 8674 = Persia as in Morier (probable class); 4087 stays unresolved.

The decryption files are the unedited output of key K2 on each reader's transcription (`decryption_A.txt`, `decryption_B.txt`); `disagreements_AB.tsv` lists the 103 blocks where A and B differ (digits, separators, one letter) with the variant kept in the reading.

## Transcription doubts

- the 19 words of `reading.md` with a wrong figure - read: the word of the clear copy 68/57; checked: image (contributor, readers A and B), decode; the copyist's own slips
- point or comma, where readers A and B differ - read: as in `transcription_farrow.txt`; checked: image (contributor), decode; every word but the 19 comes out whole
- figures 1/7, 3/8, 5/6, 4/9 where readers A and B differ - read: as in `transcription_farrow.txt`; checked: image (contributor), decode, two blind transcriptions

How the two copies of December were made:

Two blind passes by Claude agents (readers A and B), each with a revision pass; the final files are the revised ones, with alternatives kept as `{a|b}?`. Notes of each reader are in `transcription/A/` and `transcription/B/`. The intermediate pass files (pass1_*, pass2_*) stay with the author.

The main doubt is the separator, point versus comma (readers A and B disagree on 3.8 % of the separator positions of the learning pages; reader A says another pair of eyes is needed). Digit confusions: 1/7 (a barred 7 looks like a 1), 3/8, 5/6, 4/9, 50/56, 57/37, 64/84, 90/96. `tould` (twice in image 0010) is 56 on the image, so would (re-reader only).

Both readers transcribed without decoding, and their files are unchanged; the later corrections are in `word_changes.tsv` only. The words that did not read, and those where a third blind reader differed, were re-read on the images by a Claude agent who knew the key. Brice Dudout read 26 cropped positions blind (22 doubtful, 4 controls); he and reader A see a point, not a comma, after the 4 of 4,9,34,8 (make, image 0008), which is counted as read here.

20 lines of image 0007 are listed to be re-read (`verification/p0007/LIGNES-A-RELIRE.md`); `verification/p0007/FIGURES.md` lists the figures with their values and doubts.

## Remaining gaps

- 19 words with a slip of the copyist (list in `reading.md`) - blocker: needs-physical-access; the figures themselves are wrong, and the clear copy gives the words

## Open avenues

- In the passage of 67/74 without the clerk's words seven of 91 words rest on the sense; no clear copy is known.
- IOR/L/PS/9/67/2 (copies of Malcolm's letters, 1810-11): not opened.

## Escalation

- [x] siblings: key of Morier 1808; blind digits of Malcolm 1800; clerk's words in 67/75, 67/77 and 67/91, and in 67/74, 67/89, 67/90 and 67/92 (#4258)
- [x] clear-pages: clear copy IOR/L/PS/9/68/57 (contributor)
- [x] known-keys: Morier 1808
- [x] print: no printed text found (contributor: web search and Kaye 1856)
- [x] key-rebuild: table corrected from the clerk's words
- [x] retry: whole letter copied again, with the dots

## Credit

Key of Morier 1808: `targets/morier1808` (Brice Dudout's folder, PR #705 and write-up #815; catalogue 2649 from Daniel Bourdeau's lead). Found on the Qatar Digital Library by Brice Dudout. Transcriptions, key extension, tests and reading by Brice Dudout and Claude agents. Photographs: British Library / Qatar Digital Library, OGL.

Reading to the end, corrected key, dots and clear copy: Joshua Farrow (warrofua) with Claude, issue #4218, 26 Dec 2026, CC BY 4.0. Rule of the blind digits: Jacob Houtrouw, issue #3659.

Passage of 67/74, three code words and the tests on the sister letters: Joshua Farrow with Claude, issue #4258, 26 and 27 Dec 2026, CC BY 4.0.
