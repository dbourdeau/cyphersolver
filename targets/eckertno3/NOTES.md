# War Department telegrams in Cipher No. 3, December 1864 to April 1865 (mssEC 18 and 19)

Status: read in part (3106 of 3159 code words, 98.3%), with a key rebuilt from printed copies. The 95 telegrams with a copy in print are read; the 11 without one stand at 310 of 342 (90.6%).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Huntington Library, Thomas T. Eckert Papers, mssEC 18 and mssEC 19 ("Ciphers Sent", Washington telegraph office). Pages: `https://hdl.huntington.org/digital/collection/p16003coll11/id/<item>`; `work/telegram_list.tsv` gives the item of each. 106 ledger entries, 26 December 1864 to 9 March 1865 and one of 19 April 1865. Seven telegrams run over two pages and are two entries each, so there are 99 telegrams. None is in `eckertsent1864` or `eckertsent1865`, which have other telegrams of the same ledgers.

| | entries | code words | given by the key | share |
|---|---|---|---|---|
| no copy found in print | 11 | 342 | 310 | 0.906 |
| with a copy in print | 95 | 2817 | 2796 | 0.993 |

Readings: `reading/unprinted.md`, `reading/printed.md`. The issue counts all words, clear ones too (8,577 of 8,632, 99.4%); here only code words count, and words read from the sense are holes.

## The key

`work/key.tsv`: 768 code words, each with its evidence. No copy of the No. 3 book is known. 284 values match print two times or more, 243 once; 102 are inferred or differ in form from the print. `python decode.py --check` makes the look-up and the counts again. A few ordinary words that are also code words (weather, wash, few) are replaced by the look-up; the readings put them right.

The contributor's test: a key of 357 words made from mssEC 18 (`work/first_frozen_key.json`) was fixed and tried on mssEC 19. It gave 249 of 318 code words (78%); of 200 shuffled keys the best gave 4.4%. The key was not posted beforehand, and the maintainers did not run the test again.

## The 11 telegrams without a printed copy

| entry | code words | given by the key | unread | from the sense | share |
|---|---|---|---|---|---|
| N006 | 57 | 55 | 2 | 0 | 0.965 |
| N014 | 21 | 19 | 0 | 2 | 0.905 |
| N018 | 24 | 23 | 1 | 0 | 0.958 |
| N023 | 10 | 10 | 0 | 0 | 1.000 |
| N027 | 10 | 6 | 1 | 3 | 0.600 |
| N030 | 15 | 13 | 1 | 1 | 0.867 |
| N033 | 63 | 55 | 8 | 0 | 0.873 |
| N079 | 10 | 9 | 0 | 1 | 0.900 |
| N081 | 45 | 38 | 4 | 3 | 0.844 |
| N083 | 31 | 29 | 1 | 1 | 0.935 |
| N085 | 56 | 53 | 2 | 1 | 0.946 |

N006 Meigs to Ingalls, 31 December 1864; N014 Rucker to Ingalls, 21 January 1865; N018 Fox to Grant, 25 January; N023 Meigs for Blodgett, 31 January; N027 probably Rucker, 3 February; N030 Halleck to Scott, 5 February; N033 Rucker to Ingalls, 9 February; N079, N081, N083, N085 Rucker to Annapolis, 1 to 4 February. They are about ships, coal, horses and troops for the move of the Twenty-third Corps and Meagher's division. N018 fits the telegrams that Grant and Fox exchanged the same day, which are in print.

## Transcription doubts

- none: the ledger text is the volunteers' transcription, used as published, and it marks no doubtful word in these entries as filed here. Two pages (mssEC 18 item 9950, mssEC 19 item 9175) were compared with the images by the maintainers' AI agent and agree; the other pages were not compared.

## Remaining gaps

- **The unread words of the 11 telegrams without a printed copy (20 words)** (blocker: no-key-material). jargon, Watkins (N006); Nabot (N018); muss (N027); distress (N030); Alfred, giles, harewal, insanitys, "send lithographs and mahomet" (N033); "regents influence milliner", barter (N081); Storm (N083); oblige, Glocis (N085). The book is not known to survive.
- **Words read from the sense only (17)** (blocker: no-key-material). Blodgett, established, will you, Rucker (Punish) and others; counted as holes.
- **Unread words in telegrams that have a printed copy (16)** (blocker: no-key-material). Mostly hour, date or address words that the print leaves out: Henry, Owens, Susy, Wisdom, fold.

## Escalation

- [x] siblings - all entries headed No. 3 that the contributor found in mssEC 18 and 19 are here; other ledgers were not searched by the maintainers
- [x] clear-pages - 95 entries have a printed copy, which gave the key
- [x] known-keys - the books of Nos. 1, 2, 4, 5 and 9 are other books; N025 also went in No. 1, and the contributor found the 21 meanings compared in agreement
- [x] print - by the contributor: 66 Army volumes of the Official Records, Navy volumes 11 and 12, The Papers of Ulysses S. Grant, vols. 13 and 14
- [x] key-rebuild - done, 768 words
- [x] retry - a second AI reader read the 11 from ledger and key alone (contributor)

## Prior art

95 entries are in print in clear, so for them only the key is new. Undeciphered.ca (prabal-rje/undeciphered-canada, issue 2) had read about 17 words of No. 3. Cipher-lab had named No. 3 telegrams as blocked until a book is found. For the 11, the contributor found no print; the maintainers' web search for N018 found none either. Not checked: the War Department's press copies (National Archives, RG 107, M473) and Meigs's and Rucker's letter books.

## Provenance and licence

Issue #4048, files at commit 14a1343 of the contributor's fork. Key, readings and notes by minimumnz (GitHub), with Claude, CC BY 4.0. The ledger text is by the volunteers of Decoding the Civil War; the licence does not cover it. N053 was found in print after the files were made (The Papers of Ulysses S. Grant, vol. 14, p. 486); key, list and reading are corrected here. Filed by the maintainers. No person has checked the readings.
