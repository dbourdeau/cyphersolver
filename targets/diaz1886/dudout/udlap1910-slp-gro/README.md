# The President's code in 1910: two more shifted editions (San Luis Potosí and Guerrero)

Four telegrams of 1910, UDLAP, Archivo Porfirio Díaz, Telegramas 1910. The UDLAP record prints the whole text of each, and two sheets carry pencil words of the time. They are pairs of cipher and clear, used here as key material. They are not new readings.

| folio | date | from, to | numbers | pencil |
|---|---|---|---|---|
| [2790](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=2790&period=1910-08) | 5 Aug | Governor Espinosa y Cuevas, San Luis Potosí, to Díaz | 18, one with its last digit lost | yes |
| [4976](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=4976&period=1910-11) | 24 Nov | Díaz to Espinosa y Cuevas | 16 | no |
| [5087](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=5087&period=1910-11) | 25 Nov | Díaz to Espinosa y Cuevas | 10 | no |
| [3887](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=3887&period=1910-10) | 11 Oct | Díaz to Governor Damián Flores, Guerrero | 25 | yes |

## Results of the hashed tests
The [protocol](PROTOCOL.md) (in French) was hashed before the copies were made and before any measurement. Output: [result.txt](result.txt).

- **T1, a table built from the pairs alone: no statistical power.** The table from 2790 and the first halves of 4976 and 5087 meets 1 of the 13 numbers held out (7007 *usted*, right). The protocol asked for 10.
- **T2, the 1886 table with one constant per governor: the criterion was not met.** The constant was chosen on 2790 alone (961). On 4976 and 5087, 10 of the 11 numbers with a value agree: S = 0.909, above the 0.85 asked. The best of 200 shuffled tables has 0.80, and the margin asked was 0.30. That control rests on very few numbers, which the rule did not foresee; the rule stands as written. Over all 26 numbers: 10 right (0.385), against 4 for the best control.
- Guerrero, constant 1706 chosen on the first 12 numbers: 5 of 6 on the rest. Too few to conclude.

## What was seen afterwards (exploratory)
**One constant is not enough: it changes by steps along the book.** The steps below were chosen after the result was known.

| | syllables | later part | words from about 4450 |
|---|---|---|---|
| San Luis Potosí | +961 (up to 1334) | +960 (1341 to 4722) | +951 (from 5407) |
| Guerrero | +1706 (up to 2068) | +1716 (2151, 2157) | +1835 (from 7272) |

- [steps.py](steps.py): three constants account for 28 of the 30 San Luis Potosí pairs whose word is in the 1886 table (best of 200 shuffles, with the same freedom: 6), and for 16 of 19 in Guerrero (best: 6).
- With these steps, 38 of the 41 San Luis Potosí numbers and 18 of the 24 Guerrero numbers fall on a number that has a value in the 1886 table. All 56 but one agree with the record or the pencil. The exception is 2385, below.
- The two governors share no number, but six words give the same 1886 number from both sides: *el* 211, *de* 195, *lo* 296, *r* 360, *y* 435, *usted* 6056.
- The six numbers of *Eligio Tapia* give *el-ig-io ta-p-ia*.
- The numbers written with a peso sign, *cs* or *centavos* are the verb marks of the 1886 code. 25 (*procederé*), 43 (*pueda*) and 3 (*piensa*) have the 1886 meaning.

**Two words of the UDLAP text of 4976 look wrong (hypothesis).** The record has *Manéjelo Ud. como se pueda creer que lo conmueve Ud. mejor que yo*. The table gives 2534 = *creer* with mark 1, which the 1886 papers use for *creo*, and 2385 = *conocer* with mark 3, *conoce*:

> Manéjelo Ud. como se pueda. Creo que lo conoce Ud. mejor que yo.

Likewise in 3887, mark 49 after *tener* is a conditional in the 1886 table (*tendría*), where the record has *tendrá*.

## Values
[values_1910.tsv](values_1910.tsv): 65 numbers. Four are seen twice, always with the same word (1156, 7007, 5745, 1917); the others once. Nine have no value in the 1886 tables and rest on one telegram each: *conforme*, *párrafo*, *vecinos*, *au*, *algún*, *empleo*, *favorecer*, *pensar*, *prefectura*. No gap was filled by rule. `number_1886` comes from the steps above and is not on the sheets.

## Copies
Two agents copied the four sheets separately. They agree on every number but one: the last group of a line of 2790, cut by the margin (115 and a lost digit). A third agent settled the doubts, but opened the two copies before the images, so it is not a third blind copy. Doubtful: 4559 (or 4659) and 2157 (or 2137). The views are small (487 x 649 pixels). The pencil words are on the sheets, so the copies are not blind to them.

## Departures and limits
- The hypothesis of a constant came from these same sheets, before the protocol. The protocol lists the eight numbers already compared; without them the held-out result is 8 of 9.
- `mesure.py` refuses a lost digit, so 115. was taken out of `groups_mesure.txt`. It belongs to the sheet used to choose the constant, not to the test.
- `mesure.py` does not find the verb marks, because the table writes them *25cs*. They were compared by hand.
- `pairs.tsv` was frozen before the measurement and keeps the first pairing (*va*, *u*, *estado*, *conmover*). `values_1910.tsv` gives the remarks.
- No person has checked the readings.

## Earlier work
The table is that of [diaz1886](../../NOTES.md) (Craig Vander Galien) with its later values. Shifted editions were already known: `reyes1884`, `reyes1885` (whose constant also changes along the book), `guadalajara1886` (+255, tox5tox5) and `diaz1888` (+651, Jacob Houtrouw). What this folder adds is the two editions of 1910. The four folios were not found in `targets/` or `research/`. DECODE, HCPortal, Cryptiana and printed work were not searched.

## Run again
    python3 -I -B mesure.py ../../KEY_FROZEN.tsv groups_mesure.txt clear_runs.txt
    python3 -I -B t1.py pairs.tsv
    python3 -I -B steps.py pairs.tsv ../../KEY_FROZEN.tsv ../../second_pass_2026-12-25/values.tsv
    python3 -I -B values.py pairs.tsv ../../KEY_FROZEN.tsv ../../second_pass_2026-12-25/values.tsv

Prepared with Claude agents, for Brice Dudout.
