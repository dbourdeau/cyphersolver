# By-products of the Voynich catalogue searches, 27-28 December 2026

While library catalogues were searched for books that hide writing (Voynich provenance work), some ciphers turned up that have nothing to do with the
Voynich manuscript. This folder vets that list, records what was read and what was not, and holds the leads (`candidates.json`). No letter was sent to any archive and no scan was ordered.

## Verdicts

| Item | Date | Length | Is it cipher? | Verdict |
|---|---|---|---|---|
| Paris, BnF, **Français 3014 f. 80r-v** | 5 Mar 1530 | 1,870 signs | yes | **Read in full** with our own key. It is the sender's copy of the letter in `targets/joachim1530`, with the page of cipher that the later copy leaves out: 404 of 423 words sure (95.5%). No earlier reading found. |
| Heidelberg, **Cod. Pal. germ. 844 f. 11r** | 16th c. | 33 signs | yes | **Already read** in `targets/heidelberg844` (Tarruck Wheeler, issue #3598). Read again here before that folder was opened: six of seven words the same. All 33 signs now compared with the scan. The name *Mentzer* stays a hole. |
| Karlsruhe, **Cod. Donaueschingen 77 p. 247** | about 1470 | 7 signs | hidden, not cipher in the strict sense | **Read: CRISPVS**, in turned and mirrored capitals, probably the scribe's name. New: `targets/donaueschingen77`. |
| Munich, **Cod. graec. 253 f. 110r** | 1435-38 | 9 signs, not 12 | probably | **Not read, too short.** Lead 12974. The three large signs repeat the last three of the row. At most one sign repeats. New: `targets/graec253`. |
| Karlsruhe, **Lichtenthal 77 f. 246v** | 15th c. | 2 lines, 16 words | yes | **Already in the repository** (`targets/lichtenthal77`, Luca Di Santo, issue #3486). Line 2 agrees. Line 1, *du liebest mir und dir ein ander*, as he proposed it, was tested with controls and is probable: 13 of 16 words sure. |
| Marburg, **Ms. 22, slip at f. 106v** | 15th c. | 54 words | yes | **Already read** in `targets/marburg22` (Luca Di Santo, issue #3457), 52 of 54 words. The slip was read again here and agrees. For the open word `tzkknfn` a woman's surname in *-nen* is possible; still a hole. |
| Munich, **Clm 14443 f. 88v** | early 1430s by its names | 15 signs | a key, no message | See "A key of Ludovico de Cavallis" below. |
| Mainz, **Hs I 229 f. 75v** | 15th c. | about 130 letters | yes | Already catalogue 11865, open. Looked at here on the open scan and copied once: 130 letters. The key of `targets/mainz310`, from the same house, does not fit: it has no value for h, k, q, x, y and z, which make 27 of the 130. A free one-for-one substitution search (`mainz229_substitution.py`, words kept) finds nothing in Latin or German: the page scores -4.00 and -4.28 a letter, its own letters shuffled -3.83 and -4.16, while a known text of the same length is recovered in full (-1.46 and -1.11). So it is not a simple substitution in either language as copied. Limits: one rough copy, marks above the letters left out, no key that changes from line to line tried, German model of 1470-1610. Not solved. |
| Munich, **Cgm 617**, front pastedown | 1461 | 2 entries | yes, by its record | Already catalogue 11872. Page not seen. |
| Wolfenbüttel, **404.8 (27) Novi** | 15th c. | 2 sentences | yes, by its record | Already in the catalogue. |
| Berlin, **Fragm. var. 575** | undated | 2 leaves | unknown script | Already catalogue 2173. Not online. |
| Koblenz, **Best. 701 Nr. 216**, front cover | 14th c. parchment | grid of 36 by 36 letters | table, probably | Lead 12975. The online scan (226 images) leaves out the covers. The repeated *bdiz* in the printed description looks like a table, not a message; not proved. |
| Subiaco, **S. Scolastica 131 f. 53v** | 15th c. note in a 14th-c. book | "a long enciphered text" | yes, by its record | Lead 12976. No scan found. |
| Munich, **Cgm 3898** | 1471 | recipes partly in secret writing | yes, by its record | Lead 12977. No scan found. |
| Munich, **Cgm 5499** | about 1461-70 | not stated | yes, by its record | Lead 12978. No scan found. A hand of the late 15th century solved part of it. |
| Heidelberg, **Cod. Pal. germ. 782 f. 152v** | about 1600 | "a passage" | yes, by its record | Lead 12979, found in the saved descriptions, not on the list. The scan is open; not looked at. |
| Heidelberg, **Cod. Pal. germ. 762** | 16th c. | single words | yes, by its record | Lead 12980 of low value. The book has an alphabet of the secret writing on f. 22r, so it is probably its own key. |
| Heidelberg, **Cod. Pal. germ. 704 f. 51v** | 16th c. | one charm | doubtful | Not entered. An amulet against dog or wolf bite "in Geheimschrift": more likely magic letters. |
| Jena, **Ms. El. q. 21 f. 109r** | 15th c., first half | key | key with its solution | Nothing to solve. Not seen: the server did not answer. |
| Basel, **UB D III 77** | about 1450 | recipes | vowels replaced by the next consonant | Explained by its catalogue. Not seen. |
| St Gallen, **VadSlg Ms 395b** | 1520s | key of alchemical signs | key | Explained by its catalogue. Not seen. |
| Osimo, **A. M. Molin** | 1775-1840 | two private scripts | invented alphabets | Already noted in `research/sweep_2026-11_undeciphered_phrases/README.md`. |

## A key of Ludovico de Cavallis

Munich, BSB, Clm 14443 (Boccaccio, *De claris mulieribus*, 1432), f. 88v, below the table of contents: "Cifra ludouici de Cauallis Comitis s(an)c(t)i vrsi etc.", a list of 17 names, 15 with a sign written above.
The names fit the early 1430s: the Council, Jacopo Caldora, the duke of Milan and the king of Aragon as separate parties. It is the part of a key that stands for persons and powers; no alphabet and no message are with it.
Read from the scan (bsb00046460); the pairing follows the place of each sign above the line.

| name | sign | | name | sign |
|---|---|---|---|---|
| Papa | none | | Jacobus Caldora | a triangle with its base line drawn out |
| Imperator | none | | Veneti | Π |
| dux Mediolani | O | | Florentini | + with a small ring |
| Rex Aragonum | G with a bar | | Armata Venetorum | B |
| Regina | M, round | | Armata Januensium | C with a bar |
| Cardinales | S | | Senenses | two rings joined by a bar |
| Princeps | n with a stroke | | Januenses | an upright with a ring at each end and a bar |
| Stefanus Columpna | P with a bar below | | Concilium | a cross with two bars |
| Roma | C | | | |

## The tests

`pattern_solver.py` fits whole lines of German to a short line of signs whose word breaks are known. It draws on 58,540 word forms and word pairs from prints of 1470-1610 (`lang/`). `control` runs it on real
lines with the same word lengths, `negative_control.py` on shuffled signs.

| | Heidelberg, 33 signs | Lichtenthal line 1, 26 signs |
|---|---|---|
| real lines wholly right | 90 of 100 | 119 of 150 |
| words right | 690 of 700 | 984 of 1,050 |
| shuffled lines that gave any solution | 0 of 200 | 95 of 200, all far below the real score |
| the line itself | *ob der ... aus der gefengknus ...* | *du liebest wir/mir und dir ein ander* |

The control lines come from the same corpus as the word list, so they are easier than the case. When the lead of the first answer over the second was 5 or more, 43 of 43 Lichtenthal controls were right; at 0 to 1, 20 of 36.
`crispus_test.py` is the word-list test of Donaueschingen 77.

## Sources and access

- `api.digitale-sammlungen.de` (Munich) and `openapi.bnf.fr` (Paris) answer scripts; the Paris one only a few requests a minute. `digi.ub.uni-heidelberg.de` and `digital.blb-karlsruhe.de` do not, and need a browser.
- Rough copy of Mainz Hs I 229 f. 75v, one look, not checked: `megb meffb hn k eqoe t ah hohara / an fqeqm byayk hsab fdezn qiep bk ecgseqr / smebt bbid . kk azs gdsa / cmeff kbamy gersl dcerg hmeny kasin da / oxyb mesi dcebmefb dbaqe`. Several letters have small raised letters or marks above, left out here.
- Koblenz: `https://apertus.rlp.de/Bild/LHAKO_701_216.pdf` opens in a browser.
- No manifest was found for Cgm 3898 and Cgm 5499, nor any scan of Subiaco 131.
- The list came from `CIPHER_BYPRODUCTS.md` of the Voynich provenance session, which is kept outside this repository.
