# mssEC 23: three keys in one ledger, and a table for the field cipher of June 1863 (27 December 2026)

Brice Dudout, with Claude agents. The files of the earlier additions are not changed.

Huntington Library, Thomas T. Eckert Papers, mssEC 23, "Ciphers sent commencing April 29th 1863": the telegrams sent from the headquarters of the Army of the Potomac, 29 April to 13 June 1863. Item 3574 of `https://hdl.huntington.org/digital/collection/p16003coll11`; page N of the ledger is item 3405 + N. The words stand in reading order, with the code words left in.

## Result

- **The ledger is not in Book No. 1**, as `../NOTES.md` had it. It uses three keys: **No. 10** (Washington, and the staff departments), **No. 9** (Fort Monroe, Yorktown, some telegrams to Lincoln), and from 5 June a **field cipher** between headquarters and Pleasonton, Buford, Reynolds and Howard.
- **The field cipher now has a table**: 29 words (`field_key.tsv`), all taken from telegrams that the Official Records print in clear. 23 words rest on two or more printed telegrams, 6 on one (wean, wedding, wayworn, wheat, weld, whack). Its words nearly all begin with W or Y; two of them (Yonker, Wheat) are not in the printed list that Nos. 9, 10 and 12 share. The same words mean other things in Books 1, 2, 5, 9 and 10. We found no table of it in this repository, in Plum (1882), or on the Cryptiana page on Stager ciphers. That is as far as we looked.
- **Test on pages kept closed until the table was fixed: 156 of 161 places right (96.9%)** where the print can be compared, all three keys together; the field cipher alone 43 of 45 (95.6%). Values shuffled among the words: 6.0% on average and 18.6% at best; field cipher alone 8.6% and 40.0%.
- **24 entries for which we found no printed text**, out of 81 on the pages measured: 22 telegrams with code words, one in clear and one note of the operators. Of their 96 code words 88 are sure and 8 weak; 17 telegrams are read and 5 read in part (`reading.md`). They are short and mostly about supplies.

**A partial job.** Most of the ledger is in print already: 57 of the 81 entries measured, and 19 of the 31 used to set up the method. The other 12 of those 31 were not checked further and are not given here.

**The keys are not ours.** No. 9 was printed by W. R. Plum in 1882. No. 10 was rebuilt by Andrew Beling, with AI agents (`../addition_2026-12-22/`), with values added by Joshua Farrow, with Claude (`../addition_2026-12-26/`). The transcription is by the volunteers of Decoding the Civil War. Only the field table is made here, and it rests on the War Department's own print.

## How it was done

1. 19 pages had been seen with the keys applied. They served to set up the scripts (31 telegrams) and are in no measurement.
2. **First measurement, failed.** Five of seven blocks of seven pages were drawn by lot (items 3429-3449 and 3464-3477, 53 telegrams), the protocol written and hashed before any was opened. Asked: 85% right. Found: 144 of 202 (71.3%; shuffled 21.8% at best). The rule that picks the key knew only Nos. 9 and 10, and gave the field telegrams to No. 10.
3. The field table was made from those same telegrams. Read again with it, they give 95%; that is no test.
4. **Second measurement, passed.** Table, scripts and rule hashed again, then the last 25 pages opened (items 3405-3409, 3411-3413, 3450-3463, 3480-3482; four of them blank; 28 telegrams, 21 in print) and the script run once.

A telegram counts as printed if at least 55% of its plain words line up with a passage of the Official Records. Each code word is then compared with the words that stand in its place (`test/`, `python test/recount.py`; `printed_matches.tsv`).

**The five misses of the second measurement, read by eye.** Two are scan or spelling noise (Yorktown as "torlctown"; "rebs" for rebel). For Vernon, Major General, the print has only "general". Wafer (Hooker) was lined up with the postscript instead of the signature, and is right. One is a real difference: on 11 June the ledger signs Wampum (S. Williams) and the print Butterfield.

**Not blind.** The hashes were kept on our own machine: a notice, not a registered freeze. The list of the most frequent words of mssEC 23 in `../codewords.tsv` had been seen, and so had a first list of what the ledger holds. The page images were read with the values known.

## The margin words

Under many field telegrams stands a word in the margin, such as America or Egypt. It goes with the number of rows of six words: Denmark 3, America 4, Dacotah 5, Austria 6, Europe 7, Africa 8, Egypt 9, Amboy 10, Florida 11, Bremen 12. This fits 32 of 33 places (`margin_words.tsv`); in the other, Africa stands under 16 rows, which may be two divisions of eight. Sheridan (11 rows), Austin (6) and Burlington (16; hard to read) occur once each. We take them for the words that told the receiver how many lines to rule, as the commencement words do in Plum. The rule was seen after all pages were open and has not been tested; the route itself is not in the ledger.

On 11 June an operator writes to Eckert and Emerick: "Write Pleasantons name in as Watchman what say you". From 12 June the telegrams we read use Watchman for him; before that his name stands in clear.

## No. 10

17 words that rested on one telegram, or only on the printed pair, are met again here with the print beside them (`key10_support.tsv`). Two values are not in the table, each from one telegram: Wharf = General Beauregard (14 May), Ivory = City Point (10 June).

## Limits

- **"No printed text found" is not "unpublished".** We compared with scans of I/25 parts 1-2, I/27 parts 1 and 3 and I/51 part 1, and looked by word groups in Haupt's *Reminiscences*. Not searched: I/27 part 2 (the download failed), series III, the reports of the Joint Committee, the papers of Hooker, Butterfield and Lincoln, and the War Department's ledgers of telegrams received, which may hold clear copies of those to Halleck, Stanton and Townsend.
- For the 24 entries and the six one-telegram words the page images were looked at, 1,400 pixels wide, by the agent that made the table. Ten places were corrected (`corrections.tsv`). Two of these are code words the volunteers had not read (Weld, Wheaten). The other pages rest on the volunteers.
- The telegram of p. 63 is headed July 12, among those of 12 June.
- No person has checked this work.

## Files

| file | what it holds |
|---|---|
| `field_key.tsv` | the table: word, meaning, printed telegrams when it was fixed and now, ledger pages |
| `transcription.txt`, `corrections.tsv` | the 24 entries; our corrections from the image |
| `decode.py`, `decoded.txt`, `counts.tsv` | applies the keys; `--check` repeats it. Counted with the tables as fixed before these pages, 79 of 96 words are sure and 13 telegrams read |
| `reading.md` | the texts as sentences |
| `printed_matches.tsv` | the 76 telegrams found in the Official Records |
| `margin_words.tsv`, `key10_support.tsv` | see above |
| `test/` | the two protocols (in French), the draw, every word scored, the recount |

No image is included; the Huntington's terms apply to them.

