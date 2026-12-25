# Nine minutes and three incomplete ones of the Bavarian legation in Vienna, 1720 (BayHStA, Gesandtschaft Wien 139): the code of 1718 tested and still in use, read in part

Status: **read in part.** The minutes of 1720 use the code of [torring1718](../torring1718/NOTES.md), not that of 1721. The key was frozen before the tests and none of its values comes from this volume. Four complete minutes reach 95% of all their words (6 January, 24 July, 26 September, 2 October); the other pieces do not, or are not complete. All are given in [French](decryption/reading_fr.md) and [English](decryption/reading_en.md).

**One of the tests failed, on two of the pieces.** Test 9, set before the copies were made, did not pass on the undated fragment and the minute of 6 January taken together. They are read with the same key and stand here with that failure beside them.

Contributed by Brice Dudout, with Claude agents. No person has checked the readings against the images.

## Counts

One word = the numbers written for one word. Shares are cut after three decimals, not rounded.

| Piece | Words | Sure, glossed values only | Sure, with the sheet in The Hague | Sure or probable, persons left out | **Sure or probable, all words, 750 and 728 open** | The same, 750 and 728 named from the context | State |
|---|---|---|---|---|---|---|---|
| 6 January 1720, to de Wilhelm | 94 | 59 of 86 (0.686) | 70 of 86 (0.813) | 86 of 86 (1.000) | 91 of 94 (0.968) | 92 of 94 (0.978) | read (see test 9) |
| 17 January 1720, to the Elector | 154 | 78 of 122 (0.639) | 86 of 122 (0.704) | 118 of 122 (0.967) | 131 of 154 (0.850) | 139 of 154 (0.902) | in part |
| 21 February 1720, to de Wilhelm | 191 | 113 of 178 (0.634) | 132 of 178 (0.741) | 172 of 178 (0.966) | 180 of 191 (0.942) | 180 of 191 (0.942) | in part |
| 24 February 1720, to de Wilhelm | 194 | 101 of 169 (0.597) | 123 of 169 (0.727) | 165 of 169 (0.976) | 178 of 194 (0.917) | 178 of 194 (0.917) | in part |
| 21 July 1720, to the Elector | 690 | 413 of 637 (0.648) | 495 of 637 (0.777) | 619 of 637 (0.971) | 646 of 690 (0.936) | 658 of 690 (0.953) | in part |
| 24 July 1720, to the Elector | 512 | 290 of 448 (0.647) | 347 of 448 (0.774) | 432 of 448 (0.964) | 491 of 512 (0.958) | 493 of 512 (0.962) | read |
| 3 August 1720, to de Wilhelm | 514 | 321 of 484 (0.663) | 405 of 484 (0.836) | 471 of 484 (0.973) | 481 of 514 (0.935) | 489 of 514 (0.951) | in part |
| 11 September 1720, view 361 only, to de Wilhelm | 39 | 25 of 38 (0.657) | 29 of 38 (0.763) | 36 of 38 (0.947) | 36 of 39 (0.923) | 36 of 39 (0.923) | in part |
| 15 September 1720, to de Wilhelm, end wanting | 378 | 198 of 348 (0.568) | 238 of 348 (0.683) | 346 of 348 (0.994) | 371 of 378 (0.981) | 372 of 378 (0.984) | in part |
| 26 September 1720, to de Wilhelm | 313 | 186 of 295 (0.630) | 228 of 295 (0.772) | 293 of 295 (0.993) | 305 of 313 (0.974) | 308 of 313 (0.984) | read |
| 2 October 1720, to de Wilhelm | 226 | 141 of 214 (0.658) | 174 of 214 (0.813) | 212 of 214 (0.990) | 217 of 226 (0.960) | 217 of 226 (0.960) | read |
| Fragment without its beginning, 1720, undated | 255 | 148 of 192 (0.770) | 163 of 192 (0.848) | 190 of 192 (0.989) | 217 of 255 (0.850) | 223 of 255 (0.874) | in part (see test 9) |

All pieces together: 3344 of 3560 words (0.939); 3385 (0.950) with the two names from the context.

The first three share columns leave persons out; the state follows the column in bold. **21 July is therefore "read in part"**: 0.953 with two names taken from the context, 0.936 without. 3 August is in the same case (0.951 and 0.935).

*Sure*: both blind copies have every number of the word and every value is fixed. *Probable*: one copy differs, or both do, and the agent that knew the key settled the number on the image; or a value is deduced; or a small stroke shortens a word. *Restored*: a slip of the writer or a missing letter; not counted as read. A person counts as "named" when a gloss, a clear document or, for some, the context gives the name (see Persons). `verification/COMPTES-2.txt` gives the counts and lists every word with a number that neither copy has.

## Tests

Protocols and copies were hashed before each run (local hashes only). Nobody outside this machine can check the order of events.

| Test | Result | Best control | Bar set before | Outcome |
|---|---|---|---|---|
| 1. Key of 1718, seven pages (views 031, 073, 271, 361) | 360 of 451 numbers covered, 222 joints, score -2.164 | -2.681 (400 shuffled keys) | 60 joints, above every control | passed |
| 6. Same key, 14 other pages | 338 of 433 covered, 195 joints, score -2.231 | -2.690 | same | passed |
| 5. Faint pencil glosses of the time, views 047-049 and 317-320 | agreement in letters 0.801 | 0.272 (200 shuffled keys) | 0.85 and 0.30 above | **failed** |
| J21. Same key, minute of 21 July, 15 pages (view 271 left out, used in test 1) | 648 of 817 covered, 427 joints, score -2.477 | -2.691 | same | passed |
| J24. Same key, minute of 24 July, 14 pages | 532 of 690 covered, 325 joints, score -2.188 | -2.743 | same | passed |
| 7. Same key, 32 pages: 3 August, 15 and 26 September, 2 October | 1575 of 1974 covered, 1028 joints, score -2.285 | -2.779 | same | passed |
| 9. Same key, 16 pages: undated fragment (views 339-345) and 6 January (views 051-052) | 388 of 506 covered, 240 joints, score -2.802 | -2.558 | same | **failed** |
| 3 and 4. Table of 1721 on Wien 140 (glosses of view 073; view 271 without gloss) | 31 of 33; score -2.296 | 3; -2.558 | 30 places and 0.80; as test 1 | passed |

The score is the mean log probability of letter triples that lie across two neighbouring numbers, against printed French texts.

**Test 9 failed and is kept as a failure.** The score of the 16 pages is below the best shuffled key. Two documents are concerned: the fragment without its beginning (views 339 left to 345 right; alone -2.918 against -2.508) and the minute of 6 January (views 051 right to 052 right; alone -2.490 against -2.560; no bar was set for the documents alone). After the fact we saw that the name Cadogan, spelled 114.197.279.414 again and again, weighs heavily in these short pages; without it the 16 pages give -2.221 against -2.698. That is an explanation found afterwards. It does not replace the test. The protocol made the reading depend on test 7, which had passed, so both documents were read.

Test 8 had no bar: with the values deduced in January and February added to the key, the 32 pages stand above the controls (-2.322 against -2.764) and the 16 pages do not (-2.775 against -2.601).

**Second reading of the autumn pieces and of 6 January.** Three agents that had not seen our reading put the words together from the copies, the key and the sheet: 1529 of 1598 enciphered words the same (0.956), persons left out; 1533 (0.959) after the correction of 568 below. This tests how the words were put together, not the key or the copies.

**The gloss test failed its bar and is not claimed.** Its first run also measured nothing: the second copyist had written the pages in the opposite order and the program did not put them back, so it found 65 common numbers of 338 (kept in `MESURES.txt`). It was run again with the page order repaired and nothing else changed: 336 common numbers, 0.801. Many misses are pale syllables that both or one of the copyists misread (*font* for *tout*, *la* for *sa*), but the bar was fixed and stays.

**The table of 1721 is not the key here.** On the seven pages it covers 158 of 451 numbers, with a score of -2.989. It fits the two views of Wien 140 that were tested. So the change of table falls between 2 October 1720 (views 388-390) and July 1721.

**Independent check of the deduced values.** 31 values had been deduced here from the context and the alphabet. They were hashed before we opened the table that Andrew Beling published on 25 December 2026: a sheet of 1707 by d'Alonne in The Hague (Nationaal Archief 1.02.20 inv. 17, scan 94), on which he found that number = number of 1718 plus 27. 29 of our values have an entry there and **23 are the same** (best of 1,000 shuffled sheets: 1). See `verification/CONFRONTATION.tsv`. The sheet also gave 12 numbers that we could not fill, such as 185 *depuis*, 699 *huit*, 701 *dix*, 635 *troupes*.

At 900 pixels the numbers cannot be copied safely: 62 of 157 (0.394) equal to the settled text of view 073. Everything here was copied at 2,000 pixels.

## Corrections of the first version of this folder

Checked on the images.

- **568, not 569, in "Savoyards".** The last figure is the lying knot (8) with the small stroke hooked under it; a true 569 *sçavoir* stands at view 283 right and has a plain loop. Nearly all the blind copies have 569. It is 568 *Savoye* cut short, + *ar-d-s*, in every piece. The second readers, who had 569 *sçavoir* before them at ten places, wrote "Savoyards" and never "Sçavoyards".
- **368 is *lord*, not *par*** (*mi-lord* Cadogan, five times). In "de la part de" of 21 February the image does have 368.603: a slip for 468.603. The word is now restored, [par]t, and no longer counted as read; the minute goes from 181 to 180 of 191.
- **403, not 409, in "la mort"** of 17 January: 403.531.603, *mo-r-t*. The minute of 6 January writes *mort* as 403.563. So 409 is *mouv(em)* and the value *mo* is dropped.
- The fragment of view 271 is replaced by the whole minute of 21 July. "recommenc[ent] par leur instances" becomes "recommenc[oient] leur instances": 468 is probably written for 448, twice.
- Of the 31 values deduced before the sheet was opened, 368 and 409 were wrong. Both were already counted among the six that differ from the sheet, so 23 of 29 stands.

## New values

`corpus/new_values.tsv` holds 25 values deduced from the context of the new pieces, all of grade D: probable at most, never sure in the first count. The agent that proposed them had already seen the sheet, so their agreement with it proves nothing. `added_values.tsv` lists every value used that is not glossed in torring1718, with its basis.

## How the writers used the code

- A small stroke under a number means: take the value without its ending. 626 with stroke is *tou* in *tourna*, 136 *che* in *achevé*, 647 after a stroked 499 gives *pou-vant*. It also stands at places where nothing seems to be cut.
- A lying knot is the figure 8, as in the letters of 1718.
- Dots under a struck number restore it.

## Persons

Names come from torring1718, from [Beling's list](https://github.com/dbourdeau/cyphersolver/pull/3983) or from these minutes. The sheet in The Hague does not serve above 722.

**Left open everywhere, because only the context gives the name:**

- 750, the King of England: a match "that could give umbrage to 750 and to the English nation" (21 July); his letters to the Emperor and his orders to English ministers. The context is strong, but no gloss or clear text gives the name. 750 and 728 stand at 41 places.
- 728, the archduchess whose marriage is negotiated: to the prince of Piedmont or to the Electoral Prince. Which archduchess is not said.
- 788, a sum or a coin, after *cent* and *cent mille*; ducats is a guess.

Named: 723 the Emperor (gloss), 725 the Empress Amalia, 761 Prince Eugene, 776 the Elector as addressee (clear reply of 1719), 735 the Electoral Prince (gloss), 765 Count Althan (worn gloss). From context, in agreement with earlier work: 742, the Duke of Savoy, and 733, the Elector. From context here: 724, the dowager Empress Eleonore: the minute of 17 January speaks in clear of the Empress in convulsions, right after "the illness of 724".

Open, with a lead only: 726, the reigning Empress; 730, the Regent of France; 755, the King of Prussia; 756, whose minister is Baron Siking; 757, the King of Poland; 773, the Austrian Netherlands; 791, an English minister in Vienna; 794 and 800, envoys of Savoy; 796, a minister of the Emperor who has to do with religion. 734 is glossed as the Electress elsewhere, which does not fit "the 734 ministers" of 2 October. Without a lead: 736, 749, 770, 771, 772, 777, 789, 795, 797, 801.

## What it says

Reported by the writer, not established by us. The legation wants a marriage for the Electoral Prince and works against a Savoyard match. In January, by a letter of Stanhope, Craggs told the ambassador of Savoy that his King had ordered his minister in Vienna to oppose the marriage of the prince of Piedmont. In February the envoy prepares "the great attack", an audience to hand over the Elector's letter; the Empress Amalia has put her foot out of joint; Count Althan promises support for the first time; 796 advises waiting. In July the Savoyards court "the mistress" to reach Althan; the envoy sets 772 to forestall them and talks of a hundred thousand florins; Cadogan says he will ask the Emperor for the formal exclusion of the Savoyards; Althan receives the envoy well and promises to speak. In August the envoy advises money rather than reason of state, opens the letters that 800 sends to the ambassador of Savoy in Paris, and offers a hundred 788 for his cipher. In September Count Stella is dying and another go-between is wanted; the envoy puts off his journey to Bavaria because of rumours about the Savoyards. In October he suspects that 800 works on Althan through the abbé Valenti. The undated fragment tells how 796 sent the English ministers an answer on religion that went against the one the conference had agreed. On 6 January a courier from England has arrived and Cadogan is expected.

## Transcription doubts

- 21 and 24 July: both copies agree and the reading departs from them, on the image, at 776 (copies: 446), 151 (157), 801, 385 and 376 (336). A new reader should begin with these. Checked: image.
- 21 July, 47 before *laquelle*, 572 after *telle*, 127.23.619; 24 July, 177.354, 69.119.436, 139.23.619, 318 for *ne*: not read or restored. Checked: image.
- 24 July, "vor ein gar gutes Omen" and some additions between the lines (view 285 right), in clear: not certain. Checked: image.
- 3 August, 723 as the thing 730 wants to buy: probably a slip for 773; left open. Checked: image.
- 3 August, 261, 367, 247 and 338.565: not read. 15 September, "at the end of this moment": so written, perhaps for *mois*. 2 October, 673 after *l'archimandritat*: not read. Checked: image.
- 26 September: both copies have the date 26, and the letter answers one of the 24th. An earlier version of these notes left 20 or 26 open.
- `verification/autumn/corrections.txt` lists every number changed from copy A in the autumn pieces and 6 January. For "Savoyards" the changes of 569 to 568 came later.
- 17 January, 797.206 (views 030 right and 031 left): not read. Checked: image. Perhaps a slip for *en veue de*.
- 17 January, 367: read *Lon[dres]* from the sense and the alphabet; no value on the sheet. Checked: image.
- 21 February, 349.631.387.392: 349 is *juge*; *ex* is 249. Taken as a slip. Checked: image.
- 21 February, 293 in "s'[est]imera", 466 for 566 *sa*, 511 for 501 in *preceder*: taken as slips. Checked: image.
- 24 February, 669 (*votre* or *vouloir*) for 699 *huit*, and 692 for 662 in *devoit*: taken as slips. Checked: image.
- 24 February, 217.524: *en* and perhaps *qu'en*; not read. Checked: image.
- One copyist (15 September, copy A) did not read the copy over as asked; others did so in part.
- Copy A of views 029-031 and 067-069 wrote many lying knots as 0 against the instruction. Those words are counted as probable at most.

## Remaining gaps

- Persons left open (list above), 750 and 728 first: a gloss or a clear text is needed - blocker: workable; the volume has several hundred views.
- The beginning of the undated fragment, before view 339, and the end of the minute of 15 September, after view 383 - blocker: workable; the views have to be found.
- The rest of the minute of 11 September (views 361-362) and the minute of 13 January (033-036) - blocker: workable; images at 2,000 pixels are at hand.
- Test 9: a new test of the fragment and of 6 January on other grounds than letter triples - blocker: workable.
- De Wilhelm's letters with pencil glosses (047-051, 317-321): copied, not read here - blocker: workable; a larger image of the pencil would help.

## Prior art (25 December 2026)

Searched: this repository, its leads and catalogue, pull requests and issues. Nothing on Wien 139. The code itself is known: torring1718 (rebuilt from glosses, Brice Dudout, 2026) and the sheet of 1707 in The Hague (found and described by Karl de Leeuw; copied and matched by Andrew Beling, pull request 3983, open on this date). **Not searched:** DECODE, printed studies. The search was not repeated for the pieces added later the same day.

## Source and credits

Bayerisches Hauptstaatsarchiv, München, Gesandtschaft Wien 139, https://www.gda.bayern.de/mets/bca254ad-395f-45ee-b6fc-4141131501f9 . No image is copied here.

The clerks of 1718-1722 who wrote the decipherments from which the key was learned; Abel Tasien d'Alonne (sheet of 1707); Karl de Leeuw; Andrew Beling (sheet copied, offset of 27, list of persons, pull request 3983); Brice Dudout (volume, key of 1718); Claude agents (copies, tests, reading).

## Limits

Copyists, second readers and the agent that settled disagreements are all Claude agents. That last agent, the coordinator, knew the key and was not blind; for 21 and 24 July nobody made a second reading. Hashes are local, with no outside time stamp.

## Files

`transcription/minutes.txt`; `decryption/`; `corpus/new_values.tsv`; `added_values.tsv`; `verification/`:

- top level and `copies/`: the first lot (17 January, 21 and 24 February, views 271 and 361, glosses). `COMPTES.txt` and `tools/minutes.py` are the first version, kept as hashed; `COMPTES-2.txt` and `tools/minutes-2.py` replace them.
- `july/` and `autumn/`: protocols, hashes, results and blind copies of the two later lots; `autumn/second-reading/`; `tools/compare-second-reading.py`.

The hash lists also name files that are not here: the readings and counts of each lot before they were put together, the July version of `minutes.py`, the French corpus of the test, and two short notes to the copyists, left out because they name a private folder (they also say that the lying knot is to be copied as w). In `autumn/GEL-A0.txt` such a path was shortened; the hash is as made. The programs also need `key.tsv` of torring1718 and the sheet of pull request 3983 (`targets/dalonne1712keys/tables/scan094.tsv`): `python verification/tools/minutes-2.py <sheet>`.
