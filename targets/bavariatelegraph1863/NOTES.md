# Bavarian telegraph code, Vienna legation, 1863-67 (BayHStA, Gesandtschaft Wien 1704, 1705, 1706 and 1708): partial keys from clear texts of the time

Status: **mostly already known from clear texts of the time; the legation's own code book of 1827 is known since 25 Dec 2026 and gives every open piece**, the telegram of 28 April 1863 and the four telegrams of 1866-67 without a clear text among them; 1866_332 stays read in part (83 of 88 words, 94.3%, strict count); no write-up (whether to make a page is for the maintainers to decide).

## 25 Dec 2026: the code book of 1827 (Jacob Houtrouw, issues #3814 and #3820)

This section wins over everything older below. Jacob Houtrouw (TheLightningCount), with Claude, CC BY 4.0. Files in `codebook1827/`.

- **The key:** two folding tables "pour Vienne, mai 1827, Lett: a.", BayHStA, Gesandtschaft Wien 1554, images 44-53 (CC0). Numbers 1001 to 3800: 2,570 values in the first hand, 63 names put in later, 167 blanks used as full stops. `key_book.tsv` has all 2,800.
- **The rebuilt keys** (`key.tsv`, `key_1866_*.tsv`, Brice Dudout) stay as they were: 445 of 502 values agree with the book, 43 get another word or another cut (1354 pousser, 2450 voit, 2754 ennemi, 1917 trouver, 1653 ee, 1600, 1660 and 1900 blank ...), 14 were slips of the clerks. The list is in issue #3814.
- **The fourteen open pieces** are decoded again: 672 of 689 words by the strict count (a word with a doubtful sign, a slip or a hole does not count). v172 has one group without sense, 3056.
- **Thirty-five more pieces** of 1859 to 1870 (Gesandtschaft Wien 1698, 1699, 1700, 1702, 1709, 1712): 1,034 of 1,048 words. 34 of them have a clear text of the time.
- `python codebook1827/replay.py` looks up every group.
- Corrected groups: 1866_341 2663 -> 2668 and 233? -> 2336; 1866_342 1436 -> 1486, 1935 -> 1635, 1501 added; 1866_332 2957 -> 1957; 1866_314 1672 3117 -> 1678 2117; 1867_275 204?, 272?, 249? -> 2040, 2720, 2498 (from the working slip, Wien 1709, image 456). `transcription/` keeps the first readings.
- Image 268 of Wien 1708 (Malaisé) is read in `../malaise1866`. Two telegrams of 1870 in volume 1712 are in the two-figure disk of `../bavariaparis1870`.
- No person has checked the copy of the book or the transcriptions.

- **1863-64**, nine pieces (volumes 1704 and 1705): the sections from "Documents" on.
- **1865-67**, twenty-five pieces (volumes 1706 and 1708): the next section.

No claim is made that any of these texts is read for the first time: the main editions could not be opened.

Contributed by Brice Dudout, with Claude agents. No person has checked the transcriptions or the keys against the images.

## The telegrams of 1865-67: the same code

Gesandtschaft Wien 1708 is the legation's political correspondence of 1866; image 275 carries a telegram of 4 April 1867. Count Bray was the envoy; Baron von der Pfordten the minister at Munich, Daxenberger his deputy in July 1866. Gesandtschaft Wien 1706 is that of 1865.

| Id | Volume, image | Date | From, to | Groups | In the measured key | With the added values | Clear text of the time |
|---|---|---|---|---|---|---|---|
| 1865_364 | 1706, image 364, left | 25 Oct 1865 | Bavarian legation, Vienna to Pfordten, Munich | 32 | 24 | 32 | yes |
| 1866_379 | 1708, image 379 | 27 Apr 1866 | Pfordten, Munich to Count Bray, Vienna | 10 | 8 | 8 | **none** |
| 1866_373 | 1708, image 373 | 5 May 1866 | Pfordten, Munich to Count Bray, Vienna | 14 | 12 | 12 | **none** |
| 1866_372 | 1708, images 372 and 374 | 5 May 1866 | Count Bray, Vienna to Pfordten, Munich | 10 | 10 | 10 | yes |
| 1866_360 | 1708, image 360 | 4 Jul 1866 | Count Bray, Vienna to Pfordten, Munich | 23 | 13 | 23 | yes |
| 1866_352 | 1708, image 352, right | 10 Jul 1866 | Count Bray, Vienna to Pfordten, Munich | 22 | 21 | 21 | yes |
| 1866_341 | 1708, image 341 | 12 Jul 1866 | Pfordten, Munich to Count Bray, Vienna | 49 | 34 | 44 | none for the first 29 groups |
| 1866_342 | 1708, image 342 | 12 or 13 Jul 1866 | Pfordten, Munich to Count Bray, Vienna | 59 | 52 | 52 | yes, in part |
| 1866_345 | 1708, image 345 | 13 Jul 1866 | Pfordten, Munich to Count Bray, Vienna | 30 | 25 | 25 | yes |
| 1866_348 | 1708, images 348-349 | 13 Jul 1866 | Count Bray, Vienna to Pfordten, Munich | 59 | 52 | 54 | yes |
| 1866_334 | 1708, images 334-335 | 15 Jul 1866 | Count Bray, Vienna to Pfordten, Munich | 65 | 62 | 62 | yes |
| 1866_340 | 1708, image 340 | 15 Jul 1866 | Pfordten, Munich to Count Bray, Vienna | 60 | 40 | 57 | yes |
| 1866_339 | 1708, image 339 | 16 Jul 1866 | Pfordten, Munich to Count Bray, Vienna | 34 | 24 | 31 | yes |
| 1866_336 | 1708, image 336 | 17 Jul 1866 | Pfordten, Munich to Count Bray, Vienna | 52 | 37 | 52 | yes |
| 1866_332 | 1708, images 332-333 | 17 and 18 Jul 1866 | Count Bray, Vienna to Pfordten, Munich | 101 | 91 | 93 | yes, in part |
| 1866_331 | 1708, image 331 | 20 Jul 1866 | Count Bray, Vienna to Pfordten, Munich | 23 | 22 | 22 | yes |
| 1866_326 | 1708, images 326-327 | 21 Jul 1866 | Count Bray, Vienna to Pfordten, Munich | 52 | 44 | 45 | yes, in part |
| 1866_314 | 1708, image 314 | 21 or 22 Jul 1866 | Count Bray, Vienna to Foreign Ministry, Munich | 32 | 23 | 24 | yes, in part |
| 1866_325 | 1708, image 325 | 22 Jul 1866 | Munich to Bavarian legation, Vienna | 77 | 44 | 76 | yes |
| 1866_320 | 1708, images 320-321 | 24 Jul 1866 | Daxenberger, Munich to Bavarian legation, Vienna | 119 | 66 | 113 | yes |
| 1866_312 | 1708, images 312-313 | 26 Jul 1866 | Daxenberger, Munich to Count Bray, Vienna | 73 | 60 | 64 | yes, in part |
| 1866_303 | 1708, images 303-304 | 27 Jul 1866 | Daxenberger, Munich to Bavarian legation, Vienna | 103 | 65 | 95 | yes, in part |
| 1866_346 | 1708, images 346-347 | July 1866, no day | Count Bray, Vienna to Pfordten, Munich | 63 | 59 | 59 | yes, in part |
| 1866_284 | 1708, image 284 | no date, July 1866? | Count Bray, Vienna to Munich | 10 | 10 | 10 | yes |
| 1867_275 | 1708, image 275, foot of the sheet | 4 Apr 1867 | Count Bray, Vienna to Prince Hohenlohe, Munich | 30 | 15 | 21 | **none** |

**Already known from their clear text of the time**: all but the four below. Where the draft or the gloss has holes, the piece is marked "read in part".

**Without a clear text, read in part or (1866_379, 1867_275) decoded, not read** (letters in square brackets are guesses from the context, never sure; numbers are groups without a value):

| Id | With the key | Open |
|---|---|---|
| 1866_373 | Est-il [2970] que tout[e l'] armée autrichien[ne] est [2547]se en état de guerre ? | 2 of 14 |
| 1866_341, first 29 groups | Les forces prussien[nes] sont [2536]. Nous somm[es] [1337] du huit[ième] de [1786] [3284]. L'armistice est d'une urgence grand[e]. Dans huit jours les Prussiens seront à (Vienne ...) | 4 of 29 |
| 1866_379 | Si l'Autriche veut [la] guerre, elle [1297] a abandon[...] par [1383]. | 2 of 10 |
| 1867_275 | On ne croit pas [204?] à un[e] guerre [3268]. Si elle [2262]ait, l'Autriche est [2671] à rester [3204] et [1098]ait [272?] les [3044] ses résolution[s] [249?]. | 9 of 30, three cut at the edge |

1866_373 and 1866_379 use values of the measured key only; 1866_341 and 1867_275 also use values that are not measured. Bray's telegram of the same 5 May 1866 (1866_372: "Armement très considérable, mais pas encore pour l'armée entière") would fit as the answer to 1866_373. **That is a hint, not a proof.** No name is proposed for 1383.

Image 268 (undated, Malaisé for General von der Tann) has nine groups of letters in another system and is left out. Images 353, 354, 357 and 359 are in clear.

### Two keys, kept apart

- `key_1866_measured.tsv`: **364 values, frozen, then measured once.** It is the table of 1863-64 with the values of fourteen pieces of 1866; each value names its piece. S (153) = at least two agreeing uses; P (211) = one. It is given as measured, so three errors found later stand in it with a note (1258, 1917, 3247).
- `key_1866_added.tsv`: **135 values added after the measurements, each marked "not measured"**: 128 from the test pieces, 7 from Wien 1706, image 364. Three measured values are withdrawn at the same time as contradicted, so the working table went from 364 to 489 (a net 125) and then to 496.
- `key.tsv` stays the table of 1863-64, with the corrections given under "Key".

**Contradictions left open**: 1354 pourra (image 313) or pousse (340); 2450 verra (346) or voix (304); 2754 belligérantes (346) or ennemi (304); 2416 on (348) or Italie (360).

### Measurements

The score counts the known values that can be placed in order in the clear text. **It is not a share of words read.** The bar, written down before: at least 10 known groups, a score of 0.85 and 0.30 above the best of 2000 permuted keys. None of the permuted keys reached any observed score.

| Test | Known groups | In place | Best of 2000 permuted keys | Bar |
|---|---|---|---|---|
| Table of 1863-64 (148 values) on images 303, 304 and 284 | 40 | 37 (0.925) | 0.500 | met |
| **Main test: 364 values on telegram 5926 (images 303-304, 103 groups)** | 65 | 58 (**0.892**) | 0.308 | met |
| Same, only the 219 values new in 1866 | 27 | 23 (0.852) | 0.333 | met |
| 1866_339 | 20 / 24 | 0.950 / 0.958 | 0.450 / 0.375 | met |
| 1866_340 | 37 / 40 | 0.919 / 0.950 | 0.351 / 0.350 | met |
| 1866_336 | 36 / 37 | 0.944 / 0.946 | 0.361 / 0.351 | met |
| 1866_320 | 62 / 66 | 0.984 / 0.985 | 0.371 / 0.348 | met |
| 1866_325 | 41 / 44 | 0.976 / 0.955 | 0.488 / 0.455 | met |
| 1866_360 | 13 | 11 (**0.846**) | 0.462 | **missed** (below 0.85) |
| **Later control: 1865_364 (Wien 1706), 364 values** | 24 of 32 | 23 (**0.958**) | 0.375 | met |
| Same, only the values new in 1866 | 7 | 7 | 0.571 | too few to count |

Two figures stand for the two transcriptions. The last piece is the best control: it is of another year and volume, and its protocol was hashed before the operator had seen the sheet, its figures or its text. Its one value out of place is 2045, "l'autriche", where the text has "d'Autriche": the article is not part of the group.

**Limits**
- All freezes are local, without an outside time stamp: by this repository's convention these tests are indicative.
- The gloss of images 303-304 and the clear texts of 317, 334, 337, 338 and 360 had been seen before the table was made. They gave no value of the measured key.
- Two transcriptions by separate Claude agents agree on 1116 of 1182 groups (0.944), and on 32 of 32 for 1865_364. The second is the one in `transcription/`. **No person has read any of it.**
- The addendum to the second protocol took one line (1866_373 and 1866_379 dropped for want of a clear text) after the table was frozen and before the measurement; its valid hash is the one in `GEL-test2.sha256`.

Everything is in `verification/1866/` (in French): protocols, hashes, both transcriptions, tables, scripts, results. The scripts name the folder of 1863-64 as it stood on the contributor's machine; the same files are in `verification/`.

# The pieces of 1863-64

Nine pieces in the same code pass between the Bavarian Foreign Ministry or the King's cabinet at Munich and the Bavarian legation at Vienna. Eight have a clear text of the time in the same two volumes. The ninth, the telegram of 28 April 1863, has none and is **not read**.

## Documents

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft Wien 1704** (political correspondence 1863, 606 images) and **Gesandtschaft Wien 1705** (1864, 588 images, METS `https://www.gda.bayern.de/mets/1d14dc88-60bb-4e1b-990f-9cf7d7ba2a30`). No image is copied here. Both volumes were looked through at 600 to 900 pixels a double page; small figures between lines of prose could have been missed. The pieces below were read at 1800 pixels.

| Id | Piece | Groups | In the frozen key | Clear text of the time |
|---|---|---|---|---|
| v097 | 1704, image 97: Schrenck to Count Bray, 4 Mar 1863 | 66 | 51 | between the lines, partly illegible |
| v172 | 1704, image 172: Schrenck to the legation, 28 Apr 1863 | 79 | 24 | **none found** |
| v404 | 1704, image 404: Malsen to the Ministry, no 536, 8 Sep 1863 | 37 | 16 | draft above the groups |
| v542 | 1704, image 542: worksheet for an addition to the German draft telegram of 2 Dec 1863 (image 539) | 21 | 20 | beside the groups |
| v546 | 1705, image 546: Pfistermeister to the legation, 30 Dec 1863 | 19 | 5 | **known from a contemporary draft**, 1704 image 602, first paragraph |
| v602 | 1704, image 602: the reply to Pfistermeister, 30 Dec 1863 | 20 | 5 | draft above the groups, second paragraph |
| v549 | 1705, image 549: Schrenck to Bray, 18 Jan 1864 | 34 | 29 | draft decipherment, image 550, one blank |
| v329 | 1705, image 329: the legation to Schrenck, 15 Jul 1864 | 44 | 37 | draft above the groups |
| v477 | 1705, images 477-478: Neumayr to the legation, 28 Nov 1864 | 115 | 97 | fair copy, image 476 |

435 groups, 269 different, from 1009 to 3784. The key was built from v097, v542, v549, v329 and v477, so their high counts say nothing about its worth.

Terms of use of the images: the page https://www.gda.bayern.de/footer/nutzungsbedingungen (404 on 22 Dec 2026, read in the Internet Archive copy of 13 Feb 2026) puts the digitised items under CC0 where the archive holds rights and calls the others public domain (Public Domain Mark); it asks for archive and shelfmark to be cited. It does not name these files and says nothing about AI analysis.

## The texts

| Id | Clear text of the time | English |
|---|---|---|
| v546 | Nomination du Comte Blome pour Munich est-elle définitive, ou peut-elle être révoquée encore ? [in clear:] Telegrafiez. | Is the appointment of Count Blome to Munich final, or can it still be revoked? Telegraph. |
| v602 | Comte Blome parti hier doit être actuellement à Munich pour présenter ses lettres de créance. | Count Blome, who left yesterday, must now be in Munich to present his credentials. |
| v404 | Baron Beust arrive aujourd'hui soi-disant pour se rendre à Gastein. Grand-duc Constantin attendu jeudi prochain. Il descendra au château impérial, restera un jour. | Baron Beust arrives today, supposedly on his way to Gastein. Grand Duke Constantine expected next Thursday. He will stay at the imperial palace, for one day. |
| v542 | mais ne céderont pas à la majorité à cause d'incompétence de la diète | but will not yield to the majority because the Diet is not competent |
| v549 | les Commissaires de la Diète seront ..... par les deux puissances de quitter le Holstein et que les troupes fédérales y seront tolérées si elles veulent se mettre sous leurs ordres | the Commissioners of the Diet will be ..... by the two powers to leave Holstein, and that the federal troops will be tolerated there if they are willing to place themselves under their orders |
| v329 | Le Secrétaire du ministre danois des affaires étrangères, Monsieur Holten, vient d'arriver pour la conclusion d'une suspension d'armes. Les puissances allemandes sont disposées à l'accorder (pour un court délai pour) la recherche d'une base de traité de paix. | The secretary of the Danish foreign minister, Mr Holten, has just arrived to conclude a suspension of arms. The German powers are disposed to grant it (for a short time for) the search for a basis for a peace treaty. |
| v477 | Le Ministre de Saxe m'a fait une communication suivant laquelle la Prusse, en concentrant des forces près de Torgau, irait sommer la Saxe d'évacuer les Duchés. On dit à Berlin que la Prusse aurait déclaré à Dresde et à Hannovre son intention d'occuper militairement Hannovre et Leipzig dans le cas que les troupes fédérales n'auraient pas évacué le Holstein dans l'espace de cinq jours. Demandez au Comte Mensdorf ce qu'il en sait, et quelle attitude prendrait l'Autriche si ces nouvelles venaient à se confirmer. | The Minister of Saxony has informed me that Prussia, massing forces near Torgau, is about to summon Saxony to evacuate the Duchies. It is said in Berlin that Prussia has declared at Dresden and Hanover that it intends to occupy Hanover and Leipzig if the federal troops have not left Holstein within five days. Ask Count Mensdorff what he knows of it, and what attitude Austria would take if this news were confirmed. |
| v097 | begins in clear: Hompesch left last night by Vienna for Athens; the cipher is glossed in part: de rester à Vienne jusqu'à nouveaux ordres ... | that he is to stay at Vienna until new orders ... |

Accents and punctuation are supplied in this table and in `reading/`, which holds the same texts; the files in `transcription/` have none. In `profile.json` six pieces are marked "read" because their text of the time is complete, and v549 is marked "read in part" because its text has one blank; neither state comes from the key. v097 is only partly legible and is marked "decoded, not read", like v172.

**v546 was not read with the key.** The frozen key gave 5 of its 19 groups. The text comes from the draft reply. The link rests on: the same day and correspondents; 4 of the 5 known values in place in the first paragraph, which none of 200 permuted keys reaches (best 0.60); six groups shared with the ciphered reply, each with the same value; and 19 units of text for 19 groups, a division made after the draft was seen.

## v172, 28 April 1863: not read

Sender: Schrenck, the Bavarian foreign minister, at Munich. Addressee: "A la légation de Bavière à Vienne". The form says 79 groups; 79 were transcribed, and two readers agree on every one. The frozen key has 24 of them (15 different groups; grade S: 1311 1612 1636 1788 1928 2283 2687 2837 3096 3435; grade P: 1439 1606 2045 3386 3391). 51 different groups have no value. No meaning is proposed.

- **Second attempt with the keys of 1866 (22 Dec 2026): still not read, too many holes.** The working table of 489 values covers 51 of 79 groups, 38 of them from the measured key. The protocol was hashed first (`verification/1866/v172-lecture/`). The sequence is more like French than any of 5000 permuted keys (p = 0.0002), so the key holds here too. Two new Claude agents (Opus and Sonnet) then read the text with its 28 holes, without date, subject, shelfmark or hypothesis, mixed with two decoys made with permuted keys and one telegram whose text is known. They agree on no word for any hole. By the rule 22 groups are sure, 9 probable and 48 open: 31 of 79 (0.392), and the longest run without an open group is 4, where 8 were asked for. The sure groups are common words (que, de, notre, des puissances, ces, Bavière, leurs, l'Autriche, à, Paris, un); they give no sentence and no meaning is proposed. One reader kept known words even in a decoy it called senseless, so agreement on a known word does not prove its value.
- Faint pencil traces stand over 1612, 2275 and 2283, and 3777 is in brackets: someone at the legation worked on these groups. The traces are too faint to transcribe with confidence.
- The despatch of the legation of 30 April 1863 (images 187-188, in German) answers "the telegram of the 28th" and deals with the Greek throne. It is an answer, not a clear text.
- Where a clear text should be: Schrenck sent it, so its minute and cipher worksheet belong to the files of the Foreign Ministry at Munich (BayHStA, MA), not to the legation. The legation would only have had a decipherment, and none was seen in the 606 images.

## The system

French words, parts of words, endings and a few phrases (3464 = le ministre de Saxe, 2380 = traité de paix), with several groups for common ones (1311 and 1411 = à / a). Clear words and names may stand among the groups.

**The code is partly alphabetical, by the last figure.** From 1 to 9 and then 0 the values move through the alphabet: the 14 frozen values ending in 1 run from *a* to *déclaré*, the 5 ending in 0 from *on* to *ven-*. The other figures show no order.

| Test (148 frozen values, 5000 permutations) | Observed | Mean of controls | p |
|---|---|---|---|
| T1 number against alphabet, Kendall tau | 0.007 | 0.044 | 0.90 |
| T2 neighbours with the same initial | 0.054 | 0.061 | 0.68 |
| T3 order inside a hundred | 0.154 | 0.061 | 0.042 |
| T4 same initial inside a hundred | 0.070 | 0.060 | 0.24 |
| T5 best of number mod 10, 20, 25, 40, 50, 100 | **0.387** (mod 10) | 0.092 | 0.0002 |

The bar was 0.01. The five tests were written down before the run; the reading of T5 as "last figure, 0 last" came after it. That form was then run once on the 23 values of `key_extension.tsv`, which had no part in it: tau 0.431, p = 0.006 (20,000 permutations). Limit: that list had been on screen before the rule was written, though not measured. A value cannot be predicted from this order; it only makes some initials more likely.

It is not the Bavarian code of 1804 (Gesandtschaft Wien 777, pull request #3037): 58 groups have a value in both and none agrees.

## Key

- `key.tsv`: 147 values, no accents: the frozen table of 148 (`verification/table.json`) with the corrections below. S (51) = seen at least twice with one value, or fixed between two sure neighbours; P (96) = seen once, cut plausible. Groups whose cut was not settled are left out (`verification/table.json`, "exclus").
- `key_extension.tsv`: 23 values from v546 and v602, added after the test and not measured. The conflict on 1951 is closed, see the corrections.
- `decryption/`: the output of `key.tsv`, unedited. It is not a reading.

### Corrections of 22 Dec 2026

Telegrams of 1866 in the same code (Gesandtschaft Wien 1708) show that the frozen table had cut two passages in the wrong place.

| Group | Frozen | Now | Piece that shows it |
|---|---|---|---|
| 1949 | comte (S) | **z** | Wien 1708, image 326: 3427 2837 1949 = go-l-z (Goltz); image 341: 1453 1949 = demande-z; images 320 and 340: communique-z, pousse-z. (In image 342, "demandez" is written 1453 1939 in both transcriptions.) |
| 1453 | au (P) | **demande** | images 341 (once) and 342 (twice) |
| 1917 | tresor (P) | **trouve** | image 303, "se trouver"; image 313, 3017 1917 2535 2263 3243 = the ministers find a great embarrassment |
| 1951 | none; comte in the extension, conflict open | **comte** | images 326 (Comte Goltz) and 347 (Comte Mensdorff); image 332 has the same words, but both readers saw 2957 or 2757 there |
| 3247 | priez (S) | **prie** | follows from 1949: priez = 3247 1949, twice in v097 |
| 1258 | demandez (P) | **no value** | follows from 1453 and 1949: in v477 "demandez au comte" is 1453 1949 1061 1951, so 1258, just before, is something else |

So v477 reads "... cinq jours [1258] demande-z au comte Mens-d-or-f", and v097 "le trouve necessaire", where the faint gloss had been read "tresor".

Effect on the published counts: the test on v404 stays **14 of 16** (none of the six groups occurs there; best of 200 permuted keys 0.438 for the frozen table; best of 5000 is 0.562 with the corrected one, 0.500 before); v172 stays at 24 of 79; v477 falls from 97 to 96 groups with a value; the others do not move. The order by last figure rises from 0.387 to 0.420 (p 0.0002 both times). The tables in this file keep the figures of the frozen table. `verification/corrections_1866.py` makes the run again.

## Test

The clear text of v404 was kept out of the table, but it **had been seen before the table was made**. Score: known values that find a place, in order, in the clear text.

| Control on v404, 16 known groups of 37 | Score | Best control | At or above the score |
|---|---|---|---|
| Measure, 200 permuted keys (bar 0.85 and control + 0.30) | **14 of 16 (0.875)** | 0.438 | 0 |
| Same, 5000 permuted keys (added later) | 14 of 16 | 0.500 | 0, p = 0.0002 |
| Words of the clear text permuted, 5000 (added later) | 14 of 16 | 0.875, mean 0.662 | 7, p = 0.0016 |

Sixteen groups are few: this shows that the key is far from random, not how much of a new telegram it would read. The permuted clear text scores high because short values find a place almost anywhere. All freezes are local, without an outside time stamp, so by this repository's convention the test is indicative.

## Second reader

A second Claude agent transcribed the groups from straightened strips in which the clear text was masked or cut off. It had no key, clear text, first transcription or shelfmark, and its file was hashed before the comparison. **432 of 435 groups are the same (99.3 %)**; v172 79 of 79, v546 19 of 19, v404 37 of 37 (same score, 14 of 16). It marked 20 groups as doubtful, 7 of them in v602. Limits: both readers are Claude agents, and the general notes of the project were loaded in the second one's session; it reports that they held nothing on these groups.

## Prior art (22 Dec 2026): no publication found

Searched: this repository (catalogue, leads, targets, pull requests and issues; nothing on Wien 1704 or 1705; Wien 1703, `targets/sicilies1862`, holds Two Sicilies telegrams in other codes); the web, some ten queries on the Bavarian side of the Greek succession of 1863, Srbik and *Die auswärtige Politik Preußens*; *Das Staatsarchiv* (Aegidi and Klauhold), vols IV and VII, by word search in the Internet Archive text: Greek papers from British, French, Russian, Danish and Greek sources, no telegram of Schrenck.

**Not opened, so nothing is claimed about them:** H. von Srbik, *Quellen zur deutschen Politik Österreichs 1859-1866*, vols III and IV; *Die auswärtige Politik Preußens 1858-1871*, vols III to V; *Das Staatsarchiv*, vols V and VI; studies of the Bavarian claim to the Greek throne. No full text of the first two was found online.

### DECODE and Cryptiana, searches of 22 Dec 2026

DECODE (https://de-crypt.org/decrypt-web/RecordsList, public list, no account, basic search set to "Exact match", which also matches inside words; no CAPTCHA, 403 or 429 met). Only the list rows were read, no record page or image.

| Term | Records | What was seen |
|---|---|---|
| Gesandtschaft Wien | 0 | |
| Bayerisches Hauptstaatsarchiv | 0 | DECODE names the archive "Bavaria Main State Archive" |
| Schrenck | 0 | |
| Bray | 3 | British Library Add MS 32256, ff. 82 and 84 ("Cambray"); Biblioteca Nacional de España ms. 994 |
| Pfistermeister | 0 | |
| Wien (added as a control) | 18 | Mantua, Windischgrätz family papers, Dresden keys, a Vienna letter of 1640, postcards of 1886-1904 |
| 1863 | 2 | record no. 1863 (Venice, 1580); a Freemasons' handbook printed at Leipzig in 1863 |
| Bavaria | 154 | 141 from Kurbayern Äußeres Archiv 4591, 11 British Library, 1 Lille, 1 Brussels; no row dated 1863 or 1864 |
| Bavière | 1 | British Library Add MS 32270, ff. 196-197 (1814-1830) |

No record seen concerns Gesandtschaft Wien 1704 or 1705.

Cryptiana: the site's article index (https://cryptiana.web.fc2.com/code/crypto.htm) and the 23 pages linked in its sections "German (and Germanic) Ciphers" and "Telegraph Codes" were searched for whole words. Gesandtschaft Wien, Bayerisches Hauptstaatsarchiv, Schrenck, Bray, Pfistermeister and Bavière: 0 pages. 1863: 1 page (the index: a cipher of the American Civil War). Bavaria: 1 page (`german.htm`, 20 occurrences, all about the 16th century or the Napoleonic age). The other pages of the site were not searched. One web search restricted to Cryptiana (site and blog) with these names returned only the forum's front page, nothing on this code.

### Searches for 1865-67, 22 Dec 2026

- **Not opened, so nothing is claimed about them**: H. von Srbik, *Quellen zur deutschen Politik Österreichs 1859-1866*, vol. V (1865-66, in two parts; library records seen, no text online); *Die auswärtige Politik Preußens 1858-1871*, vols VI to X (no text online; a publisher's extract of the volume for April to August 1866 is listed but its host did not answer). The dates to look up are 28 April 1863, 25 October 1865, 27 April, 5 May and 12 July 1866, and 4 April 1867. The Internet Archive has neither title under a title search; HathiTrust refused the automated request (403) and Google Books its search quota, and neither was tried another way.
- Opened by an earlier search: Bray-Steinburg, *Denkwürdigkeiten* (1901), chapter on 1866, in a poor machine text: no telegram found. Hohenlohe, *Denkwürdigkeiten* I (1907): not conclusive for April 1867.
- DECODE (public list, "Exact match"): Wien 1708 0, Gesandtschaft Wien 0, Pfordten 0, Daxenberger 0, Hohenlohe 0, Bray 3 (the same as below), 1866 and 1867 one each, by record number only; 1708 matches a date in British Library papers. The rows seen under "Bavaria Main State Archive" are Kurbayern Äußeres Archiv 4591.
- Cryptiana: the index and the 298 pages it links in the same folder: Wien 1708, Gesandtschaft Wien, Hauptstaatsarchiv, Pfordten, Daxenberger and Hohenlohe on none. The blog was not searched.

## Transcription doubts

- 2868 (1866_332, telegram of 18 July 1866, last group) - read: 2868 (*grec s* in the book); checked: image, second reader; two blind copies have 2968 (*conjecture*), and Brice Dudout, who compared the second figure with sample figures on 29 December 2026 without seeing the reading, also took it for 9 (his one control figure on this image, a 4, was right). The clear text wants 2468, *militaire s*, and nobody reads a 4. The transcription is not changed, the word stays a hole and the count stays 83 of 88.

For the other groups of 1865-67 see the DOUBTS lines in `verification/1866/`. For 1863-64:

- 2311 (v477, third line, twelfth group) - read: 2311; checked: image, second reader; second reader has 1311?; the first figure is between 1 and 2, undecided.
- 1646 (v602, second line) - read: 1646; checked: image, second reader; second reader has 2646?; undecided.
- 1233 (v602, last line) - read: 1233; checked: image, second reader; both readers doubt it, 1283 is possible and would remove a conflict in the key; undecided.
- 3404 (v097, first line) - read: 3404; checked: image, second reader; second reader has 3494?; a stroke of the gloss crosses the 0.
- 1951, 3038, 1071, 2095, 1041 (v602) - read: as written; checked: second reader, who agrees with doubt; dark or damaged paper.
- the other groups marked `?` in `verification/lecteur2.txt` - read: as in `transcription/`; checked: second reader, who agrees with doubt.

## Remaining gaps

- 1866_332: [?Le] [?Comte], [?militaires] and two words with a slip of one figure - blocker: open-codes (the clerk wrote other words of the book).
- v172: 3056 "autant que" where a capital is wanted - blocker: open-codes.
- Single slips of the clerks in seven of the older and thirteen of the new pieces, marked in the readings - blocker: open-codes.

## Escalation

- [x] siblings: volumes 1697-1702, 1704 and 1707-1712 looked through by Jacob Houtrouw, 1704-1708 by Brice Dudout.
- [x] clear-pages: drafts and glosses of the time used throughout.
- [x] known-keys: the legation's own code book found.
- [x] print: no edition found; Srbik's Quellen and Die auswärtige Politik Preußens not opened.
- [x] key-rebuild: done before the book was found, replaced by it.
- [x] retry: every open piece decoded again with the book.

## Files in `verification/`

Protocols (`PREREG*.md`, in French, each with its hash), frozen table and transcriptions, scripts, results, the second reader's file and the review of the differences. Scripts run from that folder; `strips.py` needs the images, which are not here.
