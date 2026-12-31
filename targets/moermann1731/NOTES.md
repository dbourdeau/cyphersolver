# Vienna, September 1731 (BayHStA, Gesandtschaft Wien 196/1): the small Bavarian code of 1719-1726 still in use; five drafts, a postscript and a leaf read in part with the published key

Status: in progress; read in part. No page yet. 1,066 numbers on 23 images, none with words written above them. The key already published in this repository for 1719-1726 fits: score -2.473 on 778 pairs of neighbouring numbers, against -3.464 for the best of 200 shuffled keys. 489 cipher words: 384 sure (0.785), 83 probable, 4 supplied, 18 open. This is a reading with a known key, not a broken cipher.

Contributed by Brice Dudout, with a Claude agent. No person has checked the copy against the images.

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, Gesandtschaft Wien 196/1, "Korrespondenz Mörmanns mit Kurfürst Karl Albrecht: September 1731", 188 images, https://www.gda.bayern.de/mets/5f4df246-1266-427f-a89a-e8378ecafd43. Drafts of the Bavarian envoy in Vienna, Franz Hannibal von Mörmann, to the Elector, in German, numbers mixed with clear text.

| Images | Date | Images with cipher |
|---|---|---|
| 129 right-133 left | 8 September 1731 | 130, 132 |
| 133 right-147 left | 12 September 1731 | 137, 139, 144, 145, 146, 147 (two numbers in the margin) |
| 147 right-148 right | postscript, bound after the draft of 12 September | 148 |
| 149 right-152 left | 15 September 1731 (day read with doubt) | 149, 150, 151 |
| 153 right-157 right | 19 September 1731 | 154, 155, 156, 157 |
| 158 right-166 right | 22 September 1731 | 160 to 166 |
| 167 left | leaf without a date | 167 |

**Is there a clear text of the time?** None on these 23 images: every line with numbers was looked at on full-size images, and the only writing between the lines is the writer's own corrections. **The letters as received in Munich, where a decipherment may stand, were not consulted.**

Only the lines with cipher are copied, with the clear words around them. The clear text of the drafts as a whole is not given.

## What they say

This is what an envoy reports of talks, not established facts. Words in {braces} rest on context.

- **Subject.** The Emperor asks the Elector of Bavaria to guarantee the succession in his hereditary lands. The Elector of {Mainz} is in Vienna and stands between the two courts.
- **12 September.** Religion is put forward as an objection to the guarantee. Count {Kuefstein}, "in full secrecy at the court", urges the Elector to follow the example of his {father}. Someone was sent from Munich to a place not read (410) to counter the Imperial envoy.
- **19 September.** Mörmann visits a woman (422⅓, not read; he calls her "ipsa"). She wants the Elector to write to {the Emperor} himself, without going through Starhemberg. She holds against him "an {alliance with France}" and the subsidies he draws from it.
- **22 September.** The Aulic Council's {president} had once suggested that Bavaria ask for Massa and Carrara in place of its claim on Mirandola. Mörmann has now read in a news-sheet that the duke has died without a son, and wonders whether the two might be given for the guarantee. Baron Kiau, merry, and the {French secretary} tell him that the Elector of Cologne has granted the guarantee.
- **Leaf without a date.** The court is more displeased with {the Elector} than with Saxony. A suit with "the Jew Wertheimer" is mentioned.

**A check from outside.** Alderano Cybo-Malaspina, duke of Massa and prince of Carrara, died on 18 August 1731 and his daughter followed him (https://en.wikipedia.org/wiki/Maria_Teresa_Cybo-Malaspina). The numbers for Massa, Carrara, *herzog*, *sohn* and *gestorben* all have sure values from the folders of 1719-1726.

## Test

Protocol, joined key and programs were hashed before the numbers were copied (`verification/FREEZE-0.txt`), the copy before a program applied the key (`FREEZE-1.txt`). Local hashes, no outside time stamp. One run (`verification/RESULT.txt`). Values of grade C and D were left out.

| Piece | Pairs | Key | Best of 200 shuffled | 200, equal length |
|---|---|---|---|---|
| all | 778 | **-2.473** | -3.464 | -3.757 |
| 12 September | 99 | **-2.638** | -3.191 | -3.463 |
| 15 September | 78 | **-2.093** | -2.969 | -3.469 |
| 19 September | 252 | **-2.466** | -3.291 | -3.736 |
| 22 September | 257 | **-2.493** | -3.347 | -3.577 |

Required: at least 40 pairs, and the key above all 400 shuffled keys. The other three pieces also score above them, but have 22, 32 and 38 pairs and are not judged.

**What is not blind.** One agent made the only copy. It had seen the key table before, had seen small images of most of these pages before the protocol was written, and knew that a first look at image 155 had given German with the key of `moermann1726`. A copyist who knows the key can lean towards a number that makes sense. The test therefore supports the key, but a second copy by someone without the key is still wanted.

**Corrections after the key was known** (the test stands on the copy as first hashed, in `verification/copies-as-frozen/`):

| Place | First copy | Corrected | Reason |
|---|---|---|---|
| 148 left | 727 | 722 | seen again larger: the last figures are the writer's 2 |
| 154 right | 517 | 117 | seen again larger; "da-gesteren" |
| 164 left, margin | 388 | 38 | one lying knot, not two; "ver-wi-ll-i-ge-t" |
| 161 left | the marginal words "und 625 75 151 63" after 10 | before 165 | the insertion mark stands before 165 |
| 155 left | 102 before 121 | 102 after 51 | the number stands above the end of the line; "con-do-le-n-z" |

## Key (`key.tsv`)

416 values come from the folders of 1719-1726, joined with `moermann1726d` as the base. Added here, all from the context and all counted as probable:

- 808 *Mainz*: "Ihro Churf. Drl. zu [808]" at seven places, where the clear text has the same phrase with *Mainz*.
- 432 *Canzler*: two places, between 431 *cardinal* and 433 *cammerherr*.
- 1087 *secretarius*: two places, after 1083 *Starhemberg*.
- 873 *Palatin* where the published table has *pabst* (weak): "Elector [873]", one place.

**Support for weak published values.** 157 *ku* gives Kuefstein three times, a name that also stands in clear (images 147, 156). 517 *Eur Churf. Drtl.* fits at all 16 places, 670 *JKM* at eight of nine; the ninth, "[670] zu Mainz" (166 right), looks like a slip of the writer for 672. Their grade is not changed here.

**Open:** 422⅓ (a woman, five places), 658 (four), 1007⅓ (two), 410 (a place, two), 1025, 526, 680, 452, 487 (one each). The fraction ⅓ was not seen in the older folders.

**Values carried over on 28 December 2026.** 72 is *ss* (`moermann1725b`, PR #4510): *Massa*, 161 left. 386 *Buol* (the same) and 558 *frau* (`moermann1726d`, PR #4433) are no longer weak; they do not stand here. No count changes.

**Counted again on 29 December 2026: 384 of 489 cipher words sure (0.785), before 382 (0.781).** 102 is *z*, 825 *niemahl* and 857 *obrist Camerer*; none is weak now. One person, Brice Dudout, matched the letters written above these numbers to sample letters, without seeing the reading (`moermann1726d/verification/signs-dec29/`; four of five controls right). *condolenz* and one *allianz* of 19 September leave the braces; the second *allianz*, on 157 right, is written with 83 and stays. The first counts in `verification/` are unchanged.

## Readings

| Piece | Cipher words | Sure | Probable | Supplied | Open | Share sure |
|---|---|---|---|---|---|---|
| 8 September | 15 | 11 | 1 | 0 | 3 | 0.733 |
| 12 September | 58 | 53 | 4 | 0 | 1 | 0.913 |
| postscript | 37 | 25 | 6 | 0 | 6 | 0.675 |
| 15 September | 49 | 43 | 6 | 0 | 0 | 0.877 |
| 19 September | 158 | 114 | 37 | 1 | 6 | 0.721 |
| 22 September | 153 | 126 | 25 | 1 | 1 | 0.823 |
| leaf | 19 | 12 | 4 | 2 | 1 | 0.631 |
| together | 489 | 384 | 83 | 4 | 18 | 0.785 |

Every probable, supplied or open word counts as a hole. "Sure" means that every number of the word has a grade A or B value in a published folder and that the word is understood in its place. It does not mean that a person has checked it. 14 numbers that only add an ending to a clear word are not counted. A few sure words lack a letter as written (*votheil*, *garatie*); the reading gives the usual form. `verification/tools/build.py` checks that the readings use every number of the copy, in order (run it with `verification/key-frozen.tsv`; `key.tsv` has other columns).

## Transcription doubts

- 282 (167 left, margin) - read: *et*; checked: image, decode; blotted, 252 *zu* is possible and gives "zu-fi-ge-n".
- 133 (155 right) - read: *go*; checked: image, decode; first figure written over; *sache* is expected.
- 212 (156 right) - read: *scha*; checked: image, decode; 217 *schu* is expected in "schuldigkeit".
- 232 301 (163 left, margin) - read: *we-ig*; checked: image, decode; *wein* is supplied.

## Prior work

- In this repository, its pull requests and its issues: nothing on Wien 194 to 197, and nothing on 1731 in the folders of this code.
- A short web search on 27 Dec 2026 found catalogue entries of the archive, and no edition or decipherment of these letters. **Not consulted for this volume:** DECODE, printed studies of the Bavarian legation, and the letters received in Munich.

## Remaining gaps

- the nine open numbers - blocker: workable; other volumes of 1731 may settle them.
- values given from the context, and weak published values - blocker: workable; a page of 1731 with words above the numbers would confirm them. Brice Dudout reports one, Wien 195 image 040 (comment on #4416, 27 Dec 2026); it is not yet copied here.
- a second, blind copy - blocker: workable.
- the rest of Wien 196/1 - blocker: workable; outside images 128-170 only one image in four was looked at.
- Wien 194, 195, 196/2 and 197 (March to December 1731) - blocker: workable; cipher without words above it was seen in all four, in this code and in the larger French one of `moermann1735`. **Since 28 December 2026** the drafts of Wien 196/2 and 197 in this code are decoded, not read: 730 of 866 cipher words sure, see [NOTES-late-1731.md](NOTES-late-1731.md).
- letters as received in Munich - blocker: needs-physical-access; may carry a decipherment.

## Escalation

- [x] siblings: the folders of this code, 1719 to 1726.
- [ ] clear-pages: the letters received in Munich were not seen.
- [x] known-keys: the published key fits.
- [ ] print: not searched beyond a short web search.
- [ ] key-rebuild: open numbers left for the other volumes of 1731.
- [ ] retry: a second copy.
