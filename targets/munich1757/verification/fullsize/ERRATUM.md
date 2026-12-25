# Erratum after a new copy from full-size images, 24 December 2026

The first work on these letters used images 900 pixels wide for two pages. The same ten images (13-15, 22-28) were then copied again at 4,703 pixels, twice: copy 1 by the agent who then made the key and who had read the first publication, copy 2 by two other agents who had seen neither. The hashed files of the first work are unchanged. This note says what in them is wrong.

## The copies

- New copies: **1,207 of 1,216 numbers alike (0.993)**, line by line in `AGREEMENT.txt`. First copies: 901 of 1,211 (0.744).
- Of the 901 numbers on which the two first copies *agreed*, **176 (19.5%) are other numbers on the full-size images**. Two blind copies of one small image shared their errors: their agreement was not a proof of the figure.
- Of the 310 on which they differed, copy 1 was right 70 times, copy 2 113 times, neither 127 times.
- These counts align the old and new lines by program (`tools/compare_small.py`, output in `COMPARE-SMALL-IMAGES.txt`); a few places may be matched one number off.

The nine disagreements between the new copies were settled by one agent on enlarged crops (`FIX` in `tools/key.py`): 013L-09 748, 013R-05 1097 (last figure doubtful), 014R-08 717, 024R-09 and 027L-42 496, 027L-44 6?2 (652 or 692), 027R-07 413 (first figure doubtful), 028L-05 278 (doubtful), 025R-21 146 (doubtful). A few other figures are written over and marked `~` in `transcription/`.

## The key that was tested (`../cle-test.tsv`)

Of its 182 values of grade A, B or C, 133 stand, some with another ending or cut, 23 are replaced and 26 belong to numbers that are not on the pages: misread figures. Two causes: the figures, and a clear text that runs ahead of the numbers, so that a word was given to its neighbour. The worst case is **10, given as *et*, grade A: it is *de***, 14 places of 14. Others: 14 *les*, not *ses*; 202 *qui*; 377 *réponse*; 416 *confiance*; 503 *e*; 848 *Roi*; 890 *vous*. Full list in `COMPARE-SMALL-IMAGES.txt`.

## The test

The measure of 24 December (22 of 57 and 21 of 54, 0.386 and 0.389) stands as what it was: the score of that key on copies of small images. **It is not run again**: images 15 and 25 have been opened, and their words now serve the key. The wrong values and figures above are part of why the score was low; how large a part was not measured.

**The new `key.tsv` has no test of its own.** All ten images served to make it. The other pages with numbers seen so far (6, 41, 42) exist here only as small images. `tools/build.py` finds the value in the clear text of the place for 1,174 of 1,216 numbers; that is consistency on the text the key was cut from, not a test.
