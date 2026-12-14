# lombard1944 — key (double columnar transposition)

The 320-letter body (between the indicator WMDAQ, first and last group, and the identification group SGBEZ) was
transposed twice. Grids are irregular: the columns of the last, short row are the leftmost ones. Ties in a keyword are
numbered left to right. To decrypt, undo K2, then K1 (`decrypt.py`).

## K1, first pass (applied first when enciphering): 29 columns
Keyword: **NATURE COULEURS LE LE COUCHER TOUT** (29 letters). This is the poem key S. Albertelli gives for this message
(*Les services secrets de la France libre*, p. 177), in the form corrected by Thomas on Cipherbrain (comment 9,
14 Jan 2022). It was found here as a permutation by the search, without the keyword as input, and recognised afterwards.

Number of each column (1-based): 14 1 22 25 18 5 2 15 26 11 6 27 19 21 12 7 13 8 3 16 28 4 10 9 20 23 17 29 24

Reading order of the columns (0-based): 1 6 18 21 5 10 15 17 23 22 9 14 16 0 7 19 26 4 12 24 13 2 25 28 3 8 11 20 27

## K2, second pass: 31 columns
Recovered as a permutation; its keyword is **not identified** (probably more words of the same poem: the ranks form at
least 12 increasing runs of 2, 2, 5, 2, 2, 2, 2, 3, 4, 5, 1 and 1 positions, i.e. at least 12 distinct letters).

One candidate wording that fits the order pattern (EST CHATOYANTES MOMENT DU SOLEIL EST, issue #1999) is recorded in NOTES.md; it is a fit, not an identification.

Number of each column (1-based): 5 21 25 3 10 1 26 18 31 2 16 27 6 22 14 19 15 7 17 28 4 30 23 20 12 8 11 13 9 24 29

Reading order of the columns (0-based): 5 9 3 20 0 12 17 25 28 4 26 24 27 14 16 10 18 7 15 23 1 13 22 29 2 6 11 19 30 21 8
