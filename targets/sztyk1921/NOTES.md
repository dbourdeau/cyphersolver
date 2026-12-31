# Opening of a report of the 3rd Kazan Division, 17 April [1921], bureau worksheet `Wolnyj`, keyword ШТЫК

Status: in progress. Decoded, not read: 7 of 17 cipher words come out exactly as the figures stand (41%), measured on
`reading.md`. The contributor counts 6 of 15, leaving out стр and к.

## The document

A worksheet of the Polish Cipher Bureau, not an intercept: CAW-WBH, NDWP Division II, I.301.8.664, part 2, PDF p. 78
(folio 216), the back of the worksheet used for `targets/tula1921`. It has 36 places for groups in two columns, the word
`Wolnyj` and trial additives (208594 and 334455 among them), with no heading, station or date. The intercept has not
been found. The year is inferred: the Konsul reports of 19 and 26 April 1921 (`targets/konsul1921`) have the same sender,
the same opening words and the same additives.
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

Additives 188797 and 334255 in turn, the bureau's own pair, written on its worksheets for this traffic and used in `targets/konsul1921`. Keyword ШТЫК. Tarruck Wheeler tried the additive pairs known here and found the keyword by a word-list search (issue #5432, 30 December
2026).

## Control

The review (30 December 2026) rebuilt the table from the rule and the keyword and decoded every group again: the letters
are the contributor's. It then tried the 17,650 or so tables that the Russian word forms of 4 to 12 letters in the
repository's Russian texts give, with the same additives, scored with a letter model from the same texts (this message
is not in them): ШТЫК ranks first (-2.67; mean -4.151, sd 0.231, z = 6.4; next штук -2.868). With the pairs shuffled five times the best keyword of all reached -3.408.

## Transcription doubts

- Place 29, middle pair (circled and blotted) - read: 73; checked: transcription, decode.
- Place 32, first figure (written over) - read: lost; checked: transcription.
- Place 36, middle pair 96 (struck through) - read: 96; checked: transcription, decode; it gives no letter.

## Remaining gaps

- Ten words with a wrong, blank or broken group - blocker: workable; the intercept behind the worksheet may be in I.301.8 and has not been searched for beyond the contributor's look.
- The rest of the report - blocker: needs-physical-access; the worksheet stops after 36 places.

## Escalation

- [ ] siblings - the Konsul reports of 19 and 26 April compared by the contributor; the intercept not found.
- [x] clear-pages - the sheet has trial additives, no reading.
- [x] known-keys - the known additive pairs were tried; the tables held here do not fit.
- [ ] print - not searched.
- [x] key-rebuild - keyword search by the contributor over about two million tables; control by the review.
- [ ] retry - the doubtful figures should be looked at again on the scan.

## Credit

Tarruck Wheeler (issue #5432, CC BY 4.0 for the transcription, reading and translation): keyword, transcription and
reading, with Claude (Anthropic). The Polish cipher bureau of 1920: additives and the table rule. CAW-WBH: the scan
(not licensed with this folder).
