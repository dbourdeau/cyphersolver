# The San Luis Potosí table on UDLAP folio 1966 (20 June 1910)

Folio [1966](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=1966&period=1910-06): Governor J. M. Espinosa y Cuevas, San Luis Potosí, to Rafael Chousal, 17 numbers. The table is the one frozen in PR #5705 (built in PR #5680), unchanged. UDLAP prints the text of the telegram, so this is a pair of cipher and clear, not a new reading.

## Result: no verdict
The [addendum](ADDENDUM4.md) (in French), the table, the script and the clear were hashed before the scan was opened. It ruled out a verdict beforehand: only an extract of the UDLAP record was at hand, *Recibo listas... mi carta fecha 17*, with a gap of unknown length.

| | |
|---|---|
| numbers | 17 |
| with a value in the table | 16, of which 12 never seen in the 1910 pairs of #5680 |
| found in the extract, in order | 5 (*recibir, li, s, ta, s*); the 200 shuffled tables: 3 at best, 1.0 on average ([result](result.txt)) |
| falling in the gap | the other 11; the record at hand cannot check them |

The share printed by the script (5 of 16, 0.31) is therefore not a score of the table.

## The words written under the numbers
The sheet is glossed number by number in a second hand. This was a description set out in the addendum, not a test ([pencil_out.txt](pencil_out.txt), pair by pair in [pairs.tsv](pairs.tsv)). Table and gloss have the same word in 14 cases of 16. The other two:
- 5852: table *recibir*, gloss *Recibo*. The number has mark 1, first person in 1886.
- 1256: table *li*, gloss read *le* with a doubt (*li* possible by shape). The extract has *listas*.

With the clear words of the sheet, the table and the gloss of 8062 give:

> Recibo listas ruego a U se sirva dar cuenta al Presidente de la República con mi carta fecha 17

From *ruego* to *República* the text rests on the table and the glosses, not on the record.

**The step +951** had met few numbers with a value. It gets one more here, 5852 *recibir* (4901 in 1886).

## New value, exploratory
8062 = *(al) Presidente de la República*, from the gloss alone, seen once ([new_values_exploratory.tsv](new_values_exploratory.tsv)). It was not added to the table. None of the 17 exploratory values of #5705 occurs on this sheet.

## Folio 2790 was not used
The constant +961 was chosen on 2790 and the other steps were seen on it afterwards (#5680). A test there would be circular.

## Copies
Two agents copied the sheet separately, without the table, the record or the expected words. They agree on all 17 numbers. A third read every number afresh without seeing the copies, and agrees. The glosses stand under the numbers, so no copy was blind to them. Seven glosses are doubtful in one copy or in all; `pencil.tsv` says which.

## Limits
- The extract came through another agent. The full record should be read on the UDLAP page before anyone relies on the middle of the text.
- The agent who wrote the addendum and ran the count knew the table and the extract, not the numbers.
- The third reader opened, by mistake, five unrelated images of other ciphers. It reports using nothing from them.
- The date and the author of the glosses are not known. They may come from the receiving office.
- Folio 1966 was not found in `targets/`, `research/`, `catalogue.json` or `leads.json`. DECODE, HCPortal, Cryptiana and printed work were not searched.
- All readers are the same model. No person has checked the readings. The scan is not included.

## Run again
    python3 -I -B mesure.py recouvrement table_slp.tsv groups.txt
    python3 -I -B mesure.py pouvoir table_slp.tsv groups.txt clear_runs.txt
    python3 -I -B mesure.py mesure table_slp.tsv groups.txt clear_runs.txt
    python3 -I -B gloses.py table_slp.tsv pencil.tsv

Prepared with Claude agents, for Brice Dudout.
