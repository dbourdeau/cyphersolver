# Catalogue 9603 · Lwów reception 1651, 23 December 1920, keyword ПОЕЗД

Status: in progress. Read in part: 13 of 15 cipher words read as the figures stand (86.7%), measured on `reading.md` (28 Dec 2026, after the rule for groups ending in 33; issue #3608). Two of the 13 (Помазкин, Карпенко) rest on a choice of sense, see Reading.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The document

The end of a message (start missing on both copies), RAK to 1 RV: the Polish typed copy, CAW-WBH I.301.8.664, part 2,
PDF p. 54 (Lwów no. 1651, 23 December, 12.42), and the station 11 pencil reception, part 1, PDF p. 120, with four
more groups before the first toczka. `transcription.tsv` follows the pencil reception where the two differ and notes
the typed reading.

## Key

Subtract the additive given for each group in `transcription.tsv` (whole six-figure numbers, modulo 1,000,000); the
remainder is three pairs 01-29. Read the pairs in the table of `key.json`: the keyword with repeated letters dropped,
then the unused letters of the 29-letter alphabet (а-я without ё, й, ъ, э; й is written и), in rows as wide as the
keyword; the columns are numbered in turn from the left downwards and from the right upwards (first column down, last
column up, second down, next to last up ...). The rule is the Polish cipher bureau's typed sheet, CAW-WBH
I.301.8.631, part 1, PDF p. 80; the same rule gives the bureau's own Kursk table (01 к, 02 а, 03 д, 04 и, 05 о ...).
`python decode.py` writes `decryption.txt`, the unedited output of the key. Groups named in `rules.tsv` are read by another rule (one letter for a group ending in 3333, two letters and a filler for a group ending in 33); the filler shows as |.

Additives 245013 and 310542 in turn, restarting after each toczka (the Kursk additives); keyword ПОЕЗД, found by
Tarruck Wheeler with a lexicon search (issue #3608, 24 Dec 2026).

## Control

The review (24 Dec 2026) re-implemented the table rule and the additives from the issue and reproduced the
contributor's decryption exactly. It then tried every Russian word form of 4 to 12 letters found in the repository's
Russian texts (26,834 forms) as the keyword, with the same additives, scored with a 4-gram model built from the same
texts (none of these messages is in it): the claimed keyword ranks first; the bureau's other keywords (КУРСК, КУЗНЕЦ,
ЗВЕЗДА, ЖУРНАЛ) stay at the mean, and shuffled pairs score far lower. Numbers are in `profile.json`, solution steps.

## Reading

… December this year; the guard of the sugar factories unchanged; the chief of staff of the 60th Division (наштадив
шесть ноль), Pomazkin, acting commissar …; enciphered by Karpenko. The signature Наштадив шесть ноль … Помазкин also
closes catalogue 9604 (target palba1920), sent the same day with the same additives and another keyword.

- **Groups ending in 3333** (correction by Tarruck Wheeler, issue #3608, 24 Dec 2026, 20:28 UTC): each carries one letter, the first pair minus the first two figures of the additive whose turn it is; 3333 is filler. 343333 gives и (for й), so the sentence ends "без изменений"; 433333 gives о.
- **Groups ending in 33** (Tarruck Wheeler, issue #3608, 28 Dec 2026, 12:08 and 15:04 UTC): read as two letters, the first four figures less the first four of the additive, and a filler. Under 310542 the final 33 cannot be a letter (33 less 42 borrows and spoils the middle letter), so 571133 gives ль (ноль) and 432633 ом (военком) from the figures. Under 245013 it can be у: 275933 (ин, Помазкин) and 386233 (ко, Карпенко) are read as filler by the sense. For Помазкин there is an outside check: catalogue 9604 (palba1920) ends the same name with 385933, where pair 20 is т, not у; only the filler reading gives the same name in both. Brice Dudout's test of the rule as a general law (issue #4634) was negative, so it is applied here group by group, as `rules.tsv` states.
- Applied 28 Dec 2026 (review of the follow-up on #3608): `rules.tsv`, `decode.py`, `decryption.txt` and the count. The text: […] декабря сг охрана сахзаводов без изменении наштадив шесть ноль помазкин врид военком рубо (зашифровал) карпенко. Рубо, the acting commissar, is not identified and counts as a hole.
- Typed copy (p. 54), Tarruck Wheeler on the scan, 28 Dec 2026, not checked by the review: its first group reads 365517 as in the pencil copy (a pencil line runs through the third figure), and its last group before zachifrowal reads 43333 (a pale third 3), that is 433333 with one 3 left out.

## Remaining gaps

- The start of the message - blocker: illegible; missing on both copies.
- The name Рубо and the day of the date (80945, a figure lost) - blocker: workable; other receptions not searched, and no list of the division's commissars checked.

## Escalation

- [x] siblings - the two receptions collated.
- [x] clear-pages - no gloss on either sheet.
- [x] known-keys - Kursk table fails.
- [ ] print - not searched.
- [x] key-rebuild - lexicon search; review control.
- [ ] retry - not yet.

## Credit

Tarruck Wheeler (issue #3608, CC BY 4.0 for the transcription, reading and translation): keyword, transcription
and reading, with Claude (Anthropic). The Polish cipher bureau of 1920: additives and the table rule. CAW-WBH: the
scans (not licensed with this folder).
