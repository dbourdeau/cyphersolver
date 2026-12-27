# WWI Cipher Repository rescan, 24-25 December 2026

Second full pass over George Lasry's [undeciphered list](https://www.ww1ciphers.com/messages/undeciphered), compared with `origin/main`
as of 25 Dec 2026. The list held 901 messages on 12 Dec 2026, 1,901 on 24 Dec and 1,909 on 25 Dec.

**Permission.** Daniel Bourdeau reports that George Lasry gave full access by e-mail (Dec 2026); the e-mail was not seen in this pass. PR 3645
records that he lifted the limit of 50 transcripts and wants to be notified of results. About 500 pages were read by script, one at a time. Only
citations, links and status are kept here: no transcripts, scans, keys or editorial text.

## Result

1,167 listed messages had no link in the catalogue or the leads.

| Class in `messages.json` | Messages | Meaning |
|---|---:|---|
| `new` | 487 | not in the repository; 62 leads in `candidates.json`, one per key or system as far as the site's own series show it |
| `held` | 595 | already recorded by the hunts of 22-23 Dec 2026 (same frame with date or serial, or same cipher groups) |
| `same_text_in_target` | 46 | the text is in one of our target folders (`for_lasry.md`) |
| `check` | 35 | partial match, or too few groups to compare |
| `solved_here` | 2 | `targets/shiba1900` |
| `renamed` | 2 | catalogue 4092 and 10799 under a new address |

26 of the leads, 318 messages, are telegrams handed in at Peking in May and June 1900 (PAAA RZ 201/18497).

| Largest leads | Messages | Shelfmark |
|---|---:|---|
| 1921 radiograms, roll film M316 | 60 | NARA M316, roll 41, M316, roll 42, M316, roll 47, M316, roll |
| Russian Legation Peking, May–June 1900, figure code | 44 | PAAA RZ 201/18497 |
| Russo-Chinese Bank Peking, May–June 1900, figure code | 29 | PAAA RZ 201/18497 |
| French Legation Peking, May–June 1900, system 1 | 28 | PAAA RZ 201/18497 |
| British Legation Peking, May–June 1900 | 27 | PAAA RZ 201/18497 |
| French Legation Peking, May–June 1900, admiral system | 24 | PAAA RZ 201/18497 |
| British Legation Peking, May–June 1900, consular code | 24 | PAAA RZ 201/18497 |
| 1921 radiograms, roll film M316 | 22 | NARA M316, roll 42, M316, roll 41, M316, roll 43, M316, roll |
| Russo-Chinese Bank Peking, May–June 1900, code words | 21 | PAAA RZ 201/18497 |
| Belgian Legation Peking, May–June 1900 | 20 | PAAA RZ 201/18497 |
| Japanese Legation Peking, May–June 1900 | 17 | PAAA RZ 201/18497 |
| Chinese Legation Berlin, 1900–1901 | 14 | PAAA RZ 201/18443, RZ 201/18444, RZ 201/18442 |
| Russian Legation Peking, May–June 1900, three-letter code | 13 | PAAA RZ 201/18497 |
| Austro-Hungarian Legation Peking, May–June 1900 | 8 | PAAA RZ 201/18497 |
| Italian Legation Peking to the Italian ships, May–June 1900 | 8 | PAAA RZ 201/18497 |
| Foreign signals logged by U 63, October 1918 | 8 | NARA T1022, roll 35 |
| Wireless log of S.M.S. Posen, 4–6 November 1916 | 8 | NARA T1022, roll 411 |
| F.T. journal of U 22, October and November 1916 | 7 | NARA T1022, roll 25 |
| French Legation Peking, May–June 1900, system A | 7 | PAAA RZ 201/18497 |
| French Legation Peking, May–June 1900, system B | 7 | PAAA RZ 201/18497 |
| French Legation Peking, May–June 1900, Tokyo system | 6 | PAAA RZ 201/18497 |
| Italian Legation Peking to Rome, May–June 1900 | 6 | PAAA RZ 201/18497 |

## Catalogue entries that left the list

78 entries counted as open on main have left the list under their old address. PR 3645 (`tools/ww1_sync.py`, 24 Dec 2026) deals with all of them:
63 read elsewhere, 13 kept open because less than half is read, 2 renamed (4092, 10799). Nothing was changed for them here.

## Method

- List and 114 series pages read for title, system and status; about 300 message pages read for the uncertain cases only, one at a time.
- Same frame: matched one to one with `messages.json` of the 22 Dec 2026 hunt by serial number, then date.
- Same text: adjacent pairs of cipher groups shared with the 1921 targets and the 22-23 Dec hunts. 25% or more = held, 50% = same text in a
  target, 8-25% = check by eye.

## Not done

- DECODE, cryptiana and the printed editions (for Peking: the French, British, American and Russian documents of 1900) were not searched. No lead is vetted.
- The Peking message pages were not opened one by one; no volume of that shelfmark was in the repository before 24 Dec 2026.
- `held` by frame and date alone was not confirmed group by group.
- The 742 entries that are still on the list were not rechecked.

## Intake into the catalogue, 26 Dec 2026

George Lasry asked for his open messages to be taken in (relayed by Daniel Bourdeau, 26 Dec 2026). His list was read again that day (1,900
messages) and `intake.py` added **458 entries, one per message** (`intake.json`: catalogue id and page address). As before, they hold
citation, series, link and status only.

| Messages | Number | What was done |
|---|---:|---|
| Class `new`, still on his list | 454 | added |
| Left his list with 19% read (PAAA RZ 201/18497, image 270) | 1 | added as "read in part, less than half" |
| Listed after 25 Dec, no trace in the repository | 3 | added |
| Class `new`, read or text found since 25 Dec | 32 | not added |
| Listed after 25 Dec, Polish telegrams CAW-WBH I.301.8 | 98 | not added: all 82 of I.301.8.640 are on pages the catalogue already cites; the other 16 were not settled |
| Listed after 25 Dec, others already traced in the repository or not settled | 16 | not added |
| Class `check` | 35 | still to be compared by eye |

Of the 62 grouped leads, 56 are closed as duplicates of the new entries and 5 as read or partly read; 12313 stays with `targets/tsingtau1914giles`.
Scores are carried over by rule from the grouped leads. No message was viewed, and DECODE, cryptiana and the printed editions
were still not searched. For 1900 those editions do hold clear texts: George Lasry found several of the 32 there.
