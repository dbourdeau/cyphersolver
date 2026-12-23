# The other eleven pages: ff. 87v-88r and 112v-116v

22 December 2026. Brice Dudout, with a Claude agent (Claude Opus 5.6). One reader; no second blind reading.

**This text was not lost.** A hand of the time wrote the decipherment between the lines of all eleven pages, and the two letters are in print (Jeannin, *Négociations*, 1656, 1819, 1875 editions). What is added here: the signs of the eleven pages, a key completed and checked, and the text of this manuscript with its differences from the 1875 print.

## Letters
- ff. 87v-88r: end of Villeroy to Jeannin, Fontainebleau, 15 June 1607.
- ff. 112v-116v: Henri IV to Jeannin, Buzanval and Russy, Paris, 8 July 1607.

## Files
- `signs.txt`: 5,184 signs in our own labels, line by line; text in clear in braces; `?` = not read (5).
- `key.tsv`: sign, value, source (Lasry, EscalatorStudios, or new), count on these pages, status, shape.
- `decode.py` makes `decryption.txt` from the two files above; cancelled signs are in round brackets.
- `reading.txt`: the French text; `check_reading.py` checks it letter by letter against the decode and counts the words.
- `PREREG.md`, `FREEZE.txt`, `frozen/`: the test and its files, byte for byte as hashed (so some lines keep trailing blanks).

## Test on a page kept out
F. 115r was kept out while the key was completed on the other ten pages. The key was frozen, then the signs of f. 115r were transcribed and frozen, then its gloss was transcribed, then one measure was made.

| | |
| --- | --- |
| signs of f. 115r | 541 |
| agreement of the decode with the period gloss | 0.928 |
| best of 200 shuffled keys | 0.290 |
| threshold | 0.85, and best control + 0.30 |

Passed. Two limits. The gloss stands on the same image as the signs, so the sign transcription is not blind to it. Two values of Lasry's chart (*sans*, *tant*) had been left out of the frozen file by mistake and counted as unread; they were not put back before the measure.

## Count (cipher words only, by script)

| words | sure | period gloss needed for the wording | letters supplied | slips of the cipher clerk |
| --- | --- | --- | --- | --- |
| 1,855 | 1,793 (96.7 %) | 26 | 11 | 25 |

"Sure" means that the key gives every letter of the word. Word division follows the gloss. One reader only, so this is not offered as "read" at the 95 % bar.

## Key
60 entries are new against Lasry's chart and the published additions of EscalatorStudios: 53 values (29 found at least twice, 24 found once and marked provisional) and 7 working signs. George Lasry's chart gives most of the letters and common words; without it this would have been a different piece of work.

The working signs were not known before:
- **Cancel sign** (circle over a cross, 20 times): the sign before it is to be ignored. `x^ cancel` after a *que* already in clear (ff. 88r, 116r); *bien* cancelled and written again (f. 114v).
- **Cancelled passage** (barred oval ... crossed 4, 5 times): what stands between is to be ignored. F. 114r: *cens* [*livres*] *mil livres*; f. 113v: *pour* [*eux*] *lesdites provinces*; f. 114v: *la* [*ialous*] *deffiance*.
- **Second repeat sign** (m with a raised r, twice): *celle*, *signallees*.
- **Nulls** (crossed s, thin x, barred w), mostly where cipher starts again after clear text.

Remarks:
- `R,` is *de*, but the gloss has *et* in five places (ff. 87v, 113v, 116r twice, 116v). On f. 116v the decipherer first wrote *de*, struck it and wrote *et*. The shape is the same; we leave the value *de* and mark each place.
- Barred 3 is *qu'ilz*, and also stands for plain *ilz* (*car qu'ilz ont*, f. 112v).
- Dotted 11 is *Espagnolz* or *le roy d'Espagne*, as already noted by EscalatorStudios.
- Dotted 82 (*agent* in Lasry's chart) stands on f. 88r where the gloss and print have *argent*, which is dotted 81.
- On f. 87v *pabala*, the cover name for *paix*, is itself spelled out in cipher signs.
- Unbarred 56 (f. 115v) is Barneveld, from the gloss and the print; one place.
- Barred 90 (*navire*) has no second occurrence on these pages and stays provisional.

## Differences from the 1875 print (pp. 64-65 and 86-88)
Spelling left aside. Checked on the OCR text of the archive.org copy, not on the page images.

| f. | manuscript | 1875 |
| --- | --- | --- |
| 87v | *il[z] entendent pas faire avec nous une ligue* | *ils entendent faire avec nous une ligue* |
| 87v | *de toutes leurs deliberations* | *de toutes les délibérations* |
| 88r | *par nostre gergon* | *par notre jargon* |
| 88r | *ces messieurs pour le present d'autre argent* | *ces messieurs d'autre argent* |
| 112v | *leurs pretentions souveraines que les archiducz ont promyse* (cipher; the gloss has *& souveraineté*) | *leurs prétentions et souveraineté que les archiducs ont promise* |
| 112v | *de moyens de continuer la guerre* | *de moyens de pouvoir continuer la guerre* |
| 113v | *et qu'il refuze d'y entendre* (the king of England) | *et qu'ils refusent d'y entendre* |
| 113v | *plus suspecte* | *suspecte* |
| 114r | *la somme de cinq cens mil livres* (cipher and first gloss; a darker hand corrected the gloss to *quinze ... escus*) | *la somme de quinze cent mille écus* |
| 114r | *se contenteroit, ou au pis aller* | *se contenteroit, au pis aller* |
| 114v | *lourd et oultreux* (cipher; the gloss has *onnereux*) | *lourd et onéreux* |
| 114v | *d'assegner leurs formes* (in clear; the word is hard to read) | *d'alléguer leurs formes* |
| 115r | *de neutralité; il s'entretient* (cipher; *ou il* added to the gloss) | *de neutralité où il s'entretient* |
| 115v | *intervention de moy et dudit roy d'Angleterre* | *intervention du roi d'Angleterre et de moi* |
| 116r | *mesmes celle de ladite ligue* (the plural *s* is cancelled in cipher) | *même celles de ladite ligue* |
| 116v | *leurs navires* (already noted) | *les navires* |

F. 114r is the one that matters for the sense: the cipher clerk wrote 500,000 livres where the letter meant 1,500,000 écus (4,500,000 livres, the "quatre millions cinq cens mil livres" of the same page). The correction was made on the decipherment.

## Not verified
- No second reader. 24 values rest on one place.
- Two- and three-stroke curls (*u* and *s*) are close; three words with *u* for *s* (*revolution*, *reute*, *diucorde*) are given as slips but could be our reading of the sign.
- Line ends on f. 112v run into the binding.
- The cover names in clear on f. 87v (*buglosze de fabaru clama*) are read once, without a second look.
- The 1656 and 1819 editions were not compared for these pages.

## Source and conditions
BnF, Département des manuscrits, Français 3516, ark:/12148/btv1b9059630p, views 151, 152 and 193-201. Source: gallica.bnf.fr / BnF. Images read through the BnF's public IIIF API; none is copied here. The BnF allows AI processing free of charge for non-profit academic research with credit to the source (page read 22 December 2026): <https://www.bnf.fr/fr/loffre-de-services-de-la-bnf-pour-les-acteurs-de-lintelligence-artificielle-ia>.
Print: <https://archive.org/details/negociationsdiplomatiquesetpoli>.
Prior work checked 22 December 2026: this folder and its pull requests and issues (#270, #2387), open pull requests, Cryptiana's page on Henri IV (no mention of Jeannin or of Français 3516). The DECODE check is the project's own, of 24 October 2026.
