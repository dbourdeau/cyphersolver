# Recipes for marvels in dotted numerals, Pal. lat. 1110, f. 70v

Status: read in part. 138 of 156 cipher words (88.5%) come out of the key whole; 13 more cannot be made out on the scan.
Key state: recovered.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Not in the catalogue; sent as a new cipher with its solution by Tarruck Wheeler (issue #3619, 24 Dec 2026, 20:21 UTC).

Vatican Library, [Pal. lat. 1110](https://digi.vatlib.it/view/MSS_Pal.lat.1110), f. 70v, right column: 56 lines of recipe notes below the end of Averroes, *De theriaca* (14th century). The notes themselves are not dated; the year in the folder name is that of the manuscript.

## The cipher

The numerals 1 to 9 are a to i. With one dot above they are k to s, with two dots t, u, x (y and z not seen). Some words have a few letters in clear. The contributor guessed the order from the number of possible signs, and it held.

## What the notes say

Tricks and household recipes: white flowers turned red, drowned bees brought back to life, wine kept or spoiled, vinegar made with hot steel, sea water made sweet, a room that looks silver, dogs that do not bark, stars at midday, a lamp that burns under water. See `reading.md`.

## Checks

- `python decode.py --check`: 143 words, 733 signs. Every row gives the letters of the issue.
- We compared samples of lines 12 to 36 and the new words of lines 44 to 56 with the Vatican's scan (digi.vatlib.it). Line 50 is dark and agrees. Lines 44, 49 and 51 agree as far as they can be seen. Lines 48, 52, 55 and 56 are faint; the signs there are possible, not certain. The key and the words were known to us.
- Statistical validation (`docs/_validate.py`, 25 Dec 2026, Latin letters): pass. The reading scores -2.122 per letter, random keys -6.797 (z 7.6), keys fitted to shuffled signs -3.955 at best (`validation.tsv`).
- The count: the contributor lists 143 read and 13 unread words. We count five of the 143 as not read whole: *rubificands* and *corrumpatu* (letters left out), *cope* for *cepe* (line 17), *lamp...* (line 44, the end not read) and *ab* (line 51, perhaps the number 12). That leaves 138 of 156.
- 14 of the 16 words added on 25 December 2026 have a doubtful sign or are faint.
- A second model copied the new words for the contributor without the key. It supports *posita*, *compo* and *manus*, and in part two words of line 50; it could not read *uiuum* and *ut*.

## Who read it before

Schuba 1981, p. 57, describes the cipher and gives no key or reading (as reported). Nothing else found.

## Transcription doubts

- line 1, 6 - read: p with a pale dot; checked: image (contributor, Vatican scan), decode
- line 17, 35'6'5 - read: cope; checked: image (contributor, Vatican scan), decode; *cepe* is wanted
- line 18, de - read: e, pale and without a dot; checked: image (contributor, Vatican scan), decode
- line 31, mirabilia, and line 44, ardeat - read: r, with a short slanted mark over the 8; checked: image (contributor, Vatican scan), decode
- line 44, imaginis, line 50, imaginis and ignem, line 51, igne - read: n; checked: image, decode; the dot on the 4 is not sure
- line 45, posita - read: t; checked: image, decode; the second dot is not sure
- line 48, forma - read: f, o, r, m; checked: image, decode; faint
- line 51, 12 - read: ab; checked: image, decode (the key gives *ab*); perhaps the number 12
- line 51, pannis, and line 55, tres - read: i, e; checked: image, decode; the sign is not sure
- line 52, uiuum, and line 56, ut manus - read: as given; checked: image, decode (the key gives *uiuum*, *ut*, *manus*); very faint
- the dots in general - read: with the key known; checked: image (sample), decode

## Remaining gaps

- 13 cipher words on lines 37, 39, 43, 46, 49, 51, 52, 53, 54 and 56 - blocker: illegible; tried twice on the only scan online
- the end of *lamp...* on line 44 - blocker: illegible
- rubificands, corrumpatu, cope - blocker: no-key-material (the writer's own omissions and slip)
- *ab* on line 51 - blocker: too-short (two signs, may be the number 12)

## Escalation

- [n/a] siblings: one leaf; the notes are only on f. 70v
- [n/a] clear-pages: no clear copy on the page
- [n/a] known-keys: the key is regular
- [x] print: Schuba 1981 (contributor); no printed text of the recipes was matched
- [x] key-rebuild: the regular key gives all letters
- [x] retry: lines 37 and 42 to 56 read again on the Vatican scan, 25 December 2026: 16 more words

## Provenance and licence

Tarruck Wheeler with Claude (Anthropic). The transcription, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3619. The images are copyright of the Biblioteca Apostolica Vaticana and must not be copied here. No person who reads medieval hands has checked it.
