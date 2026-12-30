# Mesopotamia sweep (29-30 Dec 2026)

Lane: unread or partly read secret writing from ancient Mesopotamia, above all cuneiform tablets with numbers or odd signs put for ordinary ones.
Later Iraq (Syriac, Arabic, Ottoman, British) was checked against earlier sweeps and DECODE, not swept again.

**Result: 5 leads. The best is K.14974+, a star-omen tablet from Nineveh in cryptic signs. Nothing was deciphered, and no lead has been vetted by a cuneiform reader.**

## Finds (`candidates.json`)

| Lead | What | State | Confidence that it is unread secret writing |
|---|---|---|---|
| **K.14974+** (British Museum, Nineveh) | Cryptic lines with a repeated refrain and one plain star omen | Called cryptographic in print (2024); no reading found | Good |
| **UM 29-15-798, N 7674+, UM 29-16-668, Ni 470** (Nippur) | Ordinary tablets that end in a line of only 9s and 10s | eBL calls one a "Cryptographic colophon"; no meaning found | Open: may be a school mark or filler |
| **UD.GAL.NUN texts** (Abu Salabikh, Fara, Nippur) | Sumerian literature, c. 2600-2500 BC, in a sign-substitution spelling | Read in part by specialists; some signs unexplained | Certain, but mostly solved |
| **IM 76937** (Uruk) | A few number groups in a broken colophon | Ambos 2004 may read it; not opened | Fair |
| **BM 40201** (Babylon) | Astrological tablet with number strings | Not called cryptographic by anyone | Low |

- The 9-and-10 lines were found by `scripts/number_colophons.py`. No source seen puts the four tablets together; Rutz 2013 (p. 223 n. 118) was not opened and may.
- The 71% of uncertain lines given for UD.GAL.NUN (`scripts/kiengi_uncertainty.py`) counts question marks in one site's draft translations. It is not a count of undeciphered signs.

## Looked at and left out

| Item | Reason |
|---|---|
| Sm.2087, 2089, 2092, 2095, 2098, 2153, 2154 (British Museum; "unknown alphabetic characters", Bezold IV) | eBL now describes them as forgeries. The reason was not found |
| Seven colophons of the Šumu-libši family | A decipherment is proposed (May 2024, DOI 10.31857/S086919080030027-6) |
| N 4516, N 5551, UM 29-15-314+, MSL 11 112 I1, MSL SS 1 084 ("undeciphered" in CDLI) | School and lexical tablets that are hard to read, not cipher |
| BM 35598, K.7841, K.1776, IM 50909, IM 135158, 1881,0204.258 | Astronomy, ordinary omens, a number-writing exercise, sums |
| Tablets in number-syllabary, Assyrian "astroglyphs" | Key known, or already read |
| Incantation bowls in pseudo-script | No text behind them (Waller 2019) |
| BM 30432+, 92684-5, 41523, 54288+, 40475 | Already leads 12829-12832 |

## What was searched

| Source | How | Result |
|---|---|---|
| eBL (Munich) | Full scan of the October 2023 dump (23,289 records, Zenodo 10018951) for cipher words, number runs and repeated signs; single queries on the live site | Leads 1, 2, 4, 5. The scan found all 3 control tablets |
| CDLI | Keyword search: cryptography, undeciphered, UD.GAL.NUN and similar | Lead 3 |
| Bezold's Kuyunjik catalogue I-V, King's supplement, Smith 1875 | Full text for cipher words (OCR) | The Smith fragments |
| OIP 99 | Full text | Biggs on UD.GAL.NUN |
| DECODE | 14 place and script words | 0 for Mesopotamia; R8986-8987 (key, 1809) under "Bagdad" |
| `known.py` | Every museum number above | No hits |

## Not covered

- **About 17,000 eBL transliterations newer than October 2023.** The bulk export gave no answer twice (waits of 2 and 15 minutes). The other tablets on eBL have no transliteration to search.
- **ORACC**: its server and build server send an incomplete certificate chain, so the connection cannot be verified. Verification was not switched off.
- **British Museum collection search**: bot check (needs Chrome). Freie Universität Berlin repository: connection reset. Google Books: no usable answer.
- **Print not opened**: Pearce, *Cuneiform Cryptography* (1982); Zand 2009; Krecher 1992; Krebernik 1984 and 1998; Rutz 2013; Bartelmus 2016; Ambos 2004. Any of these could change a status above.
- eBL genres "Fake" (109) and "Uncertain" (1,140) were listed, not opened one by one.

Request rate: eBL's robots.txt asks for 10 seconds between requests and CDLI's for 60. Early requests in this sweep were faster (about 2 seconds apart on eBL) until the files were read.
