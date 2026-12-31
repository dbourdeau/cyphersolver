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

## Wien 141 (October 1721 to February 1722) and Wien 163 (July 1726), added on 31 December 2026

Two more volumes of the same legation, read with the same code: catalogue entries 12903 and 12905. Everything above this line is about Wien 158 and is unchanged. New files are in the sub-folders `w141w163/` of `transcription/`, `decryption/`, `reading/` and `verification/`; they are kept out of the count of the whole code (`moermann1726c/verification/whole-code/recount.py`), which looks only at `reading/*.md`.

- **Wien 141**, https://www.gda.bayern.de/mets/526ae8cc-789a-4e42-bbaf-57e37b3aae74, images 024-059: French drafts to "Mr le B. de Mallknecht", the latest first in the volume. Numbers stand on images 028, 030, 032-033, 035-037, 039, 041-042, 048-052, 055 and 056; the others are in clear. No words above the numbers.
- **Wien 163**, https://www.gda.bayern.de/mets/d7e908ee-32b9-408a-9b69-a2126de596bb, images 005-008 (French letter with words of the time above the numbers) and 095-106 (German draft, none; the leaf on 105 right-106 left belongs after 096 left). A sheet of the time (093 right-094 right) writes out part of the cipher of the draft, and a fair copy in clear stands on 086 right-091 left. Images 009, 076-092, 104 and 106 have no numbers; 076-084 are the draft in clear of a report of 6 July 1726, and 106 right begins a paper of 17 July 1726.

A first round used images 032-052, 006-008 and 095-099; images 024-031, 053-059, 005, 009, 090-094 and 100-104 were added later the same day, under `PROTOCOL-ADDENDUM.md`, and Wien 163 images 076-089, 105 and 106 after them, under `PROTOCOL-ADDENDUM-2.md`. The key was not changed.

**Not fresh:** on 31 December 2026 the maintainers had already tried the key of this folder on Wien 141 image 049 and on Wien 163 images 007 and 097. Those pages are no test here.

### Who writes, to whom

- **Wien 141.** Each letter but one names Mallknecht and has a day. None is signed; the letters of 29 October 1721 to 4 March 1722 on the images added later are not signed either, and no answer of Mallknecht is among them. The writer represents the Elector of Bavaria in Vienna: he hands letters to the Emperor, visits the Nuncio and speaks of "ma Relation Allemande" and of a quarrel with the Count of Cifuentes. Both Mörmann and Count Törring are placed in Vienna in these years by the other folders (`moermann1720b`, `torring1721`); the letter of 29 October 1721 decides for itself: its writer keeps his "caractere d'Envoyé" and had himself announced to the Nuncio "sous le nom du Comte de Terring simplement" (image 057 left, margin, an insertion called for on image 056 left). So that letter is by a **Count Törring**; no first name is given. The letter of 1 November, three days later, goes on with the same affair to the same person; for it and the later ones the same writer is likely, not proved, and the hands change. One loose leaf (images 035 right-036 left) is in another, hurried hand, without address or date.
- **Wien 163, 2 July 1726.** Signed "Le C. de Terring de Jettenpach", Munich, to "V. E.", the Bavarian envoy in Vienna.
- **Wien 163, 13 July 1726.** Draft "an Ihro Churfrtl. Drtl. zu Bayrn", not signed; it ends on image 105 left, "Wien d. 13. July 1726". The fair copy in clear on images 086 right-091 left has the same date and the cover "Bericht an Chur Bayern vom 13 July 1726"; it is not signed either.

### What they say

These are the views of the writers, not established facts.

- **Wien 141.** The affair of 462, read from the context as a {coadjutorship} at Cologne. The letters in clear of 25 and 29 October 1721 and 11 February 1722 name "la Coadjutorerie de Cologne" for the Bishop of Münster, and list the canons to win. The writer counts on Count Blankenheim, distrusts the court of Vienna, regards the {Bishop} of Tournai as a dangerous rival, and waits for a brief of eligibility from Rome, where the Abbé de Scarlati acts and Cardinal Spinola is blamed. The provostship of Etting could buy Blankenheim's services. In January 1722 the ministers have softened. There is also talk of a hoped-for marriage, and of the Tsar after the peace of Nystad.
- **2 July 1726.** The accession to the treaty of Vienna is called settled; friends advise to temporise. The French ambassador did not invite the envoy to a concert. Cologne would ask 500 000 florins for each Elector.
- **13 July 1726.** Saint-Saphorin returns a visit: Gibraltar and Port Mahon, a French-Spanish reconciliation, and the Bavarian accession, held up on the twelfth article of the peace. He says that the court of Vienna will spin out the treaty with Bavaria and not conclude it, that it had more money from Spain on account of the accession, and that a treaty with the Emperor would end all {friend}ship between France and Bavaria. The rest is on Sweden, Moscow and Schleswig.

### Test

Protocol and keys were hashed before any image was opened, the copies before the test (`GEL-0.txt`, `GEL-1.txt`; local hashes, no outside time stamp). For Wien 141 the frozen key is that of `moermann1720b`, the nearest in date; for Wien 163 the key of this folder. Values of the sister keys are listed apart, with source and grade (`key-141-added.tsv`, `key-163-added.tsv`). Grade D is left out. Programs of `verification/tools` unchanged. Required: above all of 200 shuffled keys and 200 of equal length.

| Pages | Key, letter model | Joins | Score | Best of 200 shuffled | 200, equal length | |
|---|---|---|---|---|---|---|
| Wien 141 without 049 (the decisive test) | base, French | 256 | **-2.707** | -3.515 | -3.458 | passes |
| the same | base, German | 256 | -3.175 | -3.090 | -3.439 | does not pass; the pages are French |
| the same | with added values, French | 293 | **-2.646** | -3.488 | -3.742 | passes |
| letter of 1 November | base, French | 106 | **-2.651** | -3.462 | -3.176 | passes |
| letter of 8 November without 049 | base, French | 63 | -3.216 | -3.202 | -3.019 | **does not pass** |
| Wien 163, images 095, 096, 098, 099 | base, German | 109 | **-2.413** | -3.169 | -3.526 | passes |
| Wien 163, images 100-103, added later (planned in the addendum, run once) | base, German | 78 | **-2.323** | -3.152 | -3.446 | passes |

The other pieces of Wien 141 have fewer than 40 joins and are not tested alone. The letter of 8 November fails alone: a long name with a confused end (Blankenheim, twice) and short words fill its few joins. The letter of 7 February 1722 has 8 joins; the addendum asked for 40, so it is no test (its score is below the best shuffled key). The first row for Wien 163 was added after the protocol, which had planned no test there. All outputs, those of the pages that are not fresh too, are in `MEASURES.txt`.

**Second control, the words of the time on Wien 163 images 005-008.** On images 006-008, of 357 numbers with a word above them, 334 have the value of the key. On image 005, of 95, 93 do; the two others are *Empereur* / *kaiser* and 1158 *V. E.*, a row added from `torring1726`. The other 23 of images 006-008 are French words for a German word of the key (*Empereur* / *kaiser*, *mais* / *aber*), spelling (*ce* / *c*), three slips (35 for *g*; 11 for *c* in *Plettenberg*; 377 *ur*, where 337 is meant) and two numbers new to the key, 55 and 788.

### Copies

Both copies of each page were made by one agent, the second in the other order of pages and without looking back; that agent knew the code, so they are not blind. No person has checked them.

**Blind copy.** For the four texts that reached the bar with less than two words of margin (6 and 20 December 1721, 7 February 1722, 13 July 1726) a new AI reader, without the key and without the text, copied the cipher lines again, under a rule written first: 408 of 413 numbers agree, 411 if the order of three is left aside. Three differences were looked at again by an agent who knew the values; no person was involved. 18 on 100 left is kept; 56 on 097 right is now 56?; a number written over before 18 on 100 right (132?), which we had copied as cancelled, takes *errichtet* back to a hole. See `verification/w141w163/BLIND-COPY-REVIEW.md`. The leaf on 105 right was not part of it.

Back to our own copies: The copies agree except at the places in `settled-places.tsv`. For the images added later the second copy has the numbers only. The sheet of the time was looked at before the numbers of images 100-103 were written down (not before those of 095-099), so there it is a control of the values, not of the copying. On image 052 left and in one place of 051 right the second copy was made with a word in mind, and every word that rests on such a number is in braces. For images 005-008 there is one copy; the words above the numbers are its check.

### Values added to `key.tsv`

The rows say Wien 141 or Wien 163 in the last column; `places_here` counts there the places in the new texts.

- 418 *Blankenheim*, grade B: the letter of 8 November 1721 says "que nous marquerons à l'avenir par le chiffre de 418" right after the name spelled out.
- 55 *q*, grade A, from *cinq* on image 008. 788 *Mad.* on the same image, grade D because the end of the word is not clear.
- 462 *coadjutorie*, 811 *Münster*, 831 *Nuntius*: grade D, from the context only. For 811 one figure is also not clear on image 051.
- 272, 320, 322, 1158: from the sister keys, with their grade.

**What the later images say of the values given from the context.** No value and no grade was changed.

| Number | Evidence on the later images | |
|---|---|---|
| 462 *coadjutorie* | "touchant la situation de la 462" (7 February 1722), then in clear the Bishop of Münster, the chapter and the election; "l'affaire de la Coadjutorerie de Cologne" in clear on 25 and 29 October 1721 | agrees; still no word written for the number, so grade D and braces stay |
| 811 *Münster* | "l'Evesque de Munster" is in clear the candidate; on 29 October the writer waits for leave to hand over the letters, on 1 November he is told to put it off | agrees; stays D |
| 418 *Blankenheim* | "la lettre que 418 de Cologne ecrite a son frere", then in clear "le dit comte de Blanckenhaimb de cologne" | confirmed |
| 1015 *reichsvicecanzler* | on 1 November 1015 speaks of the confirmation of Ratisbon; on 29 October the writer had raised that affair with the "vice chancelier de l'Empire" | agrees; stays D |
| 831 *Nuntius* | the writer visits the Nuncio and means to speak to him (29 October); the number does not occur | nothing for or against |
| 326, 563, 675, 677, 1002 | none occurs again | nothing for or against |
| 353, 562, 656, 667, 1068, 1100 | written out in the sheet on images 093 right-094 right of Wien 163, and in the fair copy on 086 right-091 left (`verification/w141w163/period-clear-text.md`) | **confirmed by words of the time**; `key.tsv` still has D, for the maintainers to raise, and the words count as probable |

**Open:** 326 (*Et-* in *Etting*, so {d'Etting}), 563 (a state whose envoy speaks for the Florentines), 675 (a German feminine noun after *guete*), 677, and 1002 on the loose leaf, whose third figure is open at the top (1082, *Sinzendorff* in the sister keys, is possible). 1150 stands where 115 *co* is wanted (*recommendations*), a slip.

### Readings

Counted by `build.py`, cipher word by cipher word (`COUNTS.txt`). Only sure words count as read; shares are cut, not rounded.

| Text | Cipher words | Sure | Probable | Supplied | Open | Share sure | With the probable ones |
|---|---|---|---|---|---|---|---|
| Wien 141, 1 Nov 1721 | 92 | 76 | 15 | 1 | 0 | 0.826 | 0.989 |
| Wien 141, 8 Nov 1721 | 74 | 69 | 1 | 2 | 2 | 0.932 | 0.945 |
| Wien 141, 6 Dec 1721 | 31 | 30 | 1 | 0 | 0 | 0.967 | 1.000 |
| Wien 141, lines of three letters of Dec 1721 | 11 | 9 | 2 | 0 | 0 | 0.818 | 1.000 |
| Wien 141, 20 Dec 1721 | 12 | 11 | 1 | 0 | 0 | 0.916 | 1.000 |
| Wien 141, loose leaf | 9 | 3 | 4 | 0 | 2 | 0.333 | 0.777 |
| Wien 141, Jan 1722 | 24 | 21 | 2 | 0 | 1 | 0.875 | 0.958 |
| Wien 141, 7 Feb 1722 | 12 | 11 | 1 | 0 | 0 | 0.916 | 1.000 |
| Wien 141, lines of 29 Oct 1721 and 28 Jan 1722 | 3 | 3 | 0 | 0 | 0 | 1.000 | 1.000 |
| Wien 163, 13 July 1726 | 182 | 163 | 15 | 2 | 2 | 0.895 | 0.978 |
| Wien 141 together | 268 | 233 | 27 | 3 | 5 | 0.869 | 0.970 |
| Wien 163, 2 July 1726 (deciphered at the time) | 172 | 169 | 1 | 2 | 0 | 0.982 | 0.988 |

- 6 December 1721: with this count the text passes the 95 percent bar, with no word to spare (31 words, one hole). 20 December 1721 and 7 February 1722: 12 words and one hole each, within the rule for texts under 40 words. All three are "read".
- Lines of three letters of December 1721: two holes in 11 words, the most the rule for short texts allows, so "read". The loose leaf (3 of 9) is "decoded, not read".
- **13 July 1726 is below the 95 percent bar: 163 of 182, 0.895.** Our round before gave 168 of 176, with ten words of grade D counted as sure on the strength of the sheet of the time. Now the leaf on 105 right adds six sure words, the blind copy takes one away, and those ten words are counted as probable, because the sheet and the fair copy may be working papers of the legation. If both are taken as copies in clear of the same message, seven of the ten stand in them at their place (†): 170 of 182, 0.934. If the value they confirm is also used at the three other places (‡): 173 of 182, 0.950, with no word to spare. Which of the three counts is right is for you to say; the profile has the lowest.
- The fair copy fills no other hole: the passages with {errichtet}, {wie}, {freind}, {I.K.M.}, 56? and 675 are left out of it.
- 8 November 1721 is short of the bar by two words. The name spelled out twice there (*Blankhenh...*) is counted as supplied, because the end of the spelling is confused.
- 2 July 1726 was deciphered at the time; the reading joins the words of the time and is not a result of this work.

### What remains in these volumes

- A cold reader, or a person, could settle on the images: 052 left, lines 18-19 (*nous rendre*, *grands*), line 7 (*argent*) and line 16 (*137*); 051 right, lines 9 and 11 (*les*, 811); 1002 or 1082 on 035 right and 036 left.
- Words above the numbers in another volume for 462, 383, 811, 831, 1015 and 431 would close most holes of Wien 141.
- In Wien 163, what the Elector received, or another copy with the passages left out of the fair copy, could settle 56?, 675, {freind}, {wie} and {errichtet}. Images after 106 were not looked at.
- Whether the fair copy (086 right-091 left) is the text sent or a copy kept in Vienna: a person who knows these papers could say.
- In Wien 141 the images before 024 and after 059 were not looked at. The clear pages of 024-031 and 053-059 were read for names only and are not copied in full.
- The dispatches as received in Munich, and printed works on the coadjutorship of Cologne, were not consulted for these pages.
