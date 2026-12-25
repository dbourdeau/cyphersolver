# Catalogue 12220 · 14th Army order of 23 December 1920, keyword МОСКВА

Status: in progress. Decoded, not read yet: the key is recovered and the decryption builds sentences, but no marked reading or word count exists and the pencil receptions are not transcribed.

## The documents

The Polish typed copies of the traffic of 5LCH and 5ZU to 7CO, CAW-WBH I.301.8.664, part 2, PDF pp. 38-45 (Lwów
no. 1651, 23 December, 16.05 to 19.30), 14 segments and 649 group positions in `transcription.tsv` (the contributor
counts 633 groups; the difference is lost-group placeholders). Not yet transcribed: the pencil reception in 664/1
pp. 127-136, the other handwritten receptions in 664/2, and the segment the contributor numbers S6.

## Key

Subtract the additive given for each group in `transcription.tsv` (whole six-figure numbers, modulo 1,000,000); the
remainder is three pairs 01-29. Read the pairs in the table of `key.json`: the keyword with repeated letters dropped,
then the unused letters of the 29-letter alphabet (а-я without ё, й, ъ, э; й is written и), in rows as wide as the
keyword; the columns are numbered in turn from the left downwards and from the right upwards (first column down, last
column up, second down, next to last up ...). The rule is the Polish cipher bureau's typed sheet, CAW-WBH
I.301.8.631, part 1, PDF p. 80; the same rule gives the bureau's own Kursk table (01 к, 02 а, 03 д, 04 и, 05 о ...).
`python decode.py` writes `decryption.txt`, the unedited output of the key.

Additives 128732 and 237821 in turn, restarting with 128732 at each copy and after each toczka (two segments start
with 237821); where a copy lost a group the turn is repeated (`transcription.tsv`, note "turn repeated"). 128732 is on
the bureau's sheet 631/1 p. 80; 237821 and the keyword МОСКВА were found by Tarruck Wheeler by search (issue #3606,
24 Dec 2026).

## Control

The review (24 Dec 2026) re-implemented the table rule and the additives from the issue and reproduced the
contributor's decryption exactly. It then tried every Russian word form of 4 to 12 letters found in the repository's
Russian texts (26,834 forms) as the keyword, with the same additives, scored with a 4-gram model built from the same
texts (none of these messages is in it): the claimed keyword ranks first; the bureau's other keywords (КУРСК, КУЗНЕЦ,
ЗВЕЗДА, ЖУРНАЛ) stay at the mean, and shuffled pairs score far lower. Numbers are in `profile.json`, solution steps.

## Reading

An order of the 14th Army over the names of Yakir (for the commander), Zorin, Terpilovsky, Adamovich and Vasilyev:
depots, workshops and technical trains attached to the military district from 25 December, armoured trains to the
front, veterinary and medical services disbanded and their staff sent to the field divisions. The contributor's
passages are in `contributor_passages.md`; a review estimate (not a measured count) is about 130 of about 320 words
read as the figures stand.

## Remaining gaps

- A marked reading and a word count - blocker: workable.
- Garbled stretches - blocker: workable; the pencil receptions are a second witness of the same text.

## Escalation

- [ ] siblings - pencil receptions not transcribed.
- [x] clear-pages - no gloss.
- [x] known-keys - Kawalerja and Kursk tables fail.
- [ ] print - not searched.
- [x] key-rebuild - additive and lexicon search; review control.
- [ ] retry - not yet.

## Credit

Tarruck Wheeler (issue #3606, CC BY 4.0 for the transcription, reading and translation): keyword, transcription
and reading, with Claude (Anthropic). The Polish cipher bureau of 1920: additives and the table rule. CAW-WBH: the
scans (not licensed with this folder).
