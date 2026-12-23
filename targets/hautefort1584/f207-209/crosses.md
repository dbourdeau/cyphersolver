# When is a cross a four?

The [early inventory](GLYPHS-hand2.md) distinguished three possible values for a cross by context. The [early rows](transcription_fable.txt) have 34 such labels. Align them with the revised sign rows, counting dividers. On 207r.24 the restored r in *plusieurs* shifts position 21 to 22. These are all the matches.

| Earlier label | Revised + (g) | Revised 4 (a) |
|---|---:|---:|
| + | 16 | 3 |
| +e | 5 | 6 |
| +m | 2 | 2 |

The simplest comparison is on a page outside those four. On [207v.2](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f216.item) positions 22–23 give *ag* in *compagnie*. The 4 has a short diagonal on its left. The cross has a longer arm. On 207v.12 the order reverses in *grande* with an intervening r. On 209v.8–9 the same word stem crosses the page's last line break, *gr | and*. The four there is broad but has the diagonal. All 29 + tokens in the new six-page transcription give g with the existing key. The two context labels can be retired for this edition. This does not settle the separate short diamonds in *[?bagues]* or *[?grandeur]*.

## What the replay checks

The script compares literal output with each decryption.tsv and joined prose with each reading file. These are separate checks. The key does not generate every letter of the edited prose. For example, on 207r.12 the proposed output has *sapele* for *s’apelle* and *seigneuu* for *seigneur*. On 207v.9 it gives *plusieus* for *plusieurs*. The first is a doubled consonant in the edition. The last two require changing or supplying an r. They count as intelligible words in the edition. For the low bar and two long descenders on 207r, see [Beck’s amendments and the new comparison](../f207r/README.md#two-returns-on-the-first-page).

## Image check

Run `python targets/hautefort1584/f207-209/check_crosses.py` for the complete position list, all six literal replays, both joins and the word count. For the image comparison supply a folder containing 215.jpg through 218.jpg. Download each view by replacing 215 in [this half-size IIIF request](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f215/full/pct:50/0/default.jpg). With Pillow, NumPy and OpenCV the script writes crosses.png there. Read the middle sign in each cell. Source gallica.bnf.fr / Bibliothèque nationale de France, Français 15568.

For each hand-picked centre take an 80 × 84 pixel window. Use the nearest connected ink component larger than 35 pixels. Count it as a cross if its bounding box is at least four fifths as wide as tall. I chose the cutoff after comparing these signs. The table measures agreement with the edited rows on this scan. It is not a blind test of the key.

| Grey values below | Original 34 | Six other crosses and six comparison fours |
|---|---:|---:|
| 140 | 32 | 11 |
| 150 | 32 | 11 |
| 160 | 33 | 11 |
| 170 | 32 | 9 |

An exclamation mark in the output flags disagreement. At every setting width misclassifies the four by the stamp at 207r.24.1 and the four at 209v.9.1. At 208r.2 the four at position 6 and the cross at 19 are both sensitive to the cutoff. Two further fours on 207v fail at 170. Examine the diagonal before assigning a value. The readings remain those of the collated edition, including the uncertainty on *acompaigné*.
