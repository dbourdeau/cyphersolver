# Three minutes of the Bavarian legation in Vienna, 1720 (BayHStA, Gesandtschaft Wien 139): the code of 1718 tested and still in use, read in part

Status: **read in part.** The minutes of 1720 use the code of [torring1718](../torring1718/NOTES.md), not that of 1721. The key was frozen before the test and none of its values comes from this volume. Three complete minutes and two fragments are given in [French](decryption/reading_fr.md) and [English](decryption/reading_en.md).

Contributed by Brice Dudout, with Claude agents. No person has checked the readings against the images.

## Counts

One word = the numbers written for one word. Shares are cut after three decimals, not rounded.

| Piece | Words | Sure, glossed values only | Sure, with the sheet in The Hague | Sure or probable, persons left out | Sure or probable, all words, persons named |
|---|---|---|---|---|---|
| 17 January 1720, to the Elector | 154 | 78 of 122 (0.639) | 86 of 122 (0.704) | 118 of 122 (0.967) | 131 of 154 (0.850) |
| 21 February 1720, to de Wilhelm | 191 | 113 of 178 (0.634) | 132 of 178 (0.741) | 173 of 178 (0.971) | 181 of 191 (0.947) |
| 24 February 1720, to de Wilhelm | 194 | 101 of 169 (0.597) | 123 of 169 (0.727) | 165 of 169 (0.976) | 178 of 194 (0.917) |
| Fragment, view 271 (21 July 1720) | 103 | 64 of 100 (0.640) | 75 of 100 (0.750) | 97 of 100 (0.970) | 99 of 103 (0.961) |
| Fragment, view 361 | 39 | 25 of 38 (0.657) | 29 of 38 (0.763) | 36 of 38 (0.947) | 36 of 39 (0.923) |

*Sure*: both blind copies have every number of the word and every value is fixed. *Probable*: one copy differs and the agent that knew the key settled the number on the image, or a value is deduced, or a small stroke shortens a word. *Restored*: a slip of the writer or a missing letter. A person counts as "named" when a gloss, a clear document or the context gives the name; many of these rest on context alone. No complete minute reaches 95% of all its words, so none is called read. View 271 does, but it is a fragment.

## Tests

Protocols and copies were hashed before each run (local hashes only). Nobody outside this machine can check the order of events.

| Test | Result | Best control | Bar set before | Outcome |
|---|---|---|---|---|
| 1. Key of 1718, seven pages (views 031, 073, 271, 361) | 360 of 451 numbers covered, 222 joints, score -2.164 | -2.681 (400 shuffled keys) | 60 joints, above every control | passed |
| 6. Same key, 14 other pages | 338 of 433 covered, 195 joints, score -2.231 | -2.690 | same | passed |
| 5. Faint pencil glosses of the time, views 047-049 and 317-320 | agreement in letters 0.801 | 0.272 (200 shuffled keys) | 0.85 and 0.30 above | **failed** |
| 3 and 4. Table of 1721 on Wien 140 (glosses of view 073; view 271 without gloss) | 31 of 33; score -2.296 | 3; -2.558 | 30 places and 0.80; as test 1 | passed |

The score is the mean log probability of letter triples that lie across two neighbouring numbers, against printed French texts.

**The gloss test failed its bar and is not claimed.** Its first run also measured nothing: the second copyist had written the pages in the opposite order and the program did not put them back, so it found 65 common numbers of 338 (kept in `MESURES.txt`). It was run again with the page order repaired and nothing else changed: 336 common numbers, 0.801. Many misses are pale syllables that both or one of the copyists misread (*font* for *tout*, *la* for *sa*), but the bar was fixed and stays.

**The table of 1721 is not the key here.** On the seven pages it covers 158 of 451 numbers, with a score of -2.989. It fits the two views of Wien 140 that were tested. So the change of table falls between 11 September 1720 (view 361) and July 1721.

**Independent check of the deduced values.** 31 values had been deduced here from the context and the alphabet. They were hashed before we opened the table that Andrew Beling published on 25 December 2026: a sheet of 1707 by d'Alonne in The Hague (Nationaal Archief 1.02.20 inv. 17, scan 94), on which he found that number = number of 1718 plus 27. 29 of our values have an entry there and **23 are the same** (best of 1,000 shuffled sheets: 1). See `verification/CONFRONTATION.tsv`. The sheet also gave 12 numbers that we could not fill, such as 185 *depuis*, 699 *huit*, 701 *dix*, 635 *troupes*.

At 900 pixels the numbers cannot be copied safely: 62 of 157 (0.394) equal to the settled text of view 073. Everything here was copied at 2,000 pixels.

## How the writers used the code

- A small stroke under a number means: take the value without its ending. 626 with stroke is *tou* in *tourna*, 136 *che* in *achevé*, 647 after a stroked 499 gives *pou-vant*. It also stands at places where nothing seems to be cut.
- A lying knot is the figure 8, as in the letters of 1718.
- Dots under a struck number restore it.

## Persons

Names come from torring1718, from [Beling's list](https://github.com/dbourdeau/cyphersolver/pull/3983) or from these minutes. New proposals, from context only:

- 724, the dowager Empress Eleonore: the minute of 17 January speaks in clear of the Empress in convulsions, right after "the illness of 724".
- 733, the Elector: he orders the letter to be handed over and it is his request that is supported. This agrees with the proposal in torring1718 and with Beling.
- 726, the reigning Empress; 750, the King of England; 791, his minister in Vienna; 794, the envoy of Savoy; 796, a minister of the Emperor. Left open in the text and in the counts, as are 728, 736, 749, 772, 777, 789 and 797.

## What it says

Reported by the writer, not established by us. The legation wants a marriage for the Electoral Prince and works against a Savoyard match. In January, by a letter of Stanhope, Craggs told the ambassador of Savoy that his King had ordered his minister in Vienna to oppose the marriage of the prince of Piedmont. In February the envoy prepares "the great attack", an audience to hand over the Elector's letter; the Empress Amalia has put her foot out of joint; Count Althan promises support for the first time; 796 advises waiting. In the fragment of July the Savoyards court "the mistress" to reach Althan, and the envoy sets 772 to forestall them.

## Transcription doubts

- 17 January, 797.206 (views 030 right and 031 left): not read. Checked: image. Perhaps a slip for *en veue de*.
- 17 January, 367: read *Lon[dres]* from the sense and the alphabet; no value on the sheet. Checked: image.
- 21 February, 349.631.387.392: 349 is *juge*; *ex* is 249. Taken as a slip. Checked: image.
- 21 February, 293 in "s'[est]imera", 466 for 566 *sa*, 511 for 501 in *preceder*: taken as slips. Checked: image.
- 24 February, 669 (*votre* or *vouloir*) for 699 *huit*, and 692 for 662 in *devoit*: taken as slips. Checked: image.
- 24 February, 217.524: *en* and perhaps *qu'en*; not read. Checked: image.
- Copy A of views 029-031 and 067-069 wrote many lying knots as 0 against the instruction. Those words are counted as probable at most.

## Remaining gaps

- 728, 736, 749, 772, 777, 789, 791, 794, 796, 797 and other persons - blocker: workable; the volume has several hundred views, of which 86 were at hand at 2,000 pixels when this was written.
- The rest of the minute of 21 July (views 270 right to 278 right) and other minutes seen but not copied: 13 January (033-036), 24 July (279-286), 3 August (346-352), 11 September (361-362), 15, 20 (or 26) September (379-387) and 2 October (388-390) - blocker: workable; images at 2,000 pixels are at hand.
- De Wilhelm's letters with pencil glosses (047-051, 317-321): copied, not read here - blocker: workable; a larger image of the pencil would help.

## Prior art (25 December 2026)

Searched: this repository, its leads and catalogue, pull requests and issues. Nothing on Wien 139. The code itself is known: torring1718 (rebuilt from glosses, Brice Dudout, 2026) and the sheet of 1707 in The Hague (found and described by Karl de Leeuw; copied and matched by Andrew Beling, pull request 3983, open on this date). **Not searched:** DECODE, printed studies.

## Source and credits

Bayerisches Hauptstaatsarchiv, München, Gesandtschaft Wien 139, https://www.gda.bayern.de/mets/bca254ad-395f-45ee-b6fc-4141131501f9 . No image is copied here.

The clerks of 1718-1722 who wrote the decipherments from which the key was learned; Abel Tasien d'Alonne (sheet of 1707); Karl de Leeuw; Andrew Beling (sheet copied, offset of 27, list of persons); Brice Dudout (volume, key of 1718); Claude agents (copies, tests, reading).

## Files

`transcription/minutes.txt`; `decryption/`; `added_values.tsv` (every value used that is not glossed in torring1718, with the sheet's value); `verification/` (protocols, hashes, blind copies, results, programs). The programs also need `key.tsv` of torring1718, the sheet of pull request 3983 and the French corpus of the test; paths inside them are those of the working folder.
