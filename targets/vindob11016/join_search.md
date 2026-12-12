# What survives a change of sample on PERF 844?

**12 December 2026. Exploratory, no accepted plaintext.** The new upper lines give enough repetitions for a test of word order on the [whole drawing](tr/karabacek19.txt). The strongest alternative to Karabacek that merits testing against independent material is B T as the Arabic article ال [?]. Here B is the tall 6 and T the stroked loop. Karabacek's proposals would make this pair وا. The two assignments diverge even before reaching the disputed cup.

## Replay and scope

From this folder run `PYTHONPATH=../.. python3 join_search.py` with NumPy and g++ installed. This uses the project's ar-mamluk Arabic model, a later proxy (14th century). The first run can fetch its corpora. The Python script compiles [the search](join_search.cpp) in a temporary folder, supplies four-gram log probabilities and prints each winning trial and the five best restarts' sign assignments. Outputs are **diagnostic guesses throughout**, including the unmarked Arabic strings printed by the script. The last block prints the assignments in B T D O K E order and the excluded row. Numbers below use Python 3.12 and g++ 13.3 with libstdc++. Other standard libraries may shuffle differently.

Each fit tries 32 restarts of 25,000 proposed pair swaps of a one-to-one key including unused letters, seed 2832. Only the divider is fixed as space in the free search. The score sums 120 log probabilities of the fourth character given three preceding ones. No padding or crossing lines, ellipses or bare question marks. A qualified token like E? takes its proposed identity. The pooled version collapses bars, cross strokes and dots. The separate version preserves them. Both distinguish the angular V from U. The drawing's continuous groups might contain several words, so this segmentation is a strong assumption.

## Controls

The synthetic Arabic letter in the script is an invented formulaic text cut at 147 letters, enciphered by replacing each letter with a unique numeric label. The best free result recovered all 147. Splitting at the drawing's line lengths, keeping the control's own word breaks and obscuring seven letters in the positions of the bare question marks gave 138/140. This easier text has intact word divisions, no misidentified signs and no spelling ambiguity. It measures feasibility on simple substitution.

For the pooled free search, the drawing scored −282.083 in reading order and −326.965 reversing each row. Each pseudo-document below was separately refitted with the same search budget.

| Randomization | Scores at least as high as the drawing |
|---|---|
| Permute signs inside each line with divisions and damage fixed | 0/99 |
| Permute only interior signs inside each intact stretch between divisions, gaps or line ends, keeping first and last fixed | 0/99 |

This is evidence of internal order under this particular model. A repeated prefix or suffix also has order. The test cannot establish Arabic, a unique key or any individual word. These are exploratory comparisons chosen after inspecting candidates.

## What to test next

For each of the 18 nonempty rows, omit that row and fit the remaining rows from scratch with pooled marks. The best keys gave these assignments.

| Sign | Value to investigate | Runs agreeing |
|---|---|---|
| B | ا [?] | 18/18 |
| T | ل [?] | 18/18 |
| O | و [?] | 18/18 |
| K | ه [?] | 18/18 |
| D | ي [?] | 17/18 |
| E | م [?] | 9/18 |

These fits share almost all their data. There is no independent key verification. For example, omitting row 16 still gives اليه [?] for B T D K there, but omitting row 11 gives اليوف for B T D O E. The tempting اليوم [?] in the full fit fails that check. O K O on 11 would be وهو [?] instead of Karabacek's لكل [?]. Many other groups are incoherent. In particular the candidate mapping needs independent checks of whether the 6-shaped signs at the start of 2, 10, 11 and the second group on 16 really are interchangeable.

## Cup check

Fixing A B K O T Y to ع و ك ل ا ز respectively and leaving the cup free gives ر in all five best restarts for both mark treatments. Adding the printed د and ت assignments for Q+ and X- gives the same outcome. These constraints virtually supply the surrounding letters of زروعك on 5. Omit all three lines with historical cup readings (1, 5 and 7) and refit with all eight constraints. Of the five highest restarts, two give ي and three ر with marks pooled. Two give ن and three ر with marks separate. The free fit also varies. No stable resolution of the cup from the other lines.

The photo in [ÖNB fig. 7](https://www.onb.ac.at/fileadmin/_processed_/7/c/csm_Abb.7_f467606157.jpg) shows a dark round cup on 5 between the fork and the tall 6. On 1 and 7 the right limb next to the crossed triangle is much fainter. Those two occurrences do not support a reliable subdivision by eye at this resolution.

## Do the five pairs predict the Arabic article?

The single-row omissions leave at least four copies of the pair in training. Here we hide **all five** on rows 1, 2, 10, 11 and 16, leaving the rest of the text in place. Any four-gram touching a hidden position is discarded. In a second check we remove those five rows altogether. These comparisons use the same solver with pooled marks. Run both from this directory.

```
PYTHONPATH=../.. python3 join_search.py --loops ar-jahiz
PYTHONPATH=../.. python3 join_search.py --loops ar-mamluk
```

The first command uses [al-Jahiz, Rasail, OpenITI Hindawi selection](https://github.com/OpenITI/0275AH/blob/bcd338b0a4d98cfda90ff189320ddc4142e0f992/data/0255Jahiz/0255Jahiz.Rasail/0255Jahiz.Rasail.Hindawi047090584-ara1), a ninth-century literary comparison containing some modern editorial matter. It recovered 146/147 on the clean free control and 134/140 on the split one. Both models see the same damaged text, use the same space convention and share a search algorithm.

### Manuscript variants

Compare [A.P. 11016](https://iiif.onb.ac.at/images/REPO/4865249/00000001.jpg/full/full/0/default.jpg) with [reader 9's earlier shape descriptions](tr/reader9_ap1255.md). Coordinates below refer to the 636-pixel-wide image.

* **drawing** uses the pooled drawing throughout.
* **narrow** assigns G to three thick stems with a slit at the foot. In reading order these start the final groups on rows 12, 16 and 17 (old lines 5, 9 and 10, x = 160–222, 263–322 and 252–300). The fit now requires G and B to differ. This is a sensitivity test. They could be variant forms of one sign.
* **reader9** changes only the last group on row 17. The drawing has B I? X B V U B. The earlier manuscript reading allows B O X B N K, with N a comb, the second B faint and the final K uncertain. The pointed ring at x = 223–247 and the traces at x = 95–165 are particularly consequential. This changes the number of scored four-grams from 120 to 119.
* **reader9-narrow** combines the two changes. The same five positions are masked even when the row 16 pair is now G T.

### Output of the best fit

These are **trial assignments to B T**, not readings of the papyrus. In narrow runs they apply to only four of the five positions. The script prints assignments in B T D O K E G order for each omission.

| Model | Input | Full | Five pairs masked | Five rows removed |
|---|---|---|---|---|
| ar-jahiz | drawing | ال | ان | ان |
| ar-jahiz | narrow | ال | ال | ال |
| ar-jahiz | reader9 | ال | ال | ال |
| ar-jahiz | reader9-narrow | ال | ال | نم |
| ar-mamluk | drawing | ال | ان | ير |
| ar-mamluk | narrow | ال | ال | نم |
| ar-mamluk | reader9 | ال | نه | نم |
| ar-mamluk | reader9-narrow | ال | نه | نم |

On the drawing alone both models prefer ان after masking, and disagree after the larger deletion. The article remains conjectural. Removing so much context can also destabilize the solver. No alternative pair is established by this test.

In all eight fits withholding row 11 alone, O K O gives وهو [?], while the preceding group never gives اليوم. Withholding row 17 alone gives علي [?] for F T D in all eight fits. The latter spelling admits more than one interpretation. Withholding row 16 alone gives اليه [?] in the four runs pooling the loop shapes, but فليه, حليه or صليه in the four splitting them. The initial letter of that group therefore depends on a disputed shape. There is no continuous reading to select any of these trials. All comparisons are exploratory and the eight fits overlap.
