# Letter-table oracles: answers woven into a grid of letters (six tables in four BnF Arabic manuscripts)

Status: read (295 words, one of them a conjecture). The rule stands beside each table. Not checked by a reader of Arabic.

## What they are

A table holds one Arabic letter in each cell. The person with a question prays, puts a finger on a cell, then takes every nth letter, going on from the end of the table to its beginning. The letters join into an answer.
In cipher terms it is a transposition: n texts of equal length are written in turn, one letter at a time. Any cell gives one of only n answers. The rule is in clear on the page, so these are explained texts, not secret messages; nothing was broken here.

| File | Where | Date | Table | Rule on the page | Answers |
|---|---|---|---|---|---|
| 2684 | BnF Arabe 2684, f. 126r (rule f. 125v), Gallica btv1b10884378b view 128 | 17th c. (BnF) | 9 rows of 15, 132 letters | count "seven letters", the first included: every 6th letter | 6 of 22 letters |
| 4839 | BnF Arabe 4839, f. 77r, btv1b10030650x view 82 | on the last leaf of a book dated 1145 H / 1732-33 (BnF); the table may be later | 10 x 10 | count five, write the fifth, until twenty letters | 5 of 20 |
| 2631a | BnF Arabe 2631, f. 79r, btv1b110022813 view 80 | 18th c. (BnF) | 10 x 10 | count four, write the fifth, until twenty letters | the same 5 |
| 2631b | the same, f. 78v (rule f. 78r, view 79), headed "to know the za'iraja" | 18th c. | 20 x 20 | count to ten, write the tenth; forty letters come out, "a line of poetry" | 10 of 40 |
| 2631c | the same, f. 80r (rule ff. 79r-79v, view 81) | 18th c. | 15 rows of 15 | to the ninth letter | 9 of 25 |
| 6998 | BnF Arabe 6998, f. 101r (rule on the facing page), btv1b100311060 view 104 | 19th c. (BnF); mostly Yemeni texts | 18 rows of 12, one of 8 and a letter squeezed in | the ninth letter; twenty-five letters | the same 9 |

Attributions on the pages: 2684 to Ali; 2631a to "the Maghribi"; 2631c to Ja'far al-Sadiq from Ali; 6998 to Ja'far al-Sadiq. These are the usual names for such texts, not evidence of authorship.
4839, 2631a, 2631c and 6998 have the user recite the Fatiha or the verse "With Him are the keys of the unseen" (Quran 6:59), or both.
In 2631b the starting cell is not chosen by finger: the letters of the question and of the day and hour are cast out by twelves.

## Reading

`transcription_*.txt` (one row per line, right to left, as written), `decode.py` (applies the rule), `decryption_*.txt`, `reading_*.txt` (letters in [ ] are corrections), `translation_*.txt`, `check.py` (compares readings with the rule's output).

- The cell counts are exactly right for the rules: 132 = 6 x 22, 100 = 5 x 20, 400 = 10 x 40, 225 = 9 x 25. The pages themselves name 20, 40 and 25 letters.
- 2684 prints its six answers in clear above the table; all six agree in substance: answer 4 lacks بخير in the clear text, answer 5 has حسن for احسن, answer 3 has ويحذر.
- 4839 and 2631a, answer 2: ومزادك with a clear z in 4839 is read ومرادك, "and desire": مطلوب and مراد are a usual pair and stand together in the nine-answer table.
- 2631b, line 8: the table has ن ر ت. Read ت د ن, لا تدن واحذر, "do not draw near, and beware": the first and last letters exchanged (cells 8 of rows 2 and 3) and ra for dal. It scans. A conjecture by the second reader.
- 4839 and 2631a: 6 of 100 cells differ. The lam in 4839, cell 3, is a slip: 2631a has the ra of وخير.
- 2631c and 6998: the same 225 letters in rows of 15 and of 12. 38 cells differ, many only in dots or in the form of the final letter. Answer 5 is garbled in 2631c and clear in 6998.
- 2631b gives ten lines of verse in two halves, all rhyming in -la; the metre is kamil (scanned by the second reader; the opening of line 2 fails; not checked by a specialist).
- `check.py`: 295 words, none unread, 77 letters stand in brackets as corrected or supplied (8, 2, 1, 28, 27, 11), against 1,182 cells; the script itself counts 65, because it leaves out bracketed letters that happen to align with a letter of the table. Its few "other differences" are alignment leftovers of the same slips.

## What the tables show about copying

- 2631b, row 18: cells 13 and 14 have changed places (kaf and sin). As written, line 3 ends همكتعجلا and line 4 همومسقللا; exchanged, they read مستعجلا and همومك قللا.
- 2631c: the copyist wrote row 5 with 14 letters, a lam missing and others out of order, struck it out and wrote it again. 6998: a missed ya is squeezed in between two cells of row 2. One letter lost would spoil every answer after it.
- 6998, row 2: with the added ya the table has 225 letters, without it 224.

## Already published?

- E. W. Lane, *An Account of the Manners and Customs of the Modern Egyptians* (1836), on superstitions: a "zairgeh" of 100 squares ascribed to Idris, with the same Quran verse and every fifth letter. He shows the construction by an English imitation, not the Arabic. It gives: Do it without fear of ill; Who does it will do wrong; Wait and attain thy wish; Abstain and enjoy peace; Who waiteth succeedeth. Four match four of the answers in 4839 in sense; the fifth does not match the "way of joys". He explains the method in full.
- *Catalogue of the Arabic and Persian Manuscripts in the Oriental Public Library at Bankipore* vol. 1 (Persian poets, Firdausi to Hafiz), pp. 233-234: a letter table for omens from Hafiz, every ninth letter. Read as machine-made text.
- E. G. Browne, *A History of Persian Literature under Tartar Dominion* (1920), pp. 312-315: 15 x 15 table, nine half-lines of Hafiz of 25 letters; cites Lane and the Bankipore catalogue.
- D. Link, "Scrambling T-R-U-T-H", *Variantology* 4 (2010), p. 264: calls Lane's table a late remnant of the za'iraja and compares its operation with the columnar transposition that ends the za'iraja procedure. So the comparison with transposition is his, not new here.
- India: the Ram Shalaka Prashnavali, 15 x 15, every ninth letter (websites only; age not checked).
- Not found: these six tables, or the Arabic text of their answers, in print. About a dozen web searches in English and Arabic. Not seen: Vajda's typed notices of the BnF volumes, Arabic chapbooks, J. Schmidt on Ottoman Hafiz oracles (*Persica* 21, 2006-7). The BnF online notices do not mention the tables.
- The device was common, not rare. What may be new is the Arabic text and the comparison of copies.

## Transcription doubts

- kha or jim in 2631b, row 13, cell 11 - read: kha; checked: image, decode; smudged, the word is تختشي, which stands clearly in line 7
- two blots in 2631b, row 14, cells 8 and 9 - read: ?; checked: image, decode; the words require dhal and ra (الذي, ربي)
- noon ra ta in 2631b, line 8 - read: as written; checked: image, decode, transcription; conjecture ت د ن, see above
- ba in 2631b, row 10, cell 5 - read: ba; checked: image, decode; the word makes sense as مقصرا, corrected in the reading
- ra in 2631b, row 14, cell 16 - read: ra; checked: image, decode, transcription; first read as ta (واشتاق); وإشراق scans and makes sense
- za in 4839, cell 87 - read: za; checked: image, decode, transcription; corrected to ra in the reading, see above
- noon for fa in 2684, row 4, cell 14 - read: noon; checked: image, decode; بالفراق stands in clear above the table

## Remaining gaps

- one word in 2631b, line 8 (لا [تدن]) - blocker: no-key-material; a conjecture, no second copy known

## Escalation

- [x] siblings: all scanned volumes looked at so far in the sweep; two tables found in two copies each
- [x] clear-pages: rules and the six clear answers of 2684 read
- [x] known-keys: the rule stands beside each table
- [x] print: Lane, Bankipore, Browne, Link, web searches
- [n/a] key-rebuild: the key is the number in the rule
- [x] retry: ten verses reread from full-size scans, rows 14-16 included

## Reviews

- 28 Dec 2026, Claude (the model that made the reading): not independent.
- 28 Dec 2026, a separate AI agent of the same model, given the images, transcriptions, readings and translations: every table compared cell by cell, 13 cells and several readings and translations corrected, the open word and واشراق proposed, line-by-line scansion; grade A for all six. Its corrections are taken in.
- 28 Dec 2026, claims review of the page by another separate AI agent (page against sources and scans): one count, one contradiction and several overclaims, all corrected.
- No person who reads Arabic has checked the reading.

## English demonstration

The page opens with an English table made here (28 Dec 2026, asked for by Daniel Bourdeau), not a historical text: five answers of twenty letters, ten by ten, every fifth letter. All 100 starting cells were tested in the page. Lane printed an English table of his own in 1836; ours uses other answers.
