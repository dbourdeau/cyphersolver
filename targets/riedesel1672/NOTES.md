# riedesel1672: number cipher in the file on Riedesel's mission to Sweden, 1672-73 (HStAD D 4 Nr. 309/5)

Status: read in part, open avenues. **Five texts read in part with the key of the same file; two short ones decoded, not read.** Counted on the five: 60 of 72 places sure (83.3 %), 71 of 83 with the names, open Roman numerals counted as holes.
- f. 5r, a loose sheet: 14 of 16 spelled words sure (87.5 %), 2 probable; 16 of 18 sure with the two names. No clear text found, but probably decoded before by a later reader (f. 3, below).
- ff. 96r-97v, Riedesel's dispatch "N. 4" from Stockholm, February 1673: **already known in clear** (f. 8r is its contemporary decipherment). 18 of 18 spelled words sure; three Roman numerals open, so 18 of 21, and 21 of 24 with the three names.
- f. 84v, a letter of 25 January 1673: 2 of 2 spelled words sure; and the postscript facing f. 123: 9 of 10 sure, 1 probable, 11 of 12 with the names. No clear text found. Same key.
- f. 150, end of a letter of 16 March 1673: **already known in clear** (f. 149 is its contemporary decipherment). 17 of 20 spelled words sure, 3 probable; 17 of 23 with three open Roman numerals, 21 of 27 with the names too.
- f. 73, a letter from Hamburg of 30 December 1672, and its postscript: **decoded, not read.** They have 15 and 8 letters and do not pass the shuffled-key test, so they are left out of the counts. The proposed text is in `reading_f73_f150.md`. No clear text found.

## Source
Hessisches Staatsarchiv Darmstadt, D 4 Nr. 309/5. The 19th-century-looking cover reads: "Acten, die Abschickung des Obristlieutenants Johann Riedesel zu Eisenbach aus Schweden und die Herreise der Prinzessin Magdalena Sybille, Landgräfin zu Hessen betr. 1672/1673".
233 views on digitalisate-he.arcinsys.de. The images used here were taken on 24 Dec 2026 by another agent of ours with a declared program (`private-research-fetch/1.0`, 12 s or more between requests); this work made no request of its own. The robots.txt of this site disallows all programs (read on 24 Dec 2026, see `targets/lichtenberg1801/PROVENANCE.md`). Size 3500 x 2713 px. No image is in this folder.

| view | leaf | content |
|---|---|---|
| 001 | f. 3 | inverse table of the key, 1 z ... 90 n, in a later hand; some slips (33-36 are shifted by one against f. 4r) |
| 002 | f. 4r | the key: letters, names, "Otiosa" (nulls) |
| 003 | f. 5r | the cipher sheet, two paragraphs, no clear text |
| 004 | f. 9, f. 7 | a slip of hasty notes in clear that names Holland, Riedesel and "no more subsidies" (not a decipherment of f. 5r, f. 84v or the postscript as far as we can read it; `RULE.md` calls it f. 6 by mistake); a cover: Riedesel's letter from Sweden, received 1 March 1673 |
| 005 | f. 8r | the contemporary decipherment of the dispatch of ff. 96-97; its first numeric word, "geistliche", is glossed letter by letter |
| 061 | f. 73 | end of a letter, Hamburg, 30 December ("Xbris") 1672, with one number passage and two signs for the King of Sweden |
| 062 | left page | its postscript, with one word in numbers |
| 072 | f. 84v, f. 85 | end of a letter, Stockholm, 25 January 1673, with one line of numbers |
| 083-085 | ff. 96r-97v | the dispatch "N. 4", number passages in clear text |
| 108 | facing f. 123 | an undated postscript with two number passages; it follows a letter of March 1673 (view 107) and faces letter "N. 6" |
| 133 | f. 149 | slip with the contemporary decipherment of f. 150 |
| 134 | f. 150 | end of a letter, Stockholm, 16 March 1673 ("April" above in pencil), with a large block of numbers |

Views 000-011, 060-063, 071-073, 081-086, 107-109 and 133-136 were looked at for this folder (small size, except those above, 006-007 and the right page of 107). Another agent of ours went through all 233 views at reduced size. It found the letters, no other number passage, no clear text of f. 5r, no other slip like f. 149 and no list of the Roman numerals. A short group inside a clear text may have escaped it.

## What was done, in order (24 Dec 2026)
1. f. 5r copied and hashed (`f5_ciphertext.txt`).
2. Key and names of f. 4r copied (`key_f4.tsv`, `nomenclator_f4.tsv`). The 90 numbers are each used once.
3. Rule written and hashed (`RULE.md`, `hashes.txt`), then `decode.py` run once. The words "Gott gebe" and "-verrichtung" had been recognised by eye before the rule was written; the test is not blind for them.
4. f. 8r: 10 of 10 numbers agree with the key.
5. 5000 shuffled keys: true key -2.524 per letter, best shuffled -4.027, mean -5.018 (sd 0.287).
6. Another agent copied f. 5r, f. 8r and f. 4r without seeing our copies (`second_copy/`). f. 5r: same groups everywhere; the 58/38 of "verrichtung" is doubtful in both, with opposite first choices. f. 4r: same first choices everywhere. f. 8r: one difference in the clear words ("Holl" or "soll", line 7) and some signs left open. That agent says its copies of f. 8r and f. 4r may have been helped by the word "Geistliche" and by the number runs.

7. Dispatch (second step, same day): two copies, the second blind, then `RULE2.md`, hashed (`hashes2.txt`) before `decode2.py` was run once. Key unchanged. 114 letter groups; true key -2.255 per letter, best of 5000 shuffled keys -4.097, mean -5.014 (sd 0.250). All 18 words are in f. 8r. Not blind: f. 8r had been read, and words were recognised while copying.

8. f. 84v and postscript (third step, same day): two copies, the second blind, then `RULE3.md`, hashed (`hashes3.txt`) before `decode3.py` was run once. Key unchanged, each letter tested alone: true key above all 5000 shuffled keys (`reading_f85_f123.md`). Three words had been recognised by eye while copying.

9. f. 73, its postscript and f. 150 (fourth step, same day): two copies, the second blind, then `RULE4.md`, hashed (`hashes4.txt`) before `decode4.py` was run once. Key unchanged. f. 150 (108 letter groups): -2.396, best of 5000 shuffled keys -4.009. f. 73 (15): -3.042, 8 shuffled keys as good or better. Postscript (8): -2.309, 11 as good or better. f. 149 was found after the run (`f149_note.txt`, one reader) and has 19 of the 20 words of f. 150.

The clear text around the numbers of the dispatch is in `second_copy/copyT.txt` (one reader; the sentences quoted in `reading_f96.md` were compared with the image by the first reader).

To rerun: `python3 decode.py <text file>`, `python3 decode2.py <text file>`, `python3 decode3.py <text file>`, `python3 decode4.py <text file>`. The score was made with the Wikisource text of Merian's *Topographia Hassiae* (1655), not included; without a file the script only decodes.

## Not settled
- "zeigen": the leaf has 31 (a), not 32 (z).
- Numbers above 90: all 13 on f. 5r stand between words, all 10 in the dispatch, all 5 in the postscript facing f. 123 (one is 99) and all 7 on f. 150 at a word end, so probably word dividers. The key does not say so.
- Some signs of the names list are hard to describe (`[?]` in `nomenclator_f4.tsv`). Two names seem to have the sign N (Mecklenburg, and Wolfenbüttel with a bar or correction).
- Postscript: "di" for "die".
- XXX, XXI and XXIII on f. 96v and VIIII, XXI and XXIII on f. 150 are not in the key; f. 8r and f. 149 pass over them. They stand where a person or title is expected (a guess in `reading_f73_f150.md`).
- f. 73: 63 or 65 in "regiment". f. 150: "officirer", "zwischen" and "lugen" each have one group that does not fit.
- f. 8r, line 7: "Holl" (Holland), not "soll"; the dispatch has C, the letter for Holland, at this place.
- Writer, addressee and date of f. 5r are not given on the leaf.
- Hashes were kept locally and not published before the run.

## Transcription doubts

The images were seen by the contributor's agents only.

- 38/58 (f. 5r, verrichtung) - read: 58; checked: image, decode, transcription; doubtful in both copies; 58 is u and gives the word. Counted as probable.
- 31 (f. 5r, last word) - read: 31; checked: image, decode, transcription; clear, gives *aeigen*; 32 would give *zeigen*. Counted as probable.
- 510/518 (f. 5r) - read: 510; checked: image, decode; neither is in the key.
- 25/26, 30/70, 61/68 (dispatch) - read: 25, 30, 61; checked: image, decode, transcription; the first two give the words, and 61 and 68 are both e.
- 75/35, 37/57, 57/51 (f. 84v), 21 and 18/13 (postscript) - read: the first figures; checked: image, decode, transcription; the alternatives give no words.
- 65/63 (f. 73, regiment) - read: 65; checked: image, decode, transcription; 63 gives the word. The text is not counted.
- 39 (f. 150, lugen) - read: 39; checked: image, decode; overwritten; 30 would be e. Counted as probable.

## Remaining gaps

- the second u of verrichtung, 58 or 38 (f. 5r) - blocker: illegible; the first figure is doubtful in both copies
- zeigen (f. 5r), officirer, zwischen and lugen (f. 150), di (postscript) - blocker: workable; one group each does not fit or is missing; compare the leaves at full resolution with other slips of the same clerk
- Roman numerals XXX, XXI, XXIII (f. 96v) and VIIII, XXI, XXIII (f. 150) - blocker: no-key-material; not in the key, passed over by f. 8r and f. 149
- f. 73 and its postscript - blocker: too-short; 15 and 8 letters, they do not pass the shuffled-key test
- short number groups that may have escaped - blocker: workable; all 233 views were gone through at reduced size; the next step is full resolution

## Escalation

- [x] siblings: all 233 views of the file gone through at reduced size; seven number passages found
- [x] clear-pages: f. 8r is the decipherment of the dispatch, f. 149 of f. 150; none found for the others
- [x] known-keys: the key of the same file, f. 4r
- [x] print: DECODE public search, three web searches, and one web and one Google Books search at the review; no edition found
- [n/a] key-rebuild: the key survives
- [ ] retry: the doubtful groups at full resolution

## Prior art (24 Dec 2026)
The file is listed as a bare key in `research/sweep_2026-11_printed_editions_calendars/README.md`. No target, lead text or open pull request on it; no folder with the same key numbers. DECODE public search for "Riedesel": no record. Three web searches: no edition or decipherment found. Cryptiana's page of unsolved ciphers does not name Riedesel or Darmstadt. Not checked: Cryptiana's other pages, HCPortal, the literature on the Hesse-Darmstadt court, printed Riedesel family histories.
