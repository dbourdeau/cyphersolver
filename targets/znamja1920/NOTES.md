# Soviet radiogram of 2 December 1920, the boundary of the 17th Division, keyword ЗНАМЯ

Status: in progress. Decoded, not read: 4 of 14 cipher words come out exactly as the figures stand (29%), measured on
`reading.md`. The contributor counts 4 of about 14.

## The document

One handwritten reception: CAW-WBH, NDWP Division II, I.301.8.664, part 2, PDF p. 31 (folio 168, L.dz. 1456; forwarded
by the Third Army as no. 231 of 3 December). No call signs or heading. Polish station A6, 2 December, 13:20, `grup 32`,
telegraphist Cpl Marciniak. The sheet stood in the project's hunt notes as seen and not assessed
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

Additives 164320 and 023461 in turn, the pair of `targets/majkop1920` (catalogue 7094). Keyword ЗНАМЯ. Tarruck Wheeler found the keyword by a word-list search on this message (issue #5388, 30 December 2026).

## Control

The review (30 December 2026) rebuilt the table from the rule and the keyword and decoded every group again: the letters
are the contributor's. It then tried the 17,650 or so tables that the Russian word forms of 4 to 12 letters in the
repository's Russian texts give, with the same additives, scored with a letter model from the same texts (this message
is not in them): ЗНАМЯ ranks first (-2.94; mean -4.214, sd 0.168, z = 7.6; next знают -3.276). With the pairs shuffled five times the best keyword of all reached -3.479.

## Transcription doubts

- Group 13, third figure (under the stamp) - read: 395544; checked: transcription, decode.
- Group 19, last figure (stamp and a pencil line) - read: 385636; checked: transcription, decode; 385630 would complete двенадцатой.
- Group 27, second figure (under a pencil mark) - read: 305850; checked: transcription, decode; 305830 would complete тире.

## Remaining gaps

- Ten words with a corrected or lost letter, among them the first eight letters воеточио - blocker: workable; three figures stand under a stamp or pencil and need the scan again.

## Escalation

- [ ] siblings - no second copy of the radiogram found by the contributor; other files of I.301.8 not searched.
- [x] clear-pages - no gloss on the sheet.
- [x] known-keys - the known additive pairs were tried; the tables held here do not fit.
- [ ] print - not searched.
- [x] key-rebuild - keyword search by the contributor over about two million tables; control by the review.
- [ ] retry - the doubtful figures should be looked at again on the scan.

## Credit

Tarruck Wheeler (issue #5388, CC BY 4.0 for the transcription, reading and translation): keyword, transcription and
reading, with Claude (Anthropic). The Polish cipher bureau of 1920: additives and the table rule. CAW-WBH: the scan
(not licensed with this folder).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.664/2, p. 31, 2 December 1920](https://www.ww1ciphers.com/m/2903). 75% of the words of his text stand without brackets. Our own key on our own transcription gives 31% letter for letter. State kept.
