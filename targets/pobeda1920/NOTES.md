# Soviet radiogram 9DE to 9PZ, 5 December 1920, keyword ПОБЕДА

Status: in progress. Decoded, not read: 8 of 16 cipher words come out exactly as the figures stand (50%), measured on
`reading.md`. The contributor counts 8 of about 17.

## The document

One handwritten reception: CAW-WBH, NDWP Division II, I.301.8.664, part 2, PDF p. 32 (folio 170, L.dz. 1494; forwarded
by the Third Army on 6 December, 18:30). Polish station A6, 11:20, `grup 24`, telegraphist Sgt Herbst. The heading is
`9 de á 9 pz`. Catalogue 12237 (`targets/gubernija1920`), 70 minutes earlier, has `9 dr a 9pz`: the sender may be the
same station misheard. The sheet stood in the project's hunt notes as seen and not assessed
(`research/hunt_2026-12-23/wbh_rest/held.json`).
Transcription by Tarruck Wheeler with Claude (Anthropic), checked by the contributor a second time at full size. The
review did not see the scan: on 30 December 2026 the archive's site did not resolve and the Internet Archive refused
requests.

## Key

Subtract the additive given for each group in `transcription.tsv` (whole six-figure numbers, modulo 1,000,000); the
remainder is three pairs 01-29. Read the pairs in the table of `key.json`: the keyword with repeated letters dropped,
then the unused letters of the 29-letter alphabet (а-я without ё, й, ъ, э; й is written и), in rows as wide as the
keyword; the columns are numbered in turn from the left downwards and from the right upwards. The rule is the Polish
cipher bureau's typed sheet, CAW-WBH I.301.8.631, part 1, PDF p. 80. `python decode.py` writes `decryption.txt`, the
unedited output of the key.

Additives 310542 and 245013 in turn, from the bureau's Kursk sheets, as in `targets/gubernija1920`. Keyword ПОБЕДА. Tarruck Wheeler found the keyword by a word-list search on this message (issue #5364, 30 December 2026).

## Control

The review (30 December 2026) rebuilt the table from the rule and the keyword and decoded every group again: the letters
are the contributor's. It then tried the 17,650 or so tables that the Russian word forms of 4 to 12 letters in the
repository's Russian texts give, with the same additives, scored with a letter model from the same texts (this message
is not in them): ПОБЕДА ranks first (-2.647; mean -4.158, sd 0.22, z = 6.9; next form -3.166). With the pairs shuffled five times the best keyword of all reached -3.209.

## Transcription doubts

- Group 1 (50752) - read: a figure lost; checked: transcription, decode; 502752 would give дно and complete ноль.
- The group under red crayon (?16414) - read: ?16414; checked: transcription, decode; 316414 would complete девять.
- Three figures (386642, 437222, 436823) - read: as in the second copy; checked: transcription, decode; first copied as 306642, 467222, 430823.

## Remaining gaps

- Broken and doubtful groups (8 words) - blocker: workable; the crayon stroke and the first group need the scan again.

## Escalation

- [ ] siblings - no second copy of the radiogram found by the contributor; other files of I.301.8 not searched.
- [x] clear-pages - no gloss on the sheet.
- [x] known-keys - the known additive pairs were tried; the tables held here do not fit.
- [ ] print - not searched.
- [x] key-rebuild - keyword search by the contributor over about two million tables; control by the review.
- [ ] retry - the doubtful figures should be looked at again on the scan.

## Credit

Tarruck Wheeler (issue #5364, CC BY 4.0 for the transcription, reading and translation): keyword, transcription and
reading, with Claude (Anthropic). The Polish cipher bureau of 1920: additives and the table rule. CAW-WBH: the scan
(not licensed with this folder).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.664/2, p. 32, 5 December 1920](https://www.ww1ciphers.com/m/2904). 75% of the words of his text stand without brackets. Our own key on our own transcription gives 67% letter for letter. State kept: no more sure words than ours.
