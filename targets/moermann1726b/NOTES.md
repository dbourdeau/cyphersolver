# Vienna, April 1726 (BayHStA, Gesandtschaft Wien 159, images 019-054): Bavarian drafts read in part with the key of `torring1726` and `moermann1726`

Status: in progress; read in part. No page yet: this volume has now been searched for pages with words written above the numbers (`moermann1726c`), but the other volumes with this code were seen only in part. A key frozen before any image of this volume was opened passes on the draft of 6 April, on sheet 1 of the draft of 24 April and on the single pages: -2.290 on 944 pairs of neighbouring numbers (best of 200 shuffled keys -3.412), -2.213 on 128 (-3.268) and -2.369 on 74 (-3.174). Together they give 645 cipher words: 572 sure (0.886), 49 probable, 16 supplied, 8 open.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images. This folder depends on `torring1726` (PR #3991) and `moermann1726` (PR #3996), and through them on `moermann1725b` (#3970), `moermann1725` (#3965), `moermann1720b` (#3960) and `mirandola1723` (#3366).

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, Gesandtschaft Wien 159 (1726), https://www.gda.bayern.de/mets/90b53500-0b44-4781-8ef7-62ac95d5d5f5. Drafts of the Bavarian envoy in Vienna, Franz Hannibal von Mörmann, to the Elector Karl Albrecht, in German, numbers and clear text mixed.

| Images | Date | What | State |
|---|---|---|---|
| 019 right-028 right | 6 April 1726 | report, whole, with an addition | read in part |
| 036 right-039 left | 13 April 1726 | report, whole, mostly in clear | read in part, too short for a test |
| 053 right-054 right | 24 April 1726 | **sheet 1 only**; the draft goes on to image 090 right | read in part |
| 033 left, 034 left | 10 April 1726 | single pages with cipher | read in part |
| 042 right, 043 right, 049 right, 050 left | 17 April 1726 | the same | read in part |
| 047 right, 048 left, 048 right | 20 April 1726, postscript | the same | read in part |

**Not copied, among images 019-054:** 029-032, 033 right, 034 right (10 April); 041, 042 left, 043 left, 044-046, 047 left (17 and 20 April). They look all in clear on much reduced images; a stray number may have been missed. 035, 040, 049 left, 050 right, 051 and 052 are blanks or covers. Images 055-090 (the rest of the draft of 24 April) are copied apart. The rest of the volume was not looked at for this work.

**Is there a clear text of the time?** None was seen: no words above the numbers on these pages, no decipherment among images 019-054. The dispatches as received in Munich are filed elsewhere and may carry one.

## What the drafts say

These are reports and rumours passed on by an envoy, not established facts.

- **6 April.** Mörmann is treating on two sides. The {French} ambassador calls the Elector's demand on joining the treaty of Hanover "impossible" and "impracticable"; the English minister Saint-Saphorin agrees, "with {all} courtesy". Mörmann then goes to the imperial minister Sinzendorff: Bavaria and Cologne would accede {under} conditions to the Vienna peace with Spain. Sinzendorff shows {joy}, wants it in writing, finds the two mi[ll]ions much, smiles at the {bishoprics}. The same night the {French} ambassador comes back. Saint-Saphorin is to send his King a full report, and holds the matter for settled with the late Elector.
- **A passage the writer cancelled** says that England might now propose to make the Prince of Lorraine King of the Romans. Its continuation in the margin is not cancelled. It is a remark of Mörmann's, in a draft; whether it was sent is not known.
- **13 April.** Nearly all in clear: Prince Eugene, Starhemberg and Sinzendorff put off an answer. Mörmann writes that he has "dictated much in cipher".
- **17 and 20 April.** Sinzendorff says the accession goes "well, and very well". Saint-Saphorin warns that an alliance of Catholic powers with the Emperor would bring {Lutherans} and {Reformed} together. The Spanish minister Ripperda is unfriendly since Saint-Saphorin was in Munich.
- **24 April, sheet 1.** The talks on the treaty of Hanover were broken off, and those with Sinzendorff began the next morning; that night the {French} ambassador came to ask which of two texts held.

## Test

Protocol, frozen key and programs were hashed before any image was opened (`verification/GEL-0.txt`), the choice of pages before any copy (`GEL-0b.txt`), the copies before any program scored them (`GEL-1.txt`). Local hashes, no outside time stamp. The score is a letter model at the joins of two neighbouring numbers; the values of grade D are left out of the key (329 numbers used).

| German model | Pairs | Score | Best of 200 shuffled | 200, equal length | Best of 5,000 of each |
|---|---|---|---|---|---|
| 1. first pages, images 019 right-020 left | 109 | **-2.319** | -3.216 | -3.391 | -3.072 |
| draft of 6 April | 944 | **-2.290** | -3.412 | -3.679 | -3.177 |
| draft of 24 April, sheet 1 | 128 | **-2.213** | -3.268 | -3.325 | -3.048 |
| single pages, 10-20 April | 74 | **-2.369** | -3.174 | -3.282 | -2.988 |
| draft of 13 April | 36 | -2.129 | -2.983 | -3.188 | -2.916 |

Required: above every one of the 200 and of the 200 of equal length, with 100 pairs for test 1 and 40 for a piece. The draft of 13 April has 36 pairs, so it is not tested on its own; it was read because the hand, the month and the code are the same.

**With a French model** the same pages also beat the shuffled keys, but score much lower (-2.932, -2.942, -3.127, -3.025). The clear words are German.

On 1,509 numbers the two blind copies agree, on 23 they differ. 44 places were settled by the coordinator, who then knew the key (`verification/settled-places.tsv`); a few rest on the sense, and say so.

**Departures from the plan.** The protocol gave a draft that crosses image 054 to whoever holds its beginning. The images were shared out by number instead, so sheet 1 of 24 April is here and the rest is not. The copyists read the strips once.

## Key (`key.tsv`)

388 numbers: 362 of `torring1726`, 22 found only in `moermann1726`, 4 new. The two folders give no different value for the same number.

**Five values are given here from the context (grade D, no test):**

- 537 *Freud*: "absonderliche [537] bezeiget"; next to 536 *Frid*.
- 617 *heut*: "noch [617] anfangen", then "morgen: od übermorgens"; 2 places.
- 776 *mahl*: "zwey[776] in die Capellen", "noch[776] mit mir zu reden"; 2 places.
- 1133 *völlig*: "die negotiation mit deme [1133] geendet"; next to 1132 *vollständig*, itself grade D.
- **1125 *umb*, against the published *von*** (`mirandola1723`, grade B): "[1125]-s-te-n-d-lich", "[1125]-s-te-n-di-ge" here; "[1125] villes", "[1125] dise negotiation" in `moermann1726`, 27 March. *Von* is 1121 at every other place in these drafts. The other folders are not changed; the frozen key of the tests still had *von*.

**Values of `moermann1726` that rest on context fit again here:** 36 *k* (zu-ru-c-[36]-la-n-gu-n-g, er-de-n-[36]-lich-es), 83 *z* (al-li-an-[83]), 353 *absonderlich* (3 places), 850 *oft* (2), 1136 *Vatter* (2: the late Elector, and the father of the Spanish minister Ripperda, whose name is spelled in syllables). They stay grade D. 383 *Bischof* and 386 *Buol* fit too, with less to hold on to. (386 was confirmed on 27 December 2026, see *Readings*.)

**Open:** 9 (3 places, perhaps a sign without value), 4, 410 (510 *eine* may be meant), 563 (the country or prince of an envoy), 1006 (a person in Vienna or a court), 1130 and 1171 (*welcher gestalt* is possible). In "the two mi[ll]ions" the draft has 58 *ss*, not 38 *ll*: "missions" as written.

## Readings

In `reading/`, words in bold are in cipher. Every probable, supplied or open word is counted as a hole (`verification/COMPTES.txt`); shares are cut, not rounded. A word given by a single number, such as *Eur Churf. Drl.*, is counted once, which makes the share a little lower than by the count used in `moermann1726`.

| Piece | Cipher words | Sure | Probable | Supplied | Open | Share sure | With the probable ones |
|---|---|---|---|---|---|---|---|
| 6 April | 482 | 420 | 39 | 15 | 8 | 0.871 | 0.952 |
| 13 April | 26 | 23 | 3 | 0 | 0 | 0.884 | 1.000 |
| 24 April, sheet 1 | 73 | 70 | 3 | 0 | 0 | 0.958 | 1.000 |
| single pages | 64 | 59 | 4 | 1 | 0 | 0.921 | 0.984 |
| together | 645 | 572 | 49 | 16 | 8 | 0.886 | 0.962 |

"Sure" means that every number of the word has a value published or written above it at the time, in a volume of the same code. It does not mean that a person has checked it. The clear words are less certain than the numbers. The reading of the single pages leaves out sentences without cipher; the transcription has them.

**Counted again on 28 December 2026: 569 of 645 cipher words sure (0.882), before 568 (0.880).** 386 *Buol* has words of the time above it in Wien 156 (`moermann1725b`, grade B), so *Buol* leaves the braces. 72 is *ss*, not *s* (grade A: six places for, one against): *impossible* and *access* stay sure, *{unter}lassen* stays probable because of 1122. The table shows the new count; the first one stays in `verification/COMPTES.txt`. Frozen key and tests are unchanged. The count of the whole code is in `moermann1726c/verification/whole-code/`.

**Counted again on 29 December 2026: 572 of 645 cipher words sure (0.886), before 569 (0.882).** One person, Brice Dudout, matched the letters written above these numbers to sample letters, without seeing the reading (`moermann1726d/verification/signs-dec29/`; four of five controls right). 102 is *z*, grade B. Three words leave the braces: *allianz* twice and *conferenz*. One more *conferenz* (6 April) is written with 83 and stays in braces. Sheet 1 of the draft of 24 April now has 70 of 73 words sure (0.958). It is the first sheet of a report that goes on in `moermann1726c`; its state is left to the reviewer. The first counts, the frozen key and the tests are unchanged. The count of the whole code is in `moermann1726c/verification/whole-code/`.

## Prior work

- In this repository: the folders above. Nothing on Wien 159 was found in the files, pull requests or issues.
- Web: one search. Archive finding aids only. A book, *Der Staatsmann* (ISBN 9783205157632), cites reports of Mörmann of 1726 in its notes; it was not consulted. It may rest on the dispatches received in Munich, so some of this may already be known to historians.
- **Not consulted in the contributor's work; searched on 26 Dec 2026, see Escalation, print:** DECODE, Cryptiana, other printed works on the Bavarian legation.

## Transcription doubts

Taken from the lists of settled places under `verification/`; the key was known when they were settled.

- 30 (023 right, line 4) - read: 30 *e*, not 80; checked: image, decode; an open first loop, as in 049 right, lines 20 and 22.
- 280 (048 right, line 11) - read: *er* before *spannische*; checked: image, decode; written over a cancelled number.
- 61 (021 right, line 17) - read: *t* in *mit*; checked: image, decode; 61 and a point, 610 in one copy.

## Remaining gaps

- values given from the context (umb, mahl, heut, völlig, Freud; and those of moermann1726) - blocker: workable; letters with words above the numbers may confirm them.
- 9, 4, 410, 563, 1006, 1130, 1171 - blocker: open-codes.
- images 055-090, the rest of the draft of 24 April, and the volume after them - blocker: workable; not transcribed here.
- dispatches as received in Munich - blocker: needs-physical-access; not online; may carry a decipherment.
- Printed studies not seen (Rosenlehner 1906, Braubach, Hüttl) - blocker: workable; Rosenlehner used originals received in Munich and may give parts of these texts.

## Escalation

- [x] siblings: the other folders of this code in the Vienna legation, 1719 to 1726.
- [ ] clear-pages: this volume is done, all 244 images were looked at (`moermann1726c`, 26 December 2026); the other volumes with this code were seen only in part. the pages with words above the numbers in Wien 156 (`torring1726`) were used; the dispatches received in Munich are not online.
- [x] known-keys: the key of `mirandola1723` and its later extensions fit.
- [x] print: 26 Dec 2026. DECODE public search (Mörmann, Moermann, Törring, Gesandtschaft Wien, Max Emanuel, Karl Albrecht and others), Tomokiyo's Cryptiana (German page, Habsburg page, code index; the other pages not one by one) and the AI register of HCPortal: nothing on these letters. Rosenlehner, *Kurfürst Karl Philipp von der Pfalz und die jülichsche Frage 1725–1729* (1906, archive.org, poor OCR), uses the originals received in Munich: it cites a report of Mörmann of 31 October 1725 as partly in cipher and tells of the talks with Saint-Saphorin and Richelieu. So part of the contents of 1725-26 has been known to historians since 1906. Not seen: Rosenlehner's article "München und Wien 1725–1726" (*Forschungen zur Geschichte Bayerns* 14, 1906), Braubach's *Prinz Eugen*, Hüttl's *Max Emanuel*.
- [x] key-rebuild: values added from words above the numbers and from the context; the latter count as holes.
- [ ] retry: open numbers not tried again.

## What remains

The rest of the draft of 24 April (images 055-090) and the volume after it. Words written above 563, 1006, 1125, 1130 or 1171 in another volume of the code would settle most of the open places.
