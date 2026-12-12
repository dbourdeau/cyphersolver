# The "Διοικητικόν 1925" key of the Greek Ministry of the Interior code

## What the code is
- A dictionary code of the Greek Ministry of the Interior, used in 1928-1929 between the Governors-General (Crete,
  Epirus, Thrace), prefects and the Prime Minister's office. Every telegram opens with the key's name in clear,
  "Διοικητικόν 1925 στοπ" (written "Δ 1925" in one Epirus telegram); code groups are mixed with words in clear.
- A group is four digits: page label (two digits) and printed row (two digits). An optional fifth digit marks the form
  of the word. 6 goes with genitive singular forms (ἐνάρξεως 0486|6, χειμῶνος 4074|6, ἄρσεως 5881|6) and 8 with
  accusative singular forms (ἔναρξιν 0486|8, δυσχέρειαν 0823|8, ἐπέμβασιν 0180|8). The plural values are not settled:
  δικαίων 4978|4 and παραπόνων 9293|4, but δραχμῶν is glossed over 0937|1, 0937|3 and 0937|4, and αἰχμαλώτων (3705|3)
  and ἐνδείξεων (0481|3) carry 3.
- The same scheme, with three-digit page numbers and a sixth digit, is described in the Ministry's typed instructions for
  the later keys "Διοικητικόν 194x" (Venizelos archive item 95424, Kerameianidis papers, Benaki 718.09.232).

## The dictionary
- The book is the Ministry of the Interior's *Ελληνικόν Κρυπτογραφικόν Λεξικόν*. The only copy seen is the 1937 printing
  (Athens, National Printing Office), copy no. 68, keyed in manuscript "Διοικητικόν 1946β" (Venizelos archive item 95422,
  Benaki 718.09.231); the archive shows the front matter and printed pages 1-35 (Α to the start of Ζ) only. Item 107438
  (12 May 1947) is the covering letter that sent this copy to Sophocles Venizelos.
- Every page carries the same printed row numbers in a fixed, scrambled order (`key/row_order.tsv`): left column 94-90,
  69-60, 49-40, 19-10, 09-00, 99-95; right column 34-30, 29-20, 89-80, 59-50, 79-70, 39-35.
- The 1925 key fits this book in an earlier edition: the same alphabetical word list and the same row order, with page
  breaks shifted by 0 to 11 entries against the 1937 printing (`key/anchors_build.tsv`). The earlier edition itself has
  not been found.

## The page labels of the 1925 key (what was recovered)
Labels fall by one for each page of the book, in runs (anchors from the build telegrams; pages of the 1937 printing):

| Labels | Page | Anchors (group = word, 1937 page and row) |
|---|---|---|
| 29-39 | 40 − label (pp. 1-11) | 3865 ἀδελφός p2 r65; 3533 ἀνά p5 r33 |
| 49-58 | 70 − label (pp. 12-21) | 5881 ἄρσις p12; 5156 διά p19 r84; 4978 δίκαιος p21 r58 |
| 00-09 | 31 − label (pp. 22-31) | 0823 δυσχέρεια p23 r33; 0604 εἷς p25 r12; 0689 ἕκαστος p25 r27; 0681 ἑκατόν p25 r20; 0486 ἔναρξις p27 r22; 0180 ἐπέμβασις p30 r86 |

Labels outside these runs (10-28, 40-48, 59-99, among them the frequent 72xx and 73xx groups) are not placed: they
fall on pages after 35, which are not online, or on runs no anchor has fixed.

## How to decode a group
1. Split the first four digits into label and row; keep a fifth digit as the case/gender digit.
2. If the label is in a run above, the page of the 1937 printing is 40, 70 or 31 minus the label.
3. Find the row's index in the row order (0-99). The word stands in the 1937 printing between index −14 and +8 of that
   index on that page (23 entries), because the page breaks of the two editions differ by up to about a dozen entries.
   The decode files (`decode/*.tsv`) give the label, row, index, page and window for every group; they do not give a
   word, because the 1937 dictionary is not transcribed here.

## Where the evidence comes from
- Words for the build anchors: the clerks' interlinear pencil glosses (contemporary readings) on telegrams
  b173-104-06, b173-104-24 page 1 and b173-105-60, and the written decipherment of b173-104-18 (Benaki 173.104.19,
  Venizelos item 23160). Positions in the book: the page images of the 1937 printing.
- The runs and the row order are ours (structure read from the anchors and the printed book).
- The held-out test (`verification/`) checks the structure on telegrams not used to build it.
