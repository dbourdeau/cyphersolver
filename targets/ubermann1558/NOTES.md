# Barber surgeons' sign cipher in three Heidelberg recipe books, about 1553 to 1563

Status: read. 282 of 286 enciphered words are sure (98.6%); with five more groups that are not read, 282 of 291 (96.9%).
Key state: recovered.
Method: key recovered based on adjacent plaintext.
Not in the catalogue before; sent as a new cipher with its solution by Tarruck Wheeler with Claude Opus 5.6 (issue #3592, 24 Dec 2026, 18:12 UTC).

Heidelberg, Universitätsbibliothek:

- [Cod. Pal. germ. 541](https://digi.ub.uni-heidelberg.de/diglit/cpg541), ff. 48r, 50r, 54r and 56ar, about 1560; perhaps the hand of Heinrich Ruofelman
- [Cod. Pal. germ. 556](https://digi.ub.uni-heidelberg.de/diglit/cpg556), part II, 16 pages between ff. 62r and 101r, recipes dated 1553 to 1560; owned by David Übermann in 1563
- [Cod. Pal. germ. 755](https://digi.ub.uni-heidelberg.de/diglit/cpg755), ff. 1r to 21v, David Übermann's "Artzney biechlin", Amberg 1558

[Transcription](transcription.txt) · [key](key.tsv) · German [541](reading_541.md), [556](reading_556.md), [755](reading_755.md) · English [541](translation_541.md), [556](translation_556.md), [755](translation_755.md)

## What they say

The writers hid key words of recipes: arsenic in a water for bad skin, a mercury salve and a wood cure for syphilis, plaster ingredients. Book 541 also has a blessing against enemies and two tests for women. The heading of 755 f. 9r reads *Ein gut recept vir die frantzhosen*, a cure for syphilis; the library's catalogue takes it, with a question mark, for a recipe for burns (as reported).

These are old recipes with arsenic, mercury and lead. Nobody should try them.

## The cipher and the key

One sign for one letter, 23 signs, the same in all three books (`key.tsv` describes the shapes). Books 755 and 556 (f. 71r, margin) also use letters in a 3 by 3 grid with no dot, one dot or two dots; the writer drew the empty grid on 755 f. 6v.

An old hand wrote two hidden words of 541 f. 50r in clear on f. 49v, *peterollium* and *Mangnet stein*. The printed catalogue of the library gives the three enciphered headings of 541 in clear. Together they give 18 signs. The set phrases of the blessing give c and z, and 556 and 755 give k, x and q.

## Count and checks

`python count.py`: 541 82 words, 1 unsure (GNOTREICH); 556 75 words; 755 129 words, 3 unsure (ALOT, ROTEVN, STR). Six single letters (initials, N N) are left out. With the unread groups as holes: 541 81 of 84, 556 75 of 76, 755 126 of 131.

What could have failed: the same recipes stand in two or three places, and what is hidden in one is clear in another. *Alaun* is hidden in 556 f. 62r and clear in 755 f. 7r; *seifen* is hidden in 556 and clear in 755 f. 8r; the heading *Zelta pflaster* is clear in 556 f. 101r and in the grid in 755 f. 21r. The review saw these pairs in the transcription.

A fourth book, [Cod. Pal. germ. 616](https://digi.ub.uni-heidelberg.de/diglit/cpg616), has no cipher but clear copies of four of the recipes. Tarruck Wheeler found them after the key was made (issue #3592, 28 Dec 2026; not compared with the scans by us):

| 616, in clear | the same recipe, in cipher |
|---|---|
| f. 50r: Peterolium, Magnet stain 3 q | 541 f. 50r: PETEROLIVM, MANGNET STEIN 3 q |
| f. 52v: 2 lot arsenicum, saiff | 556 f. 62v: ij lot ARSENICVM, SEIFEN |
| f. 53r: wax 1/2 lib, 4 lot weyrach, 4 lot aier öl | 556 f. 71v: WAX 1/2 lb, 4 lot WIRACH, 4 lot AIER EL |
| f. 54v: 4 lot senet bletter, 2 lot zimat, 3 lot zucker | 755 f. 19v: iiij LOT SENET BLETER, ij LOT ZIMAT, iij lot ZVCKER |

The transcription has letters, not separate stand-ins for the signs, so the key cannot be replayed by machine. We did not compare the signs with the scans: the library's site showed a bot check.

## Who read it before

As reported by the contributor: the Heidelberg catalogues (Kalning, Miller, Zimmermann 2014, pp. 107-108 and 140-142; 2016, p. 341) print the three headings of 541 in clear, sum up the blessing in one line, note the two words of f. 49v, and call the rest secret writing. They give no key and none of the hidden recipe text. A web search in the review and the AI Decipherment Register (HCPortal) gave nothing. Not seen: Ulrike Schofer's printed catalogue of 2003 (pp. 305-306 and 398).

## Transcription doubts

- 755 f. 5r, ALOT or ALAT waßer - read: both, perhaps alum water; checked: image, decode (contributor); the sense stays open
- 541 f. 54r, GNOTREICH - read: gnotreich, for gnadreich (well favoured); checked: image (contributor), decode; by shape signs 3 and 4 look more like T and O, the last sign touches the torn edge. The Latin of a similar charm (Cod. Pal. germ. 212, f. 46r) has "graciosum"
- 755 f. 19r, ROTEVN and STR - read: rotten (red chard), and the start of a surname; checked: image (contributor), decode
- 556 f. 80r, DERT HOLTZ, and 755 f. 1r, MVNIA - read: as written; checked: image, decode (contributor); the sense is not sure
- the signs for o and t, and for i and u, look alike - read: as given; checked: image (contributor), decode
- 541 f. 48r, *nim* (twice) - read: nim; checked: image, decode (clear word, fits the sentence); the last m is an abbreviation, ni(m)
- 541 f. 48r, *leg es* - read: leg es; checked: image, decode (clear word, fits the sentence); written as one word, legs or leges
- 541 f. 48r, *an ainer* - read: an; checked: image, decode (clear word, both fit the sentence); probably written *ain*
- 541 f. 48r, the faint word above the first heading - read: not read; checked: image, decode (too faint to decode); probably *Item*

## Second reading of the signs, 28 December 2026

(Brice Dudout, with a Claude agent, issue #4628): the 16 cipher words of the two tests on 541 f. 48r, copied from the scan before any file of this folder was opened. Of 69 letters, 61 are the same, seven were left between two values (o or t, a or b) and one differed (V in FRVCHBAR); on a second look all eight go to the reading given here. No key value changes. The b can have a loop that crosses its stem, and the p a crossbar on its descender. The other pages were not checked. No person has looked at the image, and both readings were made with Claude.

## Remaining gaps

- 541 f. 56ar, a group of other signs before the heading - blocker: no-key-material
- 541 f. 48r, a faint word above the first heading - blocker: illegible
- 556 f. 71r, four small signs above an inked word (the other copies have arsenic there) - blocker: illegible
- 755 f. 6r, a short word and a lone S; f. 6v, the first word - blocker: illegible

## Escalation

- [x] siblings: the three books read each other; Cod. Pal. germ. 616, another book of Übermann's, was paged through by the contributor (28 Dec 2026): no cipher, four parallel recipes in clear; no cipher seen in 556 ff. 1r-61v and Cod. Pal. germ. 609 either
- [x] clear-pages: f. 49v and the parallel recipes
- [x] known-keys: not needed
- [x] print: the two Heidelberg catalogues
- [x] key-rebuild: 23 signs, all in use
- [x] retry: each cipher page read at least twice by the contributor

## Provenance and licence

Transcription, key, reading and translation: Tarruck Wheeler with Claude Opus 5.6, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3592. This does not cover the library's images (Public Domain Mark 1.0); none are in this folder. No person who reads 16th century hands has checked it.
