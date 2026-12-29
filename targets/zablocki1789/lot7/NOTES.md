# Lot 7: Zabłocki, Berlin 1782 (ZbPop 19), Nos 1–2 and 12–66

**Status: decoded, not read.** One AI reader made the transcription, the readings and the translation. There is no blind second copy, and no person has checked anything. No share of words read is given.

* Source: AGAD Warszawa, Zbiór Popielów 19, scans 3–8 and 31–146 (`scan-links.tsv`). Catalogue 423. Bernard Zabłocki, Berlin, to the minister addressed as "Monseigneur", 1 January to 31 December 1782.
* With lot 6 (Nos 3–11) this covers all the cipher we found in the volume. Nos 25, 26, 34, 38, 40, 42, 45, 49, 50, 56 and 62 are not in their place in it.
* Follows issue #4493 and PR #4811. Contributed by Krzysztof Atlasiewicz, with Claude (Anthropic). Text, transcriptions, readings, translations and added values CC BY 4.0. Images are linked, not included; their reuse terms were not confirmed.

## The key
Not ours: key B v4, `../lot4/key/key_B_v4.tsv` (Malcolm McBratney's key B, completed by Brice Dudout), used unchanged.

`added-values-no1-66.tsv` holds 407 values added from context (217 A, 165 B, 25 C), punctuation included. A = two or more contexts or a place in a number or weekday sequence, B = one context, C = guess. It replaces the two value files of lot 6 for Nos 1–66. `../lot6/decode.py` marks added values with `*`.

Four of the added values stand in place of an S or P value of the key: 86 (key: ier) janvier, 475 (rompu) rom, 609 (u) venu, 1096 (devoir) de. In `decryptions/` the added value is printed: 475 five times, 609 24 times, 1096 four times. The test below uses the key's own values. (Maintainers' note, 29 December 2026.)

## A period decipherment on scan 76
On scan 76, left page, an old hand wrote the clear text between the lines of four lines of cipher of No 29 (4 June 1782; `s76L01`–`s76L04`):

> dans le tems que le Roi de Prusse est serieusement occupé avec ses manoeuvres, ses Freres s'amusent à recevoir des visites dans les Chateaux de Plaisance où ils resident

Of the 55 text groups in these lines 54 agree with key B plus the added values (one more group is a comma); 5 of the 54 rest on an added value. The 55th gives 3758 = (Roi de) Prusse, where the key has "eprusse". We found no other interlinear text in the volume. This checks four lines, not the rest.

## Test
Same test as lot 6: French letter 4-grams across group junctions, S and P values of key B v4 only (no added value), against 1,000 shuffled keys. Not pre-registered, not in the `tools/holdout` format. "Scans" are those with cipher lines.

| No | Date (1782) | Scans | Groups | With an S/P value | z | Rank |
|---|---|---|---|---|---|---|
| 1 | 1 January | 4 left–5 left | 780 | 626 | 16.9 | 1/1001 |
| 2 | 8 January | 6 right–7 right | 598 | 497 | 13.2 | 1/1001 |
| 12 | 26 February | 31 right–33 left | 714 | 580 | 14.5 | 1/1001 |
| 13 | 5 March | 35 right–37 right | 1102 | 919 | 15.8 | 1/1001 |
| 14 | 12 March | 38 right–40 left | 748 | 623 | 15.1 | 1/1001 |
| 15 | 19 March | 40 right–41 right | 633 | 511 | 12.8 | 1/1001 |
| 16 | 26 March | 43 left–44 left | 491 | 386 | 12.6 | 1/1001 |
| 17 | 6 April | 44 right–45 right | 692 | 558 | 15.6 | 1/1001 |
| 18 | 13 April | 47 left–48 right | 920 | 747 | 15.8 | 1/1001 |
| 19 | 23 April | 51 left–52 right | 304 | 244 | 13.9 | 1/1001 |
| 20 | 27 April | 53 right–56 right | 1178 | 980 | 13.9 | 1/1001 |
| 21 | 30 April | 58 left–58 right | 487 | 419 | 12.8 | 1/1001 |
| 22 | 4 May | 60 right–61 right | 354 | 284 | 11.0 | 1/1001 |
| 23 | 11 May | 62 left–63 left | 603 | 493 | 14.7 | 1/1001 |
| 24 | 14 May | 65 right–66 left | 350 | 280 | 12.0 | 1/1001 |
| 27 | 25 May | 68 left–70 right | 903 | 704 | 13.7 | 1/1001 |
| 28 | 28 May | 71 right–72 right | 491 | 412 | 13.0 | 1/1001 |
| 29 | 4 June | 73 right–76 left | 573 | 451 | 10.4 | 1/1001 |
| 30 | 11 June | 77 right–78 right | 689 | 550 | 16.5 | 1/1001 |
| 31 | 15 June | 79 right–81 left | 888 | 737 | 13.9 | 1/1001 |
| 32 | 22 June | 81 right–83 left | 835 | 674 | 14.8 | 1/1001 |
| 33 | 25 June | 85 left–85 right | 220 | 175 | 9.8 | 1/1001 |
| 35 | 6 July | 86 right–87 left | 133 | 109 | 9.2 | 1/1001 |
| 36 | 9 July | 88 right–91 right | 1074 | 879 | 15.9 | 1/1001 |
| 37 | 13 July | 92 right–93 right | 552 | 464 | 13.0 | 1/1001 |
| 39 | 23 July | 94 right–96 left | 870 | 700 | 15.1 | 1/1001 |
| 41 | 13 August | 97 right–98 right | 644 | 513 | 13.0 | 1/1001 |
| 43 | 24 August | 99 right–102 right | 1118 | 914 | 15.7 | 1/1001 |
| 44 | 7 September | 103 right–105 right | 1078 | 882 | 15.9 | 1/1001 |
| 46 | 17 September | 107 right–108 right | 546 | 446 | 14.9 | 1/1001 |
| 47 | 24 September | 109 right–110 right | 596 | 473 | 13.5 | 1/1001 |
| 48 | 28 September | 111 right–113 right | 1253 | 1027 | 17.4 | 1/1001 |
| 51 | 15 October | 116 left–116 right | 475 | 378 | 12.1 | 1/1001 |
| 52 | 19 October | 118 right–120 right | 1159 | 941 | 15.8 | 1/1001 |
| 53 | 29 October | 122 right | 840 | 667 | 15.6 | 1/1001 |
| 54 | 2 November | 124 right | 850 | 698 | 16.2 | 1/1001 |
| 55 | 9 November | 127 left | 74 | 56 | 3.4 | 1/1001 |
| 57 | 19 November | 128 right | 599 | 464 | 13.9 | 1/1001 |
| 58 | 23 November | 130 right | 234 | 186 | 9.2 | 1/1001 |
| 59 | 26 November | 132 right | 768 | 625 | 14.6 | 1/1001 |
| 60 | 3 December | 134 right | 447 | 366 | 10.6 | 1/1001 |
| 61 | 7 December | 137 left | 356 | 289 | 11.1 | 1/1001 |
| 63 | 14 December | 138 right | 599 | 467 | 14.0 | 1/1001 |
| 64 | 21 December | 140 right | 677 | 538 | 12.7 | 1/1001 |
| 65 | 24 December | 142 right | 118 | 97 | 8.2 | 1/1001 |
| 66 | 31 December | 144 right | 506 | 425 | 13.3 | 1/1001 |

In total 24,454 of 30,119 groups (81.2 %). No 55 is short, so its result is weak (z = 3.4).

## Numbers and dates
The codes run in sequences:

| Codes | Meaning | Support |
|---|---|---|
| 86–97 | January–December | 90 = May (princess's birthday, 7 May), 93 = August, 96 = November |
| 108–114 | Monday–Sunday | 108: Monday 25 November 1782; 113 = samedi (No 11); 114 = dimanche is in the key |
| 115–145 | 1–31 | "dimanche 124" in No 57: 10 November 1782 was a Sunday |
| 146–152 | 40, 50, 60, 70, 80, 90, 100 | No 63: numbers 181, 182, 183 of a Hamburg newspaper, found in print (see Outside checks); No 41 cites his own "numéro 39", No 54 "numéro 52", and the contents fit |
| 156, 157 | thousand | 156: "deux mille ducats" (No 29); 157 is only probable |

The third column gives what was tested; the rest follows from the order. Codes 86–88, 94, 95, 97 and 145 were not met in these meanings.

## Corrections to lot 6
The author did not edit lot 6. The maintainers applied the transcription corrections there on 29 December 2026, after a look at scans 9 and 22.

* Transcription: `s09L08` (No 3) should have `1094_d` and `1082_d`, not `1094` and `1082`; `s22R03` (No 8) `1094_d`, not `1094`. The small letter was missed. The reading "de" does not change. The added value 1094 = de is therefore withdrawn (the key has 1094 = destin, 1094_d = de).
* Added values changed: 1214 gou → gouvern, 1214_c gout → gou, 1089_c de → dep.
* Sums that can now be read: No 3 (`s09L17`–`18`) "cent 50 mille écus", 150,000; No 4 (`s11L11`) "90 mille écus" and (`s11R04`) "numéro 95"; No 5 (`s13L07`) 115 150 156, taken as 180 thousand. The sums in Nos 3 and 4 rest on 157 = mille, which is probable, not proven.

## Inside checks
Cipher against ordinary script in other despatches of the volume.

* Möllendorff at Potsdam from 22 November: cipher in No 59; in clear in No 60 he says that, contrary to his last report, it did not happen.
* Anhalt and Stutterheim: cipher in No 58, clear in No 60.
* The edict on divorces: announced in cipher in No 59, sent in clear with No 61.
* The King of Poland's speech: clear in No 55, cipher in Nos 57, 59 and 63.
* Goerne's sentence: cipher in No 20, his transfer to Spandau in clear in No 22.

## Outside checks
Support for names and events, not for the wording. PC 46 = *Politische Correspondenz* 46 (friedrich.uni-trier.de/de/politKorr/46/PAGE).

**In print, with the numbers.** Nos 59 and 63 name newspaper issues by number, in cipher, and the issues contain what the despatches say.

* No 63 (14 December): the King of Poland's speech is printed in "les numéros 181, 182 et 183" of the *Nouvelle Gazette de Hambourg*. *Kayserlich privilegirte Hamburgische Neue Zeitung* 1782, nos [181](https://img.sub.uni-hamburg.de/kitodo/PPN1012334872_17821112/PDF/PPN1012334872_17821112.pdf) (12 November), [182](https://img.sub.uni-hamburg.de/kitodo/PPN1012334872_17821113/PDF/PPN1012334872_17821113.pdf) and [183](https://img.sub.uni-hamburg.de/kitodo/PPN1012334872_17821115/PDF/PPN1012334872_17821115.pdf) (15 November): beginning, continuation and "Beschluß" of the speech of 23 October. Read through the machine text of the PDFs, not on the page images. The supplement to no 173, also cited, was not seen.
* No 59 (26 November): Büsching's sheet no 47 prints the speech, corrects no 43 and calls the diet a "mouvement tumultueux". Büsching, *Wöchentliche Nachrichten* 10, no 47, 25 November 1782, [p. 369](https://www.digitale-sammlungen.de/en/view/bsb10429069?page=379): the article on Poland in no 43 needs corrections, the diet went "höchst tumultuarisch", and the speech of 23 October follows in French.
* No 63: Büsching has promised to print the Polish correction in the sheet "qui paroîtra lundi". No 50 is dated Monday 16 December and opens with corrections to no 43 ([p. 393](https://www.digitale-sammlungen.de/en/view/bsb10429069?page=403)).
* No 57: Büsching on the king's gift to Pfleiderer: same volume, [pp. 139–140](https://www.digitale-sammlungen.de/en/view/bsb10429069?page=149).

**Zabłocki himself.** No 47 (24 September): over the road at Danzig Hertzberg "me menace d'user de représailles et de couper même la communication de l'eau de la Radaune". R. Damus, *Zeitschrift des Westpreussischen Geschichtsvereins* 20 (1887), pp. 104–105 ([text](https://archive.org/details/dlibra.bibliotekaelblaska.pl.Heft20.19621080)), from a letter of the Danzig agent Wewer of 16 September 1782: Hertzberg, very angry, threatened "dem Gesandten Zablocki" with reprisals "zu Wasser und zu Lande". The Radaune is not named there. Same work: Dolgorukov's help in the Scharpau affair (p. 102; Nos 36, 39) and Lindenowski's appointment in September 1782 (p. 105; No 47).

**Others.**

* No 1: a son of the Prince of Prussia born 30 December 1781 (Prince Henry).
* No 2: the Prince of Württemberg born in Pomerania: Frederick, Treptow, 6 November 1754 ([Deutsche Biographie](https://www.deutsche-biographie.de/sfz56995.html)).
* No 12: Courrier du Bas-Rhin no 15 and the "sept tours", PC 46 pp. 517–518. Both numbers are in cipher.
* No 14: Durazzo, p. 580. No 15: the Bishop of Cracow, pp. 542–543. No 16: Prince Frederick, Finland and a house in Petersburg, p. 563; Goertz and Osterman, p. 582.
* No 20: Goerne's life sentence ([Archivportal-D](https://www.archivportal-d.de/item/JSNWHXAY5FSM33MQTHU6LPI4VB4ECTN7)).
* No 27: Leopold of Brunswick major-general in 1782 ([Deutsche Biographie](https://www.deutsche-biographie.de/sfz50423.html)).
* No 47: Lindenowski, Prussian resident in Danzig ([Archivportal-D](https://www.archivportal-d.de/item/OTPSMJG5STOWMJAG3YA73JNUVDMNQ5LM)).
* No 48: Ramin commanded against the king in the Potsdam manoeuvres. Plan of 21 September 1782: "II. Armee unter Generalleutnant von Ramin" ([HAPuls](https://www.hapuls.de/node/5718)).
* No 66: the prince's mistress marries his valet and will go to Dessau. Wilhelmine Encke and Ritz, Dessau, January 1783 ([ADB, Lichtenau](https://www.deutsche-biographie.de/downloadPDF?url=sfz51045.pdf)); the ADB says there was no lawful marriage.
* Nos 52 and 54: Bismarck, envoy in Denmark, minister in 1782 ([Deutsche Biographie](https://www.deutsche-biographie.de/sfz7073.html)). No 52 gives it as a forecast, No 54 as a fact.

## Where the text disagrees with other sources
* Nos 12 and 17 report the king ill; his own letters of those days in PC 46 do not mention it.
* Nos 44 and 46 expect the Grand Duke Paul in Vienna in September; he arrived on 4 October.
* No 12, in ordinary script: Schimmelmann dead "à l'age de 59 ans"; by his birth date he was 57.

## Not confirmed
The shot at King Stanislas Augustus (No 1, reported as a rumour); the abbé du Val-Pyreau's mission to the pope (Nos 20, 23); the secretary Günther (Nos 39, 43); the secret mission to the Swine (No 43); the two pamphlets (No 44); the Bavarian exchange (No 52); the ass's head (No 54).

## Transcription doubts
* A group marked `?`: `s58R07` (No 21, after 75), `s61R05` (No 22, last), `s68L16` (No 27, after 2058), `s72L19` (No 28, after 1143). The mark stands alone and takes the place of a group that could not be read.
* Two groups were read again on the scans after the context raised a doubt: `s133L04` (No 59) 1080, first read 2080; `s112R13` (No 48) 605_c, first read 605_f. The first is clear on the image, the second is not certain.
* `s120L13` (No 52): 1134 stands where "et" (1143) is expected; the image has 1134, probably a slip of the writer.
* The small letters under groups (`_a`, `_b`, `_d`) are the likeliest errors: they are faint, and lot 6 had three missed ones.
* A few letters fit neither the count of cut endings nor the context and may be misread or slips: 1084_c (No 20), 612_b (No 12).

## Checked by the maintainers
An AI agent that knew the text, 29 December 2026: all 46 decryptions and all counts of the test table were made again from the files and agree; the test was run again for Nos 12, 29, 55 and 63 with the same result. On scan 76 the 56 groups of the four lines and the clear text above them agree with the files. No other page of this lot was compared with the scans.

## Remaining gaps
* About a fifth of the groups have no S or P value in key B.
* 660 (No 1) is unread. 1095 rests on one place. 3763 (No 48, a town beside Danzig) as Thorn is a guess. In No 1 "1771 et 1772" the hundreds are inferred.
* Holes are marked in the texts, but not every supplied word ending is. `decryptions/` is the unedited output of the key with the added values.
* Passages in ordinary script are summarised, not transcribed (No 12 is transcribed).
* No Warsaw clear copy was searched for, and Kucharski (2000) was not consulted. Zbiór Popielów 20 was not looked at.
* A second transcription by a reader who does not know the text has not been made.

## Files
`transcriptions/` and `decryptions/` (one file per despatch), `texts-french.md`, `texts-english.md`, `added-values-no1-66.tsv`, `scan-links.tsv`. Scripts from lot 6. From this folder:

    python3 -I ../lot6/decode.py ../lot4/key/key_B_v4.tsv transcriptions/no12.txt added-values-no1-66.tsv
    python3 -I ../lot6/key_test.py ../lot4/key/key_B_v4.tsv transcriptions/no12.txt ../lot4/CLEAR_TRAINING.txt 1000

In a transcription `s24R01` is scan 24, right page, line 1; `_a` is a small letter under the group; `?` stands for a group that could not be read.
