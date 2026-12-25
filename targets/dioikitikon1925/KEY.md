# The "Διοικητικόν 1925" key of the Greek Ministry of the Interior code

## What the code is
- A dictionary code of the Greek Ministry of the Interior, used in 1928-1929 between the Governors-General (Crete,
  Epirus, Thrace), prefects and the Prime Minister's office. Most telegrams open with the key's name in clear,
  "Διοικητικόν 1925 στοπ" (written "Δ 1925" in one Epirus telegram; 173.103.41 and .46 do not name it); code groups are mixed with words in clear.
- A group is four digits: page label (two digits) and printed row (two digits). A fifth digit gives the form of the
  word: 5 nominative, 6 genitive, 7 dative, 8 accusative singular; 4 nominative, 3 genitive, 1 accusative plural; 9
  feminine, 0 neuter, for adjectives. 2 (dative plural) follows only by elimination. One pair does not fit: δικαίων παραπόνων is sent as 4978|4 9293|4.
- An entry of the book may hold several words (εὐχερής, εὐχέρεια, εὐχερῶς). The group after it says which: 7355 the first,
  7354 the second, 7353 the third.
- For verbs a separate group gives voice, mood, tense, person or the kind of participle: 7306 κάμῃ, 7206 δεχθῇ, 7313 μετέσχον.
  These signs are a printed table in the same row order as the words: 73 is active, 72 middle and passive, and one step down
  the row order is the next person or gender (7317 I, 7316 he or she, 7315 we, 7313 they, all aorist). So a sign not yet seen can
  be worked out. 7255 joins a group to the next, 7284 is a full stop. All signs seen: `key/forms.tsv`.
- Three-digit groups are proper names: 783 Κρητικός, 792 Ἰωάννινα, 633 Πρέβεζα, 309 Ἀλβανία, 703 Κέρκυρα and five more in `key/entries.tsv`.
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
  breaks shifted by −7 to +12 entries against the 1937 printing. The shift moves slowly down each page: of 171 pairs
  of neighbouring entries on a page, 167 differ by at most 2. So near a known entry a new group gives one word or two or three
  neighbours, not a window of 23. The earlier edition itself has not been found.
- `key/entries.tsv` has the 466 entries fixed by the seventeen telegrams, 207 of them placed in the 1937 printing.

## The page labels of the 1925 key (what was recovered)
Labels fall by one for each page of the book, in runs (anchors from the build telegrams; pages of the 1937 printing):

| Labels | Page | Examples (group = word, 1937 page and row) |
|---|---|---|
| 30-39 | 40 − label (pp. 1-10) | 3806 ἀδικαιολόγητος p2 r06; 3533 ἀνά p5 r33; 3439 ἀναφέρω p6 r39 |
| 49-59 | 70 − label (pp. 11-21) | 5948 ἀπολύτως p11 r46; 5156 διά p19 r84; 4978 δίκαιος p21 r58 |
| 00-09 | 31 − label (pp. 22-31) | 0823 δυσφορία p23 r34; 0604 εἰς p25 r12; 0486 ἔναρξις p27 r22; 0180 ἐπέμβασις p30 r86 |
| 17-19 | 51 − label (pp. 32-34) | 1972 ἔργον p32 r77; 1728 εὐχερής p34 r34 |
| 15, 16 | p. 35 and the next page, see below | 1555 and 1655 ἤδη p35 r81 |

**Labels 15 and 16 change places from telegram to telegram.** In some 16 is page 35 (ζα to ἡμ-) and 15 the next page (ἡμέτερος
to θι); in others the reverse. Within one telegram the use never varies: all four telegrams that have both labels keep them apart.

| 16 = p. 35, 15 = next page | 15 = p. 35, 16 = next page |
|---|---|
| 173.103.12, .34, .46; 173.104.18, .24 | 173.103.10, .38, .39, .40, .41, .48; 173.105.60 |

It goes neither by office nor by date: Ioannina and Chania appear in both columns. It misled the receiving clerks in at least three telegrams, all with
16 = p. 35: they wrote ζο at 15609 (173.103.12), θυ at 1655 and θρο at 1656 (173.104.18), and θο or θα at 1683 (173.103.34). Each time that is a
syllable of the other page, so their own copy probably had 15 = p. 35. This supports the exchange from outside our key. We do not know the reason; two printings of the key would explain it.

After page 35 the book cannot be seen, but the order of the labels can: 14-11, 70-61, 99-77, 29-21, 48-40, then 10, 20, 60.
Put in that order, the 248 entries known only from the clerks' words run from ἡμέτερος to ὡς in alphabetical order with eight
exceptions in 247 steps, all between close neighbours except 6778 (Μα, for 6478; the clerk queried it). Syllables stand at the
head of their letter. `decode.py` runs this test. It is a test of consistency: the words had been read before it was run.

## How to decode a group
1. Split the first four digits into label and row; keep a fifth digit as the case/gender digit.
2. If the label is in a run above, the page of the 1937 printing is 40, 70, 31 or 51 minus the label. For 15 and 16 try both ways and keep one way for the whole telegram.
3. Find the row's index in the row order (0-99) and take off the offset of the nearest known entry on the same page
   (`key/entries.tsv`). The word stands there in the 1937 printing, within an entry or two.
4. Apply the fifth digit and the form sign that follows.

`decode.py` does this for all seventeen telegrams.

## The next key, "Διοικητικόν 1930"
Five glossed telegrams of 1932-1933 are in it. It has the same dictionary and the same rows, with new page labels. Whether it is the same printing cannot be shown. Tested with the pass mark written first, on words whose group is known in
both keys (`verification/key1930/`, `python3 score.py`):

| Material | Words on the same row | Best of 100,000 shuffles |
|---|---|---|
| 173.112.46 and 173.113.80 | 8 of 8 | 8 (once) |
| 173.113.149 page 1, .74, .91 | 18 of 20 | 8 |
| 173.113.149 page 2, fetched later | 8 of 9 | 7 |

The order of plan, copy and result rests on file times and hashes on our own machine; no outside time stamp was taken. One of the three misses is no real one: 4493 stands over the phrase καθ' ἡμέραν,
and ἡμέρας in the same telegram is 44948, row 94 as in 1925.

Syllables were scored apart: 15 of 17, and 6 of 6 on the later page. The form signs are the same too, with 85 for 73 and 86 for 72 (8506 = 7306). Labels fixed so far, 1925 → 1930: 39 → 90, 35 → 94, 34 → 95, 31 → 98, 30 → 99;
59 → 70, 56 → 73, 53 → 76, 52 → 77, 51 → 78; 09 → 51, 06 → 54, 05 → 30, 02 → 33; 20 → 56, 42 → 07, 44 → 05, 47 → 02; 62 → 28, 66 → 24, 68 → 22, 69 → 21; 80 → 19, 81 → 18; 94 → 65, 98 → 36, 99 → 35. In 1930 page 35 is 45; 15 and 16 do not both occur for it.
μετά (173.113.149) was copied as 2502 for the test and scored so. It is 2802: the second digit is made like the 8 of 1832 on the same page, and label 28 also has μέρος (2843) and μεσονύκτιον (2807), its
neighbours in the alphabet, while 25 has λαϊκός. The row is the same, so no score changes; the frozen copy is left as it was.

## Where the evidence comes from
- Words for the build anchors: the clerks' interlinear pencil glosses (contemporary readings) on telegrams
  b173-104-06, b173-104-24 page 1 and b173-105-60, and the written decipherment of b173-104-18 (Benaki 173.104.19,
  Venizelos item 23160). Positions in the book: the page images of the 1937 printing.
- The runs, the row order, the offsets and the form signs are ours (read from the glosses and the printed book).
- `key/anchors_build.tsv`, `align_…` and `codebook_glosses_build.tsv` are the working files of 12 December, kept as the record of
  what the held-out test was built on. Their errors are listed in their first lines; use `key/entries.tsv`.
- The held-out test (`verification/`) checks the structure on telegrams not used to build it.
