# The San Luis Potosí table of PR #5680 tried on sheets it was not built from

PR #5680 proposed that the San Luis Potosí telegrams of 1910 use the numbers of the 1886 table plus a constant that changes by steps (+961, +960, +951). Its hashed test was **not met**, and stays so. The steps were found afterwards, on the same sheets. This folder tries that table, frozen, on three other telegrams between Porfirio Díaz and Governor J. M. Espinosa y Cuevas. UDLAP prints their text, so these are pairs of cipher and clear, not new readings.

| folio | date | from, to | numbers | role |
|---|---|---|---|---|
| [2877](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=2877&period=1910-08) (two leaves) | 9 Aug | Díaz to the governor | 97 | the test |
| [4732](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=4732&period=1910-11) | 21 Nov | governor to Díaz | 19 | control, no verdict |
| [2044](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=2044&period=1910-06) | 23 June | Díaz to the governor | 9 | control, no verdict |

## Result
The [addendum](ADDENDUM3.md) (in French), the table and the script were hashed before the scans were opened. Coverage and the controls were computed before the score.

| folio | numbers | with a value ([coverage](coverage.txt)) | best of 200 shuffled tables ([power](power.txt)) | right ([result](result.txt)) |
|---|---|---|---|---|
| **2877** | 97 | 85 | 0.22 | **84 of 85, S = 0.988** |
| 4732 | 19 | 13 | 0.31 | 13 of 13 |
| 2044 | 9 | 9 | 0.44 | 8 of 9 |

**The criterion is met on 2877** (S at least 0.85, and at least the best control + 0.30). Over all 97 numbers, 84 are right (0.866).

- **Numbers never seen in the 1910 pairs of #5680: 70 of 71 on 2877**, 12 of 12 on 4732, 5 of 6 on 2044. They are the real trial of the steps, since the others come from the earlier sheets.
- The miss on 2877 is 3800: the 1886 table writes *gefe*, the record *jefe*. It is the same word in an older spelling, but the rule compares letters, so it counts as wrong.
- The miss on 2044 is 3318: the table has *enviar*, with mark 1 (first person, *envío*); the record has the noun *envío*.

**What was hardly tried.** The step +951 met only four numbers with a value: 5745 twice, already known, and 5416 *político* and 6299 *San*, new. Between 4723 and 5406 the table has no step, so 4897 and 4990 have no value.

## The pencil words
The three sheets are glossed number by number, but for three numbers on the dark edge of 2877 ([pencil.tsv](pencil.tsv)). They were a second source, compared after the count with [gloses.py](gloses.py). Where a number has both a pencil word and a table value, the two are the same in 102 cases of 106. The other four are forms or spellings: *jefe* / *gefe*, *hace* / *hacer*, *envío* / *enviar*, *fuerzas* / *fuerza*. On 4732 both copyists read *fuersa* with a doubt, the third reader *fuerza*. The date of the pencil hands is not known. Those of 2877 and 2044 may be modern.

Against the UDLAP record, the pencil words give no different word. On 4732 the sheet has *a* before *Huaxteca* and *por* before *aquellos rumbos*, in clear; the record leaves them out.

The verb marks are those of 1886: 1 (*juzgo*, *envío*), 3 (*informa*, *reside*, *hace*, *ha*, *inicia*), 85, past participle (*nombrado*, *quebrado*, *residido*).

## Folio 4968 and the two words of 4976
[4968](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=4968&period=1910-11) is the governor's telegram of 24 November, in clear. He ends: *veré como pueda manejarlo*. A handwritten note at the foot, with a signature, has the text of the reply sent in cipher the same day, 4976:

> Manejelo Ud como se pueda, creo q. lo conoce Ud mejor q. yo

- *creo* is sure and *conoce* "probable to sure"; a copyist and a third reader agree. By the rule set beforehand, this **confirms the correction proposed in #5680**: *creo* and *conoce*, where the UDLAP record of 4976 has *creer* and *conmueve*. The table had given both words from the numbers alone.
- *pued-* is sure and the last letter is *a* or *e*. The cipher has mark 43, *pueda*. The record of 4968 is reported to have *proceda* (its text was not at hand here); the note does not support it.
- The word before *pueda* looks like *le* or *se*. The cipher has 6321 *se*.
- The first line, *Ent...*, is not fully read. That the note is the draft of the reply is an inference from the text, the date and the place.

## New values, exploratory
[new_values_exploratory.tsv](new_values_exploratory.tsv): 17 numbers with no value in the table, with the word of the pencil or, for 3788 and 5750, of the record alone. They were **not** added to the table and count for nothing above. All but 6130 are seen once.

## Copies
Two agents copied the sheets separately, without the table, the record or the expected words. They agree on all 125 numbers. A third looked at the doubtful places without seeing the copies. Two numbers keep a digit that is only probable: 1145 (2877, line of *un individuo*) and 1156 (2044). On 4732 six typed digits are clogged and "probable". The pencil words stand under the numbers, so no copy was blind to them.

## Departures and limits
- The addendum names infinitives for conjugated verbs, not for participles. *nombrar*, *quebrar* and *residir* were accepted as forms before the count. None of them has a value in the table, so this changed nothing.
- `clear_runs.txt` was made from the record after the copies and before any use of the table on them. The passages in clear on the sheets cut the text into runs. On 4732 two cuts needed the pencil words, as said in the file.
- The text of the record of 4732 came through another agent, not from a saved page.
- 2877 repeats a word: *Tancuayalab* is there twice. The 85 numbers are 58 different ones, 50 of them new.
- A later note on 2044 says that the telegram "está legible con folio 2028". That folio was not seen.
- `table_slp.tsv` rests on the table of `diaz1886` (Craig Vander Galien) and its later values. The four folios were not found in `targets/`, `research/` or `catalogue.json`. DECODE, HCPortal, Cryptiana and printed work were not searched.
- All readers are the same model. No person has checked the readings. The scans are not included.

## Run again
    python3 -I -B mesure.py recouvrement table_slp.tsv groups.txt
    python3 -I -B mesure.py pouvoir table_slp.tsv groups.txt clear_runs.txt
    python3 -I -B mesure.py mesure table_slp.tsv groups.txt clear_runs.txt
    python3 -I -B gloses.py table_slp.tsv pencil.tsv
    python3 -I -B table.py ../../../KEY_FROZEN.tsv ../../../second_pass_2026-12-25/values.tsv ../values_1910.tsv

`power.txt` keeps the last lines of the second command and the time it was run. The last line above needs `values_1910.tsv` of #5680. The others stand alone.

Prepared with Claude agents, for Brice Dudout.
