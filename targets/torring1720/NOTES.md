# Twenty minutes, thirteen incomplete ones and nine small pieces of the Bavarian legation in Vienna, 1720 (BayHStA, Gesandtschaft Wien 139): the code of 1718 tested and still in use, read in part

Status: in progress; **read in part.** The minutes of 1720 use the code of [torring1718](../torring1718/NOTES.md), not that of 1721. The key was frozen before the tests and none of its values comes from this volume. **Counted by the rule of this repository, where a probable word is a hole, 6354 of 8112 words are sure (0.783)**, 6035 (0.743) before 1 January 2027; 27 of the 34 pieces reach 75%, seven do not, and the minute of 12 June is not read, so the whole stays read in part. Two blind copies alone give 6068 (0.748), just under 75%: the third copy of the next section carries the figure over it. With probable words counted as well, the share is 0.929, and six complete minutes pass 95% (28 February, 6 and 9 March, 24 July, 26 September, 2 October). All is given in [French](decryption/reading_fr.md) and [English](decryption/reading_en.md).

**Three tests of the key failed, and one piece stands below its controls.** Test 9 failed on views 339-345 and the minute of 6 January; test 10 failed on views 335-338, the head of the same minute of 3 August to the Elector; the test on the minute of 12 June failed, so that minute is not claimed as read and is not counted. The April fragment (view 151), taken alone, scores below its shuffled keys, on 7 joints only. See Tests.

Contributed by Brice Dudout, with Claude agents. No person has checked the readings against the images.

**No page yet** (maintainers, 2 January 2027). The gaps are workable: more views of the same volume can be copied, and persons can still be named from clear letters. The folder of the key, torring1718, is open too. One page for the Bavarian legation, 1718 to 1720, is due when these folders close.

## Third blind copy and two names (1 January 2027)

Work of Andrew Beling with AI agents, on the folder of Brice Dudout, who solved these minutes. The key and the settled numbers are his and were not changed.

| Step | Sure words of 8112 | Share |
|---|---|---|
| Before | 6035 | 0.743 |
| 789 and 785 named from clear letters | 6068 | 0.748 |
| Third blind copy of 45 page sides, a number counting when two of three copies have it | **6354** | **0.783** |

- **Names.** 789 is Count Sinzendorf (27 places) and 785 Count Nesselrode (6): clear letters of June 1718 in Wien 130, read by Brice Dudout (torring1718, 31 December 2026).
- **Third copy.** The 45 page sides were chosen for yield: those with most words where just one of the two copies has the settled number. Three copyists (AI agents) had bands cut from the full-size images and the original instruction only, no key and no reading. The rule was written and hashed before any image was opened (`verification/third/FREEZE.md`, hash kept locally). It can only add words: with the third copies laid on the wrong pages it adds 26 to 33, with the right pages 286. Of 388 numbers on these sides that only one older copy had, the third copy confirms 373.
- **Independent AI check.** Another agent, without the reading or the change list, had 13 of the 45 sides copied a fourth time, drawn by seed. All 95 changed words on them are supported (183 numbers), and 347 of 350 unchanged ones; on the wrong pages 6 of 95. That copy is not in this folder. No person has compared the readings with the scans.
- **Left out of the count.** 750 as the King of England (57 places): a proposal only, see Persons. Old spellings of the sheet (*nostre, tems, costé*; 28 words): the freeze allowed them, but that would change the counting rule of this folder.
- `changes_2027-01-01.tsv` lists the 319 words whose status changed, with the copies that have each number.

`python3 verification/tools/minutes-2.py <sheet> -v --third` gives `verification/COMPTES-3.txt`; without `--third` the count with two copies. `verification/COMPTES-3-sure.txt` has the sure words of each piece. The tables below are those of the earlier count.

## Counts

One word = the numbers written for one word. Shares are cut after three decimals, not rounded. All dates are of 1720.

| Piece | Words | Sure, glossed values only | Sure, with the sheet in The Hague | Sure or probable | **All words, no name from the context alone** | All words, 750 and 728 open | All words, every name | State |
|---|---|---|---|---|---|---|---|---|
| Early January, beginning wanting | 55 | 0.479 | 0.583 | 0.958 | **50 (0.909)** | 50 (0.909) | 50 (0.909) | in part |
| 6 January, to de Wilhelm | 94 | 0.686 | 0.813 | 1.000 | **89 (0.946)** | 91 (0.968) | 92 (0.978) | in part, test 9 failed |
| 13 January, to the Elector, end wanting | 609 | 0.652 | 0.732 | 0.993 | **547 (0.898)** | 559 (0.917) | 571 (0.937) | in part |
| 17 January, to the Elector | 154 | 0.639 | 0.704 | 0.967 | **125 (0.811)** | 131 (0.850) | 139 (0.902) | in part |
| 3 February, to the Elector, end wanting | 62 | 0.736 | 0.842 | 0.982 | **59 (0.951)** | 59 (0.951) | 59 (0.951) | in part |
| 7 February, to de Wilhelm | 150 | 0.790 | 0.868 | 0.992 | **137 (0.913)** | 139 (0.926) | 141 (0.940) | in part |
| About 10 February, beginning wanting | 60 | 0.727 | 0.863 | 1.000 | **48 (0.800)** | 48 (0.800) | 49 (0.816) | in part |
| 21 February, to de Wilhelm | 191 | 0.634 | 0.741 | 0.966 | **176 (0.921)** | 180 (0.942) | 180 (0.942) | in part |
| 24 February, to de Wilhelm | 194 | 0.597 | 0.721 | 0.976 | **173 (0.891)** | 178 (0.917) | 178 (0.917) | in part |
| 28 February, to de Wilhelm | 83 | 0.671 | 0.821 | 0.986 | **79 (0.951)** | 81 (0.975) | 81 (0.975) | in part |
| 2 March, to the Elector | 163 | 0.604 | 0.697 | 0.985 | **151 (0.926)** | 151 (0.926) | 154 (0.944) | in part |
| 6 March, to de Wilhelm | 88 | 0.585 | 0.695 | 1.000 | **87 (0.988)** | 87 (0.988) | 87 (0.988) | in part |
| 9 March, to de Wilhelm | 73 | 0.514 | 0.600 | 0.971 | **70 (0.958)** | 71 (0.972) | 71 (0.972) | in part |
| March, after the 9th, beginning wanting | 110 | 0.620 | 0.720 | 0.970 | **98 (0.890)** | 98 (0.890) | 98 (0.890) | in part |
| April, beginning wanting | 30 | 0.611 | 0.722 | 1.000 | **26 (0.866)** | 26 (0.866) | 26 (0.866) | in part, below its controls alone |
| 8 May, to de Wilhelm | 140 | 0.688 | 0.816 | 1.000 | **132 (0.942)** | 135 (0.964) | 137 (0.978) | in part |
| 11 May, to de Wilhelm | 273 | 0.558 | 0.679 | 0.995 | **256 (0.937)** | 258 (0.945) | 262 (0.959) | in part |
| Middle of May, beginning wanting | 353 | 0.654 | 0.758 | 0.983 | **329 (0.932)** | 340 (0.963) | 345 (0.977) | in part |
| May, to the Elector, beginning wanting | 83 | 0.714 | 0.732 | 0.928 | **68 (0.819)** | 68 (0.819) | 68 (0.819) | in part |
| 8 June, to the Elector, end wanting | 239 | 0.728 | 0.794 | 0.979 | **231 (0.966)** | 231 (0.966) | 233 (0.974) | in part |
| 6 July, to the Elector | 207 | 0.626 | 0.701 | 0.959 | **193 (0.932)** | 193 (0.932) | 193 (0.932) | in part |
| 21 July, to the Elector | 690 | 0.648 | 0.777 | 0.971 | **648 (0.939)** | 648 (0.939) | 660 (0.956) | in part |
| 24 July, to the Elector | 512 | 0.647 | 0.774 | 0.968 | **493 (0.962)** | 493 (0.962) | 495 (0.966) | in part |
| 3 August, to de Wilhelm | 514 | 0.663 | 0.832 | 0.973 | **478 (0.929)** | 481 (0.935) | 489 (0.951) | in part |
| 3 August, to the Elector | 465 | 0.734 | 0.824 | 0.983 | **401 (0.862)** | 404 (0.868) | 424 (0.911) | in part, tests 9 and 10 failed |
| Summer, to the Elector, beginning wanting | 187 | 0.703 | 0.836 | 0.981 | **180 (0.962)** | 183 (0.978) | 184 (0.983) | in part |
| 21 August, to de Wilhelm | 649 | 0.662 | 0.799 | 0.972 | **613 (0.944)** | 616 (0.949) | 620 (0.955) | in part |
| 4 September, to de Wilhelm | 206 | 0.698 | 0.820 | 0.984 | **192 (0.932)** | 195 (0.946) | 195 (0.946) | in part |
| Late August or September, beginning wanting | 319 | 0.656 | 0.770 | 0.980 | **304 (0.952)** | 307 (0.962) | 307 (0.962) | in part |
| 11 September, view 361 only, to de Wilhelm | 39 | 0.657 | 0.763 | 0.947 | **36 (0.923)** | 36 (0.923) | 36 (0.923) | in part |
| 15 September, to de Wilhelm, end wanting | 378 | 0.568 | 0.678 | 0.994 | **365 (0.965)** | 374 (0.989) | 375 (0.992) | in part |
| 26 September, to de Wilhelm | 313 | 0.630 | 0.769 | 0.993 | **304 (0.971)** | 305 (0.974) | 308 (0.984) | in part |
| 2 October, to de Wilhelm | 226 | 0.658 | 0.808 | 0.990 | **217 (0.960)** | 217 (0.960) | 217 (0.960) | in part |
| Nine small pieces, June to 21 September | 203 | 0.661 | 0.811 | 0.961 | **185 (0.911)** | 194 (0.955) | 195 (0.960) | in part |

**The last three columns count probable words too. `profile.json` counts only the sure words and the persons named by a gloss or a document: 6035 of 8112 (0.743), between 0.581 and 0.834 for a piece (column "sure, with the sheet" of `COMPTES-2.txt`, plus those persons).**

Probable words included: 7540 of 8112 words (0.929) with no name from the context alone; 7627 (0.940) with 750 and 728 open; 7719 (0.951) with every name.

The first three share columns leave persons out. The last three count all words, with the persons that are named. In the first versions the state followed the column in bold; it now follows the sure words, so every piece is "in part". The names that rest on the context alone are 724, 727, 728, 733, 742, 750 and, until 1 January 2027, 785 (see Persons).

The rule is stricter than in the first two versions of this folder, which only left 750 and 728 open. **6 January is therefore now "read in part"** (0.946; 0.968 before). 8 May (0.942, 0.978 with every name), 11 May (0.937, 0.959), 21 July (0.939, 0.956), 3 August to de Wilhelm (0.929, 0.951) and 21 August (0.944, 0.955) pass 95% only with such names, and are read in part too.

*Sure*: both blind copies have every number of the word and every value is fixed. *Probable*: one copy differs, or both do, and the agent that knew the key settled the number on the image; or a value is only deduced; or a small stroke shortens a word. *Restored*: a slip of the writer or a missing letter; not counted as read. A person counts as "named" when a gloss, a clear document or the writer gives the name, or, in the last columns, the context. `verification/COMPTES-2.txt` gives the counts and lists every word with a number that neither copy has.

**522 words have a number that neither blind copy has** (561 numbers). The coordinator, who knew the key, read them on the image or took them from the sense. They are probable at most. The spring pieces hold 180 of them by their own list (`verification/spring/sans-appui.txt`); `COMPTES-2.txt` aligns the copies in another way and finds 198 there. The main cause is the lying knot (8): both copyists wrote 0 for it in part of the minute of 13 January (views 038-041) and 9 in that of 11 May. There the agreement of the two copies proves nothing, and no third copy was made. A person named in this way (728 copied as 720 or 729) still counts in the last two columns.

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
| P1. Same key, 15 spring pieces together, 13 January to mid May | 2261 of 2896 covered, 1345 joints, score -2.289 | -2.725 | same | passed |
| 12 June (views 212-215) | 170 of 209 covered, 112 joints, score -2.774 | -2.554 | same | **failed** |
| 8 June | 242 of 304 covered, 146 joints, score -2.248 | -2.586 | same | passed |
| 6 July | 201 of 272 covered, 109 joints, score -2.167 | -2.489 | same | passed |
| Summer fragment (views 295-297) | 208 of 266 covered, 139 joints, score -2.301 | -2.674 | same | passed |
| 21 August | 802 of 978 covered, 566 joints, score -2.324 | -2.756 | same | passed |
| 4 September | 228 of 279 covered, 152 joints, score -2.269 | -2.674 | same | passed |
| Fragment, views 373-377 | 417 of 486 covered, 300 joints, score -2.311 | -2.655 | same | passed |
| Small pieces, June to September | 230 of 300 covered, 149 joints, score -2.377 | -2.601 | same | passed |
| 10. Same key, 7 pages: head of 3 August to the Elector (views 335-338) | 230 of 295 covered, 144 joints, score -2.690 | -2.675 | same | **failed** |
| 3 and 4. Table of 1721 on Wien 140 (glosses of view 073; view 271 without gloss) | 31 of 33; score -2.296 | 3; -2.558 | 30 places and 0.80; as test 1 | passed |

The score is the mean log probability of letter triples that lie across two neighbouring numbers, against printed French texts.

**Test 9 failed and is kept as a failure.** The score of the 16 pages is below the best shuffled key. Two documents are concerned: the second part of the minute of 3 August to the Elector, then taken for a fragment (views 339 left to 345 right; alone -2.918 against -2.508) and the minute of 6 January (views 051 right to 052 right; alone -2.490 against -2.560; no bar was set for the documents alone). After the fact we saw that the name Cadogan, spelled 114.197.279.414 again and again, weighs heavily in these short pages; without it the 16 pages give -2.221 against -2.698. That is an explanation found afterwards. It does not replace the test. The protocol made the reading depend on test 7, which had passed, so both documents were read.

**Test 10 failed too, by a little.** It covers the seven new pages of the same minute (views 335 right to 338 right) and was not mixed with test 9, which was not run again. A second figure, planned beforehand but with no bar, leaves out the name Cadogan: -2.483 against -2.713. It points the same way as for test 9 and replaces neither test. No test has passed on the minute of 3 August to the Elector itself; its reading rests on the same key having passed test 7 on other pages.

**The test on 12 June failed.** The protocol said beforehand that a minute that fails is not announced as read. Without the name Cadogan, looked at afterwards, the figure is -2.297 against -2.592. That does not replace the test. A working reading is kept apart, outside all counts: [j12-outside-protocol_fr.md](verification/summer/j12-outside-protocol_fr.md).

**The spring pieces were tested together.** Figures for each piece were given without a bar. 13 January, 7 February, 2 March, 8 May, 11 May and the fragment of mid May have more than 60 joints and stand above their controls. The other nine have too few joints to conclude, among them 28 February and 6 and 9 March. Eight of the nine stand above their controls. **The ninth, the April fragment (view 151), is below them: -2.915 against -1.996, with 7 joints.** The key is not shown on that page by itself.

Test 8 had no bar: with the values deduced in January and February added to the key, the 32 pages stand above the controls (-2.322 against -2.764) and the 16 pages do not (-2.775 against -2.601).

**Second reading of the autumn pieces and of 6 January.** Three agents that had not seen our reading put the words together from the copies, the key and the sheet: 1529 of 1598 enciphered words the same (0.956), persons left out; 1533 (0.959) after the correction of 568 below. This tests how the words were put together, not the key or the copies.

**The gloss test failed its bar and is not claimed.** Its first run also measured nothing: the second copyist had written the pages in the opposite order and the program did not put them back, so it found 65 common numbers of 338 (kept in `MESURES.txt`). It was run again with the page order repaired and nothing else changed: 336 common numbers, 0.801. Many misses are pale syllables that both or one of the copyists misread (*font* for *tout*, *la* for *sa*), but the bar was fixed and stays.

**Another code in the same volume.** Views 374 right, 375 left and 377 right are written in another code. Three keys were tried (torring1718, torring1721, mirandola1723); none fits (best coverage 87 of 248, 28 joints or fewer). Not read; the copies are in `verification/summer/copies/AUT-*.txt`.

**Pencil glosses of views 219-220 and 316**, on letters of de Wilhelm, follow the key where they are legible (*de*, *tres*, *po-si-ti-f*, *ma-ri-a-ge*, *anglois*, *ennemi*, *secret*). Two differ: 214 (*em*) is glossed "n", and 199 (*donne*) is glossed "berg" in the name d'Aremberg. An observation, with no bar set.

**The table of 1721 is not the key here.** On the seven pages it covers 158 of 451 numbers, with a score of -2.989. It fits the two views of Wien 140 that were tested. So the change of table falls between 2 October 1720 (views 388-390) and July 1721.

**Independent check of the deduced values.** 31 values had been deduced here from the context and the alphabet. They were hashed before we opened the table that Andrew Beling published on 25 December 2026: a sheet of 1707 by d'Alonne in The Hague (Nationaal Archief 1.02.20 inv. 17, scan 94), on which he found that number = number of 1718 plus 27. 29 of our values have an entry there and **23 are the same** (best of 1,000 shuffled sheets: 1). See `verification/CONFRONTATION.tsv`. The sheet also gave 12 numbers that we could not fill, such as 185 *depuis*, 699 *huit*, 701 *dix*, 635 *troupes*.

At 900 pixels the numbers cannot be copied safely: 62 of 157 (0.394) equal to the settled text of view 073. Everything here was copied at 2,000 pixels.

## Corrections of the earlier versions of this folder

Second version to this one:

- **A word with a value that is only deduced is probable, not sure.** The program counted some such words as sure in the count with the sheet. Now 24 February has 122 sure words (123 before), 3 August to de Wilhelm 403 (405), 15 September 236 (238), 26 September 227 (228), 2 October 173 (174). The shares of all words do not change by this.
- **801 is Mikoch and 802 M. d'Albani.** The writer defines both numbers himself in the middle of May: "the return of Mikoch, whom we shall henceforth mark in our cipher 801" (view 181 left), "Mr d'Albani (whom we shall mark, if you please, in our cipher 802)" (view 184 left); seen on the image. This names 801 at five places that were open: 21 July (two), 15 September (three).
- **194.565 is *discour-s*.** 194 *discour* is deduced (grade D), so the word is probable. It stands twice on 24 July, where it was only restored before, and once each on 8 June, 6 July and 3 August (to the Elector).
- The undated fragment of views 339-345 is the second part of a minute whose head stands at views 335-338. The head bears the date and the address: 3 August, to the Elector, by estafette to Linz. The sheets are numbered 2 (337 right) and 3 (339 right), and the sentence runs on from 338 to 339. The minute is complete.
- 6 January goes from "read" to "read in part", by the stricter rule above.

First version to the second, checked on the images:

- **568, not 569, in "Savoyards".** The last figure is the lying knot (8) with the small stroke hooked under it; a true 569 *sçavoir* stands at view 283 right and has a plain loop. Nearly all the blind copies have 569. It is 568 *Savoye* cut short, + *ar-d-s*, in every piece. In the spring pieces and the head of 3 August to the Elector it was set to 568 in the same way; of these places only view 041 right was looked at again. The second readers, who had 569 *sçavoir* before them at ten places, wrote "Savoyards" and never "Sçavoyards".
- **368 is *lord*, not *par*** (*mi-lord* Cadogan, five times). In "de la part de" of 21 February the image does have 368.603: a slip for 468.603. The word is now restored, [par]t, and no longer counted as read; the minute goes from 181 to 180 of 191.
- **403, not 409, in "la mort"** of 17 January: 403.531.603, *mo-r-t*. The minute of 6 January writes *mort* as 403.563. So 409 is *mouv(em)* and the value *mo* is dropped.
- The fragment of view 271 is replaced by the whole minute of 21 July. "recommenc[ent] par leur instances" becomes "recommenc[oient] leur instances": 468 is probably written for 448, twice.
- Of the 31 values deduced before the sheet was opened, 368 and 409 were wrong. Both were already counted among the six that differ from the sheet, so 23 of 29 stands.

## New values

`corpus/new_values.tsv` holds 31 values deduced from the context of the pieces added after the first version, all of grade D: probable at most, never sure in the first count. The agents that proposed them had already seen the sheet, so their agreement with it proves nothing. Seven are new in this version (the 25 given before was a miscount for 24): 154 *conference* (found in two lots apart, in different passages), 194 *discour*, 269 *fois*, 593 *souhait*, 609 *temoi*, 671 *vrai*, and 140 *cl*, which had been taken from the sheet. `added_values.tsv` lists every value used that is not glossed in torring1718, with its basis.

## How the writers used the code

- A small stroke under a number means: take the value without its ending. 626 with stroke is *tou* in *tourna*, 136 *che* in *achevé*, 647 after a stroked 499 gives *pou-vant*. It also stands at places where nothing seems to be cut.
- A lying knot is the figure 8, as in the letters of 1718.
- Dots under a struck number restore it.

## Persons

Names come from torring1718, from [Beling's list](https://github.com/dbourdeau/cyphersolver/pull/3983) or from these minutes. The sheet in The Hague does not serve above 722.

**Named by a gloss, a clear document or the writer:** 722 the Pope (struck clear text of 1719); 723 the Emperor (gloss); 725 the Empress Amalia; 735 the Electoral Prince (gloss); 761 Prince Eugene; 764 Count Starhemberg; 765 Count Althan (worn gloss); 775 Munich (worn gloss); 776 the Elector as addressee; 784 Countess Prunner; **801 Mikoch and 802 M. d'Albani (defined by the writer, May 1720)**. The definition of 801 and 802 is applied to the later minutes; the minute of 8 June still spells *Mi-k-o-sch*.

**Named from the context alone, and left out of the column in bold:**

- 750, the King of England: a proposal. A match "that could give umbrage to 750 and to the English nation" (21 July); "sa majesté Britannique" in the sentence on the letter of 750 (view 034 left). Those words are themselves in cipher there (566.374, 109.312.604.414.425.522), so they are our decoding and not a clear text of the time. Left open in the readings and in the count.
- 728, the archduchess whose marriage is negotiated: 725 is "the mother of 728" (view 036 right). Left open in the readings. The minute of 3 August to the Elector calls her, or so it seems, the Emperor's niece. With the elder sister given to Saxony this points to Maria Amalia; the family facts are from general knowledge and were not looked up.
- 727, the elder archduchess: "was given to Saxony" (view 040 left), asked "for the Electoral Prince of Saxony" (view 186). With child in June 1720 (views 211, 217).
- 785, the bishop of Fünfkirchen, Count Nesselrode (named by clear letters since 1 January 2027, see above): his quarrel with the provost over the revenues of that bishopric (views 041-042). torring1718 had "M. de Nesselrot?" for the same number, less firm.
- 733, the Elector, and 742, the Duke of Savoy, in agreement with earlier work. At view 340 right 733 may be the addressee himself, to be read "Y. H. E.".
- 724, the dowager Empress Eleonore: the minute of 17 January speaks in clear of the Empress in convulsions, right after "the illness of 724".
- 788, a sum or a coin, after *cent* and *cent mille*; ducats is a guess. Never counted as read.

Open, with a lead only: 726, the reigning Empress; 730, the Regent of France; 752, a prince, perhaps at Cologne or Liège; 755, the King of Prussia; 756, whose minister is Baron Siking; 757, the King of Poland; 773, the Austrian Netherlands; 791, an English minister in Vienna; 794, the minister of Savoy who is recalled, and 800, his successor, perhaps the Solari of 7 February; 796, a minister of the Emperor who has to do with religion. 734 is glossed as the Electress elsewhere, which does not fit "the 734 ministers" of 2 October. Without a lead: 731, 736, 739, 749, 753, 770, 771, 772, 777, 780, 787, 789, 795, 797, 799. 814 is not a person.

## What it says

Reported by the writers, not established by us. The legation wants a marriage for the Electoral Prince and works against a Savoyard match. In January, by a letter of Stanhope, Craggs told the ambassador of Savoy that his King had ordered his minister in Vienna to oppose the marriage of the prince of Piedmont. In February the envoy prepares "the great attack", an audience to hand over the Elector's letter; the Empress Amalia has put her foot out of joint; Count Althan promises support for the first time; 796 advises waiting. In July the Savoyards court "the mistress" to reach Althan; the envoy sets 772 to forestall them and talks of a hundred thousand florins; Cadogan says he will ask the Emperor for the formal exclusion of the Savoyards; Althan receives the envoy well and promises to speak. In August the envoy advises money rather than reason of state, opens the letters that 800 sends to the ambassador of Savoy in Paris, and offers a hundred 788 for his cipher. In September Count Stella is dying and another go-between is wanted; the envoy puts off his journey to Bavaria because of rumours about the Savoyards. In October he suspects that 800 works on Althan through the abbé Valenti. The second part of the minute of 3 August to the Elector tells how 796 sent the English ministers an answer on religion that went against the one the conference had agreed. On 6 January a courier from England has arrived and Cadogan is expected.

Added in this version. **January to May:** on 13 January the letter of 750 to the Emperor has come, and 796 advises to wait until after the carnival; one learns how Nimbsch accused the envoy of a plot with 780 and Prince Eugene. The ministers promise support in February and March, and 794 is told that Savoy has nothing to hope. In May the envoy makes the acquaintance of Mikoch, who might be won by buying mirrors from his manufacture; M. d'Albani tells of Cardinal Salerno's part in the Saxon marriage and of the Emperor's demand of a hat for a Spanish Jesuit. **June to September:** the Empress Amalia receives the envoy and counsels patience; Prince Eugene refuses to speak first to the Emperor (6 July). On 3 August Cadogan repeats to the envoy what he told the Emperor against giving 728 to a prince of Savoy; the Emperor answers that he will never marry her to a prince who gives umbrage to 750 and the English nation. On 21 August two hundred thousand florins are wanted in Vienna to win Count Althan, Stella, 799 or Mikoch through the bankers Heldebrant, while the envoy's own creditors wait. Count Stella is said to have had fifty thousand florins from Savoy.

## Transcription doubts

- Spring pieces, weak readings: [Würzburg] (036 right), 128.206 (038 right), 780 (040 left), 410 and 81 (127-128), 41 (091 left), 163 (187 left), [Savoyards] (183 right). 725 at view 171 right is what stands there, but the sense asks for the Electoral Prince. Checked: image.
- Copy B of the spring lot lacks line 17 of view 184 left; two copyists read only part of their pages over.
- Dates of the fragments without a beginning are estimated from their place and content.
- 8 June: the figure of the date is the lying knot, 8; the copies have "1e" and "4e". Checked: image.
- Summer pieces, numbers to look at first because the reading departs from both copies: 657 *viens* and 735 (224 right), 287 (244 right), 580 (312 right), 654 (373 left), 742 and 554.501 (375 right), 410 (378 right). Checked: image.
- 21 August, 776 "has gone to take the waters": the title of the Elector does not fit in a letter to de Wilhelm; perhaps for 796. Left open.
- 3 August to the Elector, 387.197 (day of the audience, 335 right): not read. 572 is *secret* in the key, but the place asks for *si-l-ence*: probable at most. 23.723 in the margin of 338 left stands in neither copy. `verification/fragment/corrections.txt` lists the numbers changed. Checked: image.
- German phrases in clear at views 295 right and 296 right are not certain. Clear text comes from the copies and was not measured. Checked: image.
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
- Missing beginnings and ends: views 043-046, 053-054, 084, 093, 126, 150, 168 and 180 were not at hand for the spring pieces, nor those after 226, before 295 and before 373 for the summer pieces, nor the end of 15 September after view 383 - blocker: workable; the views have to be taken.
- The rest of the minute of 11 September (views 361-362) - blocker: workable; images at 2,000 pixels are at hand.
- 12 June, 6 January and 3 August to the Elector: a new test on other grounds than letter triples - blocker: workable.
- About 1,250 words that are probable: most because one blind copy differs - blocker: workable; a third copy of the page sides that have two.
- Views 374 right, 375 left and 377 right: another code - blocker: no-key-material.
- De Wilhelm's letters with pencil glosses (047-051, 317-321): copied, not read here - blocker: workable; a larger image of the pencil would help.

## Escalation

- [x] siblings: `torring1718`, `torring1721`, `torring1722`.
- [ ] clear-pages: de Wilhelm's letters with pencil glosses copied, not read; several hundred views of the volume not seen.
- [x] known-keys: the key of `torring1718` and the sheet of 1707 (`dalonne1712keys`) fit.
- [x] print: 26 Dec 2026. DECODE public search (Törring, Max Emanuel, Karl Albrecht, Gesandtschaft Wien, Alonne and others), Cryptiana (German page, Habsburg page, code index) and the AI register of HCPortal: nothing on these letters. In print the marriage talks are known in outline: the *Allgemeine Deutsche Biographie* article on Törring, and A. Philipp, *August der Starke und die pragmatische Sanktion* (1907), pp. 11-12. Neither quotes these letters. Not seen: Hüttl, *Max Emanuel* (1976); Braubach, *Prinz Eugen von Savoyen*; De Leeuw on the d'Alonne keys was used through `dalonne1712keys` only.
- [x] key-rebuild: 31 values from the context, probable at most; values of the sheet.
- [ ] retry: a third blind copy for the words that neither copy settles.

## Prior art (25 December 2026)

Searched: this repository, its leads and catalogue, pull requests and issues. Nothing on Wien 139. The code itself is known: torring1718 (rebuilt from glosses, Brice Dudout, 2026) and the sheet of 1707 in The Hague (found and described by Karl de Leeuw; copied and matched by Andrew Beling, pull request 3983, open on this date). **Not searched in the contributor's work, done on 26 Dec 2026 (see Escalation, print):** DECODE, printed studies. The search was not repeated for the pieces added on 25 and 26 December.

## Source and credits

Bayerisches Hauptstaatsarchiv, München, Gesandtschaft Wien 139, https://www.gda.bayern.de/mets/bca254ad-395f-45ee-b6fc-4141131501f9 . No image is copied here.

The clerks of 1718-1722 who wrote the decipherments from which the key was learned; Abel Tasien d'Alonne (sheet of 1707); Karl de Leeuw; Andrew Beling (sheet copied, offset of 27, list of persons, pull request 3983); Brice Dudout (volume, key of 1718); Claude agents (copies, tests, reading).

## Limits

Copyists, second readers and the agent that settled disagreements are all Claude agents. That last agent, the coordinator, knew the key and was not blind; only the autumn pieces and 6 January had a second reading. The spring and summer pieces, the head of 3 August to the Elector and 21 and 24 July had none. Hashes are local, with no outside time stamp. The programs that count the words were written or changed after the tests; `mesurer.py`, which runs the tests, was not changed.

## Files

`transcription/minutes.txt`; `decryption/`; `corpus/new_values.tsv`; `added_values.tsv`; `verification/`:

- top level and `copies/`: the first lot (17 January, 21 and 24 February, views 271 and 361, glosses). `COMPTES.txt` and `tools/minutes.py` are the first version, kept as hashed; `COMPTES-2.txt` and `tools/minutes-2.py` replace them and cover all pieces.
- `july/`, `autumn/`, `spring/`, `summer/`, `fragment/` (head of 3 August to the Elector): protocols, hashes, results and blind copies of the later lots; `autumn/second-reading/`; `tools/compare-second-reading.py`. In `summer/copies/` the files bear the letters of the protocol: J12 = 12 June, J09 = 8 June, L06 = 6 July, E95 = views 295-297, A21 = 21 August, S04 = 4 September, S73 = views 373-377, PET = small pieces, AUT = the other code, CLA = views 298-299, nearly all in clear and not taken into the reading. In `spring/` the letters stand in `assembler.py`.

The hash lists also name files that are not here: the readings and counts of each lot before they were put together, the copies by copyist or by piece from which the files here were joined, some programs, the French corpus of the test, and the short notes to the copyists, left out because they name a private folder (they also say that the lying knot is to be copied as w). In `autumn/GEL-A0.txt` such a path was shortened; the hash is as made. The programs also need `key.tsv` of torring1718 and the sheet of pull request 3983 (`targets/dalonne1712keys/tables/scan094.tsv`): `python verification/tools/minutes-2.py <sheet>`; with `--outside` it writes the working reading of 12 June.
