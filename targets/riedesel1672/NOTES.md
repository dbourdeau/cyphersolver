# riedesel1672: number cipher in the file on Riedesel's mission to Sweden, 1672-73 (HStAD D 4 Nr. 309/5)

Status: **read in part with the key of the same file.**
- f. 5r, a loose sheet: 14 of 16 spelled words sure (87.5 %), 2 probable; 16 of 18 sure with the two names. No clear text found, but probably decoded before by a later reader (f. 3, below).
- ff. 96r-97v, Riedesel's dispatch "N. 4" from Stockholm, February 1673: **already known in clear** (f. 8r is its contemporary decipherment). 18 of 18 spelled words sure; three Roman numerals open, so 18 of 21, and 21 of 24 with the three names.
- f. 84v, a letter of 25 January 1673: 2 of 2 spelled words sure; and the postscript facing f. 123: 9 of 10 sure, 1 probable, 11 of 12 with the names. No clear text found. Same key.

## Source
Hessisches Staatsarchiv Darmstadt, D 4 Nr. 309/5. The 19th-century-looking cover reads: "Acten, die Abschickung des Obristlieutenants Johann Riedesel zu Eisenbach aus Schweden und die Herreise der Prinzessin Magdalena Sybille, Landgräfin zu Hessen betr. 1672/1673".
233 views on digitalisate-he.arcinsys.de. The images used here were taken on 24 Dec 2026 by another agent of ours with a declared program (`private-research-fetch/1.0`, 12 s or more between requests); this work made no request of its own. Size 3500 x 2713 px. No image is in this folder.

| view | leaf | content |
|---|---|---|
| 001 | f. 3 | inverse table of the key, 1 z ... 90 n, in a later hand; some slips (33-36 are shifted by one against f. 4r) |
| 002 | f. 4r | the key: letters, names, "Otiosa" (nulls) |
| 003 | f. 5r | the cipher sheet, two paragraphs, no clear text |
| 004 | f. 9, f. 7 | a slip of hasty notes in clear that names Holland, Riedesel and "no more subsidies" (not a decipherment of f. 5r, f. 84v or the postscript as far as we can read it; `RULE.md` calls it f. 6 by mistake); a cover: Riedesel's letter from Sweden, received 1 March 1673 |
| 005 | f. 8r | the contemporary decipherment of the dispatch of ff. 96-97; its first numeric word, "geistliche", is glossed letter by letter |
| 072 | f. 84v, f. 85 | end of a letter, Stockholm, 25 January 1673, with one line of numbers |
| 083-085 | ff. 96r-97v | the dispatch "N. 4", number passages in clear text |
| 108 | facing f. 123 | an undated postscript with two number passages; it follows a letter of March 1673 (view 107) and faces letter "N. 6" |

Views 000-011, 071-073, 081-086 and 107-109 were looked at (small size, except those above, 006-007 and the right page of 107). The other views were not read here: another agent of ours is going through them, and found the three letters.

## What was done, in order (24 Dec 2026)
1. f. 5r copied and hashed (`f5_ciphertext.txt`).
2. Key and names of f. 4r copied (`key_f4.tsv`, `nomenclator_f4.tsv`). The 90 numbers are each used once.
3. Rule written and hashed (`RULE.md`, `hashes.txt`), then `decode.py` run once. The words "Gott gebe" and "-verrichtung" had been recognised by eye before the rule was written; the test is not blind for them.
4. f. 8r: 10 of 10 numbers agree with the key.
5. 5000 shuffled keys: true key -2.524 per letter, best shuffled -4.027, mean -5.018 (sd 0.287).
6. Another agent copied f. 5r, f. 8r and f. 4r without seeing our copies (`second_copy/`). f. 5r: same groups everywhere; the 58/38 of "verrichtung" is doubtful in both, with opposite first choices. f. 4r: same first choices everywhere. f. 8r: one difference in the clear words ("Holl" or "soll", line 7) and some signs left open. That agent says its copies of f. 8r and f. 4r may have been helped by the word "Geistliche" and by the number runs.

7. Dispatch (second step, same day): two copies, the second blind, then `RULE2.md`, hashed (`hashes2.txt`) before `decode2.py` was run once. Key unchanged. 114 letter groups; true key -2.255 per letter, best of 5000 shuffled keys -4.097, mean -5.014 (sd 0.250). All 18 words are in f. 8r. Not blind: f. 8r had been read, and words were recognised while copying.

8. f. 84v and postscript (third step, same day): two copies, the second blind, then `RULE3.md`, hashed (`hashes3.txt`) before `decode3.py` was run once. Key unchanged, each letter tested alone: true key above all 5000 shuffled keys (`reading_f85_f123.md`). Three words had been recognised by eye while copying.

The clear text around the numbers of the dispatch is in `second_copy/copyT.txt` (one reader; the sentences quoted in `reading_f96.md` were compared with the image by the first reader).

To rerun: `python3 decode.py <text file>`, `python3 decode2.py <text file>`, `python3 decode3.py <text file>`. The score was made with the Wikisource text of Merian's *Topographia Hassiae* (1655), not included; without a file the script only decodes.

## Not settled
- "zeigen": the leaf has 31 (a), not 32 (z).
- Numbers above 90: all 13 on f. 5r stand between words, all 10 in the dispatch and all 5 in the postscript (one is 99) at a word end, so probably word dividers. The key does not say so.
- Some signs of the names list are hard to describe (`[?]` in `nomenclator_f4.tsv`). Two names seem to have the sign N (Mecklenburg, and Wolfenbüttel with a bar or correction).
- Postscript: "di" for "die".
- XXX, XXI and XXIII on f. 96v are not in the key.
- f. 8r, line 7: "Holl" (Holland), not "soll"; the dispatch has C, the letter for Holland, at this place.
- Writer, addressee and date of f. 5r are not given on the leaf.
- Hashes were kept locally and not published before the run.

## Prior art (24 Dec 2026)
The file is listed as a bare key in `research/sweep_2026-11_printed_editions_calendars/README.md`. No target, lead text or open pull request on it; no folder with the same key numbers. DECODE public search for "Riedesel": no record. Three web searches: no edition or decipherment found. Cryptiana's page of unsolved ciphers does not name Riedesel or Darmstadt. Not checked: Cryptiana's other pages, HCPortal, the literature on the Hesse-Darmstadt court, printed Riedesel family histories.
