# Vienna, March 1726 (BayHStA, Gesandtschaft Wien 158): three Bavarian drafts read in part with the key of `moermann1725b`

Status: in progress; read in part. No page yet: the rest of the volume must first be searched for pages with words written above the numbers. A key frozen before any image of this volume was opened passes on both long drafts: -2.541 on 988 pairs of neighbouring numbers (best of 200 shuffled keys -3.337) and -2.505 on 562 pairs (-3.320). The three drafts give 1221 cipher words: 1118 sure (0.915), 88 probable, 11 supplied, 4 open.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images. This folder depends on `moermann1725b` (PR #3970) and `torring1726` (PR #3991), and through them on `moermann1725` (#3965), `moermann1720b` (#3960) and `mirandola1723` (#3366).

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, Gesandtschaft Wien 158 (1725-1726), https://www.gda.bayern.de/mets/96dc0ea3-bec4-42ef-b0e8-3f0caa9e3318. Drafts of the Bavarian envoy in Vienna, Franz Hannibal von Mörmann, to the Elector Karl Albrecht, in German, numbers and clear text mixed.

| Images | Date | What | State |
|---|---|---|---|
| 019 right-046 right | 24 March 1726 | report, whole | read in part |
| 051 right-066 left | 27 March 1726 at the end, 28 March on the first sheet | postscript, whole | read in part |
| 074 right-075 left | 29 March 1726 | postscript, whole | read in part, too short for a test |

**Not copied, among the images at hand (017-080):** 067-073, a postscript of 29 March, nearly all in clear, with some numbers; 047-048, a French extract of a letter from Madrid, in clear; 017-018, 049-050 and 076-080, clear text, cover and blanks. The rest of the volume was not looked at for this work, except one image in six, much reduced, by the search that found it.

**Is there a clear text of the time?** None was seen: no words above the numbers on these pages, no decipherment among images 017-080. The dispatches as received in Munich are filed elsewhere and may carry one.

## What the drafts say

These are reports and rumours passed on by an envoy, not established facts.

- **24 March.** Karl Albrecht, Elector for a month, has told his envoy to break off the talks on joining the alliance of Hanover and to stay on good terms. The English minister Saint-Saphorin takes the matter as lost. By his instruction Bavaria can only accede "purely and simply"; he had shown it as the means to the {great} house and to the crown of the Empire. He and Mörmann argue over {subsidies}, {troops} and Bavaria's weakness: almost no {artillery} and no fortress against Austria, poor finances, a country the Emperor could overrun. Saint-Saphorin speaks of the second treaty of Vienna and Spain, by which the Emperor is said to have promised armed help over Gibraltar, and says Sinzendorff did not deny it. English couriers held at Belgrade; the Duke of Wharton and the Pretender. A courier Mörmann received in secret, and dissembled.
- **27 March.** The {French} ambassador says the same, more sharply: not to fight the Emperor is "offensive", two million German {guilders} are "a pure impossibility". Whoever wrote the points had read an "analysis" and not the treaty. The Dutch envoy says Ripperda has been used to lying from his youth. A quarrel with Buol, laid in part on the wine. At the end Mörmann says why he used cipher: so that his own people should not be {fully} informed.
- **29 March.** Mörmann met the imperial physician Garelli at the {French} ambassador's and expects him to report it to the Emperor.

## Test

Protocol, frozen key and programs were hashed before any image was opened (`verification/GEL-0.txt`), the choice of pages before any copy (`GEL-0b.txt`), the copies before any program scored them (`GEL-1.txt`). Local hashes, no outside time stamp. The score is a letter model at the joins of two neighbouring numbers; the values of grade D are left out of the key.

| German model | Pairs | Score | Best of 200 shuffled | 200, equal length | Best of 5,000 of each |
|---|---|---|---|---|---|
| 1. first pages, images 019 right-023 right | 107 | **-2.404** | -3.078 | -3.367 | -2.918 |
| draft of 24 March | 988 | **-2.541** | -3.337 | -3.653 | -3.229 |
| draft of 27 March | 562 | **-2.505** | -3.320 | -3.585 | -3.203 |
| draft of 29 March | 27 | -2.609 | -2.787 | -3.181 | -2.645 |

Required: above every one of the 200 and of the 200 of equal length, with 100 pairs for test 1 and 40 for a draft. The draft of 29 March has too few pairs, so it is not tested on its own. It was read because the hand, the week and the code are the same.

**With a French model** the same pages also beat the shuffled keys, but score much lower (-3.000, -2.995 and -3.032). The clear words on the same pages are German. The French model passing means only that real syllables beat shuffled ones in either language.

Of 2,299 numbers on which the two blind copies agree, 2,156 have a value outside grade D. 34 places were settled by the coordinator, who then knew the key (`verification/settled-places.tsv`); a few of these rest on the sense, and say so.

**Departures from the plan.** The protocol planned to test a French piece; there is none. The copyists read most strips once, not twice as asked. The first program that printed drafts stopped on some lines and was replaced; it gives no score.

## Key (`key.tsv`)

369 numbers: 336 of `moermann1725b`, 8 of `torring1726`, 25 new. 857, contested between the two folders, was put in grade D here and does not occur; it is *obrist Camerer*, grade B, since 29 December 2026.

**The 25 new values all come from the context (grade D, no test).** Each word that needs one is in braces in the readings.

- Syllables and letters, each next to its neighbours in the order of the code: 36 *k*, 83 *z*, 258 *ag*, 266 *as*.
- Words: 353 *absonderlich*, 365 *Artillerie*, 366 *Armee*, 377 *bald*, 380 *besser*, 383 *Bischof*, 577 *geheimer Rath*, 583 *Geld*, 825 *niemahl*, 850 *oft*, 1100 *Trouppen*, 1132 *vollständig*, 1136 *Vatter*.
- Names: 386 *Buol*, 656 *Holland*, 832 *Niderland*, 1022 *Regensburg*, 1057 *Schwaben*, 1068 *Schweden*, 1083 *Starhemberg*, 1113 *Teutschland*.

The firmest are those used several times (583, 7 places; 1100, 6 places). The weakest: 365 and 366 (artillery or army), 383, 1057, 1068, and 386 *Buol*, a name taken from the order of the code and from outside history. (386 was confirmed on 27 December 2026: two letters in Wien 156 have "Puehl" and "Beul" above it, `moermann1725b`.)

**They also fit places left open in other folders**, which are not changed here: 36 in `moermann1725`, 30 December 1725 ("zu ru-c-[36]-ha-l-te"); 380 in 4 April 1725 ("[380] in-fo-r-mi-er-t"); 825 in the same draft ("das Römreich [825] unter Spanien wurdte kommen wollen"); 386 and 1083 in `moermann1720b`, June 1725 (persons; the second treats with Ripperda), and 386 in `moermann1725b`, 1 August 1725, at a conference with Sinzendorff. This is agreement, not proof.

**Open:** 9 (twice), 4, 242 (*ne* 172 may be meant) and 1181 (1121 possible). 1101 is *Tochter* in the key; on image 052 left it makes no sense, and the word is given as supplied.

## Readings

In `reading/`, words in bold are in cipher. Every probable, supplied or open word is counted as a hole (`verification/COMPTES.txt`); shares are cut, not rounded.

| Draft | Cipher words | Sure | Probable | Supplied | Open | Share sure | With the probable ones |
|---|---|---|---|---|---|---|---|
| 24 March | 835 | 768 | 57 | 6 | 4 | 0.919 | 0.988 |
| 27 March | 370 | 335 | 30 | 5 | 0 | 0.905 | 0.986 |
| 29 March | 16 | 15 | 1 | 0 | 0 | 0.937 | 1.000 |
| together | 1221 | 1118 | 88 | 11 | 4 | 0.915 | 0.987 |

"Sure" means that every number of the word has a value published or written above it at the time, in a volume of the same code. It does not mean that a person has checked it. The clear words are less certain than the numbers: the marginal hand is rough, and titles and endings are written out. The English translation summarises some long passages without cipher and says where.

**Counted again on 28 December 2026: 1,105 of 1,221 cipher words sure (0.904), before 1,090 (0.892).** Words of the time in Wien 156 settle six values that rested on the context here: 72 is *ss*, not *s* (grade A: six places for, one against) and 386 *Buol* (`moermann1725b`), 267 *at*, 423 *Churfürst*, 485 *durchleichtig* and 785 *ministerium* (`torring1726`). Fifteen words leave the braces: *succession* twice, *gross*, *eusseret*, *access*, *spat*, *situation*, *situaon*, *Churfürst*, *durchleichtiges*, *Ministerium* and *Buol* four times. The table shows the new count; the first one stays in `verification/COMPTES.txt`. Frozen key and tests are unchanged. The count of the whole code is in `moermann1726c/verification/whole-code/`.

**Counted again on 29 December 2026: 1,118 of 1,221 cipher words sure (0.915), before 1,105 (0.904).** One person, Brice Dudout, matched the letters written above these numbers to sample letters, without seeing the reading (`moermann1726d/verification/signs-dec29/`; four of five controls right). 102 is *z*, 825 *niemahl*, both grade B. Thirteen words leave the braces: *allianz* six times, *Conferenz* five times, *condolenz* and *niemahl*. Two more *allianz* are written with 83, which still rests on the context, and stay in braces. The first counts, the frozen key and the tests are unchanged. The count of the whole code is in `moermann1726c/verification/whole-code/`.

## Prior work

- In this repository: the folders above. Nothing on Wien 158 was found in the files, pull requests or issues.
- Web: one search. Archive finding aids for the neighbouring volumes, and a book, *Der Staatsmann* (ISBN 9783205157632), whose notes cite reports of Mörmann of 1726. It was not consulted. It may rest on the dispatches received in Munich, so some of this may already be known to historians.
- **Not consulted in the contributor's work; searched on 26 Dec 2026, see Escalation, print:** DECODE, Cryptiana, other printed works on the Bavarian legation.

## Transcription doubts

Taken from the lists of settled places under `verification/`; the key was known when they were settled.

- 101 (020 left, margin) - read: *z* in *zwey*; checked: image, decode; the middle figure is overwritten.
- 18 (037 right, line 4) - read: *h* in *entfehrnet*; checked: image, decode; under a blot.

## Remaining gaps

- values given from the context (Geld, Trouppen, französisch, Holland ...) - blocker: workable; letters with words above the numbers may confirm them.
- 9, 4, 242, 1181 - blocker: open-codes.
- images 067-073, and the volume outside images 017-080 - blocker: workable; not transcribed.
- dispatches as received in Munich - blocker: needs-physical-access; not online; may carry a decipherment.
- Printed studies not seen (Rosenlehner 1906, Braubach, Hüttl) - blocker: workable; Rosenlehner used originals received in Munich and may give parts of these texts.

## Escalation

- [x] siblings: the other folders of this code in the Vienna legation, 1719 to 1726.
- [ ] clear-pages: not finished, the volume was seen only in part. none on the images used; the pages with words above the numbers in Wien 156 (`torring1726`) were used. The dispatches received in Munich are not online.
- [x] known-keys: the key of `mirandola1723` and its later extensions fit.
- [x] print: 26 Dec 2026. DECODE public search (Mörmann, Moermann, Törring, Gesandtschaft Wien, Max Emanuel, Karl Albrecht and others), Tomokiyo's Cryptiana (German page, Habsburg page, code index; the other pages not one by one) and the AI register of HCPortal: nothing on these letters. Rosenlehner, *Kurfürst Karl Philipp von der Pfalz und die jülichsche Frage 1725–1729* (1906, archive.org, poor OCR), uses the originals received in Munich: it cites a report of Mörmann of 31 October 1725 as partly in cipher and tells of the talks with Saint-Saphorin and Richelieu. So part of the contents of 1725-26 has been known to historians since 1906. Not seen: Rosenlehner's article "München und Wien 1725–1726" (*Forschungen zur Geschichte Bayerns* 14, 1906), Braubach's *Prinz Eugen*, Hüttl's *Max Emanuel*.
- [x] key-rebuild: values added from words above the numbers and from the context; the latter count as holes.
- [ ] retry: images 067-073 and the volume outside 017-080 not transcribed.

## What remains

Images 067-073, and the volume outside 017-080. Words written above 583, 1100, 1083, 386 or 562 in another volume of 1725-1726 would settle most of the probable words.
