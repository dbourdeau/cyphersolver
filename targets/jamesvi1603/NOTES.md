# jamesvi1603: unsigned report on James VI, the ministers and the Scottish Catholics, BnF Français 20651, f. 57r (catalogue 13077)

**Status: decoded, not read.** 276 words: 264 sure (95.7 %), 4 probable, 1 restored, 7 gaps (`reading.md`). Only sure words are counted. No reader outside the work has reviewed it.

One page, 26 lines, wholly in cipher, endorsed *Dup.ta*. No writer, addressee or date. It is bound with the papers of the baron du Tour, French ambassador in Scotland, between letters of February and March 1603.

## Earlier work
- **Key and draft reading: Daniel Bourdeau's project, hunt of 22 Dec 2026** (`research/hunt_2026-12-22/paging_bnf2/`, files `readings/dutour1603_f57_*`). The key was recovered there from the ciphertext alone, with a nearly complete raw text and a summary. That work also found that the small Roman numerals follow the alphabet, and that the Edinburgh riot points to about 1600-1601.
- **Catalogue 13077** (vetting of 27 Dec 2026) asked for a second reader and a check of the printed collections.
- **Other ciphers of the volume.** Joshua Farrow read letters of Henri IV and Villeroy to du Tour (`targets/dutour1603`, #3974 and #4131-#4134) with the key that Satoshi Tomokiyo rebuilt. This page is not in that cipher: there 12 = p, 13 = n, 17 = l; here 12 = c, 13 = a, 17 = a. The hunt found no match by eye among the 60 keys of Tomokiyo's Henri IV page; we did not repeat that search.

## What this folder adds
1. A transcription from the image at its full size (6972 x 5322; the usual "full" address gives half of that), with a blind second copy (`second_reading/`).
2. The key found again from lines 1-17 before the draft was opened, and one measurement on lines 18-26. We had read the catalogue entry, so we knew the language, the subject and that the cipher could be solved.
3. Corrected values, a reading in sentences, and a translation.

## Measurement (one, `frozen/PROTOCOL.md`, hashed before the key search)
- Key from lines 1-17 (`frozen/key_fit.tsv`), frozen before lines 18-26 were deciphered.
- Lines 18-26, 424 signs, 4 without a value: **-0.934** (log10 per letter, French 4-grams from Montaigne). Best of 200 shuffled keys **-2.109**, mean -2.341. The bar was 0.15 above the best; the margin is 1.17. Passed.
- What it shows: the key is right as a whole. It does not test single rare signs.
- Limits: the lines had been copied, though not deciphered, by the same agent; the hashes did not leave the machine before the measurement.
- `python3 frozen/measure.py pg48529.txt pg49168.txt pg58801.txt` (Project Gutenberg) repeats it.

## Validation of the whole page (`docs/_validate.py`, `validation.tsv`)
1,210 signs, 77 types: reading -1.954 (natural log per letter), 200 random keys at best -5.17, keys refitted to shuffled signs at best -3.27. Verdict: pass.

## Changes made after the measurement (whole page)
Twelve labels got their value or were set apart after lines 18-26 were seen (`key.tsv`, column *status*). They come from the sense and from the order of the numerals.

| place | hunt's draft | here | why |
|---|---|---|---|
| lines 2, 12, 17, 20, 24 (twice) | *atec, pouratoir, adesceu, neatmoins, qte, diet* (square = t) | u: *avec, pour avoir, au desceu, neaumoins, que, Dieu* | square without a dot, a different sign |
| line 2 | *neauqoins* | *neaumoins* | "m3", not "n3" |
| lines 1, 6 | *cinque, qu'elin ne* | *conque, que l'on* | barred g = o |
| lines 6, 22, 23 | tm | x: *exerce, loix, exercice* | the figure 40, linked; the numeral xl is also x |
| lines 10, 21 | r | f: *fort, fleschissent* | ring and plus |
| lines 10, 18, 19 | *zu, zt, au* | *schisme, grand, gentilzhommes* | numerals xiiij = h, xiij = g, already in the hunt's numeral list |
| lines 11, 19, 22 | a | z: *dictz, gentilz* | sign T |
| line 12 | *ious les* | *sus les* | blotted sign, taken as s |
| line 21 | *desaarbar* | *des barbar-* | arrow head with a bar = b |

Values resting on one place only: "m3" (m), arrow with a bar (b), x alone (z), xxj (q), xiij (g), E alone (p), "2p" (d), iij with dots (t). The numerals among them fit the alphabetical order.

Comparison by script: 1,185 of about 1,217 signs have the same value in the draft and here.

## Remaining gaps
- Line 1: *l'on ne tient* [IQ2] t m t [M4] *avoir estincelle*. The King is meant. *Mté* (Majesty) would need M4 = e, as in the draft, and leaves IQ2 and t over. In line 1 the 4 and the o stand apart; in lines 6, 22 and 23 the figure 40 is linked.
- The sign IQ2 (lines 1, 6, 20): perhaps a null.
- Line 7: one *i* too many before *autant*.
- Line 18: *la royne* d t d.
- Line 26: the last sign, at the page edge.
- *u l'on* (lines 1 and 17), read *[o]ù l'on* as a guess.

## Date and content (analysis, not established)
- The riot of "four years ago at Edinburgh", with the King in the town, fits 17 December 1596. That gives about 1600-1601, two or three years before the letters around it (the hunt's point).
- The King "raising some to the dignity of bishops" fits the autumn of 1600, when James named three ministers bishops. This supports the same date. The year 1603 in the catalogue is the year of filing.
- The writer says "ce pays" of Scotland and hopes for the free exercise of the Catholic religion. That suggests a Catholic writing from Scotland. The cipher does not name him.
- The statement that the Queen and most lords are "fort bons catholiques" is the writer's claim.

## Printed?
- Searched by words in the archive.org OCR, 28 Dec 2026: Teulet, *Relations politiques* (1862), IV and V; Laffleur de Kermaingant, *Mission de Jean de Thumery, sieur de Boissise*, I and II. The text was not found. OCR can miss words.
- **Not reached:** Kermaingant, *Mission de Christophe de Harlay, comte de Beaumont*; *Calendar of State Papers, Scotland*, XIII part 2 (1600-1603). They remain to be checked.
- One web search: no printing found.

## Images
Gallica, ark:/12148/btv1b9062224p, view 69, fetched 28 Dec 2026 from openapi.bnf.fr in four regions, 10 s apart. Source gallica.bnf.fr / BnF. No image is stored here.
