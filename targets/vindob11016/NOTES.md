# PERF 844, the missing upper fragments and the working sheets

**16 December 2026 · [Recovered key and partial reading](SOLUTION.md).** The two parts give matching values for eleven shared signs. The following record preserves the earlier investigation.

**12 December 2026 · Attempted, open.** All three examples printed under no. 844 can now be placed on the same sheet. No continuous decipherment. The important change for a fresh attempt is the extent of the text, including two signs on the first line previously counted as clear Arabic.

## What the library found

[Claudia Szemethy, ÖNB, 30 November 2026, “Eine Geheimschrift?”](https://www.onb.ac.at/mehr/blogs/detail/abertausende-arabische-papyri-auf-dem-weg-ins-digitale-inventar) reports the rediscovery in box 191 of an envelope containing 49 sheets of Karabacek's notes and A.P. 24208–24215. **Szemethy reports the join.** Three pieces inventoried as A.P. 24215 belong above A.P. 11016. The shelfmarks give a concrete route to the rest of the dossier. No claim that 24208–24214 use this system. No ÖNB figure is reproduced in this repository: only links, and a symbol-code transcription made from the drawing.

* [Fig. 7, drawing on left and composite on right](https://www.onb.ac.at/fileadmin/_processed_/7/c/csm_Abb.7_f467606157.jpg). Lines 1–7 are the upper portion. Karabacek marks line 3 with dots. Lines 8–18 correspond to the previous 1–11. Line 19 starts with a cup and a toothed bowl followed by a divider before ذكرت غلام اخي in his copy. Compare the same two shapes at the right edge of the [old image](https://iiif.onb.ac.at/images/REPO/4865249/00000001.jpg/full/full/0/default.jpg) just below the last long cipher line.
* [Fig. 6, working sheets](https://www.onb.ac.at/fileadmin/_processed_/d/9/csm_Abb.6_fc9a349feb.jpg). The upper sheet compares Arabic letters and proposed secret signs. The middle sheet explicitly compares Greek letters with a Coptic secret alphabet. The lower sheet includes trials indexed by line. There are erasures, alternatives and changes of ink. These are historical attempts.
* [Karabacek, Führer (1894), no. 844, p. 226](https://archive.org/details/papyruserzherzog00kara/page/n295/mode/2up). The readings in the first three rows below come from print.

## Sign concordance

| Drawing line | Signs in reading order | Historical proposal | Evidence |
|---|---|---|---|
| 5 | Y U B A K | زروعك [?] | The five signs are visible together on the middle upper piece. Compare the line numbered 5 at lower left of fig. 6, bottom sheet. The old 86-window search could never find this group on the lower portion alone. |
| 8 | Y Q+ X- O T K | زد تلاك [?] | Old line 1. The bar over X and the cross stroke on Q are present in the drawing. |
| 11 | O K O | لكل [?] | Old line 4. Karabacek draws the raised final ring on this line. No need to borrow line 12's first ring to reproduce his reading. |
| 1 | F U | في [?] | Lower right of fig. 6, middle sheet, labelled Z.1. |
| 7 | F U Q K | فيدك [?] | Same corner, Z.7. The second sign matches his line 1 trial. |

The drawing and the proposals share an author. Agreement establishes which shapes he grouped together. It gives no independent confirmation of his Arabic.

## Test of the proposed key

The middle sheet actually pairs α with θ, β with η, γ with ζ, κ with π, λ with ο and υ with χ. These are examples of the reversal within units, tens and hundreds inferred on 7 December. For an independent description of the Greek and Coptic convention see [Milizia, p. 24](https://journal.edizioniets.eu/index.php/ricerche-linguistiche/en/article/download/1453/1290#page=16). The sheet also has gaps and variant trials. In particular the Greek table predicts π for 20, but the identification of the toothed bowl with π remains unproved.

The historical assignments clash if all round cups are one symbol. Fixing U to ر reproduces زروعك on 5 and yields فر and فردك on 1 and 7. Fixing U to ي reproduces في and فيدك but gives زيوعك on 5. This tests consistency of the proposals, irrespective of whether any particular output is a possible word. The dual reading could reflect a missed graphic distinction or revisions to the key. There is no evidence here for selecting a different value at will. On 18–19 even the tempting ليبارك [?] would require switching U from ي to ر *and* passing a divider, assuming H = ب. Excluded from the reading.

## Replay

Run `python3 check_join.py` in this directory. [The transcription](tr/karabacek19.txt) records the **drawing**, right to left, one token per proposed sign. It stops at the transition to Arabic. The script reports 147 positions including 14 marked uncertain, excluding gaps of unknown size. These are counts for this copy only. It searches within each divided stretch and returns line, divider-delimited field and offset, all starting at one. Each of the three printed patterns has one hit both with marks retained and with them removed. The shorter F U trial has two. The check uses no plaintext scorer.

| Code | Shape in the drawing |
|---|---|
| A B C D E | apex on base, tall 6, angular backwards S, hooked horizontal, descending curl |
| F H I J K | crossed triangle, h, oblique stroke, bent angle, toothed bowl |
| O P Q S T | ring, ṣād-like loop and tail, tall stem with right bowl, star, stroked loop |
| U V X Y | round cup, angular cup, cross, fork |
| + - : | added cross stroke, overbar, two dots below |
| ? ... &#124; | uncertain sign (alone or suffix), gap of unknown extent, divider |

A question mark also covers traces by a damaged edge where the number of signs is unclear. A divider within the sweep of a bowl is placed after it. The distinction between U and V is provisional. The 1894 type does not preserve every detail. In particular the exact search for line 8 uses the drawing's marked version of the printed shapes.

## Remaining gaps

The key gives words and phrases on both pieces. Obtain separate photographs of 24215 and the remaining working sheets, especially any versions distinguishing the cup forms and the four cross forms sketched at lower right of fig. 6. Check the unmarked and marked stems on 7 and 8 independently. Resolve the missing line and broken right edge before treating the 19 rows as contiguous text. The [older tests](RESULT.md) remain applicable to their shorter input.

[Whole-drawing substitution and control tests](join_search.md) compare the printed assignments with a free key and omit the three rows with historical cup readings.
