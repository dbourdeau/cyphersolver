# Catalogue 9565 · Sevastopol radiogram, 28 December 1920, keyword ДУБИНУШКА

Status: in progress. Read in part: 13 of 22 cipher words read as the figures stand (59%), measured on `reading.md`.

## The document

Handwritten Hughes copy no. 673 of 29 December 1920, CAW-WBH I.301.8.665, part 1, PDF p. 114 (folio 53), taken down by
Station 5 at 08.00. 49 groups of six figures between Russian words in clear. The catalogue reads the message number as
447, the contributor as 477; not settled here.

## Key

Subtract the additive given for each group in `transcription.tsv` (whole six-figure numbers); the remainder is three
pairs 01-29, read in the table of `key.json`, built from the keyword ДУБИНУШКА by the Polish cipher bureau’s rule (see
`targets/moskva1920`). The additives 128732 and 237821 are those of catalogue 12220 (`moskva1920`, keyword МОСКВА, five
days earlier); they start again after every passage in clear. A group ending in 3333 carries one letter: its first two
figures minus the first two of the additive. `python decode.py` writes `decryption.txt`, the unedited output.

## Control

The review (25 December 2026) rebuilt the table and got the contributor’s letters for all 49 groups. 134 of 141 pairs
fall in 01-29. It tried 7,146 other Russian words as the keyword with its own four-letter model: ДУБИНУШКА comes first
(-1.430; next прапорщик -1.515; mean -1.720, sd 0.084). The contributor’s larger search (505,930 words) gives the same
first place with a wider margin; it was not run again.

## Reading

`reading.md` and `translation.md`. The cipher runs on from the clear words: сведениям | Одеском | окружном отделении;
для | доставки. “Icebreaker” rests on a garbled stretch (лб·чкол) and is likely, not certain.

## Remaining gaps

- Nine garbled words - blocker: workable; the figures have not been compared with the scan by a second reader, and no
  second reception was searched for.
- Two names at the end and some clear words - blocker: workable.

## Escalation

- [x] siblings - additives shared with catalogue 12220.
- [x] clear-pages - clear words on the sheet read in part; no decipherment on it.
- [x] known-keys - the table of `moskva1920` does not read it.
- [ ] print - not searched.
- [x] key-rebuild - keyword search, repeated by the review.
- [ ] retry - scan check of the garbled groups.

## Credit

Tarruck Wheeler (issue #3617, CC BY 4.0 for the transcription, reading and translation): keyword, transcription and
reading, with Claude (Anthropic). The Polish cipher bureau of 1920: the additive 128732 and the table rule. CAW-WBH: the
scan (not licensed with this folder).
