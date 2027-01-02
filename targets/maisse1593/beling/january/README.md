# The letters of 29 and 31 January 1593, ff. 398r-399r and 401r, and their word count (2 January 2027)

Andrew Beling, with AI agents. The leaves are on Gallica, BnF fr. 16093, canvases 449, 450 and 452 (`btv1b90074656`). Each letter stands on one leaf only; Tomokiyo lists no second encipherment of either.

**Who read them before us.** Both were put into clear at the time and copied into Brienne 13 (BnF NAF 6984, `btv1b100904592`): the first on fol. 156r-158r, the second on fol. 158r-159v, canvases 161 to 165. The first has also been in print since 1846, in full: Berger de Xivrey, *Lettres missives de Henri IV* III, pp. 719-722, with the ciphered part in italics. The second is not in that volume, and is not in its closing table of letters left out. The supplement in volume VIII has neither letter; volume IX was not opened. So nothing unknown is read here.

| file | what |
|---|---|
| `blind/out_E.tsv`, `out_F.tsv`, `out_G.tsv` | the cipher lines read by three AI readers who had only the sign catalogue, no key and no text. With `../twins/398r.tsv` every line has two blind copies. `legend_*.md` is what each wrote about doubtful shapes |
| `own_29jan.txt`, `own_31jan.txt` | our own reading, line by line, written before any clear copy was opened; [x] = supplied |
| `FREEZE.txt` | hashes of these files before the copy was opened (there the two readings are called `own_29jan_final.txt` and `own_31jan_final.txt`, and the blind copies stand in `../blind2/`). The times are our own record. Not wholly without help: while looking at doubtful shapes we had seen a few small letters that a reader of the time wrote between the lines of ff. 399r ll. 4-6 and 401r ll. 10-16 |
| `image_readings.tsv` | 40 places where a blind copy gives a shape that the image does not force, looked at again on the scan before the copy was opened |
| `nulls.tsv` | signs that carry no letter. This list and the W rows of the next were drawn up as tables afterwards, from the frozen reading, so they are not in `FREEZE.txt` |
| `key_january.tsv` | names and values used only here. N = another name for a shape already in the key, W = worked out from the words of these letters before the copy was opened, C = taken from the copy |
| `image_readings_after.tsv` | four more rows, with the copy beside the leaf |
| `copy_29jan.txt`, `copy_31jan.txt` | the Brienne copies of the ciphered parts, transcribed afterwards |
| `judged.tsv`, `own_wording.tsv`, `leaf_words.tsv` | the clerk's spellings, and the places where the leaf has other words than the copy, in full or with letters missing |

Run from `beling/`: `python3 -I scripts/january.py` (count), `python3 -I scripts/make_reading_january.py` (the running text).

## The count

The rule is that of `../twins/`: a word is read when one of the two blind copies gives every letter of it by the key. The words counted are those on the leaf, not those of the copy, as in `../twins/`. The difference is that here both are copies of the same leaf, so a slip of the clerk or a letter lost in the binding stands in both.

| | 29 Jan 1593 | 31 Jan 1593 | both |
|---|---|---|---|
| words in cipher, on the leaf | 840 | 556 | 1,396 |
| key of the later letters, unchanged, blind copies as written | 617 (73.5%) | 453 (81.5%) | 1,070 (76.6%) |
| with what we settled before opening any copy | 748 (89.0%) | 512 (92.1%) | 1,260 (90.3%) |
| **read**, with the few values taken from the copy | **750 (89.3%)** | **522 (93.9%)** | **1,272 (91.1%)** |
| of these exactly the copy's word / own spelling / other wording | 623 / 77 / 50 | 423 / 55 / 44 | 1,046 / 132 / 94 |
| holes | 90 | 34 | 124 |

Twelve words rest on the copy: *car*, *le duc de Savoye* (one sign), *dict*, *assez* (one sign, and once a last *z*), *comme*, *contre*, *voioit*, *bonté*. The second blind copy of f. 401r names the looped *t* `lam`, which is *beaucoup* in the key; we left that as it stands, which is why it reads fewer words alone.

## What the letters add to the key

- Values taken from the February and April copies meet here a text that had no part in them, and fit: *duc du Mayne*, *le pape*, *leur*, *dict*, *donner*, *aussi*, *mais*, *fort*. The sign for *fault*, until now seen only in the later letters, stands twice on f. 401r l. 18.
- New: a sign for *o* (`us+`), one for *u* (`so`), one for *g* (`6w`), *celluy*, *assez*, *le duc de Savoye*. The clerk of f. 401r writes for *p* the two signs that Tomokiyo lists under *q*, and uses one of them for *q* as well (*quoy*, l. 10).
- On f. 399r ll. 4 to 6 the clerk strewed signs that mean nothing between the letters. There are 40 of them. A reader of the time struck out about 10 of these 40 signs, all figures, and put no letter over the rest.

## What the leaves say that the copy does not

29 January: the encouragement came *de Rome*; the declaration was published *avant* the opening (the copy has *apres*; the edition had corrected it by the date); the duke's own people *n'ont encores* their hearts gripped by the poison of Spain (the manuscript copy drops the *not*; the print of 1846 has it). 31 January: a whole clause is missing from the copy, *qu'il ne fault douter qui n'en face son faict propre*: the King of Spain surely makes his son-in-law's cause his own. *Remuer toutes pierr[e]s* (leave no stone unturned; the clerk left out an *e*, so it counts as a hole) has become *touttes prieres*.

Independent AI check, 2 January 2027; no person has compared the readings with the scans. Two helpers read 21 lines blind (931 signs, 4 unlike both earlier copies, none against the settled text). A count by another script, over the words of the leaf, gives 1,275 of 1,393 (91.5%); `../../NOTES.md` lists where it and ours part.
