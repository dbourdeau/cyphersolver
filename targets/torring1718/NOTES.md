# Bavarian legation in Vienna, 1718-1719 (BayHStA, Gesandtschaft Wien 129 and 131): code rebuilt and tested; four minutes read in part

Status: in progress; two minutes **read in part**. Four letters from Munich carry their decipherment of the time between the lines; they gave the key. The key was **tested on pages kept out: 92 of 98**. It was then used on two minutes written in Vienna, on which we found no clear text: **331 of 442 enciphered words (0.749) come from glossed values, 100 more rest on a deduced value, 11 are not read**. Another 43 numbers stand for persons or places; with them counted as open, as the read share in `profile.json` does, it is **331 of 485 (0.682)**: 217 of 315 in the express minute, 114 of 170 in that of 29 January. This is below the 80% needed to close a partial reading, so the target stays open.

**Added: a minute of 4 January 1719 from the next volume but one (Wien 131) uses the same code.** The first test of this, fixed in advance, **failed** (-2.008 against -1.977 for the best permuted key); a second test, designed after that failure and run once on five images nobody had opened, **passed** (-2.316 against -2.819). See "The minute of 1719". **168 of 209 enciphered words (0.804) come from glossed values, 40 more are probable, 1 is not read**; 77 code numbers of persons are not counted. With all 77 counted as open, as the review of #3380 did for the two minutes of 1718, it is 168 of 286 (0.587). With only the numbers that have no value from a gloss counted as open (723 the Emperor and 735 the Electoral Prince are glossed, 23 places), it is **191 of 286 (0.668)**, the figure in `profile.json`. The four names from the reply are not counted as read.

**Added: the next minute, 19 January 1719** (Wien 131, images 018-024), with the same key: **154 of 201 enciphered words (0.766) come from glossed values, 44 are probable, 3 are not read**; 58 code numbers of persons or places are not counted. Counted as for the minute of 4 January (723 and 735, 14 places, read; the other names open), it is **168 of 259 (0.649)**, the figure in `profile.json`. A reading only: no new test.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images.

## Documents

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft Wien 129**, 321 images: https://www.gda.bayern.de (digital object 8296212a-64d0-4154-b609-ea405f6634f7). 22 images were taken at full size, by hand in a browser.

| Piece | Images | Clear text |
|---|---|---|
| Letters signed de Wilhelm, Munich, 11, 18, 21 and 25 January 1718, with postscripts | 047-050, 029-033, 017-018 left, 011 right-013 | glosses above or below the numbers |
| Minute to de Wilhelm, by express, undated | 040-044 | none found |
| Minute to de Wilhelm, 29 January 1718 | 008-011 left | none found |

**Gesandtschaft Wien 131** (January-April 1719), 258 images, digital object c9782529-5e33-4a23-b405-24d1f59ddb8d. 19 images were viewed at full size in a browser, one at a time; images 018 to 025 later the same day, in the same way.

| Piece | Images | Clear text |
|---|---|---|
| Minute "A S. A. S. E., ce 4 Janvier 1719" | 004-012 left | none between the lines; **its answer, in clear, is in the same volume** |
| Reply of the Elector Max Emanuel, Munich, 11 January 1719 | 014-017 | in clear, not enciphered |
| Minute "à S. A. S. E., ce 19 du mois de Janvier 1719, par une Estaphette" | 018 right-024 right (endorsed on 025 left) | none found on 018-025 |
| Used for the tests only, no reading given | 154, 183; 054, 056, 077, 223, 243 | no gloss seen on these images |

The envoy in Vienna is taken to be Count Törring: the volume is listed under that name in our survey, and the undated minute sends a letter to "Madame de Thering". The minutes are not signed. The rest of the volume was left aside (about 60 more images with glosses or numbers).

Terms of use: the Bavarian State Archives put their digitised items under CC0 or the Public Domain Mark and ask for archive and shelfmark (https://www.gda.bayern.de/en/footer/nutzungsbedingungen/, read 23 Dec 2026). They say nothing about AI analysis or text mining. No image is copied here.

## What the minutes say

See `reading/minutes_en.md`. The subject is the marriage of the Electoral Prince of Bavaria. In the express minute the envoy is relieved at a counter-order from Munich, reports that the Emperor "could not declare for" the Electoral Prince without declaring also about the Prince of Saxony, and passes on talk about Counts Sinzendorf and Flemming and the peace with the Turks. On 29 January he tells his correspondent not to take alarm, says the Saxons are as weary of the uncertainty as the Bavarians, and complains that at so haughty a court one must be feared, not loved.

## The minute of 1719

See `reading/minute-1719_en.md`. The envoy reports two talks on the marriage of the Electoral Prince with an archduchess: Prince Eugene thinks the Emperor must be pressed in the end, Count Starhemberg fears to press him; both speak of the rival Saxon match, and the envoy also asks for support at Münster, where the bishop has just died.

**The answer confirms the sense.** The Elector's clear letter of 11 January answers "vôtre relation du 4 de ce mois" and repeats it almost word for word: "voyant, que l'on n'insiste point sur le temps, il ne s'imagine, qu'on n'est pas pressé, et qu'ainsy jl n'a que faire de se presser non plus pour donner sa resolution"; in the minute *temps*, *pressé*, *se presser*, *donner sa resolution* are in code. It also names the two speakers, Prince Eugene (761) and Count Starhemberg (764), and quotes the Emperor's German answer to the Empress Amalie (725). Prince Eugene (761) and Count Starhemberg (764) also stand in the express minute of 1718, where they were open numbers; `decryption/` shows them, the counts of 1718 are left as they were. These names, and 776 for the Elector as addressee, are given as probable. The reply was read by the coordinating agent before the words were divided, so it is a check of sense, not a blind test. The second reader did not see it.

**Is it the same code? Two tests, in this order** (`verification/wien131-1719/`, protocol hashed locally before any image was opened by the coordinating agent; key of 1718 unchanged, grades A and B):

| Test | Images | Result | Best of 5,000 permuted keys | |
|---|---|---|---|---|
| 1. All letter triples | 154, 183 | -2.008 | -1.977 | **failed** |
| 3. Only triples that straddle two numbers | 054, 056, 077, 223, 243 | -2.316 (244 junctions, 60 required) | -2.819 | passed |

After the failure we looked at the text, saw French, and supposed that test 1 is weak because triples inside long values (*prince*, *ministre*) stay good French when the key is shuffled. Test 3 leaves them out. It was tried on pages already seen (`CALIBRAGE.txt`), written down and hashed (`AMENDEMENT-2.md`), then run once on five images chosen by number. Test 2, on glossed letters of volumes 132 and 133, was planned and not done. 407 of the 533 numbers on which both copies agree have a value in the key of 1718; with the key of the Mörmann reports of 1730-35 (row 582), 45.

**Second reader.** Another agent received the numbers and glossed values, not our reading nor the reply. It gave the same value for all 24 unknown numbers, 17 as sure and 7 as probable. We count them all as probable.

**Doubtful places.** Slips of the writer, or so we think: 466.679 and 565.679 for 566.679 *Saxe*; 472 for 427 in Father Salerno's name (006 left), left as a gap. The gloss *gra* of 290 (one place, 1718) does not fit *gr-as* and *gr-o-s*: now *gr*, grade C. 757 (father of an only son, "of return to Saxony") should be the King of Poland, Elector of Saxony; 727 and 728 should be the two archduchesses; not put in the key. The German words on image 010 are not all legible. In seven places a number was settled from the second copy or the context; they are marked in the transcription.

## The minute of 19 January 1719

See `reading/minute-19jan1719_en.md`. The envoy is about to ask the Emperor for an audience on the marriage of the Electoral Prince (735) with 727. Prince Eugene (761) coaches him: mention the letter, do not ask for a secret assurance, since what the Emperor had written two years before was hardly less. They talk of who may safely inform the Empress Amalie (725), of secret negotiations of 742 and Cardinal Alberoni, and of the two bishoprics of Münster and Paderborn. Count Starhemberg (764) blames the Emperor's irresolution; his wife "is accused of not having so much delicacy" about presents. A lady, 780, with great credit with Prince Eugene, must be humoured "in every way imaginable"; a chimney-piece is on its way to her.

**Copies.** Two blind copies: 349 of 365 numbers agree without a doubtful figure (the two numbers of image 025 included). A word that rests on one of the others is never counted as sure. Most of the clear text is the second copy; three clear words were settled on the image (*recevrai*, *s'entretenoit*, *extremement*).

**Second reader.** Another agent, given the numbers and the values of the key (grade C included), without our reading, has the same word, as sure, for every word we count as sure. For the 13 numbers without a value that we had filled in before seeing its answer, it gives the same 13 values, 10 as sure: 51 *ant*, 53 *apres*, 77 *aupres*, 99 *be*, 294 *h*, 365 *lo*, 500 *pouvoir*, 517 *publi*, 553 *ro*, 642 *va*. Each falls in its alphabetical place. These ten are now in `key.tsv` as grade C. The other three, 233 *Espagne*, 518 *pui* and 537 *rai*, and its own 502 *premier* and 112 *bu*, are proposed here only.

**Doubtful places.** 561 (019 right) is perhaps 761, "lui, Prince Eugene". 260 *fau* closes *referendaire*, where 206 *e* is expected; 575 *sen* follows 336 *interet*, where 565 *s* is expected; "l'appui le fort" lacks *plus*: slips of the writer, we think. "Louant sa maison" can be "praising" or "renting" her house. 23 and 77? (018 right) end a passage only partly struck out. 72? "gives you hope of that" and "will not give a second benefice any more": the line first written there, struck out, has "le Pape 722", so 722 may be the Pope; not put in the key. 727 is the intended bride, so one of the two archduchesses. 742, 780, 784, 785, 787 and 789 are open. 780, a woman close to Prince Eugene, makes one think of Countess Batthyány; that is general knowledge, not in the text.

Image 025 right begins another draft, almost all in clear ("Je fus hier à l'audience de ..."): the audience itself. It has two numbers. It is copied in `verification/wien131-19jan1719/copies/`, not published as a reading; its continuation was not looked at.

## The code

A **one-part code in French alphabetical order**: 23 *a*, 67 *au*, 119 *ce*, 177 *de*, 217 *en*, 354 *la*, 499 *pour*, 522 *que*, 565 *s*, 607 *te*, 649 *ve*, 692 *un*; then a few numerals, and persons and places from 723 on (723 the Emperor, 734 the Electress, 735 the Electoral Prince, 775 Munich; 765, 786 and others have worn glosses). The program that made the key knew nothing of the order: it is a check of its own.

`key.tsv`, 337 lines: 120 of grade A (same gloss in both copies, two places at least), 102 of grade B, **106 of grade C** (deduced from the context and the alphabetical place, or read from a worn gloss) and 9 names (N: 5 from worn glosses, 4 from the clear reply of 1719). It is not the syllabary of 1723 used by the same court in Gesandtschaft Wien 144 (pull request 3366).

## Test

Protocol hashed before any transcription (`verification/PROTOCOLE.md`). Held out: the letter of 21 January and a postscript slip (images 017-018 left, 013 right).

| | Result | Best permuted key (5 seeds of 1,000) | Required |
|---|---|---|---|
| Grade A values equal to the gloss | **92 of 98 (0.939)** | 0.163 | 0.80, 60 places, 0.30 above |
| Letter triples of the two minutes | -1.970 | -2.045 | above every permuted key |

One measure each. The second margin is small: the copies used for it still had the misread sign described below. With the sign read as 8 it is -1.959 against -2.110; that second figure was not a test.

## The open 8

Both copyists of the undated minute wrote 539, 469, 592 where the key has 538 *re*, 468 *par*, 582 *si*. The hand makes one sign in two strokes, a small c and a short bar, unlike its closed 9. **This was noticed after the key had been applied** (`verification/AMENDEMENT-1.md`). Two new agents copied the numbers by shape alone, without being told what was expected: 486 of 489 groups agree. Read as 8, 54 of the 71 numbers with this sign are in the key; read as 9, 21. It is taken as 8 everywhere.

## Second readings

- **Clear text, copied again.** An agent masked every number, others copied the glosses and clear words from the masked images. Against the first copy: 122 differences in about 2,900 letters of gloss (mostly worn letters and word ends), 16 in about 7,700 letters of clear text.
- **Second reader.** Another agent received the numbers of the minutes with only the glossed values, not our reading. Of 82 deduced values it reached the same one for 76, another for one, and none for five. The differing value (185, *depuis* or *dernierement*) and 505 (*pretexte*?) were put back as gaps. We still count every deduced value as probable, never as sure.

## Doubtful places

- 40 *allemand*, 338-683-206 *joye*: the number replaces that very word, struck out but legible on the sheet.
- Written 772 (044 left): we read 372 *ma*, for *mariage*.
- 458 (044 right): "is not yet ‹458›"; 548 *retour* would fit, a slip of the writer. 331 (041 left): 381 would fit, for *manqué*. 599 (042 left): *sujet* does not fit; 499 *pour* would. All three are left as gaps.
- 008 right, line 13: 371 and 69 give no sense.
- "Father Tenman" and "Father Salerno" may be the Jesuits Tönnemann and Salerno; not checked.

## Prior art (23 Dec 2026)

No key and no edition found. Searched: this repository, its pull requests and issues (catalogue row 582 is another Bavarian envoy in Vienna, 1730-1735); DECODE's public search ("Törring", "Bayerisches Hauptstaatsarchiv": no record; "Gesandtschaft": Saxon ones only); two web searches. The life of Törring in the *Allgemeine Deutsche Biographie* tells of the mission of 1717 and the marriage talks but quotes no letter. **Not done:** Cryptiana and HCPortal page by page, printed studies of the marriage talks. We do not claim that these minutes are unknown.

For 1719, searched the same day: this repository, pull requests and issues (only this folder); DECODE's public search ("Bayerisches Hauptstaatsarchiv": no record); one web search for an edition of Törring's reports (none found). For the minute of 19 January: the pull requests and issues again and one more web search (none found); DECODE was not asked again.

## Remaining gaps

- Minute of 19 January 1719: 44 words that rest on a deduced value or on one copy, three not read, persons 727, 742, 780, 784, 785, 787, 789 - blocker: workable; the minutes that follow it in the volume may name them.
- Minute of 4 January 1719: 40 words that rest on a deduced value, one not read, persons 757, 727, 728, 733, 736 and 756 - blocker: workable; volume 131 holds many more minutes in this code, volumes 132, 133, 140 and 143 have glossed letters.
- Persons and places from 723 on - blocker: workable; only a few carry a gloss, mostly worn; other letters of the volume may name them.
- 11 words not read and 100 that rest on a deduced value - blocker: workable; about 60 more images of the volume carry glossed letters or minutes, not taken at full size.

## Escalation

- [ ] siblings: about 60 more images of the same volume with glosses or numbers, not used.
- [x] clear-pages: four letters with the decipherment of the time; none found for the two minutes.
- [x] known-keys: not the syllabary of 1723 (`mirandola1723`); catalogue row 582 is another envoy, 1730-1735.
- [ ] print: see "Prior art"; studies of the marriage talks not searched.
- [x] key-rebuild: 81 values deduced from the context and the alphabetical place, grade C.
- [ ] retry: once more glossed letters are copied.

## Limits

- Volume 131 holds many more enciphered minutes (our survey guessed 8,000 to 10,000 numbers). Only the minutes of 4 and 19 January 1719 are read here. Neighbouring images 003-026 were looked at in small size and the images listed above at full size; we do not say that the volume has no clear text elsewhere.

- All copyists and readers are Claude agents; blind copies are not fully independent.
- Before the protocol was written, the coordinating agent had seen all images reduced to about 1,000 pixels, held-out pages included, to know the layout.
- Hashes are local only (`verification/GEL.txt`). Instructions to the copyists are hashed there but not included, because they name local folders.
- Protocol, programs and copies are in French or carry French comments.
