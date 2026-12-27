# Vatican Greek, second part sweep (27 Dec 2026)

Lane: outer leaves of Greek books on digi.vatlib.it, second part (first part: `research/sweep_2026-12-27_vatican_greek/`): Vat. gr. 1960 on (the
Basilian and other South Italian books), with the early Barb., Ott., Pal. and Urb. gr. books left over there, then Vat. gr. 1800 on.
**140 books, about 1270 written pages on 164 contact sheets.**

**Route.** `scripts/ends_q.py` (uses `scripts/leaves.py`), one request every 10 s as robots.txt asks. No 403, 429 or bot check.
Until 06:17 on 27 Dec 2026 the script sent a browser user agent (Chrome on Windows); from 06:18 it sends `ClaudeBot/1.0`, and the host still answers 200 (robots.txt read under
that name: no rule against it, Crawl-delay 10). Only the first four and last five written pages of each book were looked at (two and three film frames).

## Finds

None so far.

## Doubtful

- Barb. gr. 461, f. 220v (after the end of the book): four lines, about 90 letters, nearly every word cut short with letters written above it.
  "τοῦτον", "βιβλ-", "ἐπι-", "γ(ὰρ)" and Greek word shapes can be made out, so it looks like a plain note in heavy abbreviation, not cipher. Not read.
  Seen at 1,800 px. Not a lead.
- Vat. gr. 1801, f. 191v foot (torn last leaf, after the end of the text; faces drawn above): two lines in one later hand, seen at 2,000 px. Rough transcription, word division
  uncertain: "+ ἁμ(αρ)τίας ἔχω ηδας σπλαχνησα ηδας ηδα / ἔχης ηδα ηδας τω στόμας [struck out] χέος ηδαυ". Greek words show (sins, have, mercy?, mouth), but
  something like "ηδα(ς)" comes back about six times between them, so it may be a rhyme, bad spelling, or filler syllables put between words. Below and above it,
  "ζωὴν βλέπ(...)" and a word not read. On f. 191r another note, not read. Not cipher signs, too short to test. `known.py` and DECODE: nothing on the shelfmark;
  one web search found only the Pinakes entry. The description in Canart, Codices Vaticani Graeci 1745-1962 (1970) was not opened: look there first.

## Looked at and excluded

- Vat. gr. 1971, frames 251-253: verses and pen trials at the end, a troparion in rough plain letters ("ἐχθροῦ παγίδας συντρίψας ... ὅπλον σταυροῦ").
- Vat. gr. 1975, frame 134 right: two Latin letter openings ("Magnifice domine post salutem ..."), plain.
- Barb. gr. 276 (tactica): battle-order diagrams made of rows of letters, and Latin commands; no cipher.
- Vat. gr. 1981, frame 242 left, foot: a question on how long Adam was in paradise; frame 244, foot: Greek lines not fully read. Both plain.
- Vat. gr. 1985, f. 2v foot, upside down: pen trial "ἄρξου χείρ μου ... γράφε".
- Vat. gr. 1987, f. 143, and Barb. gr. 446, f. 1v head (about eight groups of strokes, looked at in a 1,800 px crop): musical neumes.
  For Barb. gr. 446 that is a judgement by eye, not checked against a table of neumes.
- Vat. gr. 1997, f. 178r-v: ornamental pen trials with ringed letters and ligatures ("Γράφε διὰ χειρός ..."), plain, not fully read.
- Vat. gr. 2005, frame 3: names in rough Greek; frame 122: Latin scribbles over show-through. Plain.
- Vat. gr. 2009 f. 203v and Vat. gr. 2011 f. 251v: pen strokes and a knot drawing.
- Vat. gr. 2019, frame 185: a wheel with writing in its rings and sectors, on a poor film; the words that show are plain Greek.
- Vat. gr. 2020, frame 3: Latin note of the birth of a son; frames 219-220: the scribe's dated colophon, plain.
- Vat. gr. 2027, f. 2r foot, upside down: two verse lines beginning "ὁ Δανιὴλ πρὸς ..."; f. 1v foot: Latin offcut lines; f. 180v: notes with lesson numbers. Plain.
- Vat. gr. 2028, frame 234: two worn lines, plain Greek as far as they show.
- Barb. gr. 318, 320, 336: Latin flyleaves (homily, law, nuptial blessing) and pen trials. Plain.
- Barb. gr. 547, f. IVv: binder's note of 1733 and a line of abbreviated Greek naming a hieromonk of Grottaferrata. Plain.
- Barb. gr. 87, f. Ir and f. 288r: logic diagrams (division of substance, syllogism figures with letters). Not cipher.
- Vat. gr. 2048, f. 220v (1,600 px crops): red colophon in twelve-syllable verse, "[Κ]τῆμα πέφυκεν ἡ τῇδε ... τοῦ κορυφαίου ... Πέτρου",
  and a dated note (year read as ϛχλδ, 1125/6; my reading), then monks' notes of taking the habit with looped monogram signatures.
  F. 219v foot: a note by a Paul, archimandrite. All plain.
- Ott. gr. 250, ff. II-V: leaves of a Latin (Beneventan) martyrology with lunar-letter tables; f. 88v Latin text. Plain.
- Ott. gr. 297, f. 183v: worn Italian legal note naming Joanni and Antoni; f. 184v Latin logic maxim. Plain.
- Vat. gr. 2055, f. 302v and Vat. gr. 2059, f. 234v: signature flourish; rough Greek notes. Plain.
- Vat. gr. 2057, frame 324 left margin (film, 700 px crop, turned): a cursive line that seems to begin "io soi fra ..." over a line of rough capitals
  "...HIN. MONEB", with a monogram. A later reader's pen trial or name; the capitals are not read. About ten letters, so nothing to work on.
- Vat. gr. 2066, f. 326r (photograph of a leaf in the Library of Congress): Latin pen trials and names all round. Plain.
- Ott. gr. 63, f. 283v: the ten categories, sayings, upside-down notes. Plain Greek.
- Ott. gr. 86, f. 232v foot (2,000 px crop): five lines in rough capitals, heavily misspelt Greek ("... αὐθάδης καὶ τολμηρὸς ὑπάρχων ...
  δέλτον ταύτην ..."), a curse on whoever takes the book. Plain, left edge lost, not fully read.
- Vat. gr. 2085, f. 213r-v: the Greek numerals written out with their names, a drawing, damaged notes. Plain; f. 213v too worn to read whole.
- Urb. gr. 154, f. 132v: pen trials round reused leaves. Plain, not fully read.
- Pal. gr. 220, f. 223v-224v: owners' monograms resolved beside them, genealogy of saints, alphabets, a loan or gift note of 1541. Plain.
- Urb. gr. 17, f. 1v margin: the Arabic name Ahmad with four small strokes (or figures, 7 1 7 1) above it; f. 1r foot, a smeared Greek line. Plain.
- Urb. gr. 19, f. 292v-293r: flourished names and two worn cursive notes on a torn leaf. Ordinary abbreviated Greek as far as it shows; not read.
- Vat. gr. 2125 (the Marchalianus Prophets): the script stopped at the modern flyleaves, so none of its written leaves was seen here.
- Vat. gr. 1804, f. 266v and 267r foot: ringed Greek signatures or monograms ("... ἅγιος"?), pen trials, not cipher.
- Vat. gr. 1806, f. 96v margin (a hymn or psalm verse with "παράδεισον") and f. 97v foot (the opening of a letter to a bishop, written twice): plain abbreviated Greek, not read in full.
- Urb. gr. 35, f. 1r-2r (logic diagrams), Vat. gr. 1800 (wind diagram), Vat. gr. 2124 (letters to Gregory XIII): plain.

## The "arcana scriptura" entries of the 1923 catalogue

Mercati and Franchi de' Cavalieri, Codices Vaticani Graeci I, index s.v. "arcana scriptura", read from the text layer (garbled there as "9 354v; 107 j4v; 908 gar; 319").
Matched with the descriptions, the entries are:

| Shelfmark, leaf | What the catalogue says | State |
|---|---|---|
| Vat. gr. 9, f. 306v | after the scribe's colophon, "cryptographice" Michael, priest and chartophylax of Chios, Kritakes | seen (film, frame 309, crop at 1,500 px): three large lines in the numeral cipher, e.g. π ϡ ϟ ψ θ π β ω = κριτάκης, ο = λ, with the clear letters written small above. Agrees with the catalogue |
| Vat. gr. 107, f. 171v | a line of numeral-cipher signs: "ὁ ἀβράμιος, ὁ θωμὰς ὁ πασειδής" | read in the catalogue; page not seen |
| Vat. gr. 308, f. 361r | "signis arcanis, quae legere nescio" | our target `vatgr308`. The garbled "908" is this book, not Vat. gr. 208 |
| Vat. gr. 319, f. 109 | alphabet of turned Greek letters, with a prayer to the Virgin written in it; also a Greek prayer in Latin letters, a mixed abecedary with star signs, crab verses | read in the catalogue, printed in Bessarione 1914, p. 354-356 (not opened); not digitised (no manifest, 27 Dec 2026) |

Outside that index entry: Vat. gr. 11, f. 107 (alphabet printed by Gardthausen 1879, p. 235); Vat. gr. 20, f. 1v (George's prayer repeated in secret letters);
Vat. gr. 56 or 57, f. 119v ("τέλος" twice in secret capitals). The catalogue gives the reading for each. The description of Vat. gr. 208 has no secret writing in the part read.

## Not reached

Stopped by the clock at 06:36. Vat. gr. 1808 to 1959, 143 shelfmarks still in the list (`queue_c.txt` order: by number; those already seen or without a manifest are left out).
Where to start: Vat. gr. 1808. The inner leaves of every book here are unseen, apart from those in the last column of the table.

## Not digitised (no manifest)

1960, 1961, 1962, 1964, 1965, 1968, 1972, 1974, 1976, 1977, 1978, 1980, 1988, 1999, 2001, 2002, 2003, 2004, 2007, 2008, 2012, 2017, 2018, 2023, 2024, 2029, 2030, 2032, 2034, 2035, 2036, 2037, 2038, 2039, 2041, 2043, 2045, 2049, 2051, 2052, 2058, 2067, 2070, 2071, 2076, 2077, 2078, 2080, 2082, 2086, 319, 2088, 2092, 2093, 2094, 2095, 2096, 2097, 2099, 2100, 2101, 2104, 2105, 2107, 2108, 2109, 2110, 2111, 2113, 2114, 2116, 2117, 2119, 2120, 2122, 2123, 1803

## Books seen

"Film" is a microfilm: numbers are frames (double pages). Pages the ink test called blank were looked at small.

| Book | Outer leaves | Inner leaves |
|---|---|---|
| Vat. gr. 1963 | 1, 2, 3, 4, 196, 197, 198, 199, 200 |  |
| Barb. gr. 158 | Ir, 1r, 1v, 2r, 159v, 160r, 160v, 161r, 161v |  |
| Vat. gr. 1966 (film) | 2, 3, 189, 190, 191 |  |
| Vat. gr. 1967 | 2-3, 2, 4-5, 4, 310, 312-313, 312, 314-1r, 314 |  |
| Barb. gr. 182 | Ir, Iv, 1r, 1v, 389r, 389v, 391r, 391v, 392v |  |
| Vat. gr. 1969 (film) | 2, 3, 117, 118, 119 |  |
| Vat. gr. 1970 (film) | 2, 3, 251, 252, 253 |  |
| Vat. gr. 1971 (film) | 2, 3, 251, 252, 253 |  |
| Barb. gr. 276 | 1r, 1v, 2r, 2v, 238v, 239r, 239v, 240r, 240v |  |
| Vat. gr. 1973 | 1r, 1v, 2r, 78v, 79r, 79v |  |
| Vat. gr. 1975 (film) | 2, 3, 134, 135, 136 |  |
| Barb. gr. 285 | Ir, 1r, 1v, 2r, 158v, 159r, 159v, IIIr, IIIv |  |
| Vat. gr. 1979 (film) | 2, 3, 67, 68, 69 |  |
| Barb. gr. 310 | 1r, 1v, 2r, 2v, 119v, 120r, 120v, 121r, 121v |  |
| Vat. gr. 1981 (film) | 2, 3, 242, 243, 244 |  |
| Vat. gr. 1982 | IIr, 1r, 1v, 2r, 221v, 222r, 222v, 223r, 223v |  |
| Vat. gr. 1983 (film) | 2, 3, 166, 167, 168 |  |
| Barb. gr. 318 | 1r, 1v, 2r, 2v, 249r, 249v, 250r, 250v, IIr |  |
| Vat. gr. 1984 (film) | 2, 3, 124, 125, 126 |  |
| Vat. gr. 1985 | 1r, 1v, 2r, 2v, 157r, 157v, 158r, 158v, IIr |  |
| Vat. gr. 1986 | 1r, 1v, 2r, 2v, 95v, 96r, 96v, 97r, 97v |  |
| Vat. gr. 1987 | Iv, 1r, 1v, 2r, 141v, 142r, 142v, 143r, 143v |  |
| Barb. gr. 320 | IIr, IIv, IIIr, IIIv, 249v, 250r, 250v, 251r, 251v |  |
| Vat. gr. 1989 | Iv, 1r, 1v, 2r, 243r, 243v, 244r, 244v, IIr |  |
| Vat. gr. 1990 | 1r, 1v, 2r, 2v, 278v, 279r, 279v, 280r, 280v |  |
| Vat. gr. 1991 | 1r, 1v, 2r, 2v, 168v, 169r, 169v, 170r, 170v |  |
| Barb. gr. 331 | 1r, 1v, 2r, 2v, 221v, 221r, 22r, 22v |  |
| Vat. gr. 1992 (film) | 2, 3, 276, 277, 278 |  |
| Vat. gr. 1993 | 1r, 1v, 302v, 303r, 303v, 304r, 304v |  |
| Vat. gr. 1994 (film) | 2, 3, 235, 236, 237 |  |
| Vat. gr. 1995 | 1r, 1v, 2r, 2v, 166v, 167r, 167v, 168r, 168v |  |
| Barb. gr. 336 | Ir, Iv, 1r, 1v, 277v, 278r, 278v, 279r, 279v |  |
| Vat. gr. 1996 (film) | 2, 3, 251, 252, 253 |  |
| Vat. gr. 1997 | 1r, 1v, 2r, 2v, 176v, 177r, 177v, 178r, 178v |  |
| Vat. gr. 1998 (film) | 2, 3, 152, 153, 154 |  |
| Barb. gr. 372 | Iv-Ir, 1v-2r, 2v-3r, 3v-4r, 271r, 271v, 272r, 272v-273r, 273v-1r |  |
| Vat. gr. 2000 | Iv, 1r, 1v, 2r, 265v, 266r, 266v, 267r, 267v |  |
| Barb. gr. 430 | 1r, 1v, 2r, 2v, 115v, 116r, 116v, 117r, 117v |  |
| Vat. gr. 2005 (film) | 2, 3, 120, 121, 122 |  |
| Vat. gr. 2006 (film) | 2, 3, 274, 275, 276 |  |
| Barb. gr. 446 | 1r, 1v, 2r, 2v, 203v, 204r, 204v, 205r, 205v |  |
| Vat. gr. 2009 | 1r, 1v, 2r, 2v, 202r, 202v, 203r, 203v, IIr |  |
| Vat. gr. 2010 (film) | 2, 3, 236, 237, 238 |  |
| Vat. gr. 2011 | 1r, 1v, 2r, 2v, 250r, 250v, 251r, 251v, IIr |  |
| Barb. gr. 461 | Ir, 1r, 1v, 2r, 219v, 220r, 220v, 221r, 221v |  |
| Vat. gr. 2013 (film) | 2, 3, 223, 224, 225 |  |
| Vat. gr. 2014 | Ir, Iv, II, IIv, 142v, 143r, 143v, IVr, IVv |  |
| Vat. gr. 2015 (film) | 2, 3, 94, 95, 96 |  |
| Barb. gr. 471 | 1r, 1v, 2r, 2v, 159v, 160r, 160v, 161r, 161v |  |
| Vat. gr. 2016 (film) | 2, 3, 162, 163, 164 |  |
| Vat. gr. 2019 (film) | 2, 3, 183, 184, 185 |  |
| Barb. gr. 547 | Ir, Iv, IIr, IIv, 201v, 202r, 202v, IVr, IVv |  |
| Vat. gr. 2020 (film) | 2, 3, 218, 219, 220 |  |
| Vat. gr. 2021 (film) | 2, 3, 193, 194, 195 |  |
| Vat. gr. 2022 | 1r, 1v, 2r, 2v, 257r, 257v, 258r, 258v, IIr |  |
| Barb. gr. 555 | Ir, Iv, 1r, 1v, 103v, 104r, 104v, 105r, 105v |  |
| Vat. gr. 2025 | Iv, 1r, 1v, 2r, 213r, 213v, 214r, 214v, IIr |  |
| Vat. gr. 2026 | 1r, 1v, 2r, 2v, 163v, 164r, 164v, 165r, 165v |  |
| Vat. gr. 2027 | IIr, 1r, 1v, 2r, 178v, 179r, 179v, 180r, 180v |  |
| Barb. gr. 87 | Ir, Iv, IIIv, 1r, 286v, 287r, 287v, 288r, 288v |  |
| Vat. gr. 2028 (film) | 2, 3, 232, 233, 234 |  |
| Vat. gr. 2031 (film) | 2, 3, 135, 136, 137 |  |
| Ott. gr. 174 | 1r, 1v, 2r, 2v, 74v, 75r, 75v, 76r, 76v |  |
| Vat. gr. 2033 | IIr, IIv, 327v, 328r, 328v, 329r, 329v |  |
| Ott. gr. 212 | 1r, 1v, 2r, 2v, 313v, 314r, 314v, 315r, 315v |  |
| Ott. gr. 250 | Iv, IIr, IIv, IIIr, 88v, IVr, IVv, Vr, Vv |  |
| Vat. gr. 2040 (film) | 2, 3, 307, 308, 309 |  |
| Vat. gr. 2042 | IIr, IIv, 1r, 1v, 210r, 210v, 211r, 211v, IVr |  |
| Ott. gr. 251 | 1r, 1v, 100v, 101r, 101v, 102r, 102v |  |
| Vat. gr. 2044 | IIr, IIv, 238v, 239r, 239v, 240r, 240v |  |
| Vat. gr. 2046 (film) | 2, 3, 306, 307, 308 |  |
| Vat. gr. 2047 | IIr, IIv, 1r, 1v, 306v, 307r, 307v, 308r, 308v |  |
| Ott. gr. 297 | 1r, 1v, 182v, 183r, 183v, 184r, 184v |  |
| Vat. gr. 2048 | IIr, IIv, IIIv, 1r, 218v, 219r, 219v, 220r, 220v |  |
| Vat. gr. 2050 | 1r, 1v, 2r, 2v, 123v, 124r, 124v, 125r, 125v |  |
| Ott. gr. 326 | 1r, 1v, 2r, 2v, 51v, 52r, 52v, 53r, 53v |  |
| Vat. gr. 2053 (film) | 2, 3, 310, 311, 312 |  |
| Vat. gr. 2054 (film) | 2, 3, 305, 306, 307 |  |
| Vat. gr. 2055 | IIIr, IIIv, 300v, 301r, 301v, 302r, 302v |  |
| Ott. gr. 339 | 1r, 1v, 2r, 2v, 345v, 346r, 346v, 347r, 347v |  |
| Vat. gr. 2056 (film) | 2, 3, 267, 268, 269 |  |
| Vat. gr. 2057 (film) | 2, 3, 323, 324, 325 |  |
| Vat. gr. 2059 | 1r, 1v, 2r, 2v, 232v, 233r, 233v, 234r, 234v |  |
| Ott. gr. 373 | 1r, 1v, 2r, 234v, 235r, 235v, 236r, 236v |  |
| Vat. gr. 2060 (film) | 2, 3, 285, 286, 287 |  |
| Vat. gr. 2061 (film) | 2, 3, 274, 275, 276 |  |
| Vat. gr. 2062 (film) | 2, 3, 306, 307, 308 |  |
| Vat. gr. 2063 (film) | 2, 3, 179, 180, 181 |  |
| Ott. gr. 63 | Ir, Iv, 1r, 1v, 281v, 282r, 282v, 283r, 283v |  |
| Vat. gr. 2064 | 1r, 1v, 2r, 2v, 185v, 186r, 186v, 187r, 187v |  |
| Vat. gr. 2065 (film) | 2, 3, 364, 365, 366 |  |
| Vat. gr. 2066 | 1r, 1v, 2r, 2v, 326r, 326v, 329r |  |
| Ott. gr. 85 | IIr, 1r, 1v, 2r, 232v, 233r, 233v, 234r, 234v |  |
| Vat. gr. 2068 (film) | 2, 3, 238, 239, 240 |  |
| Vat. gr. 2069 (film) | 2, 3, 653, 654, 655 |  |
| Ott. gr. 86 | 1r, 1v, 2r, 2v, 230v, 230r, 232r, 232v |  |
| Vat. gr. 2072 | 1r, 1v, 2r, 2v, 223v, 224r, 224v, IIr, IIv |  |
| Vat. gr. 2073 (film) | 2, 3, 289, 290, 291 |  |
| Vat. gr. 2074 (film) | 2, 3, 325, 326, 327 |  |
| Vat. gr. 2075 (film) | 2, 3, 263, 264, 265 |  |
| Pal. gr. 14 | 1r, 1v, 2r, 2v, 373v, 374r, 374v, 375r, 375v |  |
| Vat. gr. 2079 | 1r, 1v, 2r, 2v, 154v, 155r, 155v, 156r, 156v |  |
| Pal. gr. 220 | 1r, 1v, 2r, 2v, 222v, 223r, 223v, 224r, 224v |  |
| Vat. gr. 2081 | 1r, 1v, 2r, 2v, 133r, 133v, 134r, 134v, IIr |  |
| Vat. gr. 2083 (film) | 2, 3, 196, 197, 198 |  |
| Urb. gr. 105 | Ir, Iv, IIr, IIv, 476v, 477r, 477v, 478r, 478v |  |
| Vat. gr. 2084 (film) | 2, 3, 212, 213, 214 |  |
| Vat. gr. 2085 | Iv, 1r, 1v, 2r, 211v, 212r, 212v, 213r, 213v |  |
| Vat. gr. 2087 (film) | 2, 3, 205, 206, 207 |  |
| Urb. gr. 15 | 1r, 1v, 2r, 2v, 501v, 502r, 502v, 503r, 503v |  |
| Vat. gr. 2089 (film) | 2, 3, 231, 232, 233 |  |
| Vat. gr. 2090 (film) | 2, 3, 77, 78, 79 |  |
| Vat. gr. 2091 (film) | 2, 3, 78, 79, 80 |  |
| Urb. gr. 154 | 1r, 1v, 131v, 132r, 132v |  |
| Urb. gr. 17 | IIv, 1r, 1v, 356v, 357r, 357v, 358r, 358v |  |
| Vat. gr. 2098 (film) | 2, 3, 232, 233, 234 |  |
| Urb. gr. 18 | IIr, IIv, 1r, 1v, 166v, 167r, 167v, 168r, 168v |  |
| Vat. gr. 2102 (film) | 2, 3, 90, 91, 92 |  |
| Vat. gr. 2103 (film) | 2, 3, 233, 234, 235 |  |
| Urb. gr. 19 | 1r, 1v, 2r, 2v, 291r, 291v, 292r, 292v, 293r |  |
| Vat. gr. 2106 | Iv, 1r, 1v, 2r, 130v, 131r, 131v, 132r, 132v |  |
| Urb. gr. 20 | Iv, IIv, 1r, 1v, 361r, 361v, 362r, 362v, IVr |  |
| Urb. gr. 21 | 1r, 1v, 2r, 2v, 291v, 292r, 292v, 293r, 293v |  |
| Vat. gr. 2112 | Iv, IIv, 1r, 1v, 73v, 74r, 74v, 75r, 75v |  |
| Vat. gr. 2115 | 1r, 1v, 2r, 2v, 183v, 184r, 184v, 185r, 185v |  |
| Urb. gr. 22 | Ir, IIv, 1r, 226r, 226v, 227r, 227v, IVv |  |
| Vat. gr. 2118 | 1v-1r, 1v-2r, 2v-3r, 3v-4r, 128v-129r, 129v-130r, 130v-131r, 131v-132r, 132v-1r |  |
| Urb. gr. 35 | 1r, 1v, 2r, 2v, 439v, 440r, 440v, 441r, 441v |  |
| Vat. gr. 2121 (film) | 2, 3, 109, 110, 111 |  |
| Urb. gr. 61 | Ir, Iv, 1r, 1v, 267v, 268r, 268v, 269r, 269v |  |
| Vat. gr. 2124 | 1r, 1v, 192v, 193r, 193v, 194r, 195v |  |
| Vat. gr. 2125 | I |  |
| Vat. gr. 1800 | Ir, Iv, IIr, IIv, 253v, 254r, 254v, 255v, Vv |  |
| Vat. gr. 1801 | Ir, Iv, IIr, IIv, 191r, 191v, IIIv, IVr, IVv |  |
| Urb. gr. 82 | 1v, 2r, 2v, 3r, 109v, 110r, 110v, 111v |  |
| Vat. gr. 1802 | Ir, Iv, 1r, 1v, 326r, 326v, 327r, 327v, IIv |  |
| Vat. gr. 1804 | 1r, 1v, 2r, 2v, 266v, 267r, 267v, 268r, 268v |  |
| Vat. gr. 1805 | Ir, Iv, 1r, 1v, 190v, 191r, 191v, 192r, 192v |  |
| Vat. gr. 1806 | IIr, IIv, 1r, 1v, 95v, 96r, 96v, 97r, 97v |  |
| Vat. gr. 1807 | Ir, Iv, IIr, 85v, 86r, 86v |  |
