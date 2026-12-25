# The same cipher in nine earlier pieces, December 1671 to November 1672

Addition of 24 December 2026 by Brice Dudout, with Claude Opus agents. **The key of `fagel1673`, unchanged, reads nine more pieces of Amerongen's embassy, 1,170 cipher words. All nine were already known in clear at the time; no solution is claimed.** New: 28 word codes, and a much larger test of the five-table key.

Nationaal Archief, NL-HaNA 1.01.02 (States General), inv. 8563 and 8564, the two volumes of Amerongen's embassy to Brandenburg.

| Piece | Cipher | Clear text of the time |
|---|---|---|
| Secret resolution, 11 Dec 1671 | 8563 scan 87 | scan 89, headed "explicatie" |
| Gaspar Fagel, 21 Dec 1671 | 8563 scans 121-122 | scan 123, headed "Translaat" |
| Gaspar Fagel, 8 Feb 1672 | 8563 scans 270-271 | scans 272-273 |
| States General, 14 Feb 1672 | 8563 scans 282-283 | margin of scan 282 |
| Secret resolution, Feb 1672 | 8563 scans 295-297 | scan 300, "Eerste Cyffer", "Tweede Cyffer" |
| Gaspar Fagel, 15 Feb 1672 | 8563 scans 326-328 | scans 330-332 |
| Griffier H. Fagel, 24 Sep 1672 | 8564 scan 171 | under the cipher |
| Griffier H. Fagel, 27 Sep 1672 | 8564 scan 214 | margin of the same scan |
| Resolution, 7 Nov 1672 | 8564 scans 352-355 | scans 356-358 |

Scans 302-303 and 316-318 of inv. 8563 are second copies of two of the pieces. They were not transcribed.

So the key was in use from December 1671, fifteen months before the letter it was taken from. Only tables 33 and 39 occur here; 37, 38 and 43 are not tested by these pieces.

A note on 8564 scan 355 says that the resolution of 7 November is ciphered in the way Amerongen last used to the State. On the scans from 8563 scan 121 on, the numbers of a word are often written without a space; a point ends the word.

## Test

Rule written and hashed before any copy was made (`verification/protocol.md`, `verification/hashes.txt`); key taken from `../key.tsv` as published. Cipher words of three letters or more that stand letter for letter, in order, in the clear copy:

| | words | found | best of 400 shuffled keys |
|---|---|---|---|
| Seven pieces together | 685 | 517 (0.755), with either copy of the clear text | 9 |
| 121-122, not blind | 97 | 73 (0.753) | 1 |
| 270-271, see below | 114 | 92 (0.807) | 3 |

The rule asked for 0.60 and 0.30 above the best control. `verification/measure_output.txt` gives each piece; the lowest, 8564 scan 214, has 14 words and finds 9 or 7 according to the copy of the clear text.

What was not blind, or went off the rule:

- Whoever wrote the rule had read a machine transcription of scans 121-123, so that piece is left out of the total.
- The clear copy of 270-271 was noticed only after the decode of all pieces had been printed. The rule had foreseen another test for that piece; the common one was used instead. With one copy of its clear text the first run gave 0.62, because that file had the pages in reverse order; both figures are in the output file.
- The hashes were not published before the test; they show the order only by our own record.
- 39 of the 370 lines differed between the two cipher copies in some way, mostly in points and line ends lost in the binding. They were settled on the image by an agent who knew the key, before any decode was printed. One number settled that way (8563 scan 328 right, *voortganck*) stays marked as doubtful.

## Count

`count.py`, a word being what stands between two points:

- **1,016 of 1,170 words (86.8%) come from the numbers and the published key alone**, word codes counted as holes; 94.5% with the word codes left out.
- The 154 others: 95 word codes, 37 words with a doubtful number or cut off in the binding, 22 slips (*affismeren* for *affirmeren*, *colt* for *Coln*, *eurff* for *derff*).
- So "read in part", under the 95% bar, although the sentences are complete with the clear copies.

113 (8563 scan 271) stands where the clear copy has "heeren", which is 313 everywhere else; we take it for a slip and give it no value. "9 26" on scan 296 right is the end of *gemaeckt*, not a code.

## Files

`reading_nl.md`, `translation_en.md`; `decryption.txt` (output of the published key, codes as numbers; line-end spaces removed; ~ marks a doubtful or cut number, u stands for v); `codes.tsv` (the 28 codes, also added to `../key.tsv`); `count.py`, `count_output.txt`; `verification/` (rule, key, both copies of every text, merged transcription, scripts). In `verification/`: `python3 -B measure.py`, `measure270.py`, `measure270b.py`.

## Not checked

- No person has checked the numbers or the texts. The two cipher copies were made by two pairs of agents, without key or clear text; the clear texts by two others, who did not work on the cipher.
- The two volumes were not gone through leaf by leaf; other cipher pages are likely. Inv. 8564 scans 85-86, 191, 670-671 and 687 have cipher with glosses and were not tried.

## Prior art, 24 December 2026

- This repository, open pull requests and issues: only `fagel1673` and `crommon1672` touch these volumes. `research/sweep_2026-11-11_dutch_oai/na_hits.jsonl` has no line for inv. 8563 or 8564.
- DECODE, public search: "8563" gives only an unrelated record number. HCPortal register: no "Amerongen" or "Gaspar Fagel".
- *Nederlandse historische bronnen* 9 (1991) prints Amerongen's letters with Van Weede van Dijkveld, March 1671 to July 1672: another correspondence, by its description; not opened. Web searches found nothing on these pieces.
- Not checked: Cryptiana page by page, printed resolutions, the Amerongen papers at Utrecht.

Photographs: Nationaal Archief, public domain, taken by a declared program at full size (5,000 pixels wide). No image is copied here.
