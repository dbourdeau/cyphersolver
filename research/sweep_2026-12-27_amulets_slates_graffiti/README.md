# Amulets, slates, graffiti and charters sweep (27 Dec 2026)

Lane: Latin-letter writing outside books, about 500 to 1500: lead amulets, slates and tablets, church graffiti and
inscriptions, coded subscriptions in charters. Closed 27 Dec 2026; rows are in `candidates.json` (written by `scripts/build.py`).

## Finds
1. **Newton Stone** (Aberdeenshire): six lines in a script found nowhere else. Row.
2. **Moissac cloister, 1100**: V V V / M D M / R R R / F F F. Sigla with at least four rival expansions. Row, low score.
   RRR, FFF and VVV also occur in the prophecy told of Bede (*Regna ruent Romae ferro flammaque fameque*; *Venit victor
   validus*). MDM does not, so this is a parallel, not a reading.
3. **Gheorgheni beam** (before 1637): two worn lines in unknown signs. Row, low score.
4. **Casa dei Crescenzi, Rome** (late 11th to mid 12th c.): four rows, about 50 single letters, beside the verses over
   the door. Forcella (1879) and Bianchi (2015, quoted by Pasternak) correct the text printed by Nerini, Gabrini and Gori.
   Three different expansions; Pasternak calls the sense unexplained. Row; the longest text of this lane.
   Test (`scripts/initials.py`): the rows as word initials against 13.35 million words of the Latin Library, forward and
   reversed, match no better than shuffled rows. Both Gori's and Bianchi's text of the
   upper left row were tried.
5. **Vilnius lead strip** (13th-14th c.): both sides carry a row of signs between crosses and small labels below. The museum
   still called it undeciphered in July 2025. Row; the best find of this lane. Strockis's Greek reading of the top line is
   a guess by its own account. The upper signs look like ritual-magic characters (an impression, not checked), so perhaps
   only the labels, about 43 letters, hold text.
6. **Notre-Dame forecourt, Paris** (medieval, dug 2026): shards with the same three lines painted inside. AP, June 2026: no
   expert has deciphered them. Row. It looks like an ordinary cursive script that I could not identify, so an expert may
   read it and it may not be cipher.
7. **Hackness Cross, ogham-like panel** (North Yorkshire, 8th-9th c.): 27 signs, 14 different, each 1 to 5 strokes of one of
   six kinds. Row. Catalogue entry 3911 is the tree runes on another face of the same cross and says that this panel is not
   included; the runes and ogham lane left it out.
   - **The text is not settled.** Sermon's transcription follows Collingwood (1927) and Brown (1930). Haigh's plate of 1858 agrees with it
     on 15 signs only (line 1 signs 2-4; line 2 signs 1-5 and 7; line 3 signs 1-6). Haigh draws a ring round the first sign, one more
     sign before line 3, other line ends and another line 4 (perhaps partly hidden then). The strokes must be counted again
     on the 3D scan before any more solving. Read here from the plate: B3 A5 B2 E4 A3 | A5 D1 A2 B4 A2 B2 E4 | B3 D4 A5 A2 B4 A3 F4 F2 |
     A2 B2 F3 B1 A3 B1 A4.
   - Tests: the upright strokes taken as the five vowels, the other five kinds as consonants in alphabetical order in fours or fives,
     six reading orders, 300 controls each (`scripts/hackness.py` Latin, `scripts/hackness_oe.py` Old English from Beowulf).

     | text | language | p, all signs shuffled | p, shuffled within upright and other strokes |
     |---|---|---|---|
     | Sermon | Latin | 0.047 | 0.27 |
     | Sermon | Old English | 0.28 | 0.80 |
     | Haigh 1858 | Latin | 0.013 | 0.096 |
     | Haigh 1858 | Old English | 0.037 | 0.40 |

     The second control is the right one: it keeps the alternation of the two classes. With it nothing is left, and the best
     strings make no sense. **No reading.** The first column shows only that upright and other strokes alternate rather like vowels and
     consonants, which Haigh had already suggested. Old Irish was not tested.
   - Two earlier figures (0.013 for Latin on Sermon's text, 0.14 for Old English) allowed the real text more reading orders than the
     controls. They are wrong and are replaced by the table.
   - Prior art read: the Corpus entry, Sermon 1995 and 2001, Kilpatrick 2013, and **Haigh 1858** (archive.org `jstor-25502548`; opened after
     Wikimedia had refused it), who gives no reading. **Not opened: Sermon 1996** (*Yorkshire Archaeological Journal* 68) and
     Kilpatrick's later work. Either may hold another reading.

8. **Trieste, door of the Cancellieri house, 1498**: 16 mixed signs under the motto *Rotat omne fatum*. The museum gives the line only as
   "scritta crittografica". Row. Tribel's engraving of 1884 has 15 signs. Dabinović (1938) is reported to read "Jesus avenged them", without
   a sign-by-sign reading that I could find. Too short to solve by itself.
9. **Crete, St John near Koudoumas (1360) and St Cyril (14th c.)**: about 9 and 10 signs that Gerola (1932) could not read. Row. Not opened:
   Bougrat 1982 and Spatharakis 2001, either of which may read them.
10. **Bari, San Nicola, plate of the silver altar, 1684 by the maker's line**: 624 letters. Row; the longest text of this sweep. Next section.

## The Bari plate
- **Letters**: `scripts/bari.txt`, from the redrawing on angolohermes.com ("elaborazione grafica a cura dell'autore", so by the author of that site),
  as reproduced by Volterri. Total 624, 19 different letters. Other counts in print: 622 (Volterri), 650 (Cioffari).
  Checked against the photograph on the 1987 contest poster (Barinedita gallery): it agrees wherever the photograph is legible, side columns
  included; the middle of the upper and lower rows and some right ends are too dark to check. A second drawing online differs in several letters
  and is poorer. Every N is mirrored in the text but not in the maker's line, which is in another, cruder hand. Small points stand between many letters of the lower rows.
- **Date**: only the maker's line (MAGNIFICUS DOMINICI MARINELLI PREDITTI ALTARI FF, 1684). The altar was commissioned in 1682 and replaced
  that of King Uros II Milutin (1319). The chapter records of 1682-1691 are lost. Marinelli's punch is not on the plate, which some take as a sign that
  it is older; Annibaldis thinks of a reused tray. Nothing found proves an earlier date.
- **Earlier attempts**: national contest 1987-88, no solution; Dell'Aere and Rescio 2003 (Grail sentence, method not given); Ciancio 2003 (letter-pair table;
  second half unread). Cioffari thinks it most likely has no meaning. DECODE and `known.py`: no hit.
- **What the letters look like** (`bari.py`, `bari_order.py`, `bari_pairs.py`, `bari_window.py`): not running Latin (chi2 444; word initials 191).
  Repeated neighbours z 2.4; stretches of 624 word initials have a median of 2.2 to 2.5, running text about 10, so it is not a simple substitution of
  running text in this order. No trace of pairs, no period from 2 to 20.
  Distance of the letter counts from a text's initials, and share of that text's own stretches that are at least as far:

  | text | chi2 | own stretches as far |
  |---|---|---|
  | Italian meditations (Liguori, *Massime eterne*) | 55 | 17% |
  | Italian visits to the Sacrament and other prayers, 1831 | 62 | 3% |
  | *Imitazione di Cristo*, Italian | 86 | 5% |
  | Little Office of the Virgin, 1857 | 88 | 24% |
  | Roman Missal 1962 | 94 | 15% |
  | Roman Breviary 1902 | 102 | 15% |
  | Dante | 103 | 0.2% |
  | Falconius (Nicholas, Latin) | 344 | 3% |
  | Beatillo 1642 (Nicholas, Italian) | 178 | 3% |

  So initials of a Latin or Italian prayer text are possible, but this does not prove it, and it does not settle the language. An earlier note of mine to the
  coordinator that pointed to Latin church text only was too narrow.
- **Search for the source** (`bari_match.py`): exact seeds of six letters, stretched with misses allowed and chained over lost words. Ten reading orders
  (rows; rows joined with the sides; alternate rows reversed; round the frame; columns; each backward), I=J, U=V, with all words, without *et*, and without
  *et, in, ad* and the like.   Controls in each run: 12 shuffled plates; planted passages of 624 initials with 2.5% of words lost and 5% or 15% wrong letters.

  | texts | words | plate | best shuffled |
  |---|---|---|---|
  | Latin Library (Vulgate books included) | 13.35 million | 30.0 | 31.4 |
  | Breviary, Missal, Pontifical, Ritual, Analecta Hymnica | 3.30 million | 27.4 | 31.4 |
  | Putignani 1753 and 1771 | 0.28 million | 28.8 | 26.9 |
  | Falconius 1751, Beatillo (three printings), translation history 1626 | 0.84 million | 27.2 | 29.9 |
  | Dante, *Imitazione*, *Massime eterne*, *Quijote*, litanies, penitential psalms | 0.68 million | 29.0 | 29.8 |
  | Prayer books, Pozzuoli offices, Martyrology, Ughelli, papal bulls, history of Bari | 2.39 million | 27.9 | 31.3 |
  | Italian devotion (Scupoli, Liguori and others), Martyrology 1598 | 0.92 million | 23.5 | 29.6 |

  Separate test (`bari_near.py`) over all these texts together, 22.7 million words: the longest run with at most 2 misses is 12 letters for the plate,
  against 12 or 13 for eight shuffled plates; planted passages with 5% wrong letters give 117 to 168.
  Planted passages scored 670 to 1550 and were always found. The one row where the plate is above the shuffles (Putignani, by 1.9) is far below that and is noise.
  Also negative: first letters of sentences, clauses, lines and capitalised words (`bari_verse.py`), and every k-th letter for k 2 to 30 (`bari_skip.py`).
- **Limits**: old prints have poor OCR (F and S were counted as one letter there). The Vulgate is the Latin Library's text, not a Clementine edition.
  John the Deacon's *Vita* is in Falconius (*Sicut omnis materies*, seen in the OCR). Three items failed to download: Caeremoniale
  episcoporum of 1744 and of 1600, and Liguori's *Visite* of 1829. Not tested: the full Latin of the 1319 altar inscription (not found), Bari and
  Naples guidebooks before 1700, Greek or Slavonic. Not opened: Bibbo 1987, *Hera* 45 (2003), the video U5msuMOVyh4.
- **No reading, and no source found.**

## Doubtful
- **Csíkmadaras church** (about 1500): one word of five signs, same article as the beam. Too short.
- **Badia a Settimo** (11th c.): the building inscription of Count Guglielmo is read, but Gramigni leaves the first four
  signs and the four after *fecit* open. Probably abbreviations or a date.
- **Beckermet St Bridget 1** (Cumbria): worn, not cipher.
- **Hübner, Inscr. Hisp. Christ. 12** (near Évora, 593): a row of letters scratched on the margin which Hübner did not
  understand (OCR: MNVLoCAAIEF...). About 12 letters; later corpora not checked.
- **Pieve di Gropina**: a newspaper mentions writing still to be deciphered; no details.
- **Saint-Philbert-de-Grandlieu** (Carolingian): Treffort, *Bulletin monumental* 173 (2015), 151-156, has a figure titled
  "inscription énigmatique". Persée refuses robots; to open by hand:
  https://www.persee.fr/doc/bulmo_0007-473x_2015_num_173_2_12099
- **Igls and St Sigmund im Sellrain** (Tyrol, about 1486-1500): wall texts in secret signs, in the objects lane as read by
  Maroschek (2020-21). The published wording is odd in places; worth an independent check.
- **Silos cloister, north-west corner** (undated): Pérez de Urbel, *El claustro de Silos* (1930), p. 241, prints a drawing of an
  "inscription in unknown characters that nobody has managed to decipher" (archive.org `elclaustrodesilo0000prez`, leaf 251).
  Seen: five lines, about 45 letters, and they are Latin letters, not a secret script. I can make out *repetan(t?) monas*,
  *mias*, *in dias* and *monas* at the end, so it plays on Greek number words. It is very likely the elegiac couplet that
  Castresana López published in 2017 as "Una inscripción hermética en el claustro románico" (*Latinidad medieval hispánica*,
  425-430). That article was not opened (academia.edu refuses robots), so the match is not proved.
- **Brodski Drenovac**, Croatia: four Glagolitic inscriptions in the church, the fourth not yet read (search summary only). Not Latin, not said to be cipher.
- **Östra Sallerup**, Scania (13th c.): Latin letters in the plaster, partly unread because worn.
- **Třtice church, Bohemia**: a stone with a few signs called undeciphered by the parish; only a W is legible. Too short.
- **Toruń St Jakob, brick frieze** (1309): Polish sources call it readable Latin; Untermann's article on the scrambled part
  was not opened (degruyterbrill.com, bot check).

- **Litcham, Norfolk** (graffito, 1300-1500): the "Litcham Cryptogram" is usually read as a name, *mmwyke baumburgh*, with *a s j m a y*
  above in another hand. The reading is disputed (web summaries only).
- **Rochester Cathedral** (13th c.): lines of text by a seated figure, "not yet possible to even partially decipher" (Graham and Scott,
  *Archaeologia Cantiana* 140). Probably faint Latin, not cipher.
- **Ceffonds, Haute-Marne**: a painted retable with "an inscription that nobody has been able to decipher" (*La Correspondance
  historique et archéologique*, 1902, p. 334, with a facsimile). Seen: about ten Greek-looking capitals with two dashes. The furniture around it is 16th c. Too short and too late.
- **Vat. lat. 5750, p. 78** (Bobbio, Juvenal, 6th c.): a line of shorthand notes that "nobody has been able to decipher so far" (DACL XII, *Notes
  tironiennes*, after Mai and Havet). Shorthand, not cipher, and a manuscript; for the Vatican or Tironian lanes. Not looked at.
- **Åhave, Lolland**: a folded lead amulet, unread because it is still folded (Imer).

- **Pisa, Barga, Lucca** (8th-12th c.): signs repeated three times on six known copies. Guarducci (1959) reads Michael with triangles; Banti (1975)
  also treats them; Greco (2023) reads otherwise. Explained, but contested.
- **Worms, St Paul's church** (first half 13th c.): an inverted inscription on the north transept that "defies every interpretation" (Kraus no. 182).
  No text found. DI 29 (inschriften.net) refuses robots; to open by hand.
- **Crete, Roka** (1564): initials after a nun's name. **Milopotamo 12** (1600s): Easter table in the usual Greek key, Gerola unsure of it.
- **Castel del Monte** graffiti of 1566: abbreviations. **Naples, Gesu Nuovo**: signs on the facade, mason marks.

## Excluded
- Narni, S. Maria Impensole: the "obscure" lintel was read by De Rossi (Eroli 1898, pp. 234-235).
- Visigothic slates: the notes to all 163 pieces in Velázquez 2004 (open PDF) were searched for cipher, unknown signs and
  senseless letters. She explains the odd ones (24, 86, 87, 90, 154, 155, 157, 158, 161, 163) as writing practice or worn
  scraps. The "Ubamba cycle" script of Gómez-Moreno is a supposed cursive variety, not a cipher. Numeral slates not examined.
- Neume cipher in Iberian charters: covered by `sweep_2026-12-26_spanish_charters_early`.
- Hypogée des Dunes, Poitiers (about 700), GRAMA GRVMO...: a magic formula, not cipher.
- Znojmo rotunda, scratched inscription: damaged Latin, read.
- Nevern cross: read (Coflein). Weinsberg and Hildrizhausen: read. Forest epitaph of 1511 and the Tongeren epitaph of 1397: read.
- Brioude capital, Chartres St Vincent window, S. Saba cross, Stadil church: read.
- Dřevíč, Rękawczyn, Svendborg, Romdrup and Schleswig amulets: read. The Halle lead tablets were read by Muhl and Gutjahr
  (press reports; their book was not opened).
- Italian notaries' signs, 10th-11th c.: syllabic shorthand, read by Havet, Cipolla and Schiaparelli (1910).
- Cluny charters: the editors' notes name Tironian notes, none called unreadable in the passages seen.

- DACL (Cabrol and Leclercq), twelve open part-volumes on archive.org: OCR searched for unread or cryptic inscriptions
  (`scripts/dacl.py`, 87 passages): nothing for this lane.
- Bury St Edmunds lead crosses, Paderborn wax notebook, Rękawczyn: ordinary writing.

- Worms cathedral tower marks: assembly marks and a Marian inscription (Keil 2009). Valsamonero 1431: read with the known Greek key.
  Reichenau-Niederzell altar slab: names.
- *Christian Inscriptions in the Irish Language*, *Lapidarium Walliae*, Hübner's Spanish volumes, the Eure inscriptions: nothing for this lane.

## Routes
archive.org full text and OCR (`scripts/fts.py`, `ia.py`, `rx.py`), web search, open PDFs.

Blocked: robots refuse lrt.lt, languagehat.com, finds.org.uk (PAS), journals.socantscot.org, persee.fr, journals.iaepan.pl. Bot checks at HAL,
journals.ub.uni-heidelberg.de, degruyterbrill.com; 403 at art.torvergata.it. research.ucc.ie (the Text and Image corpus of inscribed objects)
has a bot check; upload.wikimedia.org answered 429 at 04:10 and was left alone after that. Robots also refuse
api.archives-ouvertes.fr, tirolischtoll.wpcomstaging.com, phys.org, academia.edu, assets2.cbsnewsstatic.com and inschriften.net; 403 at parisselectbook.com;
502 at historymedieval.com.

Slip: during the Bari work I ran archive.org searches twice while my own download from the same host was still going, so two requests
overlapped there. archive.org returned no 403 or 429.

To open by hand: https://languagehat.com/mysterious-script-found-in-vilnius/ ; https://research.ucc.ie/doi/tandi/Hackness8-N328 ;
https://www.academia.edu/45530440/ ; https://www.degruyterbrill.com/document/doi/10.1515/9783110353587.169/pdf ; DI 29 Worms.

## What is left
- Bari: a sharp photograph; Italian and Latin prayer books of Naples and Bari before 1690; Bibbo 1987.
- Vilnius and Notre-Dame: sharp photographs and an epigrapher. Hackness: a new stroke count on the 3D scan, and Sermon 1996.
- Crete: Bougrat 1982 and Spatharakis 2001. Trieste: a straight photograph from the museum.
- Not searched: ChLA, Bergner and Otte on church antiquities, Danmarks Kirker, the CIFM volumes, theses on graffiti, Düwel 2001, Muhl and Gutjahr 2013,
  the inscribed bricks of St Urban, DI volumes as PDF.
