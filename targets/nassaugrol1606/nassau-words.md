# Testing the Grol readings against printed correspondence

## The extra letter before h

In B08, sample 35 gives `gelege{dnx}{akt}hei{akt}`. Two other
letters by Wilhelm Ludwig attest **gelegentheit** with t between n
and h. This spelling fits all twelve cells, including the bare
lower-right corner for i at 11. In context I read *bey dieser
[?betrangten] [?gelegentheit]* as “in these difficult circumstances”.

- [To his father, 13 March 1584, letter MCLII, pp. 338–339](https://www.dbnl.org/tekst/groe009arch08_01/groe009arch08_01_0127.php).
  The edition prints *gelegenheitt* on p. 338 and *gelegentheit*
  at the top of p. 339. Both have twelve letters. Only the second
  puts the extra t in the right place.
- [To Dr Andreas, 29 October 1602, letter CCLXXXI, pp. 165–167](https://archive.org/details/archivesoucorres02groe/page/165/mode/2up).
  The heading continues the author of CCLXXX with *Le même*.
  [Page 166](https://archive.org/download/archivesoucorres02groe/archivesoucorres02groe.pdf#page=336)
  has *gegenwertige gelegentheit* in a reference to the recipient's
  present circumstances. Here *gegenwertige* is an adjective. The
  proposed noun *gegenwert* in B08 stands separately after *meine*.
- [To his brothers, 30 May 1607, letter CCCXLVI, p. 384](https://archive.org/download/archivesoucorres02groe/archivesoucorres02groe.pdf#page=554).
  The second line of text has *gelegentheyt*. This supports t in
  position 8 but uses y at 11, which would require a box.

| Spelling | Conflicts with sample 35, counting from 1 | Occurrences in the second-series volume II OCR |
| --- | --- | ---: |
| gelegentheit | none | 1 |
| gelegenheitt | 8, 9, 10, 11 | 2 |
| gelegentheyt | 11 | 1 |
| gelegenkheit | none | 0 |

These are printed readings, with two letters predating Grol. They
favor t over k at 8. The point counts in the manuscript remain open.
The [earlier corpus test](frame04-reading.md#checking-the-four-b08-groups)
covers other texts and still has no hit for sample 35.

## Adjacent words

The volume also helps distinguish two readings of sample 36. Taken
alone it matches French *flatte* three times and German *platte* once
in the OCR. Only *platte* occurs immediately before a match for 37.
In [letter CCCXV, 22 May 1604, p. 281](https://archive.org/download/archivesoucorres02groe/archivesoucorres02groe.pdf#page=451)
Wilhelm Ludwig writes *das platte landt*. This supports “the countryside”
in B10. The same page has *muglich*, consistent with B03 sample 33
when the grid uses v for u.

The postscript P05 pair 64 and 63 also has one exact consecutive match.
[Letter CCLXXXIX, p. 176](https://archive.org/download/archivesoucorres02groe/archivesoucorres02groe.pdf#page=346)
prints *alhie angelangt* about a student. The edition attributes this
letter to Teccher. It shows the shorter adverb in the same construction
as Wilhelm Ludwig's *alhier angelangt* on p. 384. The student has no
known connection to Grol. The subject on P05 remains open.

The pairs 1–2 and 34–35 have no consecutive match. Even the securely
read *meine reise* fails this test. Individual hits likewise need
context. Sample 77 admits *knien* but the surrounding words in P08
give no reason to adopt it.

## Reproduction

Download the [plain OCR of Groen van Prinsterer, second series II](https://archive.org/download/archivesoucorres02groe/archivesoucorres02groe_djvu.txt)
and run `python nassau_words.py /path/to/archivesoucorres02groe_djvu.txt`.
The script verifies the file hash, lowercases the text and separates
runs of letters at punctuation, whitespace and digits. It retains
accents and leaves words divided at line breaks apart. It maps u to v
when testing the grid and keeps i and y distinct. It tests samples
with at least five cells and a known outline at each position, then
four selected pairs in manuscript order. Counts include every language,
editorial matter and OCR errors. The direct links above allow a check
against the print. The 1584 letter is in a different volume and is
excluded from the counts.
