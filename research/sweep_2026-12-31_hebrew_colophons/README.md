# Hebrew books outside the Geniza sweep (31 Dec 2026)

By Claude Code. Aim: scribes' names and notes in atbash or another letter cipher in Hebrew books, and the eight Paris volumes that the 25 December sweep left unopened.

**Result: no new cipher in the material below; `candidates.json` is empty.** The finds of this kind came from the machine transcription of the National Library of Israel's images, which
also covers Firkovich books: four rows in `sweep_2026-12-31_geniza_text`.

## Paris, BnF (images at 700 px, viewed as contact sheets)

| Volume | Views seen | What is there |
|---|---|---|
| Hébreu 633 | 6-70, a few missing (to f. 30) | prayers and poems, ordinary Hebrew |
| Hébreu 326 | 270-310, five missing (ff. 133-153) | f. 143r, the charm against a thief: **a Latin prayer in vowelled Hebrew letters** ("omnipotens sempiterne Deus, qui ..."), not a cipher. The rest is law and chronicle |
| Hébreu 763 | 45-75 (ff. 19-34) | kabbalah; the letter circles of ff. 26v-28r are Abulafia's permutations, labelled by the author |
| Hébreu 394 | 1-40, one missing (to f. 5) | lists of tractates, notes |
| Hébreu 851 | 1-60, two missing (to f. 26) | the 72-letter name, sefirot tables, recipes. Rows of ring-letter signs on ff. 9r, 23v and 24r, given as charms to copy |
| Hébreu 1165 | 300-376, two missing (ff. 130-168) | surgery, then recipes in ordinary script |
| Hébreu 1456 | 270-330, two or three missing (ff. 131-161) | sermons; **f. 136r is a table of eight substitution alphabets**, see below |
| Hébreu 632 | none | not reached |

About 330 images. A name in atbash would look like ordinary Hebrew at this size: the pages were screened for signs and for odd passages, not read.

**Key table, Hébreu 1456 f. 136r (view 280):** neighbour pairs (א-ב, ג-ד), atbash, albam, az-bu (א-ז, ב-ו), atbah, ayak-bakhar, ahas-beta, ar-bak (א-ר, ב-ק). The writer uses them to derive the 42-letter
name from the first verses of Genesis and cites Rav Hai Gaon. Three of the eight were not in our scan; they were added to `sweep_2026-12-31_geniza_text/scripts/fastscan.cpp` and run on both text sets.
Nothing above chance: single short lines, no sense, no manuscript with a run of hits.

## Catalogues

- **Bodleian Hebrew catalogue files** (`bodleian/hebrew-mss` on GitHub, 1,737 records): 40,271 Hebrew letters and 117 colophons, scanned with the systems of the Geniza sweep. No cipher.
- **Printed catalogues on archive.org** (British Museum I-III, Bodleian 1886 and 1906, Cambridge 1876, Adler, Trinity, Columbia, Berlin, Munich, Paris): the scan text holds **no Hebrew letters
  at all**, so the colophons cannot be scanned from it. English and German words for cipher gave only numerals and "decipher". This route is closed until someone reads the pages or makes a new OCR.
- **SfarData** (the database of dated Hebrew manuscripts) refused access. In the literature searched, only the known T-S NS 246.26.2 (903/4) came up.

## What is left

1. Hébreu 632; the rest of 633 (from view 73), 394 (from f. 6) and 851 (from f. 27); the last leaves of 1165 (ff. 169-171). BnF's image server gave many 502 and 504 errors: one image took 10 to 60 seconds.
2. Hébreu 1103, 1421, 1443, 1479 (magic, mostly 17th-19th c.).
3. Colophons of dated books: SfarData or the National Library of Israel's catalogue, by a person.
