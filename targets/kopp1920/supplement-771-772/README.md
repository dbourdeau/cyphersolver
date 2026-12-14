# Kopp to Chicherin, 17 December 1920 — dispatches 771 and 772

Both provisional column orders **missed the preset +0.35 Russian language-score threshold**. They give related fragments of what appears to be a list of Polish army field-post numbers and units. The end of one reception of 771 reads `PRODSLED`, and the first reception of 772 opens `PRODNOMERA`. The number after that opening is damaged. [771 reading](771.md) · [772 reading](772.md)

## Witnesses

Polish radio intercept staff preserved these copies in the Central Military Archive of the Military Historical Bureau, Warsaw, Supreme Command of the Polish Army, Second Division, I.301.8.660, part 6. The catalogue already identifies both pairs. Page numbers below refer to the facsimile PDF. The SHA-256 of the PDF used for the transcriptions is `ecd0d3e8de56803ce81726cc1f33c0c6b3337c6bfea0dc3cee4206abcb444c6d`.

| Dispatch | Reception | Facsimile pages and folios | Literal tape | Written positions |
| --- | --- | --- | --- | ---: |
| [771, catalogue 6816](https://cyphersolver.com/solve/6816.html) | 5304 | [87](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=87), [88](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=88), [89](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=89), ff. 787–789 | [5304](data/771-5304-literal.txt) | 887 |
| 771 | 5288 | [93](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=93), [94](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=94), [95](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=95), ff. 793–795 | [5288](data/771-5288-literal.txt) | 884 |
| [772, catalogue 6817](https://cyphersolver.com/solve/6817.html) | First reception, Berlin 246 W71 | [89](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=89), [90](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=90), ff. 789–790 | [First reception](data/772-cipher.txt) | 264 |
| 772 | 5289 | [95](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=95), [96](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=96), ff. 795–796 | [5289](data/772-5289-literal.txt) | 219 |

The dispatches are from Viktor Kopp in Berlin to Georgy Chicherin in Moscow. The radio headers and trailers are clear service matter outside the tapes. For 771, separate GPT-6.2 Sol (high) readers transcribed the two receptions blind. A further GPT-6.2 Sol (high) pass checked selected discrepancies against the images. For 772, one GPT-6.2 Sol (high) reader transcribed and froze each reception before alignment. Further GPT-6.2 Sol (high) passes examined the unequal-width groups and reimplemented the fixed-order check. The dated archive copies are ciphertext. No contemporary clear copy was located in the material examined.

## Conditional reconstruction

The key files give the zero-based rank of each column in its original left-to-right position. Fill columns in increasing rank from top to bottom, then read across the rows. In an incomplete last row, the extra cells belong to the leftmost columns. The exact cipher tapes and projections keep question marks as positions. The edited Russian and English readings are separate and infer punctuation, spacing and expansions.

**771.** The last three service digits in `06888` motivated testing 888 positions. The group collation gives a shared 889-cell frame. Two short groups each receive one cell. Both copies show six signs at frame positions 591–596, and all six possible one-cell deletions were tested. Deleting position 596 gives the best scoring 888-cell grid. The six-sign group is visible, while deletion of any sign is an inference from fit. On this frame the copy-only 5288 projection contains 860 visible letters, and the agreement projection contains 647. Fresh width-27 fits using those two tapes reproduced the order. The frame was shared across checks. The checker wrote the layout plan before seeing the candidate order, but a lookup error exposed the order before the successful input hash. [Rank](data/771.key) · [Assembled input](data/771-cipher.txt) · [Exact projection](data/771-decryption.txt) · [Layout plan](data/771-test-plan.md)

**772.** The first reception has 264 positions. The second has 219 with a break around a radio note and a different ending. The aligned second-only tape leaves 60 marks open and carries 204 letters from the second reception alone. Applying the 771 rank to the 772 tapes failed. A different width-24 order was found using a model adapted to the 771 projections. A retrospective refit using the baseline corpus plus three unedited 771 projections, without the editorial restorations or supplementary vocabulary, recovered the same order on the first and conservative tapes. The generic model fit did not recover that order. [Rank](data/772.key) · [First reception input](data/772-cipher.txt) · [Exact projection](data/772-decryption.txt) · [Check plan](data/772-test-plan.md) · [Refit plan](data/772-refit-plan.md)

## Scores and controls

| Dispatch and tape | Observed score | Best shuffled rank | Best shuffled letters |
| --- | ---: | ---: | ---: |
| 771, best 5304-priority layout, with controls maximized over all 44 tapes | +0.327442 | −0.255604 | −0.295141 |
| 771, 5288-only blind letters on that same layout | +0.062302 | −0.560492 | −0.598853 |
| 771, literal 5304 at 887 positions | −0.440700 | −0.694561 | −0.682397 |
| 771, literal 5288 at 884 positions | −0.783308 | −0.613731 | −0.658831 |
| 772, first reception at 264 positions | +0.153664 | −0.468851 | −0.466987 |
| 772, 5289 alone on the 264-position frame | +0.189847 | −0.207004 | −0.279506 |
| 772, literal 5289 at 219 positions | −0.819482 | −0.524562 | −0.429017 |

Each comparison uses 999 order shuffles and 999 letter shuffles at unchanged mask positions. The 771 family controls select a best layout at every draw. The 51 previously available orders missed on all 44 variants of 771 and all six then-available variants of 772. Both literal lengths of 771 and the 219-position literal 772 copy produced no connected reading. The fits, layout choices and repeated receptions make these fixed-order checks conditional. The score separation measures these comparisons, and the overlapping fragments provide the evidence for the readings. No independent holdout was run. [771 controls](data/771-controls.tsv) · [771 second reception](data/771-second-controls.tsv) · [771 family maxima](data/771-control-families.tsv) · [771 older orders](data/771-prior-orders.tsv) · [772 controls](data/772-controls.tsv) · [772 older orders](data/772-prior-orders.tsv) · [Failed 771 transfer](data/772-transfer-771.tsv)

## Replay

Run `python3 -IB replay.py` in this directory. It uses only the Python standard library. It verifies the hashes, rebuilds the selected tapes from the two-copy alignment and compares the exact projections against the recorded letters. It also checks the archived shuffle summaries against their per-draw records and verifies the recorded refit comparisons. The default run uses the archived score records. With the original baseline weights, `python3 -IB replay.py --model PATH` also regenerates the 772 fixed-order and shuffle scores and the 771 observed scores. The 771 shuffled scores come from the recorded NumPy runs. The SHA-256 for those little-endian float32 weights is `652fda4e9fc7105b1afcfc4b7ab52ef19d8b476171c51a4e52efc3ed791bcb0c`.

Daniel Bourdeau's catalogue identifies the two dispatches. The analysis draws on tttzqw and collaborators' Stomoniakov columnar solver and Russian corpus, and Craig Vander Galien and collaborators' Kopp and ROSSIA work. Andrew Beling's research team fitted the orders and collated the receptions. The earlier surveys and project searches did not locate an exact reading of either dispatch. [Stomoniakov study](../../stomoniakov1921/NOTES.md) · [ROSSIA study](../../rossia1920/NOTES.md)
