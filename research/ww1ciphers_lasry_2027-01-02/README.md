# George Lasry's requests of 2 January 2027: 2772 updates

The WWI Cipher Repository (https://www.ww1ciphers.com, George Lasry) compared its records with Cyphersolver main on 2 January 2027 (commit fff237a8, 13:58 UTC) and checked the list again against main at 7ad5d1cf5 (15:21 UTC). All the data comes from www.ww1ciphers.com. The list is [requests.md](requests.md), one request per change, with the file on main, what main has now, the change asked and the reason; [records.json](records.json) holds the same requests, and the ww1ciphers.com record (transcription, groups, reading, translation, credit) of each fuller reading and new telegram, for scripts.

| Part | Requests | |
|---|---:|---|
| A, credit and first-solver corrections | 13 | earlier solvers and solution credits |
| B, fuller readings (ww1ciphers.com reads at least 20% more) | 335 | ww1ciphers.com reads at least 20% more of the code groups |
| C, telegrams to add | 140 | telegrams read on ww1ciphers.com that no Cyphersolver target holds |
| D, date corrections | 6 | dates read on the document |
| E, group corrections | 9 | groups corrected on the image |
| F, links to the ww1ciphers.com record | 2269 | documents and catalogue entries whose message has a ww1ciphers.com record that main does not point to |
| Total | 2772 | |

## Left out

4 rows of the audit are left out and listed in the appendix of requests.md: reading request for https://www.ww1ciphers.com/m/16404 (the record was withdrawn from ww1ciphers.com after the audit); reading request for https://www.ww1ciphers.com/m/3465 (file changed upstream after the audit: PR #6069 (2 Jan 2027) found sheet 1 of document 4202, which now has 300 code groups dated 27 April 1914, while the ww1ciphers.com record has 28; the 20% comparison no longer stands as written); link request for https://www.ww1ciphers.com/m/16404 (the record was withdrawn from ww1ciphers.com after the audit); link request for https://www.ww1ciphers.com/m/16415 (the record was withdrawn from ww1ciphers.com after the audit).

## Notes

- The pull request that brought this list changed nothing in `catalogue.json`, `research/leads.json`, the target folders or the generated pages. The requests were applied afterwards, see "What was done" below; as with the lists of 30 and 31 December 2026 (`research/ww1ciphers_lasry_2026-12-30`, `research/ww1ciphers_lasry_2026-12-31`).
- Credits follow ww1ciphers.com: the earliest published correct reading first; full names, never handles; an unnamed solver is George Lasry.
- The readings are George Lasry's or those credited on each record; the page link is the authority.

## What was done (2 January 2027)

[ledger.md](ledger.md) has an outcome for every request.

- **Credits (A).** All 13 corrected in the profiles and notes.
- **Fuller readings (B).** His records are copied into `ww1ciphers_lasry.md` of each folder with their credit lines and measured against our own key on our own transcription (`measure27.py`). A state is raised only where our own key gives enough of his words letter for letter, more than our text had, the words that stand build sentences, and the folder's own checks still pass: 11 documents, all to "read in part". The others keep their state, with the reason in the folder's notes. Catalogue entries with no folder become "read elsewhere" when at least half of the message is read in sentences. They stay open when less is read, when only a heading or a few letters are read (7081, 9583, 9584, 9587), when the words do not build sentences (10792), or when the entry holds further unread messages (669, 12009, 12010, 12072).
- **Telegrams to add (C).** 104 cables went into `targets/slatercanada1900` and 27 telegrams into `targets/kodst1920c`, counted by the words that stand without brackets. The count is of the code words; words sent in clear are not counted. 16 of the 131 build no sentences and are "decoded, not read" whatever their share. Nine more were copied into `colonias1916`, `lima1909` and `ahumada1910` as his readings and are not in our counts.
- **Dates (D).** Five changed. For no. 300 of `moroz1922` the sending date of 17 February is added beside our date of the text, 15 February; the scan was not looked at again.
- **Groups (E).** Four catalogue entries corrected. For five telegrams of `colonias1916` his figures are noted at the head of our transcription; the figures themselves are unchanged, because nobody has compared the scans here.
- **Links (F).** Catalogue entries carry the link in `links`. For target folders the links are in `docs/_ww1_links.json`, and the site shows them under each document. 57 links have no live target or catalogue entry and are kept there under "other".

Not done: no scan was opened for any of this, and no record was fetched from ww1ciphers.com. The readings of parts B and C were not checked against the page images. A reading called "his" is the work of the person named in its credit line.

Scripts: `match.py` and `measure27.py` place and measure the requests; `run_all.sh` then applies everything in order, from a clean main. Each text in `new_docs.json` was read and graded one by one by an AI reader, not a person (`grades.json`).

[doubtful_words.md](doubtful_words.md) lists places in his texts that our reader found doubtful, for him to look at. Nothing was changed there.
