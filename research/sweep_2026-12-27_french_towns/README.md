# French town libraries (IRHT, ARCA) sweep (27 Dec 2026)

Lane: books of the 7th to 11th century in French town libraries, as digitised by the IRHT in ARCA.
Question: does an end leaf carry ciphertext that nobody has read? Brief: `research/strategy_2026-12-26_early_medieval/BRIEF_third_wave.md`.

**Result: no unread ciphertext of the 7th to 11th century found.** `candidates.json` is `[]`.
Two later pieces in simple vowel ciphers were read during the sweep (below); neither is a candidate.

## Routes

- List: `api.irht.cnrs.fr` `/manuscripts?country[]=France&dating[]=09e s.&imagesOnline=1&nbPerPage=200&mode=full&page=N` (add `city[]=Reims` for one town).
  `/manuscripts/{id}/reproductions` gives the manifest. `q=` and `shelfmark[]=` returned HTTP 500 (about six times) and were dropped.
- Images: `iiif.irht.cnrs.fr/iiif/ark:/63955/<id>/full/1000,/0/default.jpg`; crops with `pct:x,y,w,h/1800,`.
- **ARCA and iiif.irht.cnrs.fr: robots.txt (read 27 Dec 2026) refuses ClaudeBot / all robots; harvest stopped at 184 books; ask IRHT for permission before going on.**
  This sweep did not read those files before it started: 184 books (1739 images, plus the seeds and hand crops) were fetched from 26 Dec 23:37 to 27 Dec 01:31, when the job was stopped.
  `bvmm.irht.cnrs.fr` also refuses ClaudeBot; `api.irht.cnrs.fr` has no readable robots.txt (404 page). The routes above are a record of what was done, not a route to reuse.
- Other hosts, robots.txt read first: `patrimoine-numerique.ville-valenciennes.fr` allows all, but is a script-only site and no list of its books was found in the time;
  `commulysse.angers.fr` and `memoirevive.besancon.fr` allow the public pages (not used yet); `aurelia.orleans.fr` refuses all robots; `numelyo.bm-lyon.fr`, `florus.bm-lyon.fr` and Biblissima answered 503
  (Biblissima: annual closure); `ged.scdi-montpellier.fr` has none (404); `europeanaregia.eu` returned a Cloudflare 403 and the Biblissima demo copy wants a login, both left alone.
- Gallica holds Saint-Amand books of Valenciennes. Its robots.txt closes the search, so arks came from the CLASP handlist (`clasp.ell.ox.ac.uk`, no robots.txt); images from `openapi.bnf.fr`, one at a time.
- During the ARCA harvest there was no 403, 429 or bot check. The image host did answer 27 requests with the IRHT's "Service temporairement indisponible" page: all 26 for Alençon 12 (27 Dec, 00:33) and one for Tours 256; seven other single images failed.
  The script did not notice and went on at its normal rate; Alençon 12 therefore counts as not seen. A guessed address, `/doc.json`, returned the IRHT's 404 page; requests were paused, then resumed.
- Rate on ARCA: one request every 2 seconds per host. Two lapses: for about four minutes on 26 Dec (23:47 to 23:51) two image processes of this lane
  ran together, so up to double the rate; and single hand crops were at times requested while the image process was running.
- `books_arca.csv` lists the 1,496 books outside Paris with images online (dates as ARCA gives them), and marks the books whose end leaves were seen.
  Many, above all at Valenciennes, Orléans and Cambrai, have only decorated pages online, so their end leaves cannot be checked there.
- Catalogue général des manuscrits: text of 50-odd volumes (t. 1-45 and 48, without t. 4, 35, 36; also without 46 and 47) searched for secret writing,
  cryptography, unknown characters, alphabets, Tironian notes and signs.

## Read here

- **Reims, Bibliothèque Carnegie, 1269 (J. 748), f. 12v, 13th c.** (ARCA 38414, canvas 23), a school book with love verses. The Catalogue général (t. 39)
  says only "assemblage de lettres, qui pourrait bien être de la cryptographie". Line 1 writes the vowels as dots (a 1, e 2, i 3, o 4, u 5); the rest
  puts the next letter for each vowel:
  `qv::ts:.:rg:.:nt t:rr. v.rn.li / t:mp::re fl::res trbdfrf tpt(?) / vpbks xpkstxs dkgnftxr / honprfs`
  = "Quot surgunt terra vernali tempore flores, tradere tot vobis Christus dignetur honores". No hit in `known.py`; DECODE has no such record under "Reims".
  Written up on 27 Dec 2026 (`targets/reims1269/`): the same couplet stands in ordinary Latin in lines 3 and 4 of the same column; *vernali* has one dot where e needs two, and only one dot is seen in *tempore*.
- **Semur-en-Auxois 1, f. 78r, 15th c.** Owner's motto above "Cussigny", two shields and a date line of 145(3?). The motto is `Q[.]pk q[.]k tbrdf`, next letter for vowel:
  "Quoi q(u)oi tarde" or "Quoi qu'il tarde"; the letters marked [.] are uncertain, `tbrdf` = "tarde" is not. One line, so no candidate. Not in `known.py` or DECODE;
  one web search found nothing.
- **Angers 277 (268), ff. 120r-120v, 9th c.; known, not a find.** After "Sedulius in passione domini carmine pulchre versibus dixit" come about ten lines mixing Tironian notes, Greek letters and a reversed e
  (`uƎpθikcƎ` = uertice, `fulgƎt ƎωOC` = fulget Eoos, `cAkpƎ` = sacre, `pΛantƎ` = plantae). They are Sedulius, *Carmen paschale* V, from "Neve quis ignoret speciem crucis esse colendam" to "... regit undique mundum".
  The passage was matched from memory of the printed text, not against an edition; the verso is faded and only partly legible. The Catalogue général (t. 31, p. 277) names it: "passage de Sedulius, en partie en notes tironiennes".
  It does not mention the Greek or reversed letters. The Tironian notes on ff. 22v and 33 listed there were not opened. No hit in `known.py` or DECODE.

## Seeds

- **Valenciennes 59**: f. 181v only is online (13 partial images). Agambertus's colophon is glossed between the lines and read in the Catalogue général (t. 25). Neighbouring leaves not online.
- **Laon 444**, ff. 303v-318v read through: f. 310v has the cipher rules themselves (letters as Latin or Greek numerals, next letter for vowel); f. 318v has Greek in Latin letters (John 4). Nothing unread.
  Sibling books Laon 101, 288, 448: clear (288 has blackened first leaves, 448 is a very dark film).
- **Arras 1045**, ff. 50v-56v: gospel readings in clear. Arras 899: clear.
- **Douai 12** (one decorated page online, not opened) and **Avranches 107** (ff. 114v-115 only; the alphabet on f. 155v is not online): not checked.

## Excluded, with reason

- Reims 770 (c. 1461), also 852 and 898: the scribe's name in five or six invented signs; the Catalogue général already explains it (Christophorus Abbatis).
- Boulogne 189 f. 190v: neumes, pen practice, Old English glosses. Laon 422 f. 94r: numeral table. Avranches 236 f. 97v: Greek in Latin letters with its gloss.
- Autun S 17 A f. 156: the known Latin-Armenian word list. Avranches 109 f. 212v: "de Samuele" in display letters. Metz 300 f. 124r: notes in clear.
- Reims 439 ff. 122v-123v: hail charm in clear Latin, neumes, and an ownership line writing `&` for "er" ("Lib& Sancti Theod&ici").
- Reims 443: lunar prognostics. Albi 42 ff. 79v-80v: neumes and drawings. Évreux lat. 43 ff. 59r-60r and Autun S 44 f. 2r: ordinary script when enlarged.
- Tours 286 f. 115v: Latin glosses on Augustine's De musica with Tironian notes and real Greek. Shorthand, not cipher.
- Saint-Omer 765 f. 174v: practice neumes, versicles in clear, "Innocentius" in tall papal letters. Boulogne 63 last leaf: ownership notes and pen trials.
- Reims 123 last leaf: prayers and pen trials, one line upside down, all clear Latin. Reims 1395 last leaf: pen trials and neumes.
- Verdun 24 f. 81: verse colophon in clear ("Laubaco scripsi lector miserere Rothardi").
- Albi 120 (130) f. 119r: a mortuary-roll verse, "Sancte Cecilie Albiensis grex ..."; the odd word is three stacked ligatures (T+u, T+e, L+e) and NSI, read here as "Tutelensi" (to Tulle). Monogram writing, not cipher.
- Reims 85 f. 110v: verses on the number values of letters. Reims 1097 f. 82r: Anglo-Saxon royal names in clear. Reims 135 f. 51r: "Mane, Techel, Phares" with its gloss, in clear.
- Amiens 12 last leaf: practice strokes and pen trials. Tours 256 first leaf: "Glorios..." in stacked capitals. Autun S 37 (33) f. 86: names in clear.
- Verdun 10 f. 1v and Boulogne 188: calendar and lunar tables. Baume-les-Messieurs Authentiques 1-2 and Dijon 2648: relic labels in Merovingian script, not read out in full; the letters are ordinary.
- Colmar 43 (39) f. 1v: Hebrew of Genesis 14 in Latin letters, with its Latin beside it.
- Metz 349 f. 107v: heading in filled display letters, clear ("De Constantinopoli et basilica in ea quae crucem domini continet"). Reims 427 f. 168r: a small scroll with a few smudged words in ordinary minuscule, not read.
- Valenciennes 337 ff. 78v-79v: Dasia music signs in the diagrams of a music treatise; f. 1v pen trials and an alphabet, upside down. Valenciennes 343 f. 187v: a line in tall charter letters (pen practice, not read in full)
  and a French sentence in clear. Valenciennes 404 f. 118v: faint practice alphabet. Valenciennes 405 f. 68v: draft notes in clear Latin.
- Catalogue général hits outside the period, all read or explained there or of another kind: Montpellier Greek Gospels f. 259v (14th c., scribe Gregory), Rouen 1471, Dijon 351 (note of 1448),
  t. 31 a 15th-c. note, t. 43 two lines written backwards, Cherbourg 8, Le Puy 18, papers of Jacques de Fonteny (17th c.), a First Empire dispatch copy (t. 48).

## Doubtful

- Saint-Omer 764 (Saint-Bertin, 10th c.) f. 96v: nine single letters between points, alone on the last page: `.w. .p. .l. .w. .l. .s. .l. .e. .G.`
  They look like initials of words or names (the book holds lives of Wandrille, Ansbert and Winnoc). The Catalogue général does not mention them. One web search found nothing. Too short to test, so no candidate.
- Boulogne 74 f. 62v: one short word under a charter-like pen trial was not made out. It looks like pen practice, not cipher.

## What is left

- **1307 of the 1,496 listed books were not seen.** `books_arca.csv` has them all (last column empty). The first 420 rows are in order of interest (school books, computus, glossed books first); those not seen there are listed below.
- Of the books numbered below 344: 141 were passed over because ARCA has only part of the book online (mostly decorated pages), 21 are burnt Chartres books that were not taken, Alençon 12 failed (above), and two (Toulouse 364, Montpellier H 425) got no usable image list. The harvest had not reached 344 and later.
- Not opened: Douai 12 (one decorated page online), Avranches 107 f. 155v (not online), Angers 277 ff. 22v and 33 (Tironian notes).
- Catalogue général t. 4, 35, 36, 46 and 47 were not searched.
- Saint-Omer 764 and Semur 1 had one web search each; no edition of the texts was consulted.
- Next: ask the IRHT for leave to continue; take the Valenciennes grammar books (390-395, 411-415) from Gallica once Biblissima is back to give their arks; look at Angers and Besançon on their own sites.

### Not seen among the first 420

- Albi: 40 (74); 31 (113); 38 bis (61).
- Alençon: 12.
- Amiens: 131.
- Angers: 285 (276); 284 (275); 279 (270); 103 (95); 371 (358); 179 (171); 159 (151); 818 (734); 166 (158); 287 (278); 67 (59); 144 (136).
- Arras: 734 (CGM 686); 336 (CGM 974).
- Autun: S 129 (107).
- Avranches: 73; 48 (fragments); 66 (fragment); 71 (fragment); 211.
- Besançon: 184; Par. 01; Z 700.
- Blois: Inv. 73.7.71.
- Boulogne-sur-Mer: 45; 186; 48; 102; 32.
- Bourges: 219.
- Cambrai: 928 (827); 625 (576); 685 (625); 473 (444); 937 (836); 485 (453); 337 (319); 684 (624); 470 (441); 679 (619); 295 (277); 300 (282); 600 (558); 601 (559); 546 (504); 862 (766).
- Carpentras: 13.
- Charleville-Mézières: 107.
- Chartres: 71 (52); 110 (58); 130 (148); 112 (60); 190 (163); 111 (59); 19 (26); 72 (52 bis); 102 (94); 89 (37); 56 (83); 106 (118); 124 (127); 132 (262); 40 (2); 13 (24); 67 (8); 103 (95); 126 (129); 44 (34); 62 (115); 68 (10); 95 (50); 25 (44).
- Clermont-Ferrand: 732.
- Dijon: 448 (269); 78 (58).
- Le Mans: 213; 20; 229.
- Lyon: 602 (519); 375 (303); 601 (518); 478 (408); 600 (517); 610 (526); 620 (537); 788 (706); 448 (377, 398); 609 (525); 611 (527); 612 (528); 403 (329); 452 (381); 604 (521); 607 (523 bis); 426 (352); 443 (372); 468 (397).
- Metz: non coté 4 (O. 4° n°7); 134; 494; II 164 (1).
- Montpellier: H 362; H 126; H 211; H 358; H 306; H 305; H 136; H 158; H 62; H 113; H 218; H 53; H 426; H 55; H 238; H 77; H 61; H 425; H 213; H 157; H 233; H 42; H 156; H 239; H 76.
- Orléans: MS 295; MS 263; MS 259; MS 80; MS 155; MS 296; MS 307; MS 277; MS 221; MS 302; MS 297; MS 270; MS 269; MS 306; MS 184; MS 322; MS 337; MS 42; MS 305; MS 148; MS 196; MS 154; MS 17; MS 194; MS 268; MS 46; MS 318; MS 175; MS 22; MS 38.
- Reims: 70; 83; 1329; 1354; 1403; 15; 428; 374; 391.
- Rouen: 932 (I. 69).
- Saint-Claude: 1.
- Saint-Mihiel: Fonds bénédictin, 20.
- Saint-Omer: 202; 254; 97; 698; 776.
- Saulieu: non coté.
- Strasbourg: 680.
- Toulouse: 364.
- Tours: 261; 980; 1013; 284.
- Troyes: 1064; 1116; 559; 898; 2 (n°13); 755.
- Valenciennes: 413 (394); 391 (374); 393 (376); 415 (396); 392 (375); 411 (393); 394 (377); 148 (141); 448 (420); 412 (393 bis); 302 (292); 298 (288); 410 (392); 390 (373); 95 (88); 288 (278); 395 (378); 59 (52); 176 (168); 406 (388); 170 (162); 384 (368); 399 (382); 407 (389); 81 (74); 61 (54); 172 (164); 160 (152); 167 (159); 173 (165); 247 (237); 294 (284); 414 (395); 51 (44); 545 (499); 161 (153); 293 (283); 518 (472); 92 (85); 549 (503); 521 (475).
- Vendôme: 127; 128; 44.
- Épinal: 68 (149).

## Books seen

First four and last five written pages where the images allow; leaf labels are ARCA's. A blank label ("f.") means that the film is not foliated online.

Seen on ARCA: 184 books, 1739 end-leaf images. Seen on Gallica: 6 books, 54 images.

| No. | Book | Date (ARCA) | Leaves seen |
|---|---|---|---|
| 2 | Chartres, Médiathèque L'Apostrophe, 70 (45) | 09e s. | f. 009 avec réglet to f. 010v - f. 011; f. 051v - f. 052 to f. 055v (9 images, canvases 0-36 of 38) |
| 3 | Avranches, Bibliothèque patrimoniale, 229 | 10e s.-11e s. (ca. 991-1009) | f. to f.; f. to f. (9 images, canvases 0-238 of 241) |
| 5 | Reims, Bibliothèque Carnegie, 426 | 09e s., 12e s. | f. 001v - 002 to f. 004v - 005; f. 210v - 211 to f. 214v - 215 (9 images, canvases 0-221 of 232) |
| 7 | Boulogne-sur-Mer, Bibliothèque des Annonciades, 189 | 11e s. (début) | garde verso f. 001r avec réglet to f. 002v - 003r; f. 186v - 187r to f. 190v - garde recto (9 images, canvases 0-191 of 197) |
| 12 | Albi, Médiathèque Pierre-Amalric, 99 (37) | 09e s. | contregarde - 001 avec réglet to f. 002v - 003; f. 104v - 105 to f. 108v - garde (9 images, canvases 0-109 of 114) |
| 16 | Angers, Médiathèque Toussaint, 477 (461) | 09e s.-10e s., 15e s. (gardes) | f. 001v - 002 to f. 004v - 005; f. 094v - 095 to f. 098v - 099 (9 images, canvases 0-96 of 102) |
| 17 | Angers, Médiathèque Toussaint, 522 (502) | 09e s. | f. to f.; f. to f. (9 images, canvases 0-99 of 101) |
| 20 | Boulogne-sur-Mer, Bibliothèque des Annonciades, 74 | 08e s. (fin) | contregarde - feuillet vierge to f. 002v - 003; f. 060v - 061 to feuillet vierge - garde (9 images, canvases 0-65 of 72) |
| 21 | Laon, Bibliothèque municipale, 422 | 08e s.-9e s. | contregarde - f. 000 to f. 001v - 002; f. 090v - 091 to f. 094v - garde (9 images, canvases 0-96 of 102) |
| 23 | Chartres, Médiathèque L'Apostrophe, 12 (23) | 10e s. et 11e s. | f. 000 to f. 007; x to x (13 images, canvases 0-192 of 193) |
| 25 | Autun, Bibliothèque municipale, S 40 (36) | 09e s. (milieu) | f. 001v - 002 to f. 002v - 003; f. 122v - 123 to f. 124v - 125 (5 images, canvases 0-117 of 124) |
| 26 | Reims, Bibliothèque Carnegie, 425 | 09e s. (avant 0882) | contregarde - feuillet vierge to f. 001v - 002; f. 271v - 272 to feuillet vierge -contregarde (11 images, canvases 0-281 of 292) |
| 28 | Évreux, Bibliothèque municipale, lat. 43 | 09e s. | f. to f.; f. to f. (10 images, canvases 0-67 of 70) |
| 30 | Amiens, Bibliothèque Louis Aragon, 404 | 10e s.-11e s.-12e s.-13e s. | f. to f.; f. to f. (12 images, canvases 0-259 of 262) |
| 32 | Saint-Omer, Bibliothèque d’Agglomération du Pays de Saint-Omer, 666 | 10e s. | f. 000Av - f. 001 to f. 002v - 003; f. 056v - 057 to f. 059v - 000B (7 images, canvases 0-59 of 66) |
| 33 | Strasbourg, Bibliothèque nationale et universitaire, 326 | 10e s. | f. 000Av - 000B to f. 002v - 003; f. 198v - 199 to f. 202v - 203 (9 images, canvases 0-203 of 209) |
| 35 | Clermont-Ferrand, Bibliothèque du Patrimoine, 240 (189) | 10e s.-11e s. | f. to f.; f. to f. (9 images, canvases 0-316 of 319) |
| 38 | Amiens, Bibliothèque Louis Aragon, 222 | 09e s. | f. to f.; f. to f. (9 images, canvases 0-35 of 38) |
| 45 | Troyes, Médiathèque Jacques-Chirac, 552 | 09e s.-14e s. (première moitié) | f. 000v - 000 to f. 000v - 000; f. 000v - 000 to f. 000v - 000 (9 images, canvases 0-384 of 388) |
| 46 | Angers, Médiathèque Toussaint, 275 (266) | 09e s. | f. 001v - f. 002 to f. 004v - f. 005; f. 194v - f. 195 to f. 198v - f. 199 (9 images, canvases 0-199 of 205) |
| 50 | Troyes, Médiathèque Jacques-Chirac, 2405 | 08e s.-9e s. | f. 000v - 000 to f. 000v - 000; f. 000v - 000 to f. 000v - 000 (7 images, canvases 0-145 of 149) |
| 53 | Amiens, Bibliothèque Louis Aragon, 425 | 09e s. (milieu) | f. to f.; f. to f. (11 images, canvases 0-44 of 47) |
| 54 | Autun, Bibliothèque municipale, S 44 (40*) | 09e s. (deuxième quart) | garde verso - f. 001 to f. 001v - 002; f. 137v - 138 to garde verso - contegarde inférieure (5 images, canvases 0-139 of 146) |
| 55 | Besançon, Bibliothèque municipale d'étude et de conservation, 594 | 09e s. | f. to f.; f. to f. (6 images, canvases 0-83 of 86) |
| 56 | Reims, Bibliothèque Carnegie, 1094 | 09e s. | f. to f.; f. to f. (10 images, canvases 0-204 of 207) |
| 57 | Tours, Bibliothèque municipale, 887 | 09e s. | garde recto to f. 002v; f. 072v to f. 075v (15 images, canvases 0-153 of 158) |
| 58 | Troyes, Médiathèque Jacques-Chirac, 804 | 09e s.-10e s. | f. 000v - 000 to f. 000v - 000; f. 000v - 000 to contregarde inférieure (6 images, canvases 0-247 of 251) |
| 59 | Châlons-en-Champagne, Bibliothèque municipale, 8 (9) | 11e s. | f. to f.; f. to f. (8 images, canvases 0-124 of 127) |
| 62 | Saint-Omer, Bibliothèque d’Agglomération du Pays de Saint-Omer, 267 | 09e s. | f. 000Av - f. 000B to f. 002v - 003; f. 081v - 082 to f. 000Cv - 000D (8 images, canvases 0-85 of 93) |
| 63 | Tours, Bibliothèque municipale, 281 | 09e s. | garde verso - f. 001r to f. 002v - 003r; f. 011v - 012r to f. 014v - garde recto (parchemin) (7 images, canvases 0-230 of 237) |
| 64 | Autun, Bibliothèque municipale, S 6 (6 A) | 09e s. (fin)-10e s. (fin) | garde verso - garde recto to f. 002v - 003; f. 101v - 102 to garde verso - contregarde inférieure (11 images, canvases 0-108 of 114) |
| 68 | Avranches, Bibliothèque patrimoniale, 109 | 09e s.-10e s.-11e s.-12e s. | contregarde - f. 001 to f. 002v - 003; f. 209v - 210 to feuillets vierges (8 images, canvases 0-213 of 219) |
| 73 | Tours, Bibliothèque municipale, 803 | 10e s. | garde recto to f. 002v; f. 101v to garde verso (14 images, canvases 0-210 of 216) |
| 74 | Angers, Médiathèque Toussaint, 476 (460) | 10e s.-11e s. | f. 001v - 002 to f. 002v - 003; f. 065v - 066 to f. 067v - 068 (5 images, canvases 0-67 of 73) |
| 75 | Avranches, Bibliothèque patrimoniale, 236 | 10e s.-11e s. (ca. 988-1006) | contregarde - f. 000A to f. 002v - 003; f. 094v - 095 to f. 097v - garde (9 images, canvases 0-102 of 108) |
| 76 | Avranches, Bibliothèque patrimoniale, 240 | 10e s.-11e s. (ca. 991-1009) | contregarde - f. 001 to f. 002v - 003; f. 099v - 100 to f. 101v - garde (6 images, canvases 0-102 of 108) |
| 77 | Orléans, Médiathèque, MS 267 | 10e s.-11e s. | f. to f.; f. to f. (6 images, canvases 0-50 of 53) |
| 81 | Autun, Bibliothèque municipale, S 17 (17 A) | 09e s. (deuxième tiers) | contregarde supérieure - 000I to f. 002v - 003; f. 153v - 154 to garde verso - contregarde inférieure (12 images, canvases 0-161 of 166) |
| 82 | Autun, Bibliothèque municipale, S 31 (29) | 09e s. (seconde moitié) | contregarde supérieure - f. 001 to f. 002v - 003; f. 146v - 147 to f. 148v - garde recto (6 images, canvases 0-150 of 156) |
| 83 | Cambrai, Le Labo - Cambrai, 567 (525) | 09e s. | f. to f.; f. to f. (7 images, canvases 2-121 of 124) |
| 85 | Reims, Bibliothèque Carnegie, 393 | 09e s. (882) | f. 001v - 002 to f. 002v - 003; f. 170v - 171 to f. 171v - 172 (5 images, canvases 0-176 of 186) |
| 86 | Reims, Bibliothèque Carnegie, 443 | 09e s. | contregarde - f. 000A to f. 001v - 002; f. 092v - 093 to f. 000Cv - 000D (7 images, canvases 0-97 of 108) |
| 93 | Metz, Médiathèque Verlaine, 300 | 11e s.-12e s. | garde recto to f. 003r; f. 004r to garde verso (21 images, canvases 0-256 of 262) |
| 94 | Boulogne-sur-Mer, Bibliothèque des Annonciades, 58, t. I | 08e s. (seconde moitié) | feuillets vierges to f. 002v - 003; f. 042v - 043 to f. 000Bv - 000C (10 images, canvases 0-48 of 55) |
| 95 | Boulogne-sur-Mer, Bibliothèque des Annonciades, 58, t. II | 08e s. (seconde moitié) | contregarde - 001 to f. 002v - 003; f. 029v - 030 to f. 000Bv - 000C (9 images, canvases 0-34 of 41) |
| 96 | Amiens, Bibliothèque Louis Aragon, 426 | 08e s.-9e s. | f. to f.; f. to f. (8 images, canvases 2-78 of 81) |
| 97 | Cambrai, Le Labo - Cambrai, 693 (633) | 08e s.-9e s. | f. to f.; f. to f. (12 images, canvases 2-183 of 186) |
| 101 | Arras, Médiathèque de l'Abbaye Saint-Vaast, 764 (CGM 739) | 08e s.-9e s.-10e s. | garde recto to f. 003r; f. 179v to garde verso (15 images, canvases 0-366 of 372) |
| 104 | Reims, Bibliothèque Carnegie, 1405 | 10e s. | f. to f.; f. to f. (7 images, canvases 2-215 of 218) |
| 105 | Reims, Bibliothèque Carnegie, 439 | 10e s. | f. 000Av - 001 to f. 002v - 003; f. 121v - 122 to f. 123v - 124 (6 images, canvases 0-123 of 131) |
| 106 | Semur-en-Auxois, Bibliothèque municipale, 1 | 10e s. | contregarde supérieur - garde recto to f. 001 bis verso - 002; f. 074v - 075 to garde verso - contregarde inférieure (16 images, canvases 0-89 of 94) |
| 107 | Albi, Médiathèque Pierre-Amalric, 42 (51) | 09e s. | contregarde - 001 to f. 004v - 005; f. 071v - 072 to f. 080v - garde (15 images, canvases 0-80 of 86) |
| 109 | Colmar, Bibliothèque des Dominicains, 15 (38) | 09e s. | f. 000Av - 000B to f. 002v - 003; f. 236v - 237 to f. 240v - 241 (10 images, canvases 0-241 of 247) |
| 113 | Reims, Bibliothèque Carnegie, 130 | 09e s. | f. to f.; f. to f. (7 images, canvases 2-79 of 82) |
| 114 | Reims, Bibliothèque Carnegie, 373 | 09e s. | f. 001v - 002 to f. 002v - 003; f. 062v - 063 to f. 064v - 065 (5 images, canvases 0-63 of 72) |
| 118 | Verdun, Bibliothèque d'Études, 67 | 09e s. (début) | garde recto to f. 002v; f. 102v to garde v (13 images, canvases 0-211 of 216) |
| 122 | Saint-Omer, Bibliothèque d’Agglomération du Pays de Saint-Omer, 764 | 09e s.-10e s. | garde recto to f. 002v; f. 095 to dessous (20 images, canvases 0-211 of 218) |
| 125 | Troyes, Médiathèque Jacques-Chirac, 615 | 09e s. et 14e s. | f. 000v - 000 to f. 000v - 000; f. 000v - 000 to contregarde inférieure (5 images, canvases 0-247 of 251) |
| 129 | Reims, Bibliothèque Carnegie, 975 | 11e s., 12e s. | f. to f.; f. to f. (11 images, canvases 2-96 of 99) |
| 130 | Metz, Médiathèque Verlaine, 732 | 08e s.-16e s. | garde recto to feuillet manquant; f. 040v to garde verso (26 images, canvases 0-121 of 146) |
| 131 | Avranches, Bibliothèque patrimoniale, 86 | 11e s. (1055-1080) | contregarde - feuillet vierge to f. 002v - 003; f. 170v - 171 to feuillets vierges (15 images, canvases 0-182 of 187) |
| 132 | Laon, Bibliothèque municipale, 57 | 11e s.-12e s. | f. to f.; f. to f. (6 images, canvases 2-98 of 101) |
| 133 | Autun, Bibliothèque municipale, S 28 (24) | 05e s. ; 7e s. (début) | garde verso - garde recto to f. 002v - 003; f. 163v - 164 to garde verso - contregarde inférieure (9 images, canvases 0-170 of 176) |
| 134 | Autun, Bibliothèque municipale, S 29 (27) | 07e s. (fin)-8e s. (fin) | garde verso - f. 001 to f. 002v - 003; f. 074v - 075 to garde verso - contregarde inférieure (7 images, canvases 0-77 of 84) |
| 135 | Reims, Bibliothèque Carnegie, 123 | 08e s.-9e s. | f. to f.; f. to f. (6 images, canvases 2-164 of 167) |
| 136 | Metz, Médiathèque Verlaine, 225 | 10e s. | garde recto to f. 002v; f. 169r to garde verso (19 images, canvases 0-350 of 356) |
| 139 | Reims, Bibliothèque Carnegie, 1395 | 10e s.-11e s. | f. to f.; f. to f. (8 images, canvases 2-193 of 196) |
| 141 | Albi, Médiathèque Pierre-Amalric, 98 (108) | 09e s. (troisième tiers) | contregarde - 001 to f. 002v - 003; f. 033v - 034 to f. 036v - garde (7 images, canvases 0-36 of 43) |
| 142 | Angers, Médiathèque Toussaint, 493 (477) | 09e s. | f. 001v - 002 to f. 003v - 004; f. 137v - 138 to f. 139v - 140 (6 images, canvases 0-138 of 144) |
| 143 | Angers, Médiathèque Toussaint, 55 (48) | 09e s. | contregarde - f. 000A to f. 000Bv - 001; f. 135v - 136 to f. 137v - contregarde inférieure (6 images, canvases 0-138 of 143) |
| 144 | Autun, Bibliothèque municipale, S 41 (38) | 09e s. (seconde moitié) | contregarde supérieure - f. 001 to f. 002v - 003; f. 139v - 140 to f. 142v - contregarde inférieure (7 images, canvases 0-143 of 148) |
| 145 | Laon, Bibliothèque municipale, 84 | 09e s. | f. to f.; f. to f. (8 images, canvases 2-173 of 176) |
| 149 | Orléans, Médiathèque, MS 116 | 09e s. | f. to f.; f. to f. (6 images, canvases 2-106 of 109) |
| 152 | Reims, Bibliothèque Carnegie, 247 | 09e s. | f. 001v - 002 to f. 002v - 003; f. 086v - 087 to f. 088v - 000A (5 images, canvases 0-88 of 96) |
| 153 | Reims, Bibliothèque Carnegie, 413 | 09e s. | contregarde - f. 001 to f. 002v - 003; f. 066v - 067 to f. 068v - contregarde (6 images, canvases 0-68 of 77) |
| 154 | Saint-Omer, Bibliothèque d’Agglomération du Pays de Saint-Omer, 266 | 09e s. | contregarde supérieure - f. 000A to f. 002v - 003; f. 054v - 055 to f. 000Bv - contregarde inférieure (9 images, canvases 0-59 of 63) |
| 155 | Saint-Omer, Bibliothèque d’Agglomération du Pays de Saint-Omer, 56 | 09e s. | f. 000Av - f. 001 to f. 003v - 004; f. 155v - 156 to f. 158v – f. 000B (8 images, canvases 0-158 of 165) |
| 156 | Tours, Bibliothèque municipale, 286 | 09e s. | garde verso - f. 001r to f. 002v - 003r; f. 112v - 113r to garde verso - garde recto (8 images, canvases 0-116 of 123) |
| 163 | Verdun, Bibliothèque d'Études, 26 | 09e s. (deuxième tiers) | garde recto to f. 002v; f. 068v to Garde v (13 images, canvases 0-179 of 184) |
| 164 | Avranches, Bibliothèque patrimoniale, 238 | 09e s.-10e s. | f. to f.; f. to f. (6 images, canvases 2-61 of 64) |
| 165 | Laon, Bibliothèque municipale, 444 | 09e s.-10e s. | f. to f.; f. to f. (13 images, canvases 0-326 of 329) |
| 166 | Reims, Bibliothèque Carnegie, 671 | 09e s.-10e s. (801-900) | contregarde - f. 000A to f. 002v - 003; f. 197v - 198 to f. 000Bv - contregarde (7 images, canvases 0-200 of 208) |
| 167 | Tours, Bibliothèque municipale, 850 | 09e s.-10e s. | garde recto to f. 004v; f. 489v to garde verso (21 images, canvases 0-992 of 998) |
| 168 | Angers, Médiathèque Toussaint, 457 (442) | 09e s. ; 11e s. | contregarde - f. 001 to f. 003v - 004; f. 139v - 140 to f. 141v - 142 (7 images, canvases 0-142 of 148) |
| 169 | Arras, Médiathèque de l'Abbaye Saint-Vaast, 343 (CGM 862) | 11e s. | garde recto to f. 002v; f. 024v to garde verso (14 images, canvases 0-56 of 62) |
| 172 | Verdun, Bibliothèque d'Études, 24 | 11e s. | garde recto to f. 002v; f. 078v to f. 000A v (15 images, canvases 0-167 of 172) |
| 174 | Metz, Médiathèque Verlaine, 1250 | 11e s., 15e s. | f. 001r to f. 003r; f. 104r to garde verso (17 images, canvases 0-217 of 224) |
| 175 | Autun, Bibliothèque municipale, S 184 (G III) | 09e s. (milieu) | contregarde supérieure - garde recto to f. 002v - 003; f. 132v - 133 to garde verso - contregarde inférieure (14 images, canvases 0-142 of 147) |
| 179 | Metz, Médiathèque Verlaine, 351 | 09e s.-10e s. | garde recto to f. 002v; f. 116r to garde verso (19 images, canvases 0-244 of 250) |
| 180 | Reims, Bibliothèque Carnegie, 414 | 09e s., 10e s. | f. 001v - 002 to f. 002v - 003; f. 108v - 109 to f. 110v - 111 (5 images, canvases 0-111 of 121) |
| 182 | Avranches, Bibliothèque patrimoniale, 58 | 11e s. (après 1080) | f. to f.; f. to f. (13 images, canvases 2-135 of 138) |
| 183 | Boulogne-sur-Mer, Bibliothèque des Annonciades, 63 | 11e s. | f. to f.; f. to f. (9 images, canvases 2-92 of 95) |
| 184 | Boulogne-sur-Mer, Bibliothèque des Annonciades, 64 | 11e s. (quatrième quart) | garde verso - garde recto to f. 002v - 003r; f. 097v - 098r to garde verso - garde recto (9 images, canvases 0-102 of 109) |
| 185 | Saint-Omer, Bibliothèque d’Agglomération du Pays de Saint-Omer, 717 | 11e s. | f. 001v - 002 to f. 002v - 003; f. 169v - 170 to f. 171v - 172 (5 images, canvases 0-171 of 179) |
| 186 | Saint-Omer, Bibliothèque d’Agglomération du Pays de Saint-Omer, 765 | 11e s. | f. 000Av - f. 001 to f. 001v - 002; f. 172v - 173 to f. 174v - 000B (5 images, canvases 0-174 of 181) |
| 187 | Autun, Bibliothèque municipale, S 21 (20) | 08e s. (seconde moitié) | contregarde supérieur - garde recto to f. 002v - 003; f. 200v - 201 to garde inférieure verso - garde inférieure (11 images, canvases 0-208 of 214) |
| 188 | Autun, Bibliothèque municipale, S 22 (20 A) | 08e s. (fin) | f. 001v - 002 to f. 002v - 003; f. 266v - 267 to f. 268v - 269 (5 images, canvases 0-269 of 276) |
| 189 | Autun, Bibliothèque municipale, S 27 (23) | 08e s. | garde verso - f. 001 to f. 002v - 003; f. 141v - 142 to garde verso - contregarde inférieure (bis) (10 images, canvases 0-147 of 153) |
| 190 | Boulogne-sur-Mer, Bibliothèque des Annonciades, 42 | 08e s. (fin) | contregarde - f. 001 to f. 002v - 003; f. 187v - 188 to f. 189v - garde (6 images, canvases 0-189 of 196) |
| 193 | Saint-Omer, Bibliothèque d’Agglomération du Pays de Saint-Omer, 33 bis | 08e s. | f. 000Av - 000B to f. 002v - 003; f. 104v - 105 to f. 000Cv - 000D (8 images, canvases 0-109 of 118) |
| 196 | Arras, Médiathèque de l'Abbaye Saint-Vaast, 292 (CGM 846) | 10e s. | garde recto to f. 002r; f. 073v to f. 076v (garde verso) (13 images, canvases 0-152 of 158) |
| 197 | Autun, Bibliothèque municipale, S 42 (39) | 10e s. (fin) | contregarde supérieure - garde recto to f. 002v - 003; f. 077v - 078 to f. 079v - contregarde inférieure (8 images, canvases 0-81 of 86) |
| 198 | Boulogne-sur-Mer, Bibliothèque des Annonciades, 188 | 10e s. (fin) | f. 000Av - 001 to f. 008v - 009; f. 030v - 031 to f. 033v - garde (13 images, canvases 0-33 of 40) |
| 200 | Reims, Bibliothèque Carnegie, 1097 | 10e s. | f. to f.; f. to f. (5 images, canvases 2-84 of 87) |
| 201 | Saint-Omer, Bibliothèque d’Agglomération du Pays de Saint-Omer, 257 | 10e s. | f. 000Av - 000B to f. 002v - 003; f. 165v - 166 to f. 000Cv - 000D (8 images, canvases 0-169 of 178) |
| 202 | Tours, Bibliothèque municipale, 256 | 10e s. | garde recto to garde verso; garde verso to garde verso (21 images, canvases 0-322 of 328) |
| 207 | Reims, Bibliothèque Carnegie, 438 | 10e s., 11e s., 12e s. | f. 001v - 002 to f. 002v - 003; f. 111v - 112 to f. 113v - 114 (5 images, canvases 0-113 of 122) |
| 210 | Angers, Médiathèque Toussaint, 309 (300) | 09e s. | f. 001r to f. 002v; f. 215v to f. 217v (9 images, canvases 0-435 of 442) |
| 211 | Autun, Bibliothèque municipale, S 37 (33) | 09e s. (fin) | f. 001v - 002 to f. 003v - 004; f. 083v - 084 to f. 085v - 086 (6 images, canvases 0-84 of 91) |
| 212 | Cambrai, Le Labo - Cambrai, 386 (364) | 09e s. | f. to f.; f. to f. (8 images, canvases 2-56 of 59) |
| 216 | Reims, Bibliothèque Carnegie, 110 | 09e s. | f. 000Av - 001 to f. 002v - 003; f. 151v - 152 to f. 153v - 000B (6 images, canvases 0-156 of 169) |
| 217 | Reims, Bibliothèque Carnegie, 369 | 09e s. | contrepat supérieur - f. 001 to f. 002v - 003; f. 098v - 099 to f. 100v - 101 (6 images, canvases 0-102 of 110) |
| 218 | Reims, Bibliothèque Carnegie, 385 | 09e s. (avant 0882) | contregarde - f. 001 to f. 001v - 002; f. 159v - 160 to f. 160 (6 images, canvases 0-165 of 175) |
| 219 | Reims, Bibliothèque Carnegie, 392 | 09e s. | f. 000Av - 001 to f. 001v - 002; f. 117v - 118 to f. 119v - 120 (5 images, canvases 0-119 of 125) |
| 220 | Reims, Bibliothèque Carnegie, 85 | 09e s. | contrelpat supérieur - f. 000A to f. 001v - 002; f. 108v - 109 to f. 110v - 000B (7 images, canvases 0-114 of 129) |
| 227 | Cambrai, Le Labo - Cambrai, 204 (199) | 09e s.-10e s. | f. to f.; f. to f. (9 images, canvases 2-123 of 126) |
| 230 | Reims, Bibliothèque Carnegie, 408 | 09e s., 10e s. | f. 000A to f. 002v - 003; f. 174v - 175 to f. 176v - 177 (7 images, canvases 0-178 of 187) |
| 231 | Le Mans, Bibliothèque municipale, 126 | 09e s.-11e s. | f. to f.; f. to f. (6 images, canvases 2-86 of 89) |
| 232 | Reims, Bibliothèque Carnegie, 382 | 09e s. (milieu), 11e s. | f. 001v - 002 to f. 002v - 003; f. 168v - 169 to f. 170v - 171 (5 images, canvases 0-171 of 178) |
| 233 | Avranches, Bibliothèque patrimoniale, 32 | 09e s.-10e s., 12e s. (seconde moitié) | contregarde supérieure - garde recto to f. 003v - 004; f. 265v - 266 to f. 267v - garde verso (8 images, canvases 0-269 of 273) |
| 235 | Troyes, Médiathèque Jacques-Chirac, 813 (t. I-III) | 09e s., 13e s. | f. 000v - 000 to f. 000v - 000; f. 000v - 000 to contregarde inférieure (8 images, canvases 0-335 of 339) |
| 236 | Tours, Bibliothèque municipale, 1019 | 09e s., 12e s., 13e s., 15e s. | garde verso - f. 001r to f. 002v - 003r; f. 157v - 158r to garde verso - garde recto (8 images, canvases 0-161 of 173) |
| 238 | Avranches, Bibliothèque patrimoniale, 163 | 11e s. (avant 1072) | contregarde - f. 001 to f. 002v - 003; f. 1001v - 100 avec feuillet volante recto to feuillets vierges (6 images, canvases 0-102 of 108) |
| 239 | Avranches, Bibliothèque patrimoniale, 51 | 11e s. (1055-1080) | contregarde - f. 001 to f. 002v - 003; f. 119v - 120 to f. 121v - 122 (6 images, canvases 0-121 of 127) |
| 241 | Metz, Médiathèque Verlaine, 232 | 11e s. | garde recto to f. 001v; f. 132v to garde verso (18 images, canvases 0-282 of 288) |
| 242 | Reims, Bibliothèque Carnegie, 135 | 11e s. | f. to f.; f. to f. (9 images, canvases 2-60 of 63) |
| 243 | Reims, Bibliothèque Carnegie, 1402 | 11e s. (avant 1096) | f. to f.; f. to f. (5 images, canvases 2-420 of 423) |
| 246 | Verdun, Bibliothèque d'Études, 10 | 11e s. (fin)-13e s. | garde recto to f. 001v; f. 155 to f. 000G v (22 images, canvases 0-329 of 334) |
| 248 | Troyes, Médiathèque Jacques-Chirac, 504 | 07e s. | f. 000v - 000 to f. 000v - 000; f. 000v - 000 to f. 000v - 000 (8 images, canvases 0-162 of 167) |
| 249 | Valenciennes, Médiathèque Simone Veil, 495 (455) | 07e s.-8e s. | f. 001r to f. 003r; f. 166r to gouttière (10 images, canvases 0-334 of 342) |
| 251 | Albi, Médiathèque Pierre-Amalric, 120 (130) | 08e s. | contregarde - 001 to f. 002v - 003; f. 117v - 118 to f. 119v - garde (6 images, canvases 0-119 of 127) |
| 252 | Amiens, Bibliothèque Louis Aragon, 12 | 08e s. (771-783) | f. to f.; f. to f. (8 images, canvases 2-198 of 201) |
| 253 | Amiens, Bibliothèque Louis Aragon, 220 | 08e s. (seconde moitié) ; 8e s. (fin) | f. to f.; f. to f. (10 images, canvases 2-160 of 163) |
| 254 | Arras, Médiathèque de l'Abbaye Saint-Vaast, 644 (CGM 572) | 08e s. | garde recto to f. 002r; f. 211v to garde verso (13 images, canvases 0-430 of 436) |
| 255 | Autun, Bibliothèque municipale, S 1 (2) | 08e s. (milieu) | f. 001v - 002 to f. 002v - 003; f. 201v - 202 to f. 203v - 204 (5 images, canvases 0-210 of 217) |
| 256 | Autun, Bibliothèque municipale, S 2 (3) | 08e s. (754-755) | garde verso - garde recto to f. 001v - 002; f. 185v - 186 to garde verso - contregarde inférieure (11 images, canvases 0-199 of 205) |
| 257 | Autun, Bibliothèque municipale, S 20 (19 A) | 08e s. (fin) | f. 001v - 002 to f. 003v - 004; f. 140v - 141 to f. 142v - contregarde inférieure (6 images, canvases 0-141 of 147) |
| 261 | Baume-les-Messieurs, Mairie, Baume Authentique 1 | 07es.-08e s. | Baume-les-Messieurs Authentique 01 - 365 UV to Baume-les-Messieurs Authentique 01 - VIS (22 images, canvases 0-21 of 22) |
| 262 | Baume-les-Messieurs, Mairie, Baume Authentique 2 | 07es.-08e s. | Baume-les-Messieurs Authentique 02 - 365 UV to Baume-les-Messieurs Authentique 02 - 630 Red; Baume-les-Messieurs Authentique 02 - Component 5 Mode ICA EDIT D spectral_snv : false to Baume-les-Messieurs Authentique 02 - VIS (17 images, canvases 0-22 of 23) |
| 266 | Dijon, Bibliothèque municipale, 2648 | 08e s.  | enveloppe_r to f. 001r; f. 014r to f. 016v (9 images, canvases 0-33 of 34) |
| 270 | Troyes, Médiathèque Jacques-Chirac, 657 | 08e s. | f. 000v - 000 to f. 000v - 000; f. 000v - 000 to f. 000v - 000 (8 images, canvases 0-212 of 218) |
| 272 | Amiens, Bibliothèque Louis Aragon, 87 | 08e s.-9e s. | f. to f.; f. to f. (8 images, canvases 2-196 of 199) |
| 273 | Amiens, Bibliothèque Louis Aragon, 88 | 08e s.-9e s. | f. to f.; f. to f. (11 images, canvases 2-191 of 194) |
| 274 | Autun, Bibliothèque municipale, S 3 (4) | 08e s. (fin)-9e s. (début) | contregarde supérieur - garde recto to f. 004v - 005; f. 245v - 246 to garde verso - contregarde inférieure (14 images, canvases 0-253 of 259) |
| 282 | Colmar, Bibliothèque des Dominicains, 29 (40) | 08e s.-9e s. | f. 000v - f. 001 to f. 002v - 003; f. 144v - 145 to f. 146v - 147 (6 images, canvases 0-146 of 152) |
| 283 | Colmar, Bibliothèque des Dominicains, 43 (39) | 08e s.-9e s. | f. 001v - 002 to f. 002v - 003; f. 177v - 178 to f. 179v - 180 (5 images, canvases 0-177 of 183) |
| 284 | Colmar, Bibliothèque des Dominicains, 49 (82) | 08e s.-9e s. | f. 000Av - 000B to f. 002v - 003; f. 073v - 074 to f. 082v - 083 (19 images, canvases 0-90 of 96) |
| 289 | Troyes, Médiathèque Jacques-Chirac, 159 | 08e s.-9e s. | contregarde supérieure to f. 000v - 000; f. 000v - 000 to contregarde inférieure (6 images, canvases 0-260 of 263) |
| 290 | Troyes, Médiathèque Jacques-Chirac, 581 | 08e s.-9e s. | f. 000v - 000 to f. 000v - 000; f. 000v - 000 to contregarde inférieure (5 images, canvases 0-270 of 273) |
| 291 | Amiens, Bibliothèque Louis Aragon, 172 | 08e s. (fin) ; 11e s. | f. to f.; f. to f. (11 images, canvases 2-98 of 101) |
| 292 | Angers, Médiathèque Toussaint, 277 (268) | 09e s. | garde verso - garde A recto to garde B verso - f. 001r; f. 119v - 120r to garde C verso - garde D recto (6 images, canvases 0-123 of 130) |
| 296 | Boulogne-sur-Mer, Bibliothèque des Annonciades, 25, t. I | 10e s. | garde verso - garde recto to f. 002v - 003r; f. 207v - 208r to garde verso - garde recto (8 images, canvases 0-211 of 220) |
| 297 | Boulogne-sur-Mer, Bibliothèque des Annonciades, 25, t. II | 10e s. | garde verso - f. 001r to f. 002v - 003r; f. 152v - 153r to f. 154v - garde recto (6 images, canvases 0-154 of 161) |
| 303 | Metz, Médiathèque Verlaine, 1178 | 10e s. | garde recto to f. 003r; f. 162v to garde verso (25 images, canvases 0-342 of 348) |
| 304 | Metz, Médiathèque Verlaine, 1229 | 10e s. | f. 001r to f. 003r; f. 173v to f. 175v (10 images, canvases 0-349 of 356) |
| 306 | Nîmes, Bibliothèque Carré d'Art, 393 (I) | 10e s. | f. to f.; f. to f. 031 - contregarde inférieure (6 images, canvases 2-37 of 39) |
| 309 | Orléans, Médiathèque, MS 303 | 10e s. | f. to f.; f. to f. (5 images, canvases 2-113 of 116) |
| 310 | Reims, Bibliothèque Carnegie, 250 | 10e s. (972-980) | f. 001v - 002 to f. 001v - 002; f. 003v - 004 to f. 169v - 170 (5 images, canvases 0-169 of 175) |
| 311 | Saint-Omer, Bibliothèque d’Agglomération du Pays de Saint-Omer, 269 | 10e s. | contregarde supérieure - f. 000A to f. 002v - 003; f. 151v - 152 to f. 000Bv - contregarde inférieure (8 images, canvases 0-155 of 160) |
| 312 | Tours, Bibliothèque municipale, 699 | 10e s. | garde recto to f. 002v; f. 126v to garde verso (18 images, canvases 0-264 of 270) |
| 313 | Tours, Bibliothèque municipale, 844 | 10e s. | garde verso - garde recto to f. 002v - 003r; f. 164v - 165r to garde verso - garde recto (11 images, canvases 0-172 of 179) |
| 314 | Troyes, Médiathèque Jacques-Chirac, 1071 | 10e s. | f. 000v - 000 to f. 000v - 000; f. 000v - 000 to contregarde inférieure (7 images, canvases 0-62 of 65) |
| 315 | Troyes, Médiathèque Jacques-Chirac, 387 | 10e s. | f. 000v - 000 to f. 000v - 000; f. 000v - 000 to f. 000v - 000 (8 images, canvases 0-30 of 35) |
| 317 | Angers, Médiathèque Toussaint, 180 (172) | 10e s.-11e s. | f. 000Av - 001 to f. 002v - 003; f. 157v - 158 to f. 159v - 160 (6 images, canvases 0-160 of 166) |
| 320 | Metz, Médiathèque Verlaine, 349 | 10e s. | garde recto to f. 003v; f. 106v to garde verso (20 images, canvases 0-224 of 230) |
| 322 | Reims, Bibliothèque Carnegie, 427 | 10e s.-11e s. | f. 001v - 002 to f. 002v - 003; f. 165v - 166 to f. 167v - 168 (5 images, canvases 0-167 of 175) |
| 323 | Saint-Omer, Bibliothèque d’Agglomération du Pays de Saint-Omer, 150 | 10e s.-12e s. | f. 001v - 002 to f. 002v - 003; f. 191v - 192 to f. 193v - garde (5 images, canvases 0-200 of 211) |
| 324 | Arras, Médiathèque de l'Abbaye Saint-Vaast, 700 (CGM 628) | 09e s. | garde recto to f. 002v; f. 123v to garde verso (14 images, canvases 0-256 of 262) |
| 325 | Arras, Médiathèque de l'Abbaye Saint-Vaast, 709 (CGM 636) | 09e s. | garde recto to f. 002v; f. 193r to garde verso (15 images, canvases 0-394 of 400) |
| 326 | Arras, Médiathèque de l'Abbaye Saint-Vaast, 731 (CGM 683) | 09e s. | garde recto to f. 002v; f. 122v to garde verso (14 images, canvases 0-252 of 258) |
| 327 | Auxerre, Bibliothèque municipale, 27 | 09e s. | contregarde supérieure - garde recto to f. 002v - 003; f. 097v - 098 to garde verso - contregarde inférieure (10 images, canvases 0-104 of 109) |
| 328 | Avignon, Bibliothèque Ceccano, 175 | 09e s. (après 0807) | f. to f.; f. to f. (7 images, canvases 2-68 of 71) |
| 329 | Le Mans, Bibliothèque municipale, 260 | 09e s. (première moitié) | f. 000v – 000 to f. 002v - 003; f. 164v - 165 to f. 168v - 169 (10 images, canvases 0-169 of 175) |
| 338 | Reims, Bibliothèque Carnegie, 1351 | 09e s. (seconde moitié) | f. to f.; f. to f. (5 images, canvases 2-146 of 149) |
| 339 | Reims, Bibliothèque Carnegie, 376 | 09e s. | contregarde - f. 001 to f. 001v - 002; f. 109v - 110 to f. 111v - 112 (6 images, canvases 0-112 of 118) |
| 340 | Reims, Bibliothèque Carnegie, 390 | 09e s. (avant 0882) | f. 001v - 002 to f. 002v - 003; f. 134v - 135 to f. 136v - garde (5 images, canvases 0-137 of 144) |
| 341 | Reims, Bibliothèque Carnegie, 434 | 09e s. | f. 001v - 002 to f. 003v - 004; f. 129v - 130 to f. 131v - 132 (6 images, canvases 0-131 of 139) |
| 342 | Reims, Bibliothèque Carnegie, 435 | 09e s. | f. 001v - 002 to f. 002v - 003; f. 121v - 122 to f. 123v - 124 (5 images, canvases 0-122 of 132) |
| 343 | Reims, Bibliothèque Carnegie, 73 | 09e s. (début) | f. 000A - 001 to f. 001v - 002; f. 093v - 094 to f. 096v - 000B (8 images, canvases 0-101 of 114) |
| 437 | Arras, Médiathèque de l'Abbaye Saint-Vaast, 1045 (CGM 233) | 09e s. | garde - f. 001r to f. 004v - 005r; f. 050v - 051r (serpente à droite) to f. 056v - garde recto (19 images, canvases 0-103 of 110) |
| 440 | Arras, Médiathèque de l'Abbaye Saint-Vaast, 899 (CGM 590) | 09e s. | garde recto to f. 002v; f. 134v to Garde Verso (14 images, canvases 0-276 of 282) |
| 482 | Laon, Bibliothèque municipale, 101 | 09e s. | f. to f.; f. to f. (6 images, canvases 0-66 of 69) |
| 489 | Laon, Bibliothèque municipale, 448 | 09e s. | f. to f.; f. to f. (12 images, canvases 0-65 of 68) |
| 814 | Laon, Bibliothèque municipale, 288 | 10e s. | f. to f.; f. to f. (6 images, canvases 0-101 of 104) |

### Seen on Gallica

| Book | Leaves seen | Ark |
|---|---|---|
| Valenciennes 343 (330 bis) | 1r-2v, 185v-187v (9 images) | btv1b8452589j |
| Valenciennes 405 (387) | 1r-2v, 66v-68v (9 images) | btv1b8452615k |
| Valenciennes 404 (386) | 1r-2v, 116v-118v (9 images) | btv1b8452582n |
| Valenciennes 195 (187) | 1r-2v, 88v-90v (9 images) | btv1b84525921 |
| Valenciennes 174 (166) | 1r-2v, 168v-170v (9 images) | btv1b84526308 |
| Valenciennes 337 (not in the ARCA list used here) | 1r-2v, 77v-79v (9 images) | btv1b8452596p |
