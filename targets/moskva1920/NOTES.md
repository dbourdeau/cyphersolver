# Catalogue 12220 · 14th Army order of 23 December 1920, keyword МОСКВА

Status: in progress. Decoded, not read yet: the key is recovered and the decryption builds sentences, and the marked reading has 198 of 287 words whole (69%); part 4 has no word by word reading yet and there is no English translation of the marked reading.

## The documents

The Polish typed copies of the traffic of 5LCH and 5ZU to 7CO, CAW-WBH I.301.8.664, part 2, PDF pp. 38-45 (Lwów
no. 1651, 23 December, 16.05 to 19.30), 14 segments and 691 group positions in `transcription.tsv`. PR #4003 (25 Dec 2026) put
back three typed rows (42 positions) and corrected 14 digits; `corrections.tsv` gives old group, new group, page and basis.
`pencil_receptions.tsv` has the handwritten receptions of 664/2 pp. 2-7 and 16-20, group by group. S6 repeats groups of
S1 to S3 and adds no text. Not yet transcribed: the pencil reception in 664/1 pp. 127-136.

## Key

Subtract the additive given for each group in `transcription.tsv` (whole six-figure numbers, modulo 1,000,000); the
remainder is three pairs 01-29. Read the pairs in the table of `key.json`: the keyword with repeated letters dropped,
then the unused letters of the 29-letter alphabet (а-я without ё, й, ъ, э; й is written и), in rows as wide as the
keyword; the columns are numbered in turn from the left downwards and from the right upwards (first column down, last
column up, second down, next to last up ...). The rule is the Polish cipher bureau's typed sheet, CAW-WBH
I.301.8.631, part 1, PDF p. 80; the same rule gives the bureau's own Kursk table (01 к, 02 а, 03 д, 04 и, 05 о ...).
`python decode.py` writes `decryption.txt`, the unedited output of the key. A group that ends in 3333 holds one letter:
only its first two figures are enciphered (273333 with 237821 gives 04, у, the end of телеграфу). The script does not
know this and prints three places.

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
first passages are in `contributor_passages.md`; `reading.txt` is the marked reading and `python count_reading.py` counts it:
287 words, 198 whole (69.0%; 133 from the typed copies alone, 65 with the pencil copies), 57 with a letter supplied or
corrected, 32 unread. The review of PR #4003 looked for each of the 198 in the output of the two files: 194 stand there,
телеграфу needs the one letter group, and three (персоналу in S7, расформированием in S8, пунктов in S14) need the two
copies put together, because each copy has a different error. Repeated copies (S9, S11, S12) are not counted again.
`decryption_part4.txt` is the key output of all of part 4 from the pencil reception of station 5; it is not in the count.

## Remaining gaps

- Part 4 (`decryption_part4.txt`): a word by word reading, and an English translation of `reading.txt` - blocker: workable.
- 32 unread words and 57 with marked letters - blocker: workable; the pencil reception in 664/1 pp. 127-136 is a further witness, not transcribed.

## Escalation

- [ ] siblings - pencil receptions of 664/2 collated (PR #4003); 664/1 pp. 127-136 not transcribed.
- [x] clear-pages - no gloss.
- [x] known-keys - Kawalerja and Kursk tables fail.
- [ ] print - not searched.
- [x] key-rebuild - additive and lexicon search; review control.
- [ ] retry - not yet.

## Credit

Tarruck Wheeler (issue #3606, CC BY 4.0 for the transcription, reading and translation): keyword, transcription
and reading, with Claude (Anthropic). The Polish cipher bureau of 1920: additives and the table rule. CAW-WBH: the
scans (not licensed with this folder).
