# Torre do Tombo, Colecção de São Vicente: thirteen volumes (liv. 3, 5, 8, 10, 12, 13, 15, 17, 18, 19, 22, 23, 24), 2026-12-29

Run by William L. L. Williams V (willwilliams111) with Claude Opus 5.5 (Anthropic) and Gemini, 29-30 Dec 2026. Thirteen volumes, paged in full (liv. 12, 13, 15, 17, 18, 19, 22, 23 and 24 by Gemini).
It follows `research/sweep_2026-12-11_antt_csv1/` (liv. 1), which found that the collection's summaries never say whether
a letter is in cipher, so its ciphers can only be found by paging. **No cipher seen on any of the 1,081 images of liv. 5, the 700 of liv. 3, the 913 of liv. 10, the 473 of liv. 8 or the 301 of liv. 13**;
`candidates.json` is `[]`.

## The volume

[PT/TT/CSV/5](https://digitarq.arquivos.pt/documentDetails/e255a73e04534d53a5038afbb523fd58), Arquivo Nacional Torre do Tombo,
Colecção de São Vicente, liv. 5, "Embaixadas", 1551-1559, about 525 numbered folios. Minutes and fair copies of João III's
and Queen Catarina's letters to their ambassadors, with some letters received:

- instructions to Manuel de Melo (to the Emperor, 1555) and to Francisco Pereira (to Castile, 1559);
- the long run of letters to Duarte de Almeida, ambassador in Castile, 1552-1558 (the Infanta Maria, the Flanders debts,
  the Barbary corsairs, Salomão Benzemero and the Xarife);
- Diogo Lopes de Sousa's embassy to England and Castile, 1554-1556 (Philip and Mary's marriage, the Guinea and Mina trade);
- the Princess Joana's letters (1552-1554), letters to the King of Bohemia (1551-1552), João Rodrigues Correia, Lourenço
  Pires de Távora and others; a Latin procuration of 1555 for the Golden Fleece chapter at Antwerp;
- a roll of embassy payments (image 967, sums in Roman numerals).

Languages: Portuguese, a little Spanish and Latin.

## Route and method

- **Search terms:** none. A paging sweep of one volume, not a catalogue search.
- **Route: DigitArq's open JSON API**, as in the liv. 1 sweep: scan list
  `GET https://digitarq.arquivos.pt/api/rdigital/e255a73e04534d53a5038afbb523fd58?fromIndex=0&max=3000` (1,081 files,
  m0001-m1085), each scan `GET /api/rdigital/dissemination?fileId=<id>`. One request at a time, 3 s apart, honest
  User-Agent. No 403, 429 or 503; three connections dropped by our own proxy and were fetched again. About 1,090
  requests in all, run with the contributor's approval of a larger budget for this host.
- `fetch_antt.py` keeps a 1,400 px copy of each scan. `ink.py` measures the share of ink inside the margins: 271 scans
  under 0.05% (blank versos, covers, show-through only) were set aside; the 810 others were laid out eight to a sheet
  (`sheetl.py`, about 900 px a page) and every sheet was looked at. Pages in dense or unusual hands were opened at full
  width (e.g. images 583-586, rough Portuguese; 967, the payment roll).

## Result

No page carries cipher: no runs of figures, invented signs or letter groups, no interlinear decipherment, no key.

## Key lead, not a cipher

- **Image 20 (about f. 9): the instruction to Manuel de Melo, 1555**, ends with the clause that issues him a cipher
  ("levarês hũa cifra ..."), like the 1552 clause for António de Saldanha in liv. 1 (m0388). His cipher reports, if they
  survive, are not in this volume.

## Second volume: liv. 3

[PT/TT/CSV/3](https://digitarq.arquivos.pt/documentDetails/c8d227568835470088d6c6576d59dbe6), "D. João III, D. Catarina,
D. Sebastião. Bispo de Viseu, D. Miguel da Silva. Cartas e papéis ...", 1499-1568, ff. 1-516; a microfilm copy (700
scans, m0008-m0707), the last leaves (ff. 513-516) refilmed at higher contrast. Same route, method and pace as liv. 5;
no 403, 429 or 503; about 700 more requests.

What it holds: letters of João III and Queen Catarina to Rome and to Castile (the Bishop of Viseu affair, the
Inquisition, the Council of Trent articles for the bishops), Diogo Lopes de Sousa and Francisco Pereira in Castile,
letters on the French fleet in the Channel (1546), the Infanta Maria's dowry, papers on the African garrisons
(Tangier, Mazagão: pay lists with sums in Roman numerals, images 656-662), the sea-route memoranda for India and the
armadas (images 639-643), and a Spanish copy of the Pope's bull on the spice trade. Pages in dense or damaged hands were
opened at full width (e.g. images 303-310, a heavily corrected minute on the armadas, clear Portuguese). On this microfilm every scan passes the ink
measure, so all 700 were looked at on sheets; none carries cipher.

## Third volume: liv. 10

[PT/TT/CSV/10](https://digitarq.arquivos.pt/documentDetails/c2674834f8ce44e88c4bdc5b53660b77), "Cartas e papéis
variados da rainha Dona Catarina. Pêro de Alcáçova Carneiro", 1552-1559, ff. 1-442 and covers; a colour scan (913
images). Same route and pace; no 403, 429 or 503; about 915 more requests. On colour scans a blank page still scores
2-3 on the ink measure, so only the very blank pages were set aside (checked: all 0.03 or below); about 740 images
were looked at on 93 sheets.

What it holds: the Queen's letters and minutes as regent, most signed "Rainha" or by Pêro de Alcáçova Carneiro,
1552-1559: to Martim Correia da Silva and Dom Fernando de Meneses; Rome (Lourenço Pires de Távora, the Cardinal
protectors, the reform of the orders); Castile and the Princess Juana; Coimbra and its colleges; India (Ormuz, Goa, the
viceroy's sealed succession letters at images 233-264, Dom Álvaro da Silveira's instructions of 1558); a printed
Castilian *Pragmática* on books, Valladolid 1558 (images 415-421); Sebastião's Latin letter to the monks of Mount
Sinai (images 327-328). Things that look odd but are not cipher: images 101-102, a heavily flourished chancery hand;
image 518, a sum worked on a cover (8,333 three times, 24,999); image 747, pen trials ("meus" over and over); image
832, a signature with a XPO monogram. None carries cipher.

## Fourth volume: liv. 8

[PT/TT/CSV/8](https://digitarq.arquivos.pt/documentDetails/e57d1b68262e4815adf9758a63af0352), "Cartas e alvarás do
Rei Dom João III e Rainha Dona Catarina", 1550-1554, ff. 1-373; a microfilm copy (473 scans). Same route and pace; no
403, 429 or 503; about 475 more requests. Every scan was looked at on sheets.

What it holds: minutes and fair copies of João III's letters, 1553 above all: the loss of Luís da Silva at Tangier
and the letters to Pedro Álvares Correia, Martim Correia da Silva and the captains of Ceuta, Tangier and Arzila; orders to
the corregedores of the Algarve on the Moorish corsairs and the coast watch; Rome (the Cardinal protectors, Carlo
Zambeccari, the Augustinian and Hieronymite reforms); the Princess Joana and the Prince's household; alvarás of favour
and office. Things that look odd but are not cipher: image 249, a list of dioceses with a small sum and pen trials;
images 449-450, a faded minute with heavy show-through (clear Portuguese). None carries cipher.

## Fifth volume: liv. 13 (paged by Gemini)

[PT/TT/CSV/13](https://digitarq.arquivos.pt/documentDetails/79f9ea521c4e414eaac87e451ffcfee0), 1559-1577 with later
additions; 301 scans (m0008-m0308), all looked at by Gemini on contact sheets, images 159-160 (ff. 147-148) again at
full width. Claude re-checked the scan list (301) and four images against the report. Holds drafts and copies from the
regency of Queen Catarina and Sebastião: Lourenço Pires de Távora's embassy in Rome, the Council of Trent, the
Inquisition, António Pinto's embassy to Prester John; a copy of André de Resende's *Vida do Infante D. Duarte* (from
image 251, f. 224); papers on the deposition of Afonso VI (1667-1668) and on Bahia (1672-1674). No cipher, and no
clause mentioning a cipher.

## Liv. 12, 22, 23, 17 and 19 (paged by Gemini)

Gemini paged these five on 29 Dec on contact sheets, doubtful pages again at full width; Claude re-checked each scan
list (907, 654, 250, 278 and 796 images, 2,885 in all) and opened the pages named below. No cipher in any of them.

| Volume | Images | Holds |
|---|---|---|
| [CSV/12](https://digitarq.arquivos.pt/documentDetails/2be3f0497f4e42c3aa99ed5266752146) | 907 | State and diplomatic papers 1549-1691, mostly 1650s-1660s (Conselho de Estado, Amsterdam letters of Jerónimo Nunes da Costa, Pedro Vieira da Silva) |
| [CSV/22](https://digitarq.arquivos.pt/documentDetails/423b372c3e7948428788d34dbf1678f0) | 654 | Instructions, treaties (1661 English marriage, 1667 French alliance), mourning protocols, a formulary |
| [CSV/23](https://digitarq.arquivos.pt/documentDetails/b2d30e90348a412a93736ee1900e56de) | 250 | Royal household, council and revenue papers 1538-1686 |
| [CSV/17](https://digitarq.arquivos.pt/documentDetails/9989513398a54f639b81df6248ca333f) | 278 | Habsburg royal letters to the governors of Portugal 1598-1639 |
| [CSV/19](https://digitarq.arquivos.pt/documentDetails/ca91f445274c4b22a15695f40a103533) | 796 | India, cartas de Estado 1625-1626 |

**Pointers (no cipher in them).** Five instructions say the envoy is given a cipher ("Levais cifra..."). They show
where enciphered replies should be looked for:

- 1604, Dom José de Melo, agent in Rome: CSV/22 image 534 (f. 266v), cap. 21.
- 1656, Feliciano Dourado, envoy to Holland: CSV/22 image 414 (f. 206v); the same cipher serves the posts in England,
  France, Sweden, Hamburg and Amsterdam.
- 1657, Francisco de Melo, ambassador to England: fair copy CSV/22 image 317 (f. 158r), cap. 28; draft CSV/12 image
  475 (f. 274v), cap. 27-28, which name the posts that share it (Rome, France, Sweden, Hamburg, Amsterdam).
- 1668, Conde de Miranda, ambassador to Castile: CSV/22 image 465 (f. 232r), cap. 20; he is to be given the ciphers of
  the posts in Holland, France, England and Rome.

## Liv. 15, 18 and 24 (paged by Gemini, checked by Claude on 30 Dec)

Gemini paged these on 29 Dec the same way. On 30 Dec Claude re-read each scan list (948, 1,376 and 70 images, the
same counts Gemini gave), looked at all 70 images of liv. 24 and at 29 and 28 images spread through liv. 15 and 18,
and found Gemini's descriptions right. No cipher seen.

| Volume | Images | Holds |
|---|---|---|
| [CSV/15](https://digitarq.arquivos.pt/documentDetails/2515540d5e25401780b4a967e25acc6c) | 948 | Literary, genealogical and geographical miscellany, 16th-17th c.: treatises on nobility (Frei Francisco Barreiros, Severim de Faria), extracts of Barros, lives of St Teotónio, roteiros and a plan of the bar of Damão |
| [CSV/18](https://digitarq.arquivos.pt/documentDetails/9dca6f40d98349c2899a5c00aed93490) | 1,376 | Philip III's signed letters to the viceroys of Portugal, January-June 1617, with dispatch lists |
| [CSV/24](https://digitarq.arquivos.pt/documentDetails/b9b6e4217b3f4a9fa88c2b8a9356c537) | 70 | Water-damaged microfilm of a register of royal grants and appointments, 1681-1684; most openings are filmed twice |

## Limits

- Sheets at about 900 px a page: a few cipher words inside a dense cursive page could be missed; whole cipher passages,
  tables and figure groups would not. Endorsements on the set-aside versos were not read.
- DigitArq's scans are narrower than the 1,500 px that `research/SWEEP.md` asks for to rule out glosses, but no cipher
  was seen to need it.

## What is left

- Colecção de São Vicente liv. 2, 4 and 6-26: liv. 7, 8, 9, 10, 12, 13, 15, 17-24 have images on DigitArq (liv. 2,
  4, 6, 14, 16, 25, 26 do not). Liv. 3, 5, 8, 10, 12, 13, 15, 17, 18, 19, 22, 23 and 24 are now done.
- Manuel de Melo's own reports from the Emperor's court, 1555-1556 (Corpo Cronológico or Gavetas).
