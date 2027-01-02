# Soviet radiogram no. 15 of 2 December 1920, a strength return, keyword ИЗЮМ

Status: in progress. Decoded, not read: 25 of 49 cipher words come out exactly as the figures stand (51%), measured on
`reading.md`. The contributor counts 25 of about 47 (issue and comment).

## The document

One handwritten reception: CAW-WBH, NDWP Division II, I.301.8.664, part 2, PDF p. 25 (folio 163, L.dz. 1470; forwarded
by the Third Army as no. 310 of 3 December). Heading `Olh á 9öf = nr 2 44 = sledite daü 71 22 nr 15 164gr, 0212 1415 =
daü`. Polish station A6 took it on 3 December at 05:27, `grup 92`, telegraphist Cpl Marciniak. The sheet has 93 groups;
the 164 of the heading may be the length of the whole message. The sheet stood in the project's hunt notes as seen and
not assessed (`research/hunt_2026-12-23/wbh_rest/held.json`).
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

Additives 164320 and 023461 in turn, the pair of `targets/majkop1920` (catalogue 7094). Keyword ИЗЮМ. Tarruck Wheeler found the additive pair by counting pairs in the range 01-29, then the keyword by a word-list search (issue #5387, 30 December 2026).

## Control

The review (30 December 2026) rebuilt the table from the rule and the keyword and decoded every group again: the letters
are the contributor's. It then tried the 17,650 or so tables that the Russian word forms of 4 to 12 letters in the
repository's Russian texts give, with the same additives, scored with a letter model from the same texts (this message
is not in them): ИЗЮМ ranks first (-2.799; mean -4.13, sd 0.185, z = 7.2; next илюз -2.874). With the pairs shuffled five times the best keyword of all reached -3.468.

## Transcription doubts

- Groups 30, 68, 74, 76 and 78 - read: as written (five, two or seven figures); checked: transcription, decode; they give no letters. 035368 for group 30 would give инш (один шесть).
- Group 18, 035262 - read: 035262; checked: transcription, decode; first copied as 055262, which would give д in лошадей.
- Groups 64 and 85 - read: 7 for a figure that could be 8; checked: transcription, decode; 8 gives no sense.
- Groups 33 and 39 - read: as copied; checked: transcription; partly under the telegraphist's mark and a stamp.
- Groups 75 and 77 - read: with 164320 and 023461; checked: decode; the turn of the additives changes somewhere in groups 74-78.

## Remaining gaps

- The opening after дезертир, and the end from group 67 (24 words with a corrected or lost letter in all) - blocker: workable; the scan should be read again there.

## Escalation

- [ ] siblings - no second copy of the radiogram found by the contributor; other files of I.301.8 not searched.
- [x] clear-pages - no gloss on the sheet.
- [x] known-keys - the known additive pairs were tried; the tables held here do not fit.
- [ ] print - not searched.
- [x] key-rebuild - keyword search by the contributor over about two million tables; control by the review.
- [ ] retry - the doubtful figures should be looked at again on the scan.

## Credit

Tarruck Wheeler (issue #5387, CC BY 4.0 for the transcription, reading and translation): keyword, transcription and
reading, with Claude (Anthropic). The Polish cipher bureau of 1920: additives and the table rule. CAW-WBH: the scan
(not licensed with this folder).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.664/2, p. 25, 2 December 1920](https://www.ww1ciphers.com/m/2901). 78% of the words of his text stand without brackets. Our own key on our own transcription gives 43% letter for letter. State kept: no more sure words than ours.
