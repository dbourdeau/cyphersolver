# Catalogue 12237 · Soviet radiogram 9DR to 9ZZ, 4/5 December 1920, keyword ГУБЕРНИЯ

Status: in progress. Read in part: 13 of 44 cipher words read as the figures stand (30%), measured on `reading.md`.

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The document

One handwritten reception on squared paper: CAW-WBH, NDWP Division II, I.301.8.665, part 1, PDF p. 71 (L.dz. 1493;
forwarded by the Third Army as no. 585 on 6 December). Heading `9 dr a 9pz = .....` (six dots where the indicator
word stands); end `stop slychac dobrze A6 dnia 5/XII godz 10.10 grup 68`, telegraphist Sgt Herbst. Two gaps are
marked przeszkoda (interference) and one more group is missing without a mark between groups 54 and 55. The review
compared all 71 group positions with the scan (Internet Archive copy, 24 Dec 2026): they agree, except that group 53 reads 380764 on the scan (the contributor gives 370764 or 380764; 370764 gives мае);
466635 (group 4) sits under a red crayon stroke and may also be read 466695.

## Key

Subtract the additive given for each group in `transcription.tsv` (whole six-figure numbers, modulo 1,000,000); the
remainder is three pairs 01-29. Read the pairs in the table of `key.json`: the keyword with repeated letters dropped,
then the unused letters of the 29-letter alphabet (а-я without ё, й, ъ, э; й is written и), in rows as wide as the
keyword; the columns are numbered in turn from the left downwards and from the right upwards (first column down, last
column up, second down, next to last up ...). The rule is the Polish cipher bureau's typed sheet, CAW-WBH
I.301.8.631, part 1, PDF p. 80; the same rule gives the bureau's own Kursk table (01 к, 02 а, 03 д, 04 и, 05 о ...).
`python decode.py` writes `decryption.txt`, the unedited output of the key.

Additives 310542 and 245013 in turn (310542 first), from the bureau's Kursk sheets; keyword ГУБЕРНИЯ (8 letters,
column starts 01, 08, 15, 22, 29 and from the right 21, 14, 07, as on the bureau's sheet). Tarruck Wheeler found the
keyword by trying 505,930 Russian keywords on this message (issue #3599, 24 Dec 2026, 19:03 UTC). Brice Dudout
reached the same keyword separately from the 25 groups already in the repository and posted it two minutes later.

## Control

The review (24 Dec 2026) re-implemented the table rule and the additives from the issue and reproduced the
contributor's decryption exactly. It then tried every Russian word form of 4 to 12 letters found in the repository's
Russian texts (26,834 forms) as the keyword, with the same additives, scored with a 4-gram model built from the same
texts (none of these messages is in it): the claimed keyword ranks first; the bureau's other keywords (КУРСК, КУЗНЕЦ,
ЗВЕЗДА, ЖУРНАЛ) stay at the mean, and shuffled pairs score far lower. Numbers are in `profile.json`, solution steps.

## Reading

The text is a radio report of 4 December: a three-verst map, the 153rd Regiment still searching its area, no reports
of clashes from the scouts, a line ending Mikashevichi, Vilcha, Turov, and reserves. 36 groups give Russian as
written; 24 need one figure changed, 4 need two, and 4 are garbled or short. Because the keyword is rebuilt here,
the one-digit rule of README Conventions does not apply and every corrected letter is a hole: 13 of 44 words are
read. With the contributor's corrections the text reads almost throughout.

## Remaining gaps

- Corrected and garbled groups (31 words) - blocker: workable; a second reception of the same radiogram (other Polish
  stations, the 664 and 665 volumes) has not been searched and could confirm the figures.
- Groups lost in reception (two przeszkoda gaps and the unmarked loss after group 54) - blocker: illegible; only a
  second reception can supply them.

## Escalation

- [ ] siblings - other receptions of 9DR traffic of 5 December not searched.
- [x] clear-pages - no gloss on pp. 70-72.
- [x] known-keys - Kursk and Kuzniec tables tried by the contributor; they fail.
- [ ] print - Nowik's volumes not seen.
- [x] key-rebuild - lexicon search over 505,930 keywords; review control over 26,834 forms.
- [ ] retry - not yet.

## Credit

Tarruck Wheeler (issue #3599, CC BY 4.0 for the transcription, reading and translation): keyword, transcription
and reading, with Claude (Anthropic). The Polish cipher bureau of 1920: additives and the table rule. CAW-WBH: the
scans (not licensed with this folder).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Station 9DR to Station 9ZZ, 4 December 1920](https://www.ww1ciphers.com/m/4048). 71% of the words of his text stand without brackets. Our own key on our own transcription gives 12% letter for letter. State kept.
