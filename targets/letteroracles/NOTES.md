# Letter-table oracles: answers woven into a grid of letters (38 tables in eleven BnF Arabic manuscripts)

Status: read (1,527 of 1,528 words, one of them a conjecture). The rule stands beside each table. Not checked by a reader of Arabic.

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
| 2562a | BnF Arabe 2562, f. 193v (rule f. 193r), btv1b100375395 view 197 | 16th c. (BnF) | 177 letters | every 7th | 7, close to nos. 1-7 of the nine in 2631c |
| 2562b | the same, f. 194r (rule f. 194v), "arranged by the poor Ahmad" | 16th c. | 15 x 15, first column hidden in the fold | every 9th | 9 others |
| 2732n, 2732s | BnF Arabe 2732, ff. 168v-169 (rules ff. 166v-168), btv1b110021914 views 172-175 | 1074 H / 1663-64 | two tables of 7 rows of 45, "north" and "south" | every 7th; the start is computed from the question and the stars | 7 verses each, in clear on ff. 169v-170 |
| 3571 | BnF Arabe 3571, after f. 50, btv1b11002985j view 52 | 17th c. (BnF) | 10 x 10, heading "from the science of the za'iraja, from Idris" | every 5th | the five of 4839 |
| 5097 | BnF Arabe 5097, ff. 14r-25v (rule f. 13v), btv1b10031948k views 21-33 | 18th c. (BnF) | 24 tables of 16 rows of 10 | leave four, take the fifth, 32 letters | 5 each, 120 passages of the Quran |
| 5437 | BnF Arabe 5437, f. 104r, btv1b90655237 view 108 | no date seen; from Segou, entered the BnF in 1892 | 10 x 10 | every 10th | 10 of ten letters |
| 6919 | BnF Arabe 6919, f. 59r, btv1b10030199q view 66 | no date or notice found | 10 x 10 | no rule on the page; read as a copy of 4839 | the five of 4839 |
| 4941 | BnF Arabe 4941, f. 31r, btv1b10031845v view 32 | 19th c. (BnF, for the book); the leaf is in another, rougher hand | 10 rows of 5 | written down the side: "drop five by five, each letter" | 5 of ten letters, but only two different: "void" twice, "firm" three times |

The first six were found by eye in the sweep, the others on 28 Dec 2026 by an image classifier run over 1,116,294 page images. 4941 was found on 30 Dec 2026: the classifier had scored it -8.1 and missed it (large cells, five columns); a line of charm signs on the facing page brought the opening up in another check. So other tables with few, large cells may have been missed too.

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
- The first six tables: 295 words, none unread, 77 letters stand in brackets as corrected or supplied (8, 2, 1, 28, 27, 11), against 1,182 cells; the script itself counts 65, because it leaves out bracketed letters that happen to align with a letter of the table. Its few "other differences" are alignment leftovers of the same slips.

- 5097: `transcription_5097.txt` has the 24 tables one after another (empty line between them), `questions_5097.txt` the headings. Copied twice, the second time by a separate agent without sight of the first copy or the expected text: 91 of 3,840 cells differed, settled on enlargements. Every answer was found in the Quran and compared with the text at api.alquran.cloud. 47 letters corrected or supplied; 20 extra letters in the table (mostly a hamza or alif written as a letter of its own) passed over. The sign like a lam-alif in table 5, row 1, cell 6 stands where the verse needs dal. Passages fitted to 32 letters: 7.5 leaves out two words in the middle of 9:41; 14.2 leaves out words in the middle of 4:95; 2.3 has the start of 78:39 and the end of 73:19; many are cut at the end. 22.5 has mudbirin ("turning your backs") where the Quran has mujrimin ("as sinners"), 15.4 yunsarun ("helped") for yunqadhun ("saved"), 4.1 la for ma, 17.2 a final alif for "li-l-(nas)": the reading keeps what the table has. 14.4 = 21.3 and 9.2 = 21.5.
- 5097, f. 13v, below the rule: a line of separate letters, not part of the tables; not studied. f. 26r begins the rule again.
- 2732: the readings follow the clear copy on ff. 169v-170; letters that the table lacks or has wrongly, or that are torn or faint, stand in brackets (36 and 89). In the north table almost all are slips of the table, not damage. In verses 5 and 7 of the south table a few words are read but not understood. The verses are padded with ha at the end of the rows. The worked example adds up: 1,413 + 8 + 4 + 5 = 1,430, remainder 2.
- 3571: many slips (15 letters corrected). 6919 begins with the first letters of the answers; its answer 2 is "your way is good fortune, joys and good". 5437: ten answers, no letter corrected; some cells are blotted.
- 2562b: one word of answer 1 not read; the checker proposed الغرض ("this aim"), which needs two letters changed and one moved, so it is left open.
- 4941: heading, cut off at the inner edge, literally "this omen: the judgement, [the] firm and the void; it is with this sand (?); you take a finger (?) and strike on the square; first recite the Fatiha, the Throne Verse, al-Ikhlas and the two chapters of refuge, and `with Him are the keys of the unseen`" (Quran 6:59). A yes-or-no table. Every fifth letter is simply one column, read down. As in 4839 the last letter of four answers stands in the top row; the fifth begins at the top with its first letter. The hand writes kha for ha in all five answers and ta for the final-syllable ta' (باتل for باطل): seven letters corrected. Two corrections by the scribe in column 3, both where the two answers part: row 8, tha' struck through its dots and made ba'; row 10, the dot below blotted and two dots put above. The copyist had begun to write the other answer there.
- All 38 tables: 1,528 words, one unread, 321 letters in brackets, 6,404 cells.

## A related puzzle: the incense square

Arabe 2710 f. 8r (Shumus al-anwar, 1164 H / 1750, btv1b110026019 view 9) and Arabe 5440 f. 7r (Segou, btv1b90655786 view 10): an 8 x 8 square that hides fifteen kinds of incense, names running in from both edges (`transcription_2710.txt`, `reading_2710.txt`, `transcription_5440.txt`). Not a letter table to count through, and not counted above. The solution is in print: Ibn al-Hajj al-Tilimsani, archive.org 20220918_20220918_1405 p. 9; read here first, list found afterwards. The two copies differ in 4 of 64 cells. Both copies say that whoever draws the names out "has reached the red sulphur (al-kibrit al-ahmar) in the secret of letters": a figure of speech for the rarest prize, not a book title.

## Another related puzzle: two poets' tables in al-Jabarti's chronicle

BnF Arabe 1863, ff. 176v-177r (btv1b11001028n view 180) and Arabe 1865, ff. 281v-283r (btv1b110025209 views 287-288): two copies of Abd al-Rahman al-Jabarti, *Aja'ib al-athar*, year 1204 H (1789-90), in the obituary of the poet Qasim b. Ata Allah al-Misri. Found 30 Dec 2026 (the classifier scored 1863 at 24.1; 1865 came up in the run for large cells).
- Two tables of 12 x 12. The rule stands between them: "The way to draw the verses out of this table, in the manner of casting lots (al-muqara'a), is to put a finger on one of its cells, count from it to the fifth and write the sixth, to the end; twenty-four letters come out, and together they make one of these verses." Six verses, meant to fill 24 cells each (lam-alif counts as one), written in clear beside each table; as read, verse a2 has 25 letters and a6 has 23. So the same device as the oracles, used to pay a compliment; it tells no fortune, and is not counted among the 38.
- Table a is by Qasim, to an Abd al-Qadir (his name ends the poem). Verse a6 is one letter short, so the last cell is spare: empty in 1863; in 1865 the whole name is written in it.
- Table b is by Abd Allah al-Idkawi, who saw the first and made his own. Al-Jabarti lists his death under 1184 H (1770-71; online text), so both tables were made before that.
- `transcription_1863a/b.txt`, `transcription_1865a/b.txt`, `reading_1863a/b.txt`, `translation_1863a/b.txt`, `poets.py`. The two copies agree in 284 of 288 cells and have the same wrong letter in 33 cells by the script's alignment (34 counted by hand), mostly dots and look-alikes, so the slips were copied, not made twice. Whether one copy comes from the other is not settled. Table 1863b, verse 5 is in the margin; it stands in the text of 1865. Verse b3 has "fi" in the clear copies and "an" in the table; the reading follows the table. Verse b6: 1865 and the table have "udhdhalihi"; the clear text of 1863 has "ghazalihi". A separate agent copied the tables afresh and checked the claims on 30 Dec 2026; its corrections (one cell, the spare cell, the counts, two translations) are in.
- In print? Three machine-readable texts of the printed chronicle (OpenITI: JK000394, Shamela0011998, Shia003630Vols) have the obituary but stop before the poems, the tables and the rule. The printed volumes themselves, S. Moreh's edition from the manuscripts and the translations were not seen, so the passage may well be in print there. One web search found nothing on the tables.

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
- For 5097 and 5437 only a few web searches were made, with nothing found.
- Not found: these tables, or the Arabic text of their answers, in print. About a dozen web searches in English and Arabic. Not seen: Vajda's typed notices of the BnF volumes, Arabic chapbooks, J. Schmidt on Ottoman Hafiz oracles (*Persica* 21, 2006-7). The BnF online notices do not mention the tables.
- The device was common, not rare. What may be new is the Arabic text and the comparison of copies.

## Transcription doubts

- kha or jim in 2631b, row 13, cell 11 - read: kha; checked: image, decode; smudged, the word is تختشي, which stands clearly in line 7
- two blots in 2631b, row 14, cells 8 and 9 - read: ?; checked: image, decode; the words require dhal and ra (الذي, ربي)
- noon ra ta in 2631b, line 8 - read: as written; checked: image, decode, transcription; conjecture ت د ن, see above
- ba in 2631b, row 10, cell 5 - read: ba; checked: image, decode; the word makes sense as مقصرا, corrected in the reading
- ra in 2631b, row 14, cell 16 - read: ra; checked: image, decode, transcription; first read as ta (واشتاق); وإشراق scans and makes sense
- za in 4839, cell 87 - read: za; checked: image, decode, transcription; corrected to ra in the reading, see above
- noon for fa in 2684, row 4, cell 14 - read: noon; checked: image, decode; بالفراق stands in clear above the table

- 5097, cells where the two copies differed and the enlargement leaves doubt: 3 r11 c3, 7 r6 c10, 11 r3 c4, 11 r15 c2, 13 r14 c2, 17 r1 c9, 18 r10 c4 (dot or no dot, waw or ra) - read: as in the file; checked: image, decode, transcription
- 5097, table 8, row 12, cell 1 - read: ?; checked: image, decode, transcription; under a smudge, the verse requires waw
- 5440, row 2, cell 3 - read: dal; checked: image, decode, transcription; under a smudge, the name is ward (rose)
- 5097, table 17, row 3, cells 2 and 8 - read: ghayn; checked: image, decode, transcription; dotted, the words need ayn

- ba over a struck tha in 4941, row 8, cell 3 - read: ba; checked: image, decode, transcription; the dots above are struck out
- ta over a blotted ba in 4941, row 10, cell 3 - read: ta; checked: image, decode, transcription; the dot below is blotted out

- dhal in 4941, rows 2 and 3 - read: dhal; checked: image, decode, transcription; first copied as nun (هنا, "here"); the blind second copy read dhal, which gives هذا, "this"

- table a, row 9, cell 7 in 1865 - read: ha; checked: image, decode; 1863 has kha, which the verse needs (khayr)
- table b, row 3, cell 4 in 1865 - read: ?; checked: image, decode; a blotted sign; 1863 has nun, the verse needs tha
- table b, row 1, cell 8 in 1863 - read: zay; checked: image, decode, transcription; first copied as dhal, but the stroke matches the zay of cell 5; 1865 has dhal, which the verse needs
- verse a2, word after "muqbilan" - read: sinwan?; checked: image, decode, transcription; both copies show an extra tooth (1865 looks like s-n-t-w-a), the table has only s, w, a; left marked as uncertain in the reading and the translation

## Remaining gaps

- one word in 2562b, answer 1 - blocker: illegible; the first column is hidden in the fold
- one word in 2631b, line 8 (لا [تدن]) - blocker: no-key-material; a conjecture, no second copy known

## Escalation

- [x] siblings: all scanned volumes looked at so far in the sweep; five answers found in four copies, nine in two
- [x] clear-pages: rules and the six clear answers of 2684 read
- [x] known-keys: the rule stands beside each table
- [x] print: Lane, Bankipore, Browne, Link, web searches
- [n/a] key-rebuild: the key is the number in the rule
- [x] retry: ten verses reread from full-size scans, rows 14-16 included

## Reviews

- 28 Dec 2026, Claude (the model that made the reading): not independent.
- 28 Dec 2026, a separate AI agent of the same model, given the images, transcriptions, readings and translations: every table compared cell by cell, 13 cells and several readings and translations corrected, the open word and واشراق proposed, line-by-line scansion; grade A for all six. Its corrections are taken in.
- 28 Dec 2026, claims review of the page by another separate AI agent (page against sources and scans): one count, one contradiction and several overclaims, all corrected.
- 28 Dec 2026, a separate AI agent of the same model, second round: every cell of 5437, 5440, 6919, 3571 and both tables of 2562, five of the 24 tables of 5097 with all headings and all 120 answers and translations, and the rule of f. 13v. Eight cells and several readings changed, one wrong verse number (7:40, not 7:36) corrected; grades A, 2562b B. The two tables of 2732 were not in this round; their readings rest on the clear copy.
- 30 Dec 2026, a separate AI agent of the same model, given only the image of 4941 and not told what the table was: all 50 cells copied afresh. It agreed on 45 and read dhal for nun in the other five, which was right; the same answers and the same two corrections by the scribe.
- No person who reads Arabic has checked the reading.
- 30 Dec 2026, the two poets' tables, checked by a separate AI agent (tables copied afresh, page section against scans and online texts): one cell, the spare cell, two counts and two translations corrected. The printed volumes and the web search were not rechecked.

## English demonstration

The page opens with an English table made here (28 Dec 2026, asked for by Daniel Bourdeau), not a historical text: five answers of twenty letters, ten by ten, every fifth letter. All 100 starting cells were tested in the page. Lane printed an English table of his own in 1836; ours uses other answers.
