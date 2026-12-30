# Ethiopic manuscripts: hidden writing, the open image hosts (29-30 Dec 2026)

Follows `sweep_2026-12-29_ethiopic_deep`, the same day. One session, models claude-opus-5-6 and then claude-opus-5-5.
The aim was to read the Ethiopic books of charms, prayers and notes on every image host open to a script, and to search
the printed literature on Ethiopian secret writing.

One new hidden text, deciphered in part (8 of 9 words): five Amharic remedies in BnF Éthiopien 77, ff. 56r-56v, whose
instructions are spelled out in the names of the Hebrew letters (`targets/ethiopien77`). Two leads (`candidates.json`), one correction to a published
page (d'Abbadie 96), and one printed decipherment found and checked (Bausi 2022).

## Which books

The books were chosen by program from the open Beta maṣāḥǝft data (its GitHub copy). These were picked:

- every record on an open host whose contents name a magic prayer, charm, amulet, *ʾasmāt*, a secret or unknown
  script, or "notes";
- every record naming an unreadable or erased passage.

For each book, the catalogue's folios were mapped to image numbers. Books of 80 images or fewer were fetched whole, along with 13
chosen books. For the rest, the first and last six images were fetched, plus the folios the catalogue names, two
images either side. Images are 1,100 pixels wide. A model reader read them (`reader_brief.md` of the deep sweep, with
two methods added: an invented alphabet of Greek- or Latin-like capitals, and a heading "speech of the scholars" or a
table of letter pairs).

## Read page by page

| Book | Images seen | Hidden writing |
|---|---|---|
| Hamburg, Cod. Orient. 401 (Psalter) | all 329 | none; f. 149v is a leaf of pen trials in many hands; short notes on ff. 66v and 149v not read |
| Hamburg, Cod. Orient. 407 | all 423, scanned by openings | none; f. 191v a list of the hidden names of God |
| Hamburg, Cod. Orient. 411 | all 257 | none; erased passages on ff. 7r, 27v, 66r, 110r, 118v-119v not read |
| Hamburg, Cod. Orient. 412 | all 66 | none; f. 8r gives the names of Christ with their meanings (Arde'et), which do not come out by letter exchange |
| Hamburg, Cod. in scrinio 225 (magic scroll, 1900) | all 8 | none |
| Oxford, Bodleian, MSS. Aeth. f. 4, f. 10, f. 11 (scrolls) | all 16 | none; the "magic signs" of f. 4 are drawings |
| Paris, BnF, d'Abbadie 82 | 148 of 152 | none; the book is a Gospel book, with a short charm on f. 50v |
| Paris, BnF, d'Abbadie 147 | all 72 | none (a glossary, then rhyme lists and recipes) |
| Paris, BnF, d'Abbadie 150 | 19 of 52 | none in the front of the book; the two magic formulas not reached |
| Paris, BnF, d'Abbadie 174 | first and last 6 | leaf ii: a note in European shorthand (below) |
| Paris, BnF, d'Abbadie 194 | all 128 | none |
| Paris, BnF, d'Abbadie 4 | first and last 6 | none; the prayers against a thief and a snake (ff. 159v-160v) are plain |
| Paris, BnF, d'Abbadie 66 B | first and last 6 | covers and blank leaves only |
| Vatican, Borg. et. 24 (scroll) | all 19 | none |
| Vatican, Comb. O 24 | all 72 | none; five lines of red-crayon letters (p. 60), probably writing practice, not read |
| Vatican, Vat. et. 29 | all 65 | none; the note of names on f. 56v is a protection charm |
| Vatican, Vat. et. 40 | all 80 | none read; the traveller's prayer on f. 78r is a list of magic names, its line ends cut off in the scan |
| Vatican, Vat. et. 1, 14, 15, 16, 18, 24, 25, 35, 36, 38 | first and last 6 each | none; Vat. et. 14 f. 186r (an erased magic prayer) is not legible in the black-and-white scan |
| Vatican, Vat. et. 48 | all 70 | none; the additions on ff. 1r-1v and the name list on ff. 61v-62r are *ʾasmāt* |
| Vatican, Vat. et. 64 | all 30 | none; ff. 1v-4r are an Italian-Ge'ez glossary, Italian words in Ethiopic letters |
| Vatican, Vat. et. 66 | all 71 | none; many additions blotted in the microfilm and read only in part |
| Vatican, Vat. et. 8, 9 | ends, and Vat. et. 8 ff. 30v-38r | none; Vat. et. 8 f. 38v (a magic text) is image 43, which was not fetched |
| Vatican, Vat. et. 14, 15, 18, 24, 29, 40, Comb. O 24 (second pass) | the folios the catalogue names, two images either side | none; Vat. et. 15 f. 138va and Vat. et. 24 ff. 166r, 172v-174r are *ʾasmāt* prayers; Vat. et. 18 f. 141r could not be placed for certain (the images there show a calendar) |

About 2,300 images in all, with the second BnF pass and the whole of Éth. 77. Every odd word in a charm was tried by the ten-pair letter exchange and backwards. Everything
found was ordinary *ʾasmāt*, lists of names of God and the angels, which are not hidden text.
A short word inside a full page can be missed at this size. No person who reads Ge'ez has checked any of it.

The Vatican viewer numbers images, not folios, and Gallica labels its pages "NP". So the first pass fetched only the
first and last leaves of the long books, not the folios the catalogue names. A second pass fetched those folios, two
images either side (Vatican rows above; BnF below).

### Second BnF pass

One request every 90 s, 30 Dec 2026: the folios the Beta maṣāḥǝft record names, two images either side, or the last six
images of a book that names none. 127 images of 20 books, read by the same reader:

| Book | Images | Found |
|---|---|---|
| **Éthiopien 77** (*Kidān*, hymns; 17th c. by its hand) | 15, then the whole book (73 views) | **ff. 56r-56v: five Amharic remedies whose instructions are spelled in Hebrew letter names (ዳሌጥ ቆፍ ሳን = ደቁስ, "pound"; ዮድ ሚም ጤት ጤት = ይምጠጥ, "let him suck").** Found on f. 56v in this pass; the three recipes of f. 56r when the whole book was read. Deciphered in part; `targets/ethiopien77` |
| Éthiopien 130 | 6 (last leaves) | f. 183r: two columns of Arabic in Ethiopic letters, in a second hand, probably a magical recipe (*li-l-ʿabd*, *qirṭās*, *wa-yarbuṭū*, *al-bayt* ...). A transliteration, not a cipher; not read in full |
| Éthiopien 13, 48, 50, 58, 160 | 5-14 each | charms against demons with *ʾasmāt* (Éth. 13 f. 1r, 48 f. 31v, 50 f. 3r, 58 ff. 1v-7r, 160 f. 1v); plain |
| Éthiopien 116, 150, 170, 71, 74 | 5-6 each | prayer against hail (116 f. 47v), a grammar treatise (150 f. 75r), numbered medical recipes (170 ff. 2v-7r), liturgical additions; plain |
| Éthiopien 32, 33, 34, 35, 37, 59, 435; d'Abbadie 95 | 2-6 each | bindings, inventories of church goods, an owner's prayer, sketches of saints; Éth. 435 is a healing scroll of the Griaule mission; plain |

Not fetched: Éth. 33 has 3 of its last 6 images (the run was restarted after a server error and skips books it has
begun); one image each of Éth. 58 (view 68) and Éth. 77 (view 58, fetched later with the whole book) failed twice
with 502 and were skipped. Éthiopien 147 (`btv1b100931070`) refuses with 403, as in the deep sweep.

## In print

- **C. Conti Rossini, "Di alcuni scritti etiopici inediti", *Rendiconti della Reale Accademia dei Lincei, Cl. di
  scienze morali*, ser. 6, 3 (1927), pp. 524-528**, section 4, "Il *Nagara liqāwent*, scrittura convenzionale". It
  prints the key on d'Abbadie 96 f. 2r. Our page on that leaf said the rule was first in print in 2017. It is now
  corrected (`targets/abbadie96`). Seen only in Google Books extracts. HathiTrust showed a human check, which was not
  cleared.
- **M. Cohen, *Nouvelles études d'éthiopien méridional* (Paris 1939), "Écritures secrètes"**:
  - cites Conti Rossini 1927 for secret writing by exchanged letters, "d'après mscr. d'Abb. 96 et d'autres sources";
  - cites M. Griaule on Ethiopian arithmomancy (*Journal des africanistes* 4, 1934, pp. 25-31);
  - says that d'Abbadie 235 holds the explanation of a cipher (below).
  Seen only in extracts.
- **A. Bausi, "Ethiopic Colophons: An Update", *COMSt Bulletin* 8/1 (2022) pp. 121-197**
  ([fdr.uni-hamburg.de, record 11530](https://www.fdr.uni-hamburg.de/record/11530)). Its figure shows a colophon from
  Tigray (Beta maṣāḥǝft GT001, Bakāffā's fourth year, about 1726), written in an invented alphabet that the
  text itself calls "Coptic script". Each sign is a consonant, with Ge'ez vowel strokes. Bausi read it all but the
  first word. His key was checked here against the figure. The first sign of that word occurs nowhere else, so the
  word cannot be finished from this text. Solved by Bausi; nothing added, so no target.
- C. Conti Rossini 1904 (d'Abbadie 185, a Galla glossary with letters above the words) was explained by E. Cerulli; it is not a cipher.

## Leads (`candidates.json`)

1. **Paris, BnF, d'Abbadie 235 (Conti Rossini no. 106), ff. 23-24.** Cohen 1939 says the end of the book holds the
   explanation of a cipher writing, and that earlier writers on the book missed it. His extract shows a table of signs and
   numbers and a note that someone sent the alphabet to an owner "known to be fond of curiosities". The book was not found
   online: it has no image link in the Beta maṣāḥǝft data, the BnF manuscripts catalogue gave errors twice, and Gallica's search
   is behind a firewall that stopped Chrome.
2. **Paris, BnF, d'Abbadie 174, leaf ii.** About twenty lines of European shorthand in brown ink, perhaps of the 1840s.
   The facing page begins the Shepherd of Hermas. The names written in longhand among the strokes follow
   the opening Visions in order: Rhoda, Rome, the Tiber, Maximus, Eldad and Modad, Clement. So it is probably a working note or
   draft translation of that text, from d'Abbadie's circle (he published the Ethiopic Hermas in 1860). The system was
   not identified and the note is not transcribed. Shorthand, not a cipher; listed for whoever reads 19th-century French
   shorthand.

## Seen and not read

- Vat. et. 14 f. 186r (erased magic prayer) and Vat. et. 40 f. 78r (traveller's prayer, line ends cut off): the scans are too
  poor; nothing read suggests hidden writing.
- Hamburg Or. 411: several erased or blacked-out passages (ff. 7r, 27v, 66r, 110r, 118v-119v).
- Vat. et. 40, image 3: two bold lines, perhaps European words in Ethiopic letters, beside an Italian note.
- Vat. et. 24 f. 63r and f. 174v: short lists of words, each glossed with ብሂል ("that is"), like the Italian-Ge'ez
  glossary of Vat. et. 64; the glossed words are not identified.
- BnF Éthiopien 77, view 69 (the opening after f. 66r): washed out, not legible on the microfilm image.
- Not fetched: Vat. et. 8 f. 38v (image 43); Vat. et. 118 is not digitised (the viewer gives 404).

## Access

- **Open by script, used:** `iiif.sub.uni-hamburg.de` (1.6 s apart), `iiif.bodleian.ox.ac.uk` (2 s), `digi.vatlib.it`
  (10 s, its robots Crawl-delay), `openapi.bnf.fr` (below), `fdr.uni-hamburg.de` (Bausi's PDF).
- **`openapi.bnf.fr`:** began at one request every 2.5 s. 45 refusals (429) came while another job used the host, and
  the script waited 60 s after each. That was too fast for the project's rule. It was stopped on 29 Dec at 23:30 and
  restarted: an hour's pause, then one request every 90 s, stopping at the next refusal, fetching only the named folios
  (or the last six images) of 21 more books. Its result is above, under "Second BnF pass".
- **Barred by robots.txt or refusing ClaudeBot, not fetched:**
  - `eap.bl.uk`, the Endangered Archives scrolls, including the two catalogued as holding "cryptographic words". Its
    robots.txt, behind a firewall check and read in Chrome, blocks ClaudeBot and other AI crawlers.
  - `figgy.princeton.edu` (all robots).
  - `content.staatsbibliothek-berlin.de` (all robots).
  - `vhmml.org`, where EMIP and EMML are (ClaudeBot).
  - `viewer.cbl.ie`, Chester Beatty (answers 403).
  - `tile.loc.gov` (403).
  - The Beta maṣāḥǝft image host.
- **Unreachable:** Manchester `digitalcollections.manchester.ac.uk` resets the connection in curl and in Chrome.
- **Human check, not cleared:** HathiTrust, for Conti Rossini 1927. Google Books' search pages hit Google's "unusual
  traffic" page in Chrome; its gdata feed by curl gave the extracts.
