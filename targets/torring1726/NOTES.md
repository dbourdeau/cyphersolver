# Munich to Mörmann in Vienna, 1725-1726 (BayHStA, Gesandtschaft Wien 156): French letters in the code of `moermann1725b`; key confirmed on the decipherments of the time and extended

Status: **the letters are already known in clear**: the decipherment of the time stands above the numbers. The code is not new here either. The key of `moermann1725b` (PR #3970), frozen before these images were opened, agrees with **575 of 598** syllables and words above the numbers (0.961; best of 200 shuffled keys 0.071). What this folder adds: 9 new numbers, 14 earlier guesses or weak values confirmed, 2 values changed, and three short passages that carry no decipherment (16 cipher words: 12 sure, 2 probable, 2 open).

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images. The key depends on `moermann1725b`, and through it on `moermann1725` (#3965), `moermann1720b` (#3960) and `mirandola1723` (#3366).

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, Gesandtschaft Wien 156. Digital object: https://www.gda.bayern.de/mets/d28854b8-c6f4-4ff1-a4d2-ff3156bd32f8 . French letters of Count Törring, in Munich, to the envoy Franz Hannibal von Mörmann. No image is copied here.

Only 43 images were at hand, one in six: four at 2000 pixels (025, 073, 151, 253), the others at 900. So no letter is complete here.

| Images | Date | What | State |
|---|---|---|---|
| 025 right | before 26 February 1726 (the Elector and the Electoral Prince are both named) | first page of a letter; no signature on this image | in clear by its glosses |
| 073 | Munich, 5 March 1726, signed | end of a letter | in clear by its glosses |
| 151 | Munich, 9 July 1726, signed | end of a letter; one number, 425, without a gloss | in clear by its glosses |
| 253 right | 26 December 1726 (pencil) | first page of a letter; no signature on this image | in clear by its glosses |
| 043, 049, 079, 085, 091, 097, 109, 127, 139, 157, 187, 223 | 1726 | parts of letters with glosses, 900 pixels | copied for the test only |
| 007 right | no date on the image | part of a letter in another hand to an "Excellence"; numbers without gloss | short passage, read in part |
| 199 right | no date on the image | part of a letter; 1030 twice without gloss | short passage, read |

Writer and addressee come from the signatures on 073 and 151, the title of the volume and the series; the writer of 007 is not named on the image.

## What is new in the key (`key.tsv`, 344 numbers)

- **1030 is Saint-Saphorin, and a letter says so.** Image 025: "la negotiation de Mons. de Saint Saphorin, que nous marquerons dorenavant [1030]". The number was given to him by this letter. On 5 March 1726 "St Sapho" stands above it.
- **New (9):** 263 *ap*, 307 *ir*, 323 *or*, 350 *ut*, 437 *com*, 556 *Ferdinand* (C), 785 *ministère* (C), 830 *negotiation*, 1030 *Saint-Saphorin*.
- **Confirmed (14):** 170 *mu*, 180 *pi*, 188 *qu*, 413 *Baron*, 456 *Cölln*, 485 *durchleichtig* (C), 521 *Eugeni*, 523 *Engelland*, 561 *Franckreich*, 632 *Heurat*, 672 *Ihro Churf. Drl.*, 673 *Ihro Drl.*, 880 *Pottschafter*, 1152 *Unertl*. 425 *Elector* and 428 *Kurprinz*, glossed elsewhere before, are glossed here too.
- **Changed (2):** 261 is *am*, not *an* (five glosses; it stands between 260 *al* and 262 *an*). 857 is *grand chambellan* (C): "Gra: Chamb." of Plettenberg, against an abbreviated gloss read *obristlieutenant* in `moermann1725`.

The glosses are French and the key is written in German where the code was first met in German: *Heurat* and *Mariage*, *Spanien* and *Espagne* are one number. Grades: A three glossed places or more, B one or two, C blurred or disputed, D from the context.

## Effect on the other volumes

These folders are open pull requests and are not changed here.

- **`moermann1725b` (Wien 154).** 59 of its 100 probable words rest on 180, 188, 413, 456, 523, 672, 673, 880 or 1152, which now have glosses. Re-run in #3970: 763 of 835 cipher words sure (0.913), was 704 (0.843); the first count of 705 was one word too high. One open number gets a value: 1 August 1725, "dem kaiserlich ‹772› {ministerio} nichts zumelden".
- **`moermann1725` (Wien 153), 4 April 1725.** Four open places close: "all seine **Negotiation** sowohl wegen des Heurats als sonsten sich zerschlagen habe" (Ripperda); "keine **Negotiation** daraus mache", where the sense is less plain; and 673 twice, "**Ihro Drl.** der Kurprinz" and "auf **Ihro Drl.** des Herzogs Printzen", where the draft has a cancelled 556, *Ferdinand*. *Eugeni* is no longer a guess (5 places).
- **`moermann1720` (Wien 137).** 587 437 167 72 265 20 77 60 is *General-com-mi-s-ar-i-u-s*; "das spannische [785]" suits *ministerium*.
- **`moermann1720b` (Wien 151).** Nothing: 386, 1065 and 1083 do not occur on these pages.

## Test

Protocol, frozen key and programs were hashed before any copy (`verification/GEL-0.txt`), the copies before any score (`GEL-1.txt`). Each measure was run once. Local hashes, no outside time stamp.

| | Result | Best of 200 shuffled keys | Required | |
|---|---|---|---|---|
| 1. Images 025, 073, 151, 253: frozen key, without grade D, against the glosses | **575 of 598** (0.961) | 0.071 | 0.80, 60 places, 0.30 above the controls | passed |
| 2. New values from those pages against the twelve reduced images, kept out | 4 of 4 | 1.000 | 20 places | **not conclusive** |
| 3. Frozen key against the glosses of the reduced images | **726 of 765** (0.949) | 0.066 | as 1 | passed |

Most of the 23 misses of measure 1 are the same word in the other language (*comte* and *Graf*).

**Departures and limits**
- The coordinator had seen the four sharp images, and recognised the code, before the protocol was written. The key was fixed before that.
- Copy A of the sharp images ignored the lying knot (8) and wrote 110 for 118. It was set aside before any score, kept in `verification/copies/n-a.txt`, and replaced by a new blind copy, n-c (`PROTOCOLE-ADDENDUM.md`).
- At 900 pixels the knot and the zero look alike. In measures 2 and 3 a 0 may be 0 or 8, for the shuffled keys too (same addendum).
- Measure 2 had four places only. The new values are therefore not tested; they rest on their glosses.
- The copyists of the reduced images say that frequent pairs may have influenced them. Measure 3 is weaker evidence than measure 1.
- No score on the passages without gloss: 16 words are too few.

Agreement of the two copies kept: 653 numbers of 694 and 695 on the sharp images, 610 of their glosses the same; 937 of 1194 and 1191 on the reduced ones. 36 places were settled by the coordinator, who then knew the key (`verification/settled-places.tsv`).

## The passages without decipherment

`reading/wien156-unglossed.md`. "Sure" means that the value has a gloss somewhere; the figures on 007 and 199 were read at 900 pixels.

- **007 right:** with this method the Emperor and Sinzendorff "auroient eu bien plus de consideration" for ‹460 or 480›; {our} Electoral Prince behaves very wisely in France, also as regards {women}. A letter of 7 August 1725 in `moermann1725b` speaks of the princes' wish to travel to France, which fits.
- **199 right:** Saint-Saphorin is blamed for every step of the other foreign ministers.
- **151 left:** a great wrong is done to the Elector if he is suspected of a liking for the new lady of the court. This is Karl Albrecht: his father had died on 26 February 1726.

## Prior work

- In this repository: nothing on Wien 156 in the files, pull requests or issues (searched 25 December 2026). `torring1718` and `torring1721` are other codes: there 437 is *nu* and *moi*.
- Web: two searches (Törring, Mörmann, Saint-Saphorin, Plettenberg 1726; Bavarian cipher, Gesandtschaft Wien) gave archive finding aids only.
- **Not consulted:** DECODE, Cryptiana, printed works on the Bavarian legation or on 1726.

## What remains

- The images between those used, at full size: 008-012 (rest of the letter of 007), 026-027 (end of 025), 072, 150, 254 and the neighbours of the glossed pages; and 007, 043, 049, 079, 085, 091, 097, 109, 127, 139, 157, 187, 199, 223 themselves.
- Glosses seen but not settled at 900 pixels: a number for "V. E." (11?0, images 049, 079, 223), one for "Theodor" (110? or 113?, image 187), 624 or 625 *Duc*.
- Open: 460 or 480, 780 or 788; and, from the other volumes, 380, 381, 386, 405, 462, 563, 607, 608, 653, 678, 680, 772, 787, 825, 827, 828, 1065, 1083.

Terms of use: the Bavarian State Archives put their digitised items under CC0 or the Public Domain Mark and ask for archive and shelfmark (https://www.gda.bayern.de/en/footer/nutzungsbedingungen/, read 23 December 2026).
