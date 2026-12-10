# Repeated signs on folio 741

The only apparent immediate repetition in the previous sign stream came from entering one drawn sign twice. After checking the opposite face, the current transcription of Medici 733 has **zero identical signed forms among 613 adjacent pairs** where both positions are classified and on the same manuscript line. The other positions and line boundaries limit this observation. The letter remains unread.

## Two joins on recto line 12

At r12.8–9 a single horizontal runs through a slanted stroke and ends in an upright on the right. The slant and the terminal can be compared with r6.18 and r9.32. The pair of dots below the terminal is darker on the verso. Turn to the verso in its normal orientation and the dots sit immediately after *mille ducati* and before *Il che* in the sentence about the requested loan. They are punctuation on that face. We retain the existing family reference r12.9 for the whole sign.

Immediately to the right, r12.10–11 share an upright at the left and one rightward arm. A short detached dash above is darker on the recto. The minims beneath are clearer in the verso writing. We retain r12.10 for this sign and assign it to the overbarred arm at r4.2. At v9.23 the opposite-face ink obscures the upper strokes, making it a weaker comparator. The closely spaced strokes at the left of the first join make its starting boundary less certain. A second model reader described both joins before being shown the proposed corrections and located the colon independently. [741r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185) · [741v](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186) · [Position changes](line12-joins.tsv)

The middle sign at v14.4 also matches r4.2 including the detached overbar. The revisions give 514 classified forms on the recto and 301 on the verso, out of 690 and 418 working positions respectively. The result is **815 of 1,108** in 92 repeated full-shape families. The earlier 771- and 800-position trial inputs retain their original positions. [Previous 815-of-1,110 edition](https://github.com/minimumnz/cyphersolver/tree/17ce4e1a53c795f3d14f67825cac82fb7b1f264e/targets/medici733)

## A limit on strict alternation

On r21.21–24, a crossed angular form occurs at both ends of a four-sign sequence. The two intervening forms are a bracket with a raised curl and a horizontal with two upper ticks. On v6.1–4, an arm on a left upright likewise recurs after two intervening signs. Both spans have four distinguishable bases. In each case three steps bring the reader back to the first form. A strict alternation between two disjoint sets of written forms would put the first and fourth forms in opposite sets. It cannot accommodate either span if every sign advances the alternation once. Systems with shared forms, skipped signs or internal resets remain possible. The [previous statistical fit](LETTER-TESTS.md#a-simpler-two-class-test) measured a tendency for neighboring signs to fall in different classes.

## A control from the following day's letter

The published key for document 734 lets us see when repeated plaintext letters actually produce repeated cipher signs. Its twelve lines contain ten within-line doubled letter pairs. Six of the seven instances of *ss* have one or two intervening nulls (signs with no plaintext value). The seventh, in *messer*, is written as two adjacent copies of the same sign. The transcriptions and key are the earlier contributors’ work. Brice Dudout later compared an independent transcription. [Original submission and credit](https://github.com/dbourdeau/cyphersolver/issues/1159) · [734 sign key](../medici1521/KEY.tsv)

| Written sign sequence | Decoded double | Where it occurs in 734 |
| --- | --- | --- |
| J J | ll | *Martelli*, line 2 |
| I P | tt | *lettere*, line 2 |
| W N O W | ss | *presso*, line 5 |
| W O W | ss | *fussi*, line 5 |
| AA N W | ss | *messere*, line 7 |
| W W | ss | *messer*, line 8 |
| W N W | ss | *fussi* and *possibile*, line 9, and *facessi*, line 11 |
| A M | nn | *Giouanni*, line 11 |

Among 226 neighboring plaintext letter pairs within lines, nulls intervene in 6 of 10 doubles and 4 of 216 unequal pairs. Searching the raw cipher for two identical signs separated by one sign finds 17 windows in 734. In four, the middle sign is a null and the outer signs represent a double. In the other thirteen the middle sign represents a letter. The adjacent *tt* and *nn* use different signs for each copy of the plaintext letter. A separate reconstruction from the published key and sign positions reproduced these counts.

In 733, seven three-sign windows have classified, identical outer signs. Each window has a different outer form. Six middle forms can be classified and all six differ. Two of these middles, r23.9 and v2.27, have an upright on a horizontal base, but only v2.27 has a detached rising curl, as at r5.17. V1.17 remains unassigned. A separate image reading initially grouped r23.9 and v2.27 together and distinguished them after checking the detached strokes on both faces. The seven windows provide no recurring middle sign comparable to N in *W N W*. The two documents use different ciphers. No null or plaintext value follows from these comparisons.

## Reproduce

From the target directory, run the following commands. The image commands use the original scans retrieved by the existing fetch script. The upper panel of each image shows the named face and the lower panel its registered reverse. The analytic script uses same-line positions, excludes bracketed deletions in 734 and keeps its active nulls. For the immediate-repeat baseline, it calculates the exact expected count after shuffling classified signs only among their occupied positions within each line. This gives 9.41 for 733 and 13.78 for 734, compared with observed counts of zero and two. The shuffle removes language structure as well as any cipher-writing habit.

~~~sh
sh fetch-scans.sh
python inspect_signs.py . joins.png r12.7 r12.8 r12.9 r12.10 r12.11 --context
python inspect_signs.py . controls.png r6.18 r9.32 r4.2 v9.23 v14.4
python inspect_signs.py . four-positions.png r21.21 r21.22 r21.23 r21.24 v6.1 v6.2 v6.3 v6.4
python doublets.py
python sign_stream.py --latest
~~~
