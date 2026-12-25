# Gaspar Fagel to Amerongen, 1 April 1673, and the truce resolution of 29 March

Nationaal Archief, NL-HaNA 1.01.02 (States General) inv. 8564, a volume of Amerongen's embassy to Brandenburg. Two pieces, received together at Hamburg on 5 April 1673:

- letter of the Grand Pensionary Gaspar Fagel, The Hague, 1 April 1673, scans 0809 right to 0810 right: 545 numbers;
- resolution of the States of Holland, 29 March 1673, on a truce with France and England, scans 0812 right to 0814 left: 482 numbers.

**Already known in clear; no solution is claimed.** The cipher passages of both were written out in clear at the time, on scans 0811 right and 0814 right. This folder gives the key, which we did not find published, and the transcription.

A note under Fagel's signature says that he used "het cyffer van[de] generaliteyt", the cipher of the States General.

## System

One number per letter. **33, 37, 38, 39 and 43** name a table, which holds until the next of these numbers, also across words in clear. A semicolon ends a word. Numbers of three figures, and 82, are words.

| | a | b | c | d | e | f | g | h | i | k | l | m | n | o | p | q | r | s | t | u/v | w | x | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 33 | 18 | 17 | 16 | 15 | 13 | 14 | 12 | 11 | 10 | 9 | 32 | 31 | 20 | 21 | *22* | *23* | 24 | 25 | 26 | 27 | 28 | 29 | 30 | |
| 37 | 24 | 23 | 22 | 21 | 20 | 32† | 31 | 30 | 29 | 28 | 27 | 26 | 9 | 10 | *11* | *12* | 14 | 13 | 15 | 16 | 17 | *18* | 19 | 4† |
| 38 | 28 | *27* | *26* | *25* | 24 | *23* | *22* | *21* | 12† | 13† | 14 | *15* | 16 | *17* | *18* | *19* | 20 | 9† | 10 | 11 | | | 31† | |
| 39 | 31 | 30 | 29 | 28 | 27 | *26* | 25 | 24 | 23 | 22 | 21 | 20 | 19 | 18 | 17 | 16 | 15 | 14 | 13 | 12 | 11 | 10 | 9 | 2 |
| 43 | 10 | *11* | 12 | 13 | 14 | *15* | *16* | 17 | 18 | *19* | *20* | 21 | 22 | 23 | *24* | *25* | *26* | 27 | 28 | *29* | *30* | *31* | 32 | |

Plain: from the letter. *Italic*: filled in from the order. †: from the resolution, after the test. Blank: open.

The tables run up or down through the alphabet, with e/f changed round in 33 and r/s in 37. z has a number of its own, 2 or 4.

Words: 82 den Duytschen Kayser, 110 Hertogh van Brunswyck tot Zelle, 140 Dennemarcken, 179 Engelandt, 196 Vranckryck, 321 Staet, 345 rupture, 346 stilstandt van wapenen, 349 oorlogh, 379 vloote, 382 schepen. All come from the clear copies.

**Same kind of cipher, another key.** `wolfsen1673` (Dutch embassy, Stockholm, December 1673) works in the same way with tables 36 and 44. Gustav Fagerlind solved a third Stockholm table, headed 33, in issue #3243. That table 33 has a = 24, b = 2, c = 23; ours has a = 18, b = 17, c = 16. The two embassies therefore had different tables under the same head number.

## Test

The key was taken from the letter alone and frozen, then tried once on the resolution (`verification/protocol_fr.md`, written and hashed beforehand; hashes in `verification/hashes.txt`).

- 50 of the 62 cipher words of three or more letters stand letter for letter, in order, in the clear copy of the resolution (0.81; 49 with the other copy of the clear text). The rule asked for 0.60 and for 0.30 more than the best control.
- Controls: 400 keys with the letters shuffled inside each table find 2 words at most. The control figures move by a word between runs, because the script does not fix Python's hash order.
- Most of the 12 others are spelling, words run together, or the letters marked † above.
- Not blind: whoever took the key had seen both pieces and both clear copies at reduced size, and had tried a few words by eye, before the rule was written. The rule says so.

## Count

190 cipher words, codes included. **147 (77%) come from the numbers and the frozen key alone.** The 43 others:

- 23 word codes, known only from the clear copies;
- 6 slips: *if* (is), *blyfft*, *dte* (de), *sica* (sich; 24 is h in table 39), *iqny* (Juny), *maiestaytan*;
- 8 words with a number that a reader marked as doubtful, or that the two readers copied differently;
- 6 words that need a letter marked †.

`count.py` lists them.

## What the numbers add to the clear copy

The clear extract of the letter has an empty space after "ende dat wy met" (scan 0811 right, line 5). The cipher has *d[e] penurie* there: "that we would not have been troubled with the want of money". The numbers 17 27 19 12 15 23 27 are plain on the image. We do not know why the word was left out.

## Transcription

- Two Claude Opus agents copied the numbers apart, without key or clear text. They agree on 1,021 of 1,027 numbers: one differs in the letter, five in the resolution. The six were settled on the image before the key was made; 26 on scan 0813 left, line 12, stays doubtful.
- Two other agents copied the clear extracts without seeing the cipher.
- The words in clear between the cipher passages were not transcribed with care and are left out of `transcription.txt`. In `verification/copies/` they are guesses and should not be quoted.
- No person has checked any of this.

## Nine earlier pieces, 24 December 2026

The key, unchanged, reads nine more pieces of the embassy (inv. 8563 and 8564, December 1671 to November 1672), all already known in clear at the time: 517 of 685 test words found in the clear copies, 9 at most with 400 shuffled keys. 28 word codes were added to `key.tsv` from those clear copies. See `addition_2026-12-24/NOTES.md` (Brice Dudout, 24 Dec 2026).

## Prior art, 23 December 2026

- This repository, its issues and pull requests: nothing on inv. 8564 or on Amerongen in 1672-1673. `research/sweep_2026-11-11_dutch_oai/na_hits.jsonl` has no line for inv. 8564.
- DECODE, public search: no record for "Amerongen"; "8564" gives only an unrelated record number. "Fagel" gives 90 records; those on the first page are keys of 1.10.29 inv. 5345, without date or destination. They were not opened.
- Web search for phrases of the letter and the resolution: nothing.
- Not checked: Cryptiana, HCPortal, the printed resolutions of Holland, nineteenth-century editions, and the Amerongen papers at Utrecht.

Photographs: Nationaal Archief, public domain. No image is copied here.

## Remaining gaps

- 6 slips of the clerk - blocker: needs-physical-access; the clear copy shows what was meant.
- 8 words with a doubtful number - blocker: workable; a person could compare them with the images.
- Letters w, x, z in table 38 and z in tables 33 and 43 - blocker: no-key-material; not used here.
