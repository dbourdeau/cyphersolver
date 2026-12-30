# Munich to Mörmann in Vienna, 1725-1726 (BayHStA, Gesandtschaft Wien 156): French letters in the code of `moermann1725b`; key confirmed on the decipherments of the time and extended

Status: **the letters are already known in clear**: the decipherment of the time stands above the numbers. The code is not new here either. The key of `moermann1725b` (PR #3970), frozen before these images were opened, agrees with **575 of 598** syllables and words above the numbers (0.961; best of 200 shuffled keys 0.071). What this folder adds: 27 new numbers, 19 earlier guesses or weak values confirmed, 2 values changed, and the passages that carry no decipherment (30 cipher words: 27 sure, 2 probable, 1 open). Twenty-four more images were opened at 2000 pixels on 25 December 2026, after the first version of this folder; what they changed is said below ("Second pass"). The values new in the first version were then tested on places kept out: **54 of 57** (0.947; best of 200 shuffled keys 0.350).

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images. The key depends on `moermann1725b`, and through it on `moermann1725` (#3965), `moermann1720b` (#3960) and `mirandola1723` (#3366).

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, Gesandtschaft Wien 156. Digital object: https://www.gda.bayern.de/mets/d28854b8-c6f4-4ff1-a4d2-ff3156bd32f8 . French letters of Count Törring, in Munich, to the envoy Franz Hannibal von Mörmann. No image is copied here.

First pass: 43 images, one in six, four of them at 2000 pixels (025, 073, 151, 253), the others at 900. Second pass: 24 more at 2000 pixels. Two letters now have all their numbers: Munich, 18 December 1725 (008 right, 009 left) and Munich, 4 January 1726 (025 right, 026, 027 left). The letter of 5 March 1726 has its first page (072 right) and its end (073), which join.

| Images | Date | What | State |
|---|---|---|---|
| 025 right | Munich, 4 January 1726 (date on 027) | first page of the letter that goes on with 026 and 027 left | in clear by its glosses |
| 073 | Munich, 5 March 1726, signed | end of a letter | in clear by its glosses |
| 151 | Munich, 9 July 1726, signed | end of a letter; one number, 425, without a gloss | in clear by its glosses |
| 253 right | 26 December 1726 (pencil) | first page of a letter; no signature on this image | in clear by its glosses |
| 008 right, 009 left | Munich, 18 December 1725, signed | a letter; copied from the second pass | in clear by its glosses |
| 026, 027 left | Munich, 4 January 1726, signed | rest of the letter of 025 | in clear by its glosses |
| 043, 049, 072, 079, 085, 091, 097, 109, 127, 139, 150, 157, 187, 223 | 1726 (dates in `reading/wien156-2000px.md`) | parts of letters, 2000 pixels | in clear by their glosses; six numbers on 085, 097 and 109 have none |
| 007 right, 008 left | no date on the images | part of a letter in another hand to an "Excellence"; numbers without gloss | read but for 788 |
| 199 right | no date on the image | part of a letter, and a note in another hand; numbers without gloss | read |
| 010-012, 254 and the pages not named above | | clear text or blank | no numbers |

Writer and addressee come from the signatures on 073 and 151, the title of the volume and the series; the writer of 007 is not named on the image. He writes "icy" of a place where Prince Eugene and Countess "Badiani" speak to him, and thanks the "Excellence" for letters about the Electoral Prince in France: so probably Mörmann himself, from Vienna.

## What is new in the key (`key.tsv`, 362 numbers)

- **1030 is Saint-Saphorin, and a letter says so.** Image 025: "la negotiation de Mons. de Saint Saphorin, que nous marquerons dorenavant [1030]". The number was given to him by this letter. On 5 March 1726 "St Sapho" stands above it.
- **New, first pass (9):** 263 *ap*, 307 *ir*, 323 *or*, 350 *ut*, 437 *com*, 556 *Ferdinand* (C), 785 *ministère* (C), 830 *negotiation*, 1030 *Saint-Saphorin*.
- **Confirmed, first pass (14):** 170 *mu*, 180 *pi*, 188 *qu*, 413 *Baron*, 456 *Cölln*, 485 *durchleichtig* (C), 521 *Eugeni*, 523 *Engelland*, 561 *Franckreich*, 632 *Heurat*, 672 *Ihro Churf. Drl.*, 673 *Ihro Drl.*, 880 *Pottschafter*, 1152 *Unertl*. 425 *Elector* and 428 *Kurprinz*, glossed elsewhere before, are glossed here too.
- **Changed (2):** 261 is *am*, not *an* (five glosses; it stands between 260 *al* and 262 *an*). 857 is *grand chambellan* (C): "Gra: Chamb." of Plettenberg, against an abbreviated gloss read *obristlieutenant* in `moermann1725`.

The glosses are French and the key is written in German where the code was first met in German: *Heurat* and *Mariage*, *Spanien* and *Espagne* are one number.

**Second pass (images at 2000 pixels)**

- **New (18):** 87 *w*, 183 *qua*, 230 *vu*, 256 *ad*, 257 *af*, 258 *ag*, 272 *ef*, 283 *en*, 313 *oc*, 367 *Augspurg*, 583 *Geld*, 1083 *Starhemberg*, 1102 *Theodor*, 1158 *V. E.*, 1186 *nouvelle*; 1012 and 883 (C) share one gloss, "le President du Conseil"; 330 *ud* (D) from the word *voudrois*.
- **1083 is Starhemberg:** "le Comte Starenb." on image 091. The two blind copies did not read the word ("fuorenti?" and nothing); it was read on the enlarged image. The number stands next to 1082 *Sinzendorff*.
- **Better read or confirmed:** 556 *Ferdinand*, 785 *ministeri*, 485 *Serenissime* are now clear (C to B); 362 *audience*, 423 *S. A. E.*, 26 *b*, 72 *s*, 267 *at* have a gloss (all five D to B). 28 values had three glossed places or more and pass to A.
- **857 stayed open (C) until 29 December 2026:** "Gra: Chamb." in December, "Obrist..mer" in June 1726, both of Plettenberg. The middle of the second word is not settled: *Kämmerer* suits the first gloss, *Hofmeister* is already 856.
- **460 or 480 is 400, *Bayern*:** the sharp image of 007 has 400. 780 or 788 is 788; it has no value.
- **283** is written for *en* nine times (*bi-en*, *ti-en-t*), but stands after 282 *et*, where the code should have *eu*.
- No number of the key ends in 9 and only two in 4 (754 and 864, from `moermann1725b`). 204, 624 and 29 on the images are slips for 205, 625 and 20, and are not in the key.
- **The key corrects the decipherer of 1726 twice:** 85 52 330 203 308 is *v-o-ud-ro-is* (he wrote "n" and "im" above 52 and 203); 227 277 13 203 310 is *con-vi-en-d-ro-it* ("im" again).
- A sign like "A." or a cross stands between clauses and never has a gloss: a stop, probably.

Grades: A three glossed places or more, B one or two, C blurred or disputed, D from the context.

**Values carried over on 28 December 2026.** 72 is *ss*, grade A: other pages of this volume have "ss" above it at five places and Wien 160 once; "s" in *am-ba-s-a-de* (091 left) is the one place against (`moermann1725b`, PR #4510). 558 *frau*, grade A (`moermann1726d`, PR #4433); it does not stand here.

**29 December 2026: 857 is settled, grade B.** It is *obrist Camerer*, in French *grand chambellan*. One person, Brice Dudout, matched the letters written above these numbers to sample letters, without seeing the reading (`moermann1726d/verification/signs-dec29/`; four of five controls right): *C* after "obrist" at two places of Wien 153, *m* before the abbreviation point. "Gra: Chamb." and "Obrist..mer" here agree with it. 102 is *z*, grade B, in the same way; it does not stand here.

## Effect on the other volumes

These folders are open pull requests and are not changed here.

- **`moermann1725b` (Wien 154).** 59 of its 100 probable words rest on 180, 188, 413, 456, 523, 672, 673, 880 or 1152, which now have glosses. Re-run in #3970: 763 of 835 cipher words sure (0.913), was 704 (0.843); the first count of 705 was one word too high. One open number gets a value: 1 August 1725, "dem kaiserlich ‹772› {ministerio} nichts zumelden".
- **`moermann1725` (Wien 153), 4 April 1725.** Four open places close: "all seine **Negotiation** sowohl wegen des Heurats als sonsten sich zerschlagen habe" (Ripperda); "keine **Negotiation** daraus mache", where the sense is less plain; and 673 twice, "**Ihro Drl.** der Kurprinz" and "auf **Ihro Drl.** des Herzogs Printzen", where the draft has a cancelled 556, *Ferdinand*. *Eugeni* is no longer a guess (5 places).
- **`moermann1720` (Wien 137).** 587 437 167 72 265 20 77 60 is *General-com-mi-s-ar-i-u-s*; "das spannische [785]" suits *ministerium*.
- **`moermann1720b` (Wien 151 and 138).** 1083, open there six times, is *Starhemberg* (second pass): "der **Starhemberg** und der ‹386› haben vorgestern gegen mir" ... 272 *ef* gets a value once (Wien 138). 386 and 1065 do not occur on these pages.
- **`moermann1725` (Wien 153), second pass.** 1083 closes two places: 17 February 1725, "einig Kaiserliche Minister, vnd in specie **Starhemberg**"; 4 April 1725, on the marriage.

## Test

Protocol, frozen key and programs were hashed before any copy (`verification/GEL-0.txt`), the copies before any score (`GEL-1.txt`). Each measure was run once. Local hashes, no outside time stamp.

| | Result | Best of 200 shuffled keys | Required | |
|---|---|---|---|---|
| 1. Images 025, 073, 151, 253: frozen key, without grade D, against the glosses | **575 of 598** (0.961) | 0.071 | 0.80, 60 places, 0.30 above the controls | passed |
| 2. New values from those pages against the twelve reduced images, kept out | 4 of 4 | 1.000 | 20 places | **not conclusive** |
| 3. Frozen key against the glosses of the reduced images | **726 of 765** (0.949) | 0.066 | as 1 | passed |

Most of the 23 misses of measure 1 are the same word in the other language (*comte* and *Graf*).

**Second pass.** Protocol, key as published in the first version and forms allowed were hashed before the new images were opened (`GEL-2.txt`); copies and program before the score (`GEL-3.txt`). Two blind copies: 2221 numbers agree of 2229 and 2230, 2124 of their glosses are the same. Each measure run once (`MESURES-2.txt`).

| | Result | Best of 200 shuffled keys | Required | |
|---|---|---|---|---|
| 4. Nine page sides never copied before: published key, without C and D | **957 of 970** (0.986) | 0.042 | 0.80, 60 places | passed |
| 5. The 25 values new, confirmed or changed in the first version, on places that did not serve to fix them | **54 of 57** (0.947) | 0.350 | 0.80, 20 places, 0.30 above the controls | passed |

Of the 57 places, 31 are on page sides never copied before (28 right); 26 are on pages seen reduced in the first pass (26 right). The three misses are names cut short or spelt otherwise by the decipherer ("S. Saphor", "Unerste", "P. Euge:"). Seventeen of the 25 numbers occur; 413, 485, 556, 561, 785, 830, 857 and 880 were not tested. Unlike measures 1 to 3, both tests accept the French word for a German one, from a list hashed before; the shuffled keys had the same freedom. The 18 values new in the second pass are not tested: they rest on their glosses.

**Departures and limits**
- The coordinator had seen the four sharp images, and recognised the code, before the protocol was written. The key was fixed before that.
- Copy A of the sharp images ignored the lying knot (8) and wrote 110 for 118. It was set aside before any score, kept in `verification/copies/n-a.txt`, and replaced by a new blind copy, n-c (`PROTOCOLE-ADDENDUM.md`).
- At 900 pixels the knot and the zero look alike. In measures 2 and 3 a 0 may be 0 or 8, for the shuffled keys too (same addendum).
- Measure 2 had four places only. The new values are therefore not tested; they rest on their glosses.
- The copyists of the reduced images say that frequent pairs may have influenced them. Measure 3 is weaker evidence than measure 1.
- No score on the passages without gloss: 16 words are too few.

Agreement of the two copies kept: 653 numbers of 694 and 695 on the sharp images, 610 of their glosses the same; 937 of 1194 and 1191 on the reduced ones. 36 places were settled by the coordinator, who then knew the key (`verification/settled-places.tsv`).

## The passages without decipherment

`reading/wien156-unglossed.md`. "Sure" means that the value has a gloss somewhere and that the two copies at 2000 pixels agree on the figures (30 cipher words: 27 sure, 2 probable, 1 open; too few for a score).

- **007 right, 008 left:** what Eugene said of the Elector's finances. With "this method" the Emperor, and {Sinzendorff}, would have had more regard for **Bavaria**. Our Electoral Prince behaves very wisely in France, also as regards women; "‹788› la **Gräfin Ba-di-an-i**" and others did not answer precisely; he must be as wise "**à München**". The countess is probably Eleonore Batthyány, Eugene's friend; that name is our inference. The last figure of Sinzendorff's number is 2 or 7.
- **085 right:** the conduct of the **Emperor** towards us since the return of the **Elector in Bayern**.
- **097 left:** **S. A. E.** will write to the other Electors. **109 left:** 626, *Hauss*, after "Serenissime".
- **199 right:** Saint-Saphorin is blamed for every step of the other foreign ministers. A note in another hand: answer about Saint-Saphorin and the {ambassador} **of France**; 880 is written there in three steps, round a word that looks like "contre".
- **151 left:** a great wrong is done to the Elector if he is suspected of a liking for the new lady of the court. This is Karl Albrecht: his father had died on 26 February 1726.

## Prior work

- In this repository: nothing on Wien 156 in the files, pull requests or issues (searched 25 December 2026). `torring1718` and `torring1721` are other codes: there 437 is *nu* and *moi*.
- Web: two searches (Törring, Mörmann, Saint-Saphorin, Plettenberg 1726; Bavarian cipher, Gesandtschaft Wien) gave archive finding aids only.
- **Not consulted in the contributor's work; searched on 26 Dec 2026, see Escalation, print:** DECODE, Cryptiana, printed works on the Bavarian legation or on 1726.

## Remaining gaps

- images between those used - blocker: workable; 24 images of this version and 4 of the first are at 2000 pixels.
- 788; the split of 1012 and 883 - blocker: open-codes.
- Printed studies not seen (Rosenlehner 1906, Braubach, Hüttl) - blocker: workable; Rosenlehner used originals received in Munich and may give parts of these texts.

## What remains

- The neighbours of the glossed pages (044, 050, 080, 086, 090, 092, 096, 108, 110, 126, 138, 158, 186, 200, 222) and the images between those used.
- Open here: 788; which word belongs to 1012 and which to 883. From the other volumes: 380, 381, 386, 405, 462, 563, 607, 608, 653, 678, 680, 772, 787, 825, 827, 828, 1065.

Terms of use: the Bavarian State Archives put their digitised items under CC0 or the Public Domain Mark and ask for archive and shelfmark (https://www.gda.bayern.de/en/footer/nutzungsbedingungen/, read 23 December 2026).

## Escalation

- [x] print: 26 Dec 2026. DECODE public search (Mörmann, Moermann, Törring, Gesandtschaft Wien, Max Emanuel, Karl Albrecht and others), Tomokiyo's Cryptiana (German page, Habsburg page, code index; the other pages not one by one) and the AI register of HCPortal: nothing on these letters. Rosenlehner, *Kurfürst Karl Philipp von der Pfalz und die jülichsche Frage 1725–1729* (1906, archive.org, poor OCR), uses the originals received in Munich: it cites a report of Mörmann of 31 October 1725 as partly in cipher and tells of the talks with Saint-Saphorin and Richelieu. So part of the contents of 1725-26 has been known to historians since 1906. Not seen: Rosenlehner's article "München und Wien 1725–1726" (*Forschungen zur Geschichte Bayerns* 14, 1906), Braubach's *Prinz Eugen*, Hüttl's *Max Emanuel*.
