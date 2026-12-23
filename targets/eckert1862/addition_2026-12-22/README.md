# Cipher No. 10 rebuilt, and open words of 1862 closed (22 December 2026)

Andrew Beling, with AI agents. The files of the earlier additions are not changed; this folder stands beside them.

## Result

- **Cipher No. 10 has a table again.** No copy of the book was found. `key_book10_rebuilt.tsv` has 312 code words on 156 lines of the printed list: 184 words proved by two or more telegrams, 81 by one, 47 only through the other word of their printed line. The proofs come from 280 telegrams of August 1862 to December 1863 in the ledgers mssEC 16 and 22 that also stand in clear elsewhere (250 when copies count once).
- **It passed one test set up beforehand.** On 31 telegrams kept back, the table of that moment gave a value for 226 of 235 code words (96.2%); where the scorer could compare it with the print, 213 of 215 values were right (99.1%). A shuffled table got 1.6% right on average, 11.4% at best.
- **Three more telegrams confirmed it afterwards.** We had read them before we found their clear texts: 24 of 24 values that can be compared are right (`later_proofs.tsv`).
- **U3 is read whole** (`reading/U3.md`), six words of six: "For Brigadier General Lockwood. Prisoners of war are expected to leave Cleveland today and will pass through Baltimore ..."
- **66 telegrams in No. 10, U3 among them, for which we found no printed or online text** in the places listed below: 57 read, 9 read in part (`no_print_readings.tsv`, `reading/`).
- **14 open words of the 1862 ledgers are closed**, with corrections and the hours, from McClellan's own telegram books (`key_1862_additions.tsv`, `hours_1862.tsv`).
- **Dates.** No. 9 was in use with McClellan by late July 1862 (`no9_in_1862.tsv`) and No. 10 by 14 August 1862. Plum dates No. 9 to January 1863, "in the Western Departments at least", and No. 10 a few months later.

## How the table was made

The ledgers keep the code words in place, and the Official Records print many of the same telegrams in clear. A script lines up the two texts; where both agree before and after, the word between them is a proof. The meanings were set by reading these pairs; the proofs, counts and dates were then found by script. Three proofs the script could not line up were read by eye (baltic, banjo, orbit). Copies of one telegram count once.

This was done twice. The first round used 63 volumes and texts, and their scans lacked pages. The second used every printed text we hold, 277 scans (`printed_texts_searched.tsv`). It found 280 of the 331 No. 10 telegrams of eight words or more in these two ledgers, raised the class of 16 words, and added two (ark, question) with their partners. `new_proofs.tsv` lists what changed. Harp and herald (Louisville) left the table again: their only telegram is not in No. 10 (see below).

Two things check the table from outside. Plum (1882, vol. 1, p. 52) says that Nos. 9, 10 and 12 share one printed list, and that Adam and Asia mean McClellan in No. 10, Lincoln in No. 9 and Halleck in No. 12. The table agrees. And in the printed list the two words of a line have one meaning. On 109 lines both words have a proof; on 103 of them the two proofs come from different telegrams. This second check is partly built in, because we gave each line one meaning and then looked for it.

### Places that disagree

The column `against` of the table lists every place inside a telegram where the print has something else. It does not record a different name in the heading or signature; `method/names_check.py` looks at those. Most are ordinary words (turnpike, Harper's Ferry, "advisable") or broken scans. These are real:

- query, mssEC 16 p. 44: "query in chief" where the print has general. The table has "guns", through the partner word only. Probably a slip for quorum.
- umber (enemy), mssEC 16 p. 46: "Umber will be moved only" where the print has "Troops will be moved only". The ledger page does say Umber.
- adverb (Burnside), mssEC 22 p. 66: the print has Franklin's troops.
- volcano (movement), mssEC 22 p. 45: the print has "offensive".
- advent (Franklin), mssEC 22 p. 267, 11 November 1862: the print has Burnside. The page seems to say Advent; the copy in mssEC 16 p. 88 has Adverb, which is Burnside. A slip or a doubtful reading.
- argyle (Burnside), mssEC 22 p. 111: the ledger is signed Argyle, the print by Parke, the chief of staff.
- mssEC 16 p. 336 mixes in words of No. 9 (valley, wales, preston).

## Sorting Nos. 9 and 10

Both books were in use side by side, so a telegram must be sorted before it is read. The lines that tell them apart are in the table in `../NOTES.md`. "Adam" was therefore never moved from McClellan to Lincoln: those are two books. On mssEC 22 p. 147 the clerk struck out udders and umbers (No. 10) and wrote wileys and windhams (No. 9) over them. On mssEC 16 p. 158 one message stands twice, in No. 9 to Fort Monroe and in No. 10 to Baltimore, and the two books agree in all five places. Two meanings were added while the book was in use: Moon = Alexandria (21 August 1862) and Apple = Curtis (18 December 1862).

Our first sorting went by a few names and missed telegrams. In the second round every telegram left over was compared with the table. That gave 19 more with a printed text and 16 without. These 16 were chosen because the table fits them and No. 9 does not, so they are not independent evidence for the table.

**Two telegrams taken out.** An outside check found that one proof telegram is in another book: Halleck to Grant, 16 October 1863 (mssEC 16 p. 331), has Asia for Halleck and Rodney for Grant, perhaps No. 12. `names_check.py` now compares the names of every proof telegram with the print. It flags that one, and it flagged 111 of 329 telegrams in No. 9 when tried on them; many others hold no name it can compare. It found one more, Stanton to Dana, 5 May 1863 (p. 181, Bangor = Grant), which had proved no word. The 14 telegrams it still flags were read one by one; the reasons stand in `method/table2.py`. On three pages (127, 174, 177) the image has Adorn (Schenck) where the volunteers have Adam, and on mssEC 22 p. 279 Adverb where they have Advent.

## The test

`test_split.tsv`: about a quarter of the No. 10 telegrams of mssEC 16, whole, picked by a fixed seed. The table was frozen before their print was looked at. Marks set beforehand: a value for 85% of the code words, 90% right, control under 10%. Run once.

- The freeze is a hash in our own log (22 December, 19:46 and 20:00 UTC), a notice, not a registered freeze.
- **Seen before:** the maker of the table had seen lists of single word pairs from all of mssEC 16 on an earlier job, though not these telegrams beside their print.
- 9 words had no value. The two misses are a scan error in the print and the plain word "advisable".
- 11 places were not scored. Read by eye afterwards: in 5 the print has the ordinary word itself (Sulphur Springs twice, "animals"), where the table would give a false meaning; in 5 the table is right (abacus, austria, ashland, adorn, quarrel); for nestor there is nothing to compare. The scorer could not record a miss at the start or end of a telegram.
- Three code words stood on our list of plain words; counted, the share given is 226 of 238 (95.0%).
- With four more volumes loaded later, the same frozen table gave 96.0% and 98.7% right (221 of 224) on 34 telegrams. That is a repeat, not a second test.
- Two scripts were changed after the freeze: `align.py` got more volumes in its list, and `test.py` a different condition for printing details on the screen. With these changes undone, both files give the frozen hashes.

`key_book10_rebuilt.tsv` was finished after the test from all telegrams; `test_table_frozen.tsv` is the table tested, left as it was. It still holds harp and herald, which came from a telegram in another book; neither word is among the places scored. The repeat, not the test, includes the telegram of p. 181.

## The telegrams with no printed or online text found

321 code words: 268 from entries on two or more telegrams, 37 on one, 4 through the printed line only, 12 not given by the table. A telegram counts as read at 95% of its code words. We do not use the allowance for short texts. Most words of these telegrams stand in clear in the ledger, and 20 of the 57 have only one or two code words: the reading is mainly the volunteers' transcription there.

**Where we looked:** the 277 texts of `printed_texts_searched.tsv`: 210 scans of the Official Records of the armies, 51 of the navies, and 16 other books. `or_pages_covered.tsv` says, volume by volume, which pages of the army series the scans really hold: 86,469 pages found by their number, 30,271 more in the text without a legible number, 4,130 short or missing, most of them tables. In the Lincoln Papers online at the Library of Congress only single pages of December 1862 and March 1863 were opened, and none that would hold Burnside's telegrams of 16 December 1862.

**Where we did not look:** army volumes I/9, I/30 parts 1 and 2 and I/36 part 2, which we do not hold; the annotated *Collected Works of Abraham Lincoln* for 1862-63 and 1864-65 (lending copies only); the rest of the Lincoln Papers; the Andrew Johnson, McClellan and Burnside papers; newspapers; the reports of the Joint Committee on the Conduct of the War.

**Known from print in other words:**

- Lincoln answers Burnside on Stahel on 16 December 1862, and asks about George Patten on the 17th (*Writings*, ed. Lapsley). Both fit the Burnside telegrams.
- The commutation for Bowles, Milligan and Horsey, and the order to keep it secret, are in print: Stanton to Hovey, 30 May 1865, and Hovey's answer (OR ser. II, vol. 8, pp. 583-586). Only the telegram to Governor Morton was not found.

Every ledger page was read line by line against the Huntington's page image, most of them twice, and 30 places were corrected (`corrections.tsv`; one is in a No. 9 telegram). Every word used that rests on one telegram was also seen on its proof page.

Five telegrams are in No. 9 (`reading/no9_read.md`), three of them from Seward in October and December 1863. They are read with Plum's printed list and are not in the counts above.

## Files

| file | what it holds |
|---|---|
| `key_book10_rebuilt.tsv` | the table: word, meaning, class, number of telegrams, partner word, proofs by the ledger page on which the telegram begins, dates, contrary places |
| `new_proofs.tsv`, `later_proofs.tsv` | words whose class the second round changed; the three telegrams found in clear after we had read them |
| `hours_book10.tsv` | 47 hour words. They stand for the nearest hour: Georgiana also closes a telegram of 5.30 p.m., Catharine one of 7.30 a.m. |
| `printed_lines.txt` | the printed word list, left and right word of each line |
| `key_book9_plum_words.tsv` | the No. 9 words used here, from Plum |
| `test_split.tsv`, `test_table_frozen.tsv`, `test_held_out.tsv` | the split, the table tested, every code word of the test |
| `no_print_readings.tsv`, `no_print_words.tsv` | the 66 telegrams with counts and subject; each code word with its class |
| `printed_texts_searched.tsv`, `or_pages_covered.tsv` | the texts searched; the pages of the Official Records they hold |
| `transcription/`, `corrections.tsv`, `plain_words.tsv` | the volunteers' lines, our corrections from the image, words that only look like code |
| `decode_no10.py`, `decoded/` | applies the table; unedited output. `--check` repeats the counts |
| `reading/` | the texts as sentences |
| `key_1862_additions.tsv`, `hours_1862.tsv`, `no9_in_1862.tsv` | from McClellan's telegram books C-10 and C-11, Library of Congress, McClellan Papers, reel 63 |
| `no10_search.tsv` | where a copy of No. 10 was looked for |
| `method/` | our working scripts, for inspection; they need the harvested ledgers and the printed volumes and do not run from this folder |

## Who read this before

The Huntington's volunteers (Decoding the Civil War, 2016-17) transcribed the ledgers. The War Department printed the clear texts that prove the table. The Lincoln Studies Center, Knox College, transcribed Burnside's telegram of 18 December 1862. McClellan's clerks wrote the meanings over the words in his telegram books. Plum described No. 10 and printed No. 9. Brandon Murphy, with AI agents, made the 1862 table of 6 December that four corrections here amend. We found no earlier table of No. 10. No person has checked this work.
