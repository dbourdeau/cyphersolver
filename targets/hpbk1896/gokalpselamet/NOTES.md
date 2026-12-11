# gokalpselamet: second pages and a second reader for System B (catalogues 2646, 2577, 2575)

Contributor: gokalpselamet (with Claude Code, Anthropic). Kind: a verification of a reading (where the transcription
agrees and where it does not) and a transcription of a page that the folder does not yet have. No key value and no
reading is changed. Every claim below can be checked on Koç University's public images (CC BY-NC-ND 3.0; linked here,
not committed): `https://libdigitalcollections.ku.edu.tr/iiif/2/HPBK:<page id>/full/full/0/default.jpg`.

## 1. Second pages not in the transcription

Several System B telegrams are two-page items in the Koç catalogue. `impossiblebearclaw/frames.tsv` records the
first page's image for each, and the transcription covers that page only. The second pages also carry cipher.

| item | page 1 (in `frames.tsv`) | page 2 | what page 2 holds | evidence that it is missing |
|---|---|---|---|---|
| HPBK 495 | 493 | **494** | a full printed grid, 17 rows of 8 cells, with the clerk's words and letters | `transcription_v1.txt` has 13 rows of 9 (page 493); codes on 494 such as 122 (ولايت), 245, 456, 474, 478, 661 occur nowhere in its 495 lines |
| HPBK 533 (cat. 2575) | 531 | **532** | a full grid, 18 rows, red numerals with the clerk's letters | 13 rows in the transcription = the 13 rows of 531; page 532 is transcribed here (section 2) |
| HPBK 1761 | 1759 | **1760** | about 20 lines of numerals with the clerk's letters | 28 lines in the transcription = the 28 lines of 1759 |
| HPBK 498 | 496 | **497** | a grid of about 9 rows with letters | `frames.tsv` gives 496 only |
| HPBK 518 | 516 | **517** | about 8 lines of numerals in red and black ink | `frames.tsv` gives 516 only |
| HPBK 524 | 522 | **523** | dense lines above and inside the grid | `frames.tsv` gives 522 only |
| HPBK 536 | 534 | **535** | 2 rows | `frames.tsv` gives 534 only |
| HPBK 623 | 621 | **622** | 1 line above the clear text | `frames.tsv` gives 621 only |
| HPBK 483 (cat. 2577, `../../hpbk1901`) | 481 | **482** | 3 lines of numerals with letters, then the signature | the codes 568 and 674 of its last line occur nowhere in `hpbk1901/transcription_483.txt` |
| HPBK 527 | 525 | **526** | cipher on page 2 (found by Brice Dudout, comment on PR #1773, 10 Dec 2026) | `frames.tsv` gives 525 only |

For 498, 518, 524, 536 and 623 we did not compare the folder's rows with page 1 cell by cell. What they show is that
`frames.tsv` names one image and that page 2 has cipher on it. The word counts in `word_audit.tsv` and the read share
in `../NOTES.md` therefore leave these pages out.

## 2. HPBK 533 page 2 (image 532)

- `cells_533.tsv`: our cell-by-cell transcription of both pages of 533 (front rows F01–F13, back rows B01–B18), with
  the clerk's interlinear letters as we read them. It was made 5–6 Dec 2026 from the Koç image, before we had seen this
  folder. Its header notes refer to our local working files.
- `transcription_533_page2.txt`: the 18 rows of page 2 (158 cells) in this folder's format. The digits are converted to
  this folder's convention by `convert_533.py` (next section). The clerk's letters are given under each row.
- `decode_533_page2.txt`: the unedited output of `impossiblebearclaw/key.tsv` on that page. It is not a reading. It
  gives Ottoman word pieces throughout (`تشويقه`, `قلنديغندن`, `ويرمك اولديغي` …).
- `reading_533_page2.md` (11 Dec 2026): that output split into words, with an English translation and every doubtful
  spot listed. 31 of 47 cipher words read, 16 holes: "decoded, not read".
- **The clerk's letters against the key.** In the single-letter cells the clerk's letter and the key's letter agree in
  106 of 128 cells. That count treats `ى` and `ي` as the same letter, a Unicode difference only. In the other 22 the
  difference is a dot or a stroke: ه for the key's ن (6), ف for ق (5), ن for ك (3), س for ش (2) and singles. We take
  these as doubts in our reading of the clerk's hand, not as evidence against the key.

## 3. Second reader for the 13 front rows

- **Digit convention.** We read the clerk's riq'a sign as ٢ where this folder reads ٣. In 52 of the 53 cells where we wrote a two-digit
  2x, the folder has 3x in the same cell: 22/33 ×12, 27/37 ×10, 29/39 ×9, 26/36 ×8, 25/35 ×6, 28/38 ×5, 24/34 ×2. The one exception is a 29 where the folder has 79 (L05 c4).
  This is the riq'a 2/3 doubt in `../NOTES.md` seen by an independent reader. The shapes are read the same way, and
  only the digit assigned to them differs. `convert_533.py` applies the folder's convention.
- After that conversion, **105 of 115 front cells agree**. The 10 that differ (`python convert_533.py` lists them):

| row, cell | folder | ours | note |
|---|---|---|---|
| L01 c1 | 142 | 557 | the clerk's word over it read by us as `گوز` |
| L02 c1 | 36 | 42 | |
| L03 c2 | 682 | 622? | |
| L03 c5 | 40 | 41 | 40 has a zero, which the table does not use elsewhere |
| L05 c4 | 79 | 39? | |
| L07 c2 | 692 | 694 | both are `لر` in the key, so the cell gives the same suffix either way (corrected 11 Dec 2026; we first wrote that 692 is not in the key) |
| L08 c3 | 288 | 188? | |
| L08 c4 | 245 | 445? | |
| L12 c6 | 206 | 226 | the clerk wrote `خلافت مظاهره` over it |
| L13 c6 | 206 | 224 | the clerk wrote `سلطنتسنه` over it: two different words, so the two cells are unlikely to be one code |

## Method and tools

Transcription and comparison: Claude Code (Anthropic) read the Koç images at native size (2000+ px) and zoomed crops
of them. The comparisons are scripted (`convert_533.py`). As in the rest of this folder, no person has checked the
signs against the images. This adds a second, independent machine reading, not a human one.
