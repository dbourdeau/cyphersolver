# malcolm1810: Malcolm to the Secret Committee, near Tabreez, 15 July 1810 (BL IOR/L/PS/9/67/88)

Status: in progress (read in part: 554 of 848 cipher words sure, 65.3%; 730, 86.1%, with the probable words; gaps still workable). The key of Morier 1808 (`targets/morier1808`) applies to this letter, with 17 extra figures and 2 changed values. The count is the one made after the figures were re-read on the images (with the probable words 705 of 851, 82.8 %, as first published). Two pre-registered held-out tests: test 1 met its bar (fragile), test 2 did not (reader A under it). Reading review: grade B, by an AI agent for the maintainers (22 Dec 2026).

Class: "read in part". Method: read after matching with key from external sources (the Morier key was found to fit and applied). Key: partial.

## Document

- British Library, India Office Records, Political and Secret, IOR/L/PS/9/67/88: Colonel John Malcolm, Royal Camp near Tabreez, 15 July 1810, to the Secret Committee (private letter on the definitive treaty with Persia); 6 folios, 12 images on the Qatar Digital Library. Notice: <https://searcharchives.bl.uk/catalog/041-003356385> ("Part of the letter is written in code and has not been deciphered"). The notice gives two dates (14 February and 15 July 1810); the letter itself is dated 15th July 1810 (image 0012).
- Images 0001 and 0012 are in clear; images 0002-0011 mix clear words with figures. Same bundle (IOR/L/PS/9/67) as Morier 1808 (/18-21). Copy certified "A true copy", Andw Jukes.
- Images are not in this repository. Conditions: photographs British Library / Qatar Digital Library, Open Government Licence; Brice Dudout keeps the images locally and the repository carries only the shelfmark and the notice link. The two readers worked from the images and nothing else (no key, no decoding).

## Prior art (searched 21 Dec 2026, clone at origin/main 38c9790)

- Nothing on this item in catalogue.json, research/leads.json, targets/*/NOTES.md, research/qdl; gh search of PRs and issues for "Malcolm", "67/88", "IOR/L/PS/9/67" returns only Morier 1808 (#705, #815, #1014) and unrelated hits.
- BL notice: not deciphered. Neighbouring 67/75 (6 May 1810) and 67/91 (23 Mar 1810) carry the same remark; not worked here.
- Not searched: Cryptiana, DECODE, Kaye's Life and Correspondence of Malcolm (1856), the Malcolm papers in the British Library (Mss Eur). A reading elsewhere cannot be excluded.

## The system

Same as `targets/morier1808`: letters as figures 2-99, several figures per letter, u/v and i/j merged, a point ends a word, a comma joins figures inside a word, clear words in between, code words 8674 = Persia and 4087 (probably "English" or "British", not established; "commanded by 4087 Officer", "the 4087 government"). The copyist cuts and joins words, writes single letters for doubles (suport, sucesion, arangement).

Key K2 (`key_K2.tsv`), over the 78 figures that occur: 59 identical to Morier's and attested; 2 changed (6 = k instead of e, 8 occurrences; 38 = q instead of m, 4); 17 new: 10 = t, 11/12/20/22 = nulls, 13 = c, 14 = m, 15 = h, 18 = e, 19 = a, 27 = i, 41 = e, 52 = t, 71 = g, 81 = e, 88 = z, 94 = q (fixed by hand on "conquer" and "questions"). Figures 10, 13, 14, 22, 27, 41, 52, 71, 88, 94 occur 1-8 times and are weak; 15 = h (34 occurrences) is not settled between h and w. Morier's 2 = e does not occur here.

K2 is not the key that was measured. K1 (Morier key + figures estimated on the learning pages only) was measured; it differs from K2 on 13 (m in K1, c in K2), 71 (null in K1, g in K2), 94 (d in K1, q in K2) and lacks 6 = k and 38 = q (K1 keeps Morier's values there). K2 was refitted on every page after both tests.

## Dots above figures: an unconfirmed hypothesis (22 Dec 2026)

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

## Reading

`reading.md`: the letter as sentences with marks (sure, probable, restored, unresolved), built from the consensus of readers A and B on images 0002-0011, with figures and separators corrected on the images. `word_changes.tsv` lists each changed word with its figures before and after; no change rests on a dot.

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

- Two blind passes by Claude agents (readers A and B), each with a revision pass; the final files are the revised ones, with alternatives kept as `{a|b}?`. Notes of each reader are in `transcription/A/` and `transcription/B/`. The intermediate pass files (pass1_*, pass2_*) stay with the author.
- The main doubt is the separator, point versus comma (readers A and B disagree on 3.8 % of the separator positions of the learning pages; reader A says another pair of eyes is needed). Digit confusions: 1/7 (a barred 7 looks like a 1), 3/8, 5/6, 4/9, 50/56, 57/37, 64/84, 90/96. `tould` (twice in image 0010) is 56 on the image, so would (re-reader only).
- Both readers transcribed without decoding, and their files are unchanged; the later corrections are in `word_changes.tsv` only. The words that did not read, and those where a third blind reader differed, were re-read on the images by a Claude agent who knew the key. Brice Dudout read 26 cropped positions blind (22 doubtful, 4 controls); he and reader A see a point, not a comma, after the 4 of 4,9,34,8 (make, image 0008), which is counted as read here.
- 20 lines of image 0007 are listed to be re-read (`verification/p0007/LIGNES-A-RELIRE.md`); `verification/p0007/FIGURES.md` lists the figures with their values and doubts.

## Remaining gaps

- 64 unresolved words, 54 restored and 176 probable (blocker: workable): mostly short spellings (wil, al, sucesion), copyist's slips confirmed on the image (kilg, wsrk) and a few ambiguous figures.
- The meaning of the dots above figures.
- 4087 (twice): probably "English"/"British"; the sense is unconfirmed.
- Weak figures listed above (1-8 occurrences); 15 = h or w.
- K2 has no held-out measure of its own.
- No person has checked the whole reading against the images (blocker: workable). The reading review is an AI agent's, who did not see the images.
- Two items that may hold a clear copy or a parallel were not opened: IOR/L/PS/9/67/2 (copies of Malcolm's letters to Minto and to the Secret Committee, 1810-11, 94 pages on the QDL) and IOR/L/PS/9/68/57 (Malcolm to Jones, 15 July 1810) (blocker: workable).

## Escalation

- [x] Sibling key of Morier 1808 applied.
- [x] Two blind independent transcriptions.
- [x] Two pre-registered held-out tests (one met, one not).
- [x] Clean word list (test 2).
- [x] A second look at the 20 lines and the separators on the images (by an agent who knew the key).
- [x] A blind reading of the dots above figures (bar not met).
- [ ] A fresh held-out measure of K2 on a page of 67/75 or 67/91 (same bundle, also noted as not deciphered).
- [x] A reader other than the authors for the reading: grade B, AI agent, 22 Dec 2026 (sentences only, images not seen).
- [ ] A clear copy or parallel in IOR/L/PS/9/67/2 and 9/68/57.
- 25 Dec 2026: the digits 1 and 2 are blinds in the letter of 1800 (`../malcolm1800`); 13, 14, 15, 18, 19, 41, 52 and 81 would then be 3, 4, 5, 8, 9, 4, 5 and 8.

## Credit

Key of Morier 1808: `targets/morier1808` (Brice Dudout's folder, PR #705 and write-up #815; catalogue 2649 from Daniel Bourdeau's lead). Found on the Qatar Digital Library by Brice Dudout. Transcriptions, key extension, tests and reading by Brice Dudout and Claude agents. Photographs: British Library / Qatar Digital Library, OGL.
