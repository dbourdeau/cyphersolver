# Check against the glossed copy on image 50

shimakaze-maker (issue #2048, with Codex) found that image 50 of volume I/9/25 carries the same groups as image 53, with the chancery decipherer's Swedish written above them. Daniel Bourdeau checked the pairing on the scans on 13 December 2026. The base key of this folder comes from a different dispatch, of 15/26 January 1740 (volume I/9/21, PR #379). Our key reading of image 53 was frozen on 12 December, before the pairing was known. The gloss on image 50 is therefore an outside test of that reading, and it supplies the groups we left open.

[Image 50](https://sok.riksarkivet.se/bildvisning/R0003628_00050) · [Gloss transcription](gloss_50.txt) · [Every group compared](out/per_group.tsv) · [The 59 groups that do not match letter for letter, classified](differences.tsv)

## Result

| Of the 405 cipher groups on image 53 | Groups |
| --- | ---: |
| Our value equals the gloss letter for letter | 346 |
| Same word in a different spelling (*att*/*at*, *slafwer*/*slafwar*, *desse*/*dessa*, *luppen*/*lupen* …) | 23 |
| Same word, but the gloss is written out of the cipher order or expands an abbreviation mark | 6 |
| Conflicts with the base key | 4 |
| Our image 53 digit questioned by the image 50 copy | 2 |
| Unread on image 53, value now given by the gloss | 23 |
| No gloss (1839 after *H.*, beyond the end of the image 50 copy) | 1 |

Of the 381 groups we had values for, 375 give the same word as the contemporary decipherment (98.4%). `python3 -IB gloss50/compare.py . gloss50/gloss_50.txt gloss50/out` (from `addendum_image53`) aligns the joined values with the gloss letter by letter and rewrites `out/`. The letter ratio is 0.904. The classification in `differences.tsv` is by hand and gives the reason for each group.

**Conflicts.** 1240 is *wa* in the base key but stands for *ä* in both occurrences of *ägare* here. 1882 is *om* in *igenom*, which agrees, but the gloss *Ministeren icke* puts *n* there in one place. 1659 is *git* in *antagit*, which agrees, but the gloss reads *något* where the key gives *nagit*. These may be homophones or slips of the encipherer; they are recorded, not corrected.

**Image checks.** At R06 group 1, image 53 reads **1603**, not the 1608 of both frozen transcriptions: its last digit has the same form as the 3 of 1263 next to it, and image 50 also has 1603. At R12 group 4, image 53 shows 1364 with a cramped third digit, where image 50 has 1354 under the gloss *lefwa* (1354 = *le*, as in *alle*). The frozen files are unchanged.

**Values from the gloss** for groups the key left open: 1026 *H.*, 1047 *bre*, 1086 *slaf*, 1105 *schna*, 1278 *fly*, 1283 *lu*, 1383 *i* (or *ni*), 1418 *gar*, 1427 *ry*, 1438 *w*, 1681 *freds*, 1694 *jd* (in *röjde*), 1727 *ap*, 1837 *Petersbourg*, 1866 *ne*, 1887 *if*. Four agree with the later witnesses compared above (1283 *lu*, 1427 *ry*, 1727 *ap*, 1837 *Petersbourg*). 1694 *jd* differs from Kvant's *rels*, and 1418 *gar* from Kvant's *ger*. The gloss also settles three readings in the edition above: *utur wägen röjde* (not *wagonrörelse*), *ägare*, and the raised 1825 as the missing *at* in *giöra til at förekomma*.

The dispatch of 29 January / 9 February 1740 is thus read in full from its contemporary decipherment, apart from 1839. The gloss was transcribed once, by Claude Opus 5.5, from the 5122-pixel image, with close-ups of the doubtful words; a second reader has not checked it.
