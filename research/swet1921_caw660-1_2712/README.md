# SWET radiograms in CAW-WBH I.301.8.660 part 1: nos. 545 and 809 (read in part), "188" (a copy of no. 183), 749 (not read)

Date: 27 December 2026. Prepared with Claude agents, for Brice Dudout.

## What is here

| Sheet (PDF page) | Heading | Result |
|---|---|---|
| p. 40, second copy pp. 137-139 | funkspruch nr. 545 v 18 juni 1921 swet, Lutowinoff | Order 005 (bank). Read in part: 66 of 71 words sure (93.0%). Furs, a Leipzig auction, no visas for furriers; signed in the text Stomonyakov. |
| pp. 131-132 | funkspruch nummer 809 vom 28 juli 1921 swet, Kopp | Order 033 (bank). Read in part: 73 of 103 words sure (70.9%). Two messages: a refused allowance, Enver and a government representation (Kopp); cement prices (Zarkh). |
| p. 68 | funkspruch nummer 188 vom 5 april 1921 swet, kopp | Same cipher text as no. 183 of 5 April 1921 (`targets/swet1921no183`, PR #4486). Not read separately; collation in `188-collation.tsv`. |
| p. 37 | funkspruch numer 749 vom 4 august 1921 swet | Not read. No order on main or in the open SWET PRs reads it; ten groups seem to be missing (heading w 57, 47 groups on the sheet). |

No. 605 (p. 31) was left out: it is already read in `targets/swet1921_latin/texts/605`.

## Earlier work (checked 27 December 2026)

- **545 and 809 were first read in this repository by the archive hunt of 22 December 2026** (Daniel Bourdeau, `research/hunt_2026-12-22/wbh_a/`): `held.json` gives order 005 and 033, the scores against shuffled copies, and the opening words; `key_tests/swet/a.txt` and `b.txt` hold the full group transcriptions, which are the base of ours. That work printed no full reading, translation or word count, and no target folder exists. This folder adds those, checked on the scans. It makes no claim of a first reading.
- 749: the same hunt tried it with 55 orders and found nothing (`key_tests/swet/test_log.txt`); our search, with more orders and a gap search, agrees.
- 188: PR #4486 (João Costa; on main since 27 December 2026 as `targets/swet1921no183`) reads no. 183 with an order 014 of width 29 it recovered, using p. 65 of part 4 and pp. 66-67 of part 1; p. 68 is not named there. We did not reuse its reading.
- Main, open PRs (searches "swet", "545", "809", "749", "188", group runs), the catalogue (`catalogue.json`), `targets/swet1921/held.json` and the hunt's `held.json`: no other record of these sheets.

## Credits

Table: Craig Vander Galien (`targets/swet1921/key.tsv`, unchanged). Orders 005 and 033: the bank `targets/swet1921/pool.tsv` of that edition. Order 014: João Costa, PR #4486; a partial form was published by David Oranchak on 21 December 2026. First reading of 545 and 809 and the group transcriptions: Daniel Bourdeau's hunt of 22 December 2026. Sources: CAW-WBH, Warsaw (no scan is copied here).

## Method

`PROTOCOL.md` was written and hashed (`FREEZE.sha256`) with the frozen transcriptions before any text was put through a table; `AMENDMENT.md` before the last run on 749. Before writing it we had seen the groups, the indicators and, for 545 and 809, the opening words printed by the hunt, so M1 confirms a known reading rather than testing blind.

- M1 (545, 809): one measurement with the indicated order. 545: 1.627; best of 1,999 random orders -0.563, of 1,999 shuffled streams -0.554. 809: 1.477; -0.706 and -0.711.
- M2 / M2b (749): best -0.199 over all 89 orders, both tables, fill 0-4, against -0.073 for 200 shuffled copies; with order 034 (early indicator) and 1-14 missing groups, -0.127 against 0.086. Not read.
- M3 (188): best 0.389 with order 014 of PR #4486, against -0.368 for 100 shuffled copies; the output is the text of no. 183.

Transcriptions (`frozen/`): checked group by group on the scans of the CAW PDF. Changes to the hunt's transcription: 749 group 22024 read 22124 (a 1 is written above the group; 22024 remains possible); 809 the group left blank was "..5.." on the sheet. 188 is our transcription. The six groups where the manuscript copy of 545 differs from the typescript are in `frozen/545-second-copy-variants.txt`; each lowers the score and spoils a word, so the typescript is kept.

Share: a word is sure when it stands letter for letter in the unedited decryption (the table has no й or э: и and е stand for them). Corrected, supplied, merged or unresolved words count against, by the number of words they stand for. `NNN-division.txt` gives decryption~reading for each of them.

## Reproduce

    python research/swet1921_caw660-1_2712/replay.py

Standard library only: hashes, framing, indicators, the two decryptions and the word counts. The searches (`run.py`, `m2b.py`) need `tables.py` (writes ru.f32 and la.f32 from the table and the language counts of `targets/swet1921` and `targets/swet1921_latin`) and `swet.c` compiled as `swet` in this folder; their outputs are `results-M1-M3.txt` and `results-M2b.txt`. `orders_all.json` lists the 89 orders searched and where each was taken from (two come from open PRs #4486 and #4489).

## Review note, 28 December 2026

The 89 orders in `orders_all.json` leave out 16 of the 23 orders that David Oranchak published on 21 December 2026 ([new_orders.tsv](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/new_orders.tsv)): 004, 005b, 013, 014 (his partial form), 020, 021, 024, 028 (tail 2 5), 029, 052, 061, 082b, 087, 088, 098 and x9194. The review put 749 through all 23, with fill 0-4 and the Russian table. None reads it. This was an AI review; the scans were not opened.

## Limits

- 809: several names ("циабеи", "лиравинова", "ция") are not identified; "нгоиссиго" as Angora (the Ankara government) and the number before "миллиона" are guesses. The second copy reading of names was not attempted.
- 545: three words need one letter or two corrected.
- 188: the order of PR #4486 was measured here but not reviewed; the header number 188 against 183 is not explained (the relay numbers also differ: w 166 against w 155).
- No status, grade or reading review is set by this folder.
