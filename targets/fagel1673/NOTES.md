# Gaspar Fagel to Amerongen, 1 April 1673, and the truce resolution of 29 March

Nationaal Archief, NL-HaNA 1.01.02 (States General) inv. 8564, a volume of Amerongen's embassy to Brandenburg. Two pieces, received together at Hamburg on 5 April 1673:

- letter of the Grand Pensionary Gaspar Fagel, The Hague, 1 April 1673, scans 0809 right to 0810 right: 545 numbers;
- resolution of the States of Holland, 29 March 1673, on a truce with France and England, scans 0812 right to 0814 left: 482 numbers.

**Already known in clear; no solution is claimed.** The cipher passages of both were written out in clear at the time, on scans 0811 right and 0814 right. This folder gives the key, which we did not find published, and the transcription.

30 December 2026: the eight texts of 1671 to 1673 that were read in part set to read by the rule of issue #4889 (words written over the cipher at the time, or given by a clear copy of the same message, count). With the clear words 1,902 of 1,928 cipher words; the count by the key alone is 1,638. See recount_2026-12-30/. The class stays already solved.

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

## Six more pieces with the decipherment of the time, 26 December 2026

Contributed by ajbeling with AI agents; files in `addition_2026-12-26/`. **This is a confirmed transcription and 29 added code values, not a new solution.** All six pieces were deciphered at the time, with the words written above or beside the numbers.

| Piece | Where | Cipher words | Whole from the published key, figures as written |
|---|---|---:|---:|
| States General, secret resolution sent to Amerongen at Cologne, 19 October 1671 | 1.01.02 inv. 8558 scan 158 | 73 | 62 (84.9%) |
| States General to Amerongen, The Hague, 5 November 1671: letter and resolution on help for the city of Cologne | 1.01.02 inv. 8558 scans 181-185 | 375 | 316 (84.3%) |
| Amerongen to H. Fagel, Berlin, 28/29 February 1672 | inv. 8563 scans 350-351 | 42 | 41 (97.6%) |
| Amerongen to H. Fagel, Halberstadt, 8 September 1672 | inv. 8564 scans 85-86 | 71 | 55 (77.5%) |
| Vrijbergen to the ambassadors at Cologne, Brussels, 9 November 1673 | inv. 8567 scans 611-612 | 26 | 21 (80.8%) |
| Vrijbergen to the same, 20 November 1673 | inv. 8567 scan 671 | 23 | 21 (91.3%) |
| Together | | 610 | 516 (84.6%) |

- **The text of 5 November 1671 is also in clear**, in two registers whose pages we opened: the secret resolutions, inv. 4570 scans 208 right to 210 left (ff. 171-173), have the resolution and the letter; inv. 3916 scans 59 right to 61 left is the draft of the resolution, with its last changes in the margin. Every one of the 375 words is known from the gloss or from these. The published key alone gives 316; the other 59 are 28 words with one of 14 codes that the key lacked and 31 words with a wrong, lost or run-together figure.
- **So is the resolution of 19 October 1671**: inv. 4570 scan 190 right (f. 153, page opened) and inv. 3916 scan 20 (seen only in the archive's machine text). It needs no new code. In 11 of its 73 words the figures as written give something else; three times a 13, which is t in table 39, stands for t under table 37.
- **In the letter of 8 September 1672** the 16 other words are 12 with one of nine codes that the key lacked or 303, and 4 with a figure cut by the gutter (*advis*, *diversie*, *soude*) or written over (*getracteert*).
- **29 codes added** to `key.tsv`, each from a gloss of the time: 14 from the text of 5 November 1671 and 15 from the four letters (`codes.tsv` names the place). The added codes are not used in the counts above. 303, *princen* in 1673, is *Prince* (van Anhalt) in 1672.
- **Glosses and registers differ in places.** The clerk wrote *Stadt* over numbers that spell *staet*, and both registers have *vanden Staet*; he wrote *concerteren* where numbers and registers have *concipieren*. 54, published as *Staten Generael*, is glossed *Haer Ho: Mo:* here, the same body.
- **One gloss is unclear**, that of 296; inv. 4570 has *Extra-ordinaris Envoyé* at the place and inv. 3916 *Extr: Envoyé*.
- The four letters and the resolution of 19 October were copied twice, the second time without sight of the first copy or the key. In the letter of 8 September the copies differed only in figures cut by the gutter and in the one written over; in the resolution they agreed on all figures but one that the first copy had doubled. The text of 5 November 1671 was also copied twice: all 155 lines with numbers, the second time without the first copy, the key or the reading (40 lines by one agent, 115 by another from crops with the gloss lines left out). In those 115 lines the copies differed in four places: two figures cut by the gutter, which stay lost, one figure at the edge of a cancelled passage, and "309", written as one group for 30 9 *bij* and now not counted as read. No person has checked the images.
- `python3 targets/fagel1673/addition_2026-12-26/decode.py` rebuilds the decode and the counts.

**What they say.** In October 1671 the States General ask Amerongen to arrange in secret, through friends in Cologne, that the city should ask them for more Dutch troops. In November they resolve to help the city of Cologne if the Elector attacks it unlawfully, together with the Emperor and Spain, ask Sweden to join, and plan a flying army near Meppel. Amerongen reports that the ministers in Berlin quarrel, one French and the other Dutch in feeling; in September 1672 he passes on an offer, made to the Prince of Anhalt in Vienna, that thirty thousand men in Poitou would rise against the French government if Brandenburg came to the frontier with an army. Vrijbergen reports on the treaty with Denmark, Brandenburg and Lunenburg, and that Spain has not yet ratified its own; then on the English terms for a separate peace.

## Prior art, 23 December 2026

- This repository, its issues and pull requests: nothing on inv. 8564 or on Amerongen in 1672-1673. `research/sweep_2026-11-11_dutch_oai/na_hits.jsonl` has no line for inv. 8564.
- DECODE, public search: no record for "Amerongen"; "8564" gives only an unrelated record number. "Fagel" gives 90 records; those on the first page are keys of 1.10.29 inv. 5345, without date or destination. They were not opened.
- Web search for phrases of the letter and the resolution: nothing.
- Not checked: Cryptiana, HCPortal, the printed resolutions of Holland, nineteenth-century editions, and the Amerongen papers at Utrecht.

Photographs: Nationaal Archief, public domain. No image is copied here.

## Remaining gaps

- 6 slips of the clerk in the pieces of 1673 - blocker: needs-physical-access; the clear copy shows what was meant.
- 1 word with a figure written over: *comen* (scan 813 left, 26 or 28) - blocker: illegible; the clear copy has *comen*. The seven other words with a doubtful number were looked at again on the scans on 26 December 2026 by an AI agent who knew the key: *groot*, *geelogneert*, *geabandonneert*, *strecken*, *des*, *consenteren* and *hoochstgem* have the numbers of `transcription.txt`. The count above still leaves all eight out; with the seven it would be 154 of 190.
- Letters w, x, z in table 38 and z in tables 33 and 43 - blocker: no-key-material; not used here.
- Text of 5 November 1671: 31 words with a wrong, lost or run-together figure (list in `addition_2026-12-26/count_output.txt`) - blocker: illegible; the clerk's slips and worn places; gloss and registers show what was meant.
- Resolution of 19 October 1671, 11 words, and letter of 8 September 1672, 4 words, of the same kind - blocker: illegible; gloss, and for the resolution the register, show what was meant.
- Text of 5 November 1671: the gloss of 296 - blocker: illegible; the registers have *Extra-ordinaris Envoyé*, a second gloss would confirm it.
- Codes that rest on one gloss: 63, 92, 108, 123, 141, 152, 180, 296, 301, 323, 326, 327, 338, 351, 354, 372, 388, 421 - blocker: no-key-material; another glossed letter would confirm them. The archive's machine text of inv. 8558, 8563, 8564 and 8567 was searched for lines of numbers on 26 December 2026: no other page in this cipher, except second copies. The leaves were not looked at one by one.

The other glossed cipher in inv. 8564 named on 24 December (scans 191, 670-671 and 686-688) is not in this cipher. These are letters of Amerongen to the Prince of Orange in the letter rule of `crommon1672`; see `targets/amerongen1672`.
