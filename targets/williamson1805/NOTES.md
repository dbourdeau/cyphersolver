# Williamson coded sheet, ca. 1805 (Newberry Ayer MS 1006, Box 10, Folder 794; catalogue 1544)

Status: in progress (attempted 2 Dec 2026, unread; the dictionary is not identified)

Photos: `research/newberry_visit_2026-12-02/1_ayer_ms_1006/b10_f794/` (local only; publication confirmed by the Newberry, December 2026).
Prior art: `research/newberry_visit_2026-12-02/PRIOR_ART_794.md`. Transcription: `ciphertext.txt` (doubtful: 41^43, 155^2, 119^20, "&c").

## System (inferred)
Page^entry in an alphabetical book, about 600 pages if W is near 591, up to 55 entries a page; plus letters a-v, aa, ab, ac
(meaning unknown, names or common words) and clear words. A raised "d" after 307^13, 345^23 and 191^23 looks like a past-tense
ending, and 191^23 also occurs without it. Later pencil marks sit under groups in the last paragraph.
48^2 (7 times) is the most common: perhaps "be", not proved.

## Tried
- 352 scans from archive.org (dictionaries etc., 1740-1815, 520-1000 images), 2 Dec 2026, `tools/scan2.py`, `scan3.py`: for each page
  offset, are common words found at the entry number? Best z 4.29 (Barlow 1772 vol. 1, offset 70, a half alphabet:
  not credible). Planted controls in four dictionaries: z 5.0-6.3. No hit. 75 scans had OCR too poor to test.
- Sheridan 1789/1790/1800, Walker 1791/1797/1806/1810, Entick 1782, Jones 1812, Perry 1788 by hand: no fit; some not ruled out.
- HathiTrust, 2 Dec 2026 (Chrome for search and page text; catalogue API `api/volumes/full/recordnumber/<id>.json` works by curl):
  about 280 catalogue records found, screened by date, language and page count; about a dozen right-sized books probed.
  Ruled out by page text: Perry 1800 (word list ends before p. 591) and 1794 (same), Perry 1788 (shorter). Walker Philadelphia 1803 and New York 1807
  have over 960 pages. Walker London 1809 (hvd.hw22iv, 601 pp) has the right spread of the alphabet (p. 591 = WHIP-WHOLE) and was
  tested in full over page shifts of -2.4 to +2.4: best 15 of 58 codes near an everyday word (about 6 by chance; two counting
  widths and 25 shifts tried), and 24 of its 62 code pages hold no everyday word at all by OCR. Rejected; no reading.
  The others probed (Jones 1804, Barclay, Sheridan 1789 and 1794, Johnson miniature 1806, Johnson 1812, Perry 1805) were
  sampled at a few pages only. Bilingual dictionaries were listed, not tested.
- Third round, 2 Dec 2026: 1,248 more archive.org scans (dictionaries, spelling books, lexicons, 1750-1845, undated, bilingual;
  500-1000 images; `tools/getlist3.py`, `scan4.py`). Best z 5.0 is a Welsh dictionary with a very low hit level (0.81; planted controls 2.4-2.6).
  843 not scorable that way, 25 errors. `scan5.py` (page text, position within 10%) retested 345 English-related ones, from the 352 and the unscorable
  843: planted controls 1.00 hit rate, z 5.5-5.8; best real z 4.27 at hit rate 0.48. No match. High hit rates in encyclopaedias have z below 2.6.
  `scan6.py`: offsets 60-480 over the second-round list for two-part books: no match (best z 4.35, hit rate 0.59); no planted
  control was valid in this range, and 173 were not scorable. Google Books API: daily quota exhausted.
  All tests assume an alphabetical book with page^entry. A match whose scan has poor OCR could still be missed.
- Google Books, 2 Dec 2026 (title feed `www.google.com/books/feeds/volumes` by curl; page text in Chrome, `books?id=..&pg=PA591&output=text`):
  133 queries, about 6,400 titles, 508 dictionaries etc. of 1740-1830, 106 full-view of 500-830 pages or unknown length. One was on
  archive.org (tested: no match). 81 English ones were asked for p. 591: 10 have it. Nine are later Walkers and a Johnson miniature
  1827 (p. 591 is a list of events); the tenth, Sheridan 1800 (0SRnAAAAcAAJ), has only about 14 entries on p. 591, against the code's 55. None
  fits; the other 71 have no page 591 label (shorter, unpaged or failed to load: 7 gave no page list). Walker 1815 also has WHISTLE on p. 591, like 1809.
  The bilingual, French and encyclopaedia titles in the 106, and the 2-volume or no-preview books, were not opened.
- Folder 837 (Cox notes): not online (Newberry finding aid, Digital Collections search, archive.org), checked 2 Dec 2026.
- Word order only (`tools/order.py`): about 3-5 bits of choice per group with OCR-thinned word lists, so many
  readings fit 88 groups. No reading is claimed.

## Remaining gaps
- The whole text: needs the dictionary (no key material found online).

## Escalation
- Newberry Box 11 f. 837 (Cox notes): not seen, physical access.
- NJHS MG 34 box 1 f. 7 ("Cipher created/used by Aaron Burr", 1806): not seen. No digital copy found 2 Dec 2026 (NJHS finding aid
  without scans, web, archive.org titles; ProQuest and other subscription databases not searched inside).
- Burr cipher keys on film, not seen: *The Papers of Aaron Burr, 1756-1836* (27 reels, 1977-78); no online copy found. The printed guide
  (pq-static-content.proquest.com/collateral/media2/documents/Burr.pdf) indexes "Cipher keys: (1801) 4:876, (1806) 6:160,
  (1808-1811) 6:498" (reel:number). 6:160 is also indexed under Wilkinson, "key to ciphers used by"; whether it is the NJHS sheet
  is not known (the guide thanks NJHS; NjHi is its code there). That any of the three fits this sheet is a guess.
  Reel 6 = 1805-May 1812. Nearest copy: University of Chicago, Regenstein, 3rd floor Microforms, microfm E354 c.1, reels 1-12,
  "Available" 2 Dec 2026 (pi.lib.uchicago.edu/1001/cat/bib/213225); visitor and scanning rules not checked.
  Also Rutgers Alexander M-FILM 2826, Maryland, New Orleans, UNB, Albany, Wisconsin-Madison, Princeton, Penn. WorldCat title 25359222
  (Chrome only: bot check): 53 libraries over 3 editions.
- Dictionaries of about 600 pages not scanned on archive.org (Evans; unscanned American printings; HathiTrust bilingual and unpaged books): untried.
