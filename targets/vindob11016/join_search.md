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
