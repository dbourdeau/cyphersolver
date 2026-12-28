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

## Second list: BnF volumes flagged by machine (28 Dec 2026)

The Voynich provenance session ran the CoMMA machine transcriptions of Gallica manuscripts through a cipher detector and sent a second list of places in BnF volumes. A "place" is a position in the machine text and is roughly a Gallica view number, about 0 to 2 views out.
Each place was checked against the printed catalogues (Ancien fonds vol. I, 1868; Dupuy, Dorez 1899; Cinq cents de Colbert, La Roncière 1908; all on archive.org), against our ledgers, DECODE (`known.py`), Tomokiyo and Lasry's list.
Français 3029 and 3092 were flagged too; they are withheld at George Lasry's request and were left alone.

**No page image of this list has been seen yet.** The BnF image service refused requests at 07:35 and the images are queued at one every 95 seconds. Every verdict below rests on the catalogue and the machine text, and says so.

### Already known or not cipher

| Volume | Places | What is there | Verdict |
|---|---|---|---|
| Dupuy 452 | 22-36 | Carpi and two Raince letters, Oct 1525, each followed by its decipherment | Known: `research/hunt_2026-12-22/paging_bnf2/` |
| Français 2961 | about 45-73 | Duprat's reports from Calais, 1521, the same group as fr. 3029 and 3092 | Left alone. A HistoCrypt paper says its authors are working on this group, fr. 2961 included |
| Français 3254 | 76-77 | f. 76 | Read by George Lasry (Tomokiyo's list) |
| Français 3005 | 256 | du Bellay, 22 Oct 1529 | Known: `targets/dubellay` |
| Français 3034 | 243-246 | Visconti f. 154, Bizozola f. 156 | Known: `targets/visconti1528`, `targets/bizozola1520` |
| Français 3040, 3019, 2984 | 24; 23, 27; 14-24 | Gramont and Raince letters | Known: `targets/gramont1529`, `targets/raince` |
| Français 3096 | 115-122 | Sormano and de Vaulx, nos. 62-66, 1529 | Known: `targets/sormano` |
| Français 4696 | 130 | Scipione Gonzaga, with its decipherment | Known: `targets/scipion1585`, `targets/fr4696num` |
| Italien 2242 | 113-126 | Tranchedini | Known |
| Colbert 338 | 278 | next to the cardinal d'Este letters, pp. 433-523 | Probably `targets/este1585` (catalogue 1572); page not matched |
| Dupuy 265 | 96-127, 240 | Langeac (ff. 96-99), Marillac (101), Monluc (103, 106), Mâcon (111-122, 132) and others | Known volume: Friedmann rebuilt keys from it (Langeac f. 97, Mâcon ff. 170, 211, du Bellay ff. 231, 253); Lasry read ff. 101, 132, 228-238 and 336. Views not matched to folios |
| Français 5473 | 24 | a list of names | Not cipher (machine text only) |
| Bourgogne 8 | 405-409 | Spanish, badly read by the machine | Not cipher (machine text only) |
| Français 15734 | 793 | print upside down | Not cipher (machine text only) |
| Clairambault 828 | 937 | print upside down | Not cipher (machine text only) |
| Colbert 337 | 208 | clear French, badly read | Not cipher (machine text only) |
| Français 3251 | 194 | clear Italian | Not cipher (machine text only) |
| Dupuy 88 | 140-141 | clear French | Not cipher; view 142 below |

### New candidates

None of these is in DECODE, in our ledgers, in Tomokiyo's pages or in Lasry's list, as checked on 28 Dec 2026.

- **Français 2976, views 8-14: Gilbert Bayard to Montmorency. Seen 28 Dec 2026.** View 8 is f. 4r, Bayard's letter "A Tollede, le v jour de janvier" [1526], **the original of `targets/bayard1526`** (whose copy, Clairambault 325 f. 84, is marked "V. 41 f. 4"): its two cipher lines follow "salue celuy de Ferrare a Calatheu", as in the copy, and a later hand wrote a note in the margin beside them. Views 13-14 are f. 7r-v, Bayard from Malines, 27 December 1530 (the year from the coming election of the King of the Romans at Cologne and the moving of the body of Margaret of Austria, who died 1 Dec 1530): **about 47 lines of cipher with a contemporary decipherment written between the lines**. Same sign pool as the Toledo lines. Worked in `targets/bayard1530` (in progress: two transcriptions, the glosses aligned, solvers and the Raince keys tried without a reading; the glosses are partial words, about two letters to a sign, so the key mixes letters with syllable or word signs). Views 15-19 deferred after BnF's refusals.
- **Dupuy 582, views 72-74: Marshal Biron to Henri IV**, "camp de Beauchamp, 1er juin 1592, orig." (f. 69 in Dorez's Dupuy catalogue). About three pages of figures, which the machine read as letters (o for 0, i for 1). Most groups begin "io", that is three-figure numbers in 10x. That fits the 1592 digit cipher of Desenclos and Lasry (HistoCrypt 2024), whose three-figure numbers all begin with 1, and which Tomokiyo says Biron used in two letters of 1591. Their key is in the paper's appendix and in Nevers's key book, fr. 3995 f. 140. The paper's server did not answer on 28 Dec. Biron's letters were printed by Ehrman and Thompson (1936); that edition is not online and was not checked. **Update 28 Dec 14:00: the key fits.** The key was read from fr. 3995 f. 140v (view 270) and the first three lines of figures decipher as "surtout je n'ay peu [m]oins faire que de representer a vostre [M]aieste le besoing de son brief retour en ceste ...". Two pages of figures (views 72-73, about 1,700 numbers), no decipherment on them. Opened as `targets/biron1592` (in progress): the rest needs sharp crops, deferred after BnF's 429 at 14:02.
- **Français 3062, views 208-212: letters to Jean d'Humières**, the king's lieutenant general in Piedmont. Views 205-207 are J. Breton's letter from Fontainebleau, 2 Sept 1537 (f. 160), with its address. By the catalogue, the next pieces are Cardinal de Tournon to Humières, Lyon, 3 and 4 Sept [1537] (ff. 161, 164), and news of the Emperor's campaign in Provence (f. 165). Which of them holds the cipher is not yet seen. No Tournon or Humières cipher is known to us.
- **Français 3000, views 45-52 and 57**: cipher mixed with clear French, and an Italian letter with cipher ("Signore Agliolo"). By the catalogue this stretch holds ff. 21-34: Spinola 1528, Ippolito d'Este 1535, the Clèves instruction of 1532, the admiral Bryon, Mâcon from Rome 1 May 1534 (f. 30; Mâcon's cipher is held in `targets/rome1536`) and Antonio Rincon in Italian (f. 34). Not matched. f. 74 of this volume is on Friedmann's list (catalogue 322).
- **Français 15967, views 386-388 and 408**: a volume on Henri d'Anjou's election to the Polish throne, 1573-74; figures in the machine text. Not matched.
- **Français 16074, views 350-357**: Italian letters partly in cipher, one naming the duke of Ferrara. Not matched.
- **Dupuy 88, view 142**: Henri IV pieces of 1589-99; Greek-like signs in the machine text. Not matched.
- **Colbert 338, views 128 and 334-337**: p. 227 (letters of Maximilian II) and pp. 639-645 (the 1639 memoirs on the murder of the marshal d'Estrées's equerry in Rome). The machine text looks like cipher, or Italian badly read. Not matched.

### A pointer from a printed book, not a page

- **Labbe, Nova bibliotheca (1653), royal library Greek no. 1237** (BSB bsb11211833 scan 299; bsb10799943 scan 301): "Varia Iatrica & remedia lingua vulgari Graeca, quaedam charactere incognito", that is, cures in common Greek, some written in an unknown character. 1237 is a number of the 1622-1645 catalogues, not today's grec 1237 (a Harmenopoulos and a list of monastery libraries). Omont's concordance (Inventaire sommaire, 1886) starts at Clément's numbers of 1682, so it does not give the present shelfmark. Omont's index has cryptographic pieces in grec 1038 and 2228 (2228 is a medical book), secret alphabets in 568, 2091, 2419, 2705 and Suppl. 475, common Greek in 2315 (f. 291v) and an iatrosophion in 2316 (f. 348). The best guess is grec 2228, but it has not been checked: Omont's volume II is not on archive.org, and Pinakes did not answer on 28 Dec. Not seen, not a lead yet.

## Three Czech leads (28 Dec 2026)

Sent by the Voynich provenance session from its Czech full-text search.

| Lead | Verdict |
|---|---|
| Šimon Tadeáš Budek of Lešín and Falkenberk, alchemical miscellany, 1604-08, "partly in secret script" | **The shelfmark is ÖNB Cod. 11133**, not Cod. 11347. Tabulae codicum VI (1873) pp. 274-275 describe Cod. 11133 (olim Med. 16), 402 ff., as Budek's collection. His "Ars artium et scientia scientiarum" on ff. 24-171 is "fere omne διὰ σημείων perscriptum" (almost wholly written in signs). Ff. 175-212 have "plura notis arcanis", and ff. 340-351 have "siglae cryptographicae". Cod. 11347 is a 16th-century German alchemical collection with Melchior Cibinensis's alchemical mass, which is probably why the 2008 book on that mass cites it. No scan link in the ÖNB record (AC13959282). **Lead row added (catalogue only).** |
| Formulary "of Přimda" f. 334v, Hynčík Pluh of Rabštejn to Domažlice, c. 1380-86, heading and date in vowel-shift secret script | Already read in print (Kanceláře a písaři, 1892, p. 188; Palacký, Formelbücher II p. 164). Vowels by the next letter or a sign is the common medieval scheme. Nothing to solve; not added. |
| Hand-written Protestant hymnal of 910 pages from Hodslavice, owned in 1929 by Karel Červinka of Letovice, "mostly in a strange script" | Whereabouts unknown and no image; the 1929 notices suggest distorted ordinary letters. Not added. |

## Seitenstetten, a student's notes in secret signs (28 Dec 2026)

The Voynich session's catalogue sweep found this entry in Benedikt Wagner's typescript catalogue of the
Seitenstetten early modern manuscripts (1968, archive.org `seitenstetten-catalogus-codicum`). The OCR text is
unreliable for figures (it reads 3 as 5 or 2), so the entry was checked on the page images (pp. 15-16, scans n16-n17):

- **Cod. MN II 24**, Simon Fyrbas's Salzburg lectures on *De anima*, written by Fr. Benedict Graff and finished on
  23 August **1634**, not 1624. The writer uses "signa occulta pro litteris" on f. **13v** (a few lines), ff. 24v/25r (a
  whole page), f. **36v** (half a page), f. 17v (three lines) and f. 41v (margin). He also writes dated clear notes on
  the closing of the school, the abbatial election at Scheyern and a disorder in the convictus. Lead row added; no scan
  online, not in DECODE.
- The index entry "arcana scriptura: MN II 55" is **MN II 35**, p. 447, written by Fr. Maximilian Kherscher in 1639/40. It is a table comparing
  the signs of the zodiac with the letters A to M, which the cataloguer thought might serve for a secret alphabet. It is
  a possible key with no ciphertext named, so it is noted here and not added as a lead.
- A 19th-century prayer book (p. 51) writes the name "Adolf Debois Pater Ludwig" in "secret Russian writing". It is a
  sample of a known script, and was not added.

## Penn LJS 382 and the manuscripta.at notes (28 Dec 2026)

| Item | Verdict |
|---|---|
| Philadelphia, Penn, **LJS 382** ff. 57r-60v (olim Kremsmünster CC 381), alchemical recipe in an invented alphabet | **Already in the repository**: `targets/ljs382`, added by Andrew Beling on 13-14 Dec 2026, in progress, with part of the alphabet rebuilt and a few words read (AVRVM, AVRORA). Left to that work; Crofton Black's 2006 catalogue entry (pp. 110-111) is still unseen there. |
| Klosterneuburg, **Cod. 1098** (England or N France, c. 1170-90), secret writing on ff. Ir, 32v, 75v, 114v, 223r | New lead, catalogue only. Full scan at HMML, not opened. |
| Klosterneuburg, **Cod. 440** f. Vr, secret writing with its key, later hand | New lead, catalogue only. |
| Klosterneuburg, **Cod. 931** f. 72v (not f. 1r), barely legible secret writing under an ownership note, 12th-13th c. | New lead, catalogue only. |
| Vienna, ÖNB **Cod. 5278** and **Cod. 3064** | Already covered by `research/sweep_2026-12-19_aut_manuscripta`. |
| Vienna Cod. 538 f. Iv, Salzburg M I 34 f. 48v, Vienna Cod. 2777 f. 60v | Explained in their catalogue entries (key beside the text, or read); not added. |
