# Log (20 Dec 2026)
Route: lbiiif + Referer, 1 req/s. pager.py caches 600-px images and makes 3x4 sheets of 12 at 450 px (scratchpad rik_deep/<name>/sheets/S<first>.jpg).

## 1. Maroccana II/I, consul P. C. Wulff, Salé 1764-75 (R0003632, 167 images) - paged in full (14 sheets, all 167 images at 450 px)
Cipher only at images 11-24 (all bare, unbroken digit strings, no separators; nothing glossed):
- 11R-13L: a letter whose body is digit rows from top to bottom (received 8 Aug; year not read); 12 = two full pages.
- 13R-15L: letter received 28 Aug, signed Salé 15 June 1765; digit rows at foot of 13R and on 14.
- 17-20: letter signed Salé 20 July 1765; digit run on 17 (left page, two long lines, 2 lines at 1800 px read as `447116...`) and more on 18.
- 22-24: letter signed Salé 23 Aug 1765; digit lines on 22 (top, 3 lines at 1800 px: `1625806981573286...`) and on 24.
Images 25-167 (letters to 1775, Arabic originals, a treaty copy, accounts, an ink-stained ledger 67-80) show no cipher at 450 px; dense text pages 49-57 and 122-165 could hide a short digit run (not looked at 1,200 px).
Existing lead 2314 already covers images 11-24 as one lead; new here: split per letter, and images 17 and 22 (not in the Nov list).
Resume: none for Wulff. Wenstrom R0003633 (281) and Wijk R0003634 (306) are the next Maroccana volumes (lead 2366 notes glossed cipher there).

## 2. Hollandica I/5/7 Camerarius (R0003234, 535 images) - in progress
Images 1-72 viewed at 450 px (sheets S00001-S00061 + S00073 pending). Images 3-58: clear Latin letters of 1626 (no cipher). NEW (not in the Nov list):
- **Images 60-71, letter of 6/16 Jan 1627** ("P. clarissime ac praestantissime vir, amice singularis", signed `Lud...`, postscript asks the reader to correct any error in the numbers): twelve images of Latin with dot-separated 2-digit code groups (values 6-103) mixed with clear Latin words and clear names (Sicilia, Albertus, Achillis, Hilaris, Seianus). Cipher on every page 60-71. Seen at 2000 px (60, 64) and 1500 px (71). Bare, except that on 71 a few groups carry tiny interlinear glosses (nullus, Ausitio, Wallensteinius, per literas, nihil, Silesia, patent) - about ten words; not a decipherment. Image 59 right: a slip with a list (not read; possibly a name list). 1927 stamp `Fran Duplettsamlingen` on 60.

### Camerarius R0003234, images 1-192 viewed (sheets S00001-S00181 + 169/181), stopped there
- 3-58 clear 1626 Latin letters. 59R slip (list, not read). 60-71 letter of 6/16 Jan 1627 = bare copy 60-64 + glossed original 65-71; already in targets/camerarius1630/NOTES.md (Dudout, casimir1629 table): row verdict `read`.
- 73-78: Feb 1627 letter(s); 77-78 glossed letter by letter above the digits (marginal summaries at left); 75 left a vertical table, not zoomed.
- 83-84, 88, 90-120, 137-155, 160-192: ciphered letters of 1627-28 with groups of 2 digits and 3-4 digits; at 2400 px 137, 145, 149, 152, 155 carry small interlinear glosses over part of the groups (partial glossing), 178-179 likewise. 90R is clear Latin.
- 157-158: chancery summaries of Camerarius's letters (`Camerar. de 14 Decemb.` ... `Elias Pauli de 5. Jan.`), contemporary content notes, a crib source.
- 175 and 187 are bare at 2400 px; 175's groups recur in glossed 178 (duplicate pair): row `partly_read`. 187 bare, no match looked for.
- Pattern: this volume ciphers almost every letter, and each bare copy sits next to a glossed original (also 426/425R, 432/431R, 460/457R in the 1630 part per camerarius1630 NOTES). Open bare letters are therefore rare; no new open Camerarius row.
- NOT viewed: images 193-535 (the 1630 part 395-535 was sheeted in Nov and is in catalogue 2313 / camerarius1630). Resume at image 193 (sheets are cached in scratchpad rik_deep/camerarius/sheets, S00193 on, downloaded up to about 190+).

### Not reached
Ebers (R0003225) is already paged in full by sweep_2026-12-06_riksarkivet_ebers (glossed, existing key ebers1664): skipped. Lilienthal R0000814, Stauden R0003619, Bonde R0003797, Hollandica 26/301 and Anglica 26/214 (40006086/88, Vellingk-Palmquist sweep of 6 Dec covers 40006087 only) not viewed; Part 2 (volumes.json riksarkivet, 42) and Part 3 not started.

### Method notes
- Digit-texture scoring (digi.py of the 11 Nov paging sweep) does NOT work on run-together digit strings (Wulff 11-24 rank below the median); contact sheets at 450 px (12 a sheet) show digit blocks as uniform dense lines but short runs in dense hands are missed.
- Throughput about 2 s an image on lbiiif; sheet view about 3.5k tokens each.
- Wulff images 7-10 are the clear copy of the 1764 cipher letter on 11-13 (targets/wulf1765/NOTES.md): the 11-13 letter is read (not a row).
