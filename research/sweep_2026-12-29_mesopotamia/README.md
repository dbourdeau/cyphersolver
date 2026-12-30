# Mesopotamia sweep (29-30 Dec 2026)

Lane: unread or partly read secret writing from ancient Mesopotamia, above all cuneiform tablets with numbers or odd signs put for ordinary ones.
Later Iraq (Syriac, Arabic, Ottoman, British) was checked against earlier sweeps and DECODE, not swept again.

**Result: 5 leads found, then worked on 30 Dec 2026. None was solved. One stays open (K.14974+); four are closed, one of them with a phrase read. No cuneiform reader has checked any of this.**

## The five leads (`candidates.json` holds the open one, `closed.json` the rest with full reasons)

| Lead | Outcome | Why |
|---|---|---|
| **K.14974+** (British Museum, Nineveh): star-omen tablet with a repeated cryptic refrain | **Open, not read** (lead 13146) | The refrain and its sign groups were searched in the eBL dump and its word lists. No parallel was found. Proposals for the layout and a few signs are in `targets/k14974/NOTES.md` |
| **IM 76937** (Uruk): number groups in a broken colophon | Closed: too broken | Key known. `1 21` is probably the start of a man's name, "Anu-..." (Anu is Ambos's suggestion). The sign for 3 is not in the table we could open |
| **BM 40201** (Babylon): astrological tablet with number strings | Closed: not a cipher | Learned number-writing. `3 20 ina GABA UR.A` = "the King (star) in the breast of the Lion", Regulus. Other numbers in the section are not read |
| **UD.GAL.NUN texts** (Abu Salabikh, Fara, Nippur) | Closed: already deciphered in principle | By Krebernik, Krecher and Zand. Nothing added here |
| **UM 29-15-798, N 7674+, UM 29-16-668, Ni 470** (Nippur): last line only 9s and 10s | Closed: no cipher shown | Two values carry too little to test. A school mark or filler fits as well |

Evidence for the two partial readings:

- **"Anu-..." (IM 76937).** A number colophon on another Uruk tablet, TCL 6, 51, opens its two names with the man's-name wedge and 21, as CDLI notes ("personal name cryptography"). 21 = AN, the sign for Anu.
- **Regulus (BM 40201 obv. 13').** 3.20 is a usual writing of "king". MUL.APIN I i 9 calls the star LUGAL ("King") the one "that stands in the breast of the Lion". The photograph agrees with eBL's `3 20`.

- The 9-and-10 lines were found by `scripts/number_colophons.py`. No source seen puts the four tablets together; Rutz 2013 (p. 223 n. 118) was not opened and may.
- The 71% of uncertain lines given for UD.GAL.NUN (`scripts/kiengi_uncertainty.py`) counts question marks in one site's draft translations. It is not a count of undeciphered signs.

## Second pass (30 Dec 2026)

`scripts/ebl_notes_crawl.py` reads eBL's live list of tablets, 200 at a time, for the editors' descriptions and notes. It finished on 30 Dec 2026 with 153,621 tablets, whose notes were searched for words such as "cipher", "crypt", "Geheim", "undeciphered" and "unknown script" (127 hits, no lead beyond those below).
Not reached, because the server refuses pages far into a long list or holds a bad record: about 58,500 of 68,321 tablets with no period given, 13,100 Neo-Babylonian and 11,600 Ur III administrative tablets, and about 2,400 others. New:

- **LB 891 and LB 892** (Leiden): two clay tablets in an unidentified letter-like script, about 200 signs on LB 892. Not read; possibly forgeries. Lead 13147. LB 892 was then transcribed twice and tested without a reading. The two copies agree on only 46% of the signs, too few for the tests to mean anything (`targets/lb892/NOTES.md`).
- **Ashmolean 1923.724** (sale contract, Larsa, 225 BC): a note on eBL says it "carries an inscription in unknown characters on the reverse". The CDLI photograph and the published drawing (OECT 9, 26) show only cuneiform. The article behind the note was not opened. Not a lead yet.
- **VAT 8800** (Berlin, from Assur; KAM 10, no. 11-bis): an old museum register, read by software and garbled, seems to say "Kryptschrift". No photograph or text on eBL. Not a lead yet.
- **Jiménez 2016** (*Babel und Bibel* 9, 227-239): almost thirty scribes' notes with one learned formula. All the examples are read.
- **Live transliteration search** (`scripts/ebl_transliteration_query.py`): eBL's site can search all its transliterations, those newer than October 2023 included. 20 sign strings were tried: the K.14974+ refrain, the number codes of BM 92685, the Regulus phrase, the 9-and-10 lines and numbers after "son of", "hand of" and the man's-name wedge. The cryptic strings found only the tablets already known; the other hits looked at are astronomy, mathematics and accounts. This covers those strings only, not every possible number code.
- K.21207 ("Odd signs"): five broken lines of cuneiform, left out. N 4516 ("Undeciphered"): a worn school tablet in what looks like ordinary cuneiform, by the CDLI photograph. BM 91445 (stone, "alphabetic script"): no photograph on eBL, not followed.

### K.8668 used as a key

K.8668 (Neo-Assyrian, copied from a Nippur original) is an ancient two-column list; an eBL note calls it a "cryptographic list of bird names". Left: unusual spellings. Right: Akkadian words, e.g. GIR₂.PA = *ku-pi-t*[*u*], HUR.GIŠ.GI = *ur-ša₂-nu*, EDIN.E₂ = *tu-ku*[*r₂-ru*], BA.NA₂ = *har-ba-q*[*a-nu*]. One editor calls the match between the columns doubtful.

Its 13 usable left-hand spellings were searched by sign (`scripts/k8668_glossary_search.py`) in the 23,289 tablets of the October 2023 export, and eight of them in the live database. **No use as a bird name was found.** Five spellings occur only on K.8668: DU₃ GIR₂ GID₂, UD HUM TU, HUR GIŠ GI, TI TAG ŠE₃, KIR KU₆ GI; so does the opening of a sixth, LU₂ DILI ŠU₂ UGU. The other hits looked at are ordinary text: GIR₂ PA in liver omens ("the Path has a branch"), BA.NA₂ as the Sumerian verb "lay down", and accidental sign sequences. Not opened: AMM 119.1.9 and Tarsus 8 (live hits for HUL AB₂). Only the first 14 hits of the three commonest pairs were read.
K.14974+ and BM 92685 share no whole entry with it.

**How the spellings work (30 Dec 2026): not one rule, and mostly unexplained.** Proposals, best first; the Akkadian side is broken in most rows.

| Row | Spelling | Bird | Proposal | Strength |
|---|---|---|---|---|
| 10' | BA NA₂ | *harbaqānu* | By meaning. The usual Sumerian name is ŠEN.ŠEN.NA.BA.UG₇ "killed in battle" (CAD H; Hg. B IV 259a); BA.NA₂ is "he lay down". | good |
| 12' | IR URAŠ | *e-*[...] | By sound. URAŠ is the sign IB, so *er-ib*, for *ēribu* (crow or locust). The word after *e-* is restored. | fair |
| 8' | HUR GIŠ GI | *uršānu* | By sound. HUR reads *ur₅*; GIŠ GI is not explained. | weak |
| 11' | LU₂ DILI ŠU₂ UGU | *ha-a*[*h-*...] | If *hahhuru* "raven": UGU sounds like UGA, its Sumerian name (Hg. D 350). The first three signs are not explained. | weak |
| 5' | HUL AB₂ | *ab-*[...] | AB₂ gives *ab*. HUL is not explained. | weak |
| r. 1 | KIR KU₆ GI | *kir-*[...] | Same first sign on both sides, damaged on both. | weak |

No proposal: 3', 4', 6' (*qa-...*), 7' (*kupītu*; CAD K also doubts this pair), 9' (*tukurru*, a word not found in the text of CAD T), 13', 14'.

A test of sound alone (`scripts/k8668_sound_test.py`: does any sign on the left have a reading that begins the word on the right?) fits 5 of 11 rows. Shuffling the words among the rows gives 3.5 on average and does as well 21% of the time, so sound is not shown to be the rule. The sign readings are learnt from eBL's own lines and contain some noise. The proposals were made with the answers in view. Not opened: Langdon, *RA* 28, 140; Landsberger, *MSL* 8/2, 136; Weidner, *BE* D 1.

### Last sign searches (30 Dec 2026)

Eight more strings on eBL's live search: HI TA AB 30 NAGAR, HI TA AB, NU GIN₂ ŠID (learned spellings of "may he not carry it off"), rows of BA, AN, AŠ and ŠU₂, and BA NA₂ MUŠEN. Only the row of AN had hits:

- **BM 113865** (black stone amulet against ghosts): a museum note says "partly mumbo-jumbo with seven signs repeated seven times" (AN, KI, LAGAR, GIDIM, ŠITA₂, BARA₂, EZEN). It is transliterated on eBL. The rest is a Sumerian spell against an evil ghost, sworn by heaven and earth. Taken as magical repetition, not hidden text; not a lead.
- **K.13376** (Nineveh): broken star omens, two of which begin with a row of AN signs. Discussed by Reiner (*Fs. Borger*, 265), not opened. Too broken to test; not a lead.

### Photographs of eBL's "Uncertain" and "Fake" tablets (30 Dec 2026)

Of 1,256 tablets, 839 have a photograph; and all were looked at on contact sheets, mostly at about 240 pixels wide. **No non-cuneiform script or unusual sign system was seen.** Nearly all are Nineveh chips of 1 to 3 cm with a few cuneiform signs, or with none. This was a check for odd scripts only: at this size an unusual text in ordinary cuneiform signs would not show.
Looked at larger: HS 316 and HS 429 (recorded forgeries; HS 429 is discussed in *NABU* 2003-84), K.14780 ("split stylus" wedges), K.14965 (bowl with a capacity mark), K.21176, K.21207 ("Odd signs"; worn ordinary cuneiform), K.21784, K.22196 (clay nail), K.22308, HS 1421, 1879,0708.161 (seal impression), 1856,0903.1410 (painted cuneiform on glazed brick), BM 48984, and BM 31311, 31350, 31594 and 31638 ("Illegible": worn smooth). None is a lead.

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
| eBL (Munich) | Full scan of the October 2023 dump (23,289 records, Zenodo 10018951) for cipher words, number runs and repeated signs; single queries on the live site | K.14974+, IM 76937, BM 40201 and the Nippur tablets. The scan found all 3 control tablets |
| CDLI | Keyword search: cryptography, undeciphered, UD.GAL.NUN and similar | UD.GAL.NUN |
| Bezold's Kuyunjik catalogue I-V, King's supplement, Smith 1875 | Full text for cipher words (OCR) | The Smith fragments |
| OIP 99 | Full text | Biggs on UD.GAL.NUN |
| CTMMA 2, no. 54 (archive.org) | Pearce's edition of the New York number table, text and page image | Used on IM 76937 |
| DECODE | 14 place and script words | 0 for Mesopotamia; R8986-8987 (key, 1809) under "Bagdad" |
| `known.py` | Every museum number above | No hits |

## Not covered

- **About 17,000 eBL transliterations newer than October 2023.** The bulk export gave no answer twice (waits of 2 and 15 minutes). The other tablets on eBL have no transliteration to search.
- **ORACC**: its server and build server send an incomplete certificate chain, so the connection cannot be verified. Verification was not switched off.
- **British Museum collection search**: bot check (needs Chrome). Freie Universität Berlin repository: connection reset. Google Books: no usable answer.
- **Print not opened**: Pearce, *Cuneiform Cryptography* (1982); Zand 2009; Krecher 1992; Krebernik 1984 and 1998; Rutz 2013; Bartelmus 2016; Ambos 2004; Pearce 1996 (*JAOS* 116) and SpTU 4, 218 (number tables). Any of these could change a status above.
- eBL genres "Fake" and "Uncertain": 417 tablets have no photograph.

Request rate: eBL's robots.txt asks for 10 seconds between requests and CDLI's for 60. Early requests in this sweep were faster (about 2 seconds apart on eBL) until the files were read.
