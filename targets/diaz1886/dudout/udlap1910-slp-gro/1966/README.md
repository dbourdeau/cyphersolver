# The San Luis Potosí table on UDLAP folio 1966 (20 June 1910)

Folio [1966](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=1966&period=1910-06): Governor J. M. Espinosa y Cuevas, San Luis Potosí, to Rafael Chousal, 17 numbers. The table is the one frozen in PR #5705 (built in PR #5680), unchanged. UDLAP prints the text of the telegram, so this is a pair of cipher and clear, not a new reading.

## Result: no verdict, 15 of 16 values right
Two counts were made. Both are *no verdict* by rules hashed beforehand.

**1. Against an extract of the UDLAP record** ([addendum 4](ADDENDUM4.md), in French, hashed before the scan was opened). Only *Recibo listas... mi carta fecha 17* was at hand, so a verdict was ruled out. 5 values were found in it, against 3 for the best of 200 shuffled tables ([result](result.txt)).

**2. Against the full record** ([addendum 5](ADDENDUM5.md), in French, hashed before the record was read). Table and copies unchanged. The record says:

> Recibo listas ruego a Ud. sirva dar cuenta a Presidente de la República con mi carta fecha 17.

| | |
|---|---|
| numbers | 17 |
| with a value in the table | 16 |
| **right, in order** | **15 of 16, S = 0.938** (15 of 17 over all numbers) |
| numbers never seen in the 1910 pairs of #5680 | 12 of 12 |
| best of 200 shuffled tables | 5 of 16 (0.31), mean 2.6 |
| best of 200 shuffled word orders, true table | 13 of 16 (0.81), mean 9.6 |

The rule asked for S at least 0.85 and at least the best control + 0.30, with the better of the two kinds of control. With 0.81 that cannot be reached, so there is **no verdict** ([power](power_full.txt), [result](result_full.txt)). The second control is high because it keeps the true table and the same words. It moves only a few whole words, and most values are syllables inside one word. It tests the order, not the values. With the shuffled tables alone, the control of #5705, the margin would have been passed. The rule stands as written.

**The miss** is 1333 = *se*. The gloss has *se* there too, though doubtful in shape; the record has *Ud. sirva*, without it. The record may have dropped the word, but this was not corrected and counts as wrong.

This count was not blind for the agent who wrote addendum 5. It had seen the output of the table and the glosses, and a good score was expected. What was fixed beforehand is the table, the copies and the rule.

## The words written under the numbers
The sheet is glossed number by number in a second hand. This was a description set out in the addendum, not a test ([pencil_out.txt](pencil_out.txt), pair by pair in [pairs.tsv](pairs.tsv)). Table and gloss have the same word in 14 cases of 16. The other two:
- 5852: table *recibir*, gloss *Recibo*. The number has mark 1, first person in 1886.
- 1256: table *li*, gloss read *le* with a doubt (*li* possible by shape). The record has *listas*.

With the clear words of the sheet, the table and the gloss of 8062 give:

> Recibo listas ruego a U se sirva dar cuenta al Presidente de la República con mi carta fecha 17

The record differs in two places: it has no *se*, and *a Presidente* where the gloss has *al*.

**The step +951** had met few numbers with a value. It gets one more here, 5852 *recibir* (4901 in 1886).

## New value, exploratory
8062 = *(al) Presidente de la República*, from the gloss, seen once; the record has *a Presidente de la República* at that place ([new_values_exploratory.tsv](new_values_exploratory.tsv)). It was not added to the table. None of the 17 exploratory values of #5705 occurs on this sheet.

## Folio 2790 was not used
The constant +961 was chosen on 2790 and the other steps were seen on it afterwards (#5680). A test there would be circular.

## Copies
Two agents copied the sheet separately, without the table, the record or the expected words. They agree on all 17 numbers. A third read every number afresh without seeing the copies, and agrees. The glosses stand under the numbers, so no copy was blind to them. Seven glosses are doubtful in one copy or in all; `pencil.tsv` says which.

## Limits
- The extract, then the full record, were copied from the UDLAP page by another agent.
- The agent who wrote addendum 4 knew the table and the extract, not the numbers.
- The third reader opened, by mistake, five unrelated images of other ciphers. It reports using nothing from them.
- The date and the author of the glosses are not known. They may come from the receiving office.
- Folio 1966 was not found in `targets/`, `research/`, `catalogue.json` or `leads.json`. DECODE, HCPortal, Cryptiana and printed work were not searched.
- All readers are the same model. No person has checked the readings. The scan is not included.

## Run again
    python3 -I -B mesure.py recouvrement table_slp.tsv groups.txt
    python3 -I -B mesure.py pouvoir table_slp.tsv groups.txt clear_runs.txt
    python3 -I -B mesure.py mesure table_slp.tsv groups.txt clear_runs.txt
    python3 -I -B mesure_full.py pouvoir mesure.py table_slp.tsv groups.txt clear_full.txt
    python3 -I -B mesure_full.py mesure mesure.py table_slp.tsv groups.txt clear_full.txt
    python3 -I -B gloses.py table_slp.tsv pencil.tsv

Prepared with Claude agents, for Brice Dudout.
