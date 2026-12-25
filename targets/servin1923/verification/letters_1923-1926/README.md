# Letters of 1923-1926: checks, 23 Dec 2026

The frozen files keep their first language: the protocol is in French.

**Order (hours of Paris).** Protocol and key were hashed at 19:08. Two copies of the cipher groups of 31 letters (page 1) and one copy of the period clear texts followed, by three agents who had no key. The key was applied once at 19:22. Pages 2 and after were copied twice after that. Before the protocol, some fragments had been tried on the screen and the small pictures of the sheets had been seen: the test measures the table, it is not blind in the strict sense.

**Copies.** Page 1: 5 groups differ out of 4,909. Pages 2 to 5 of DCXXI.8.825.1, 9.875.2 and 10.980.1: no figure differs; both copyists doubt the same group of 9.875.2, under the library's mark.

**Test: 21 letters that carry a period clear text** (`mesure_c.py`, `result_test.txt`). Counted: words of five letters or more of the period text found, letter for letter, in the output of the key. 266 of 387 (0.687; bar 0.60); best of 2,000 shuffled tables 0.016. Pass. The rest are mostly words that stand in clear in the letter itself, or values not yet known.

**DCXXI.8.825.1 has a period clear text too.** Its download had stopped at page 5 by a limit in our script. The letter has 11 pages, and page 11 lists in ink what each cipher passage says (`period_clear_8.825.1.txt`). We opened it after pages 1 to 5 had been read and hashed. Its 23 entries for pages 1 to 5, and the six for pages 6 to 9, agree with our reading, in the same order. Pages 6, 7 and 9 (`copy_A_p3.txt`) were copied once only, by the agent who knew the reading. The other four letters were fetched to their last page.

**Control for each letter without full clear text** (8.825.1 was taken for one) (`temoin_c.py`, `result_control.txt`; announced). Score per letter triple against 1,000 shuffled tables; the letter must beat them all.

| Letter | Groups, page 1 | Score | Best control | Verdict |
|---|---|---|---|---|
| DCXXI.8.825.1 | 30 | -2.390 | -2.428 | pass, narrow |
| DCXXI.9.875.2 | 48 | -2.831 | -2.311 | **fail** (66 tables score as well) |
| DCXXI.9.915.1 | 163 | -2.238 | -2.555 | pass |
| DCXXI.10.980.1 | 215 | -2.485 | -2.459 | **fail** (1 table scores as well) |
| DCXXI.13.1278.2 | 114 | -2.117 | -2.541 | pass |

The two that fail are given as decoded, not as read. The control was badly built for short texts: a shuffled table can put a long value such as *movimiento* on a frequent number and score well. A second control, made **after** the result was known, shuffles only values of the same length (`temoin_c_apres_coup.py`): all five letters then beat all 1,000. It does not change the verdicts.

**Five other letters left out.** DCXXI.11.1062.1, 11.1064.1, 11.1080.1, 12.1151.2 and 12.1182.1 were on the list "without clear text" and were in the control run. They do have one: pencil letters over the groups (11.1062.1, 11.1064.1), the text typed at the foot (12.1182.1) or on the next page (11.1080.1, 12.1151.2). They are not in the counts.

**Second reading.** Another agent of the same model, with the second copy and the key only, divided the words again (`second_reading.tsv`). Same words everywhere. It saw better than we did that `44-38-10` after "convencion" is *convencional* and *la*.

**Corpus of the control:** 599,069 letters of Spanish prose, not included, SHA-256 766fa610ee2e475753525e49918afb08fc73348503364db782c0dbc0ff41f6f8.

**Copy C, a blind second copy of the pages first copied with the key (25 Dec 2026).** The later pages of 11.1064.1, 11.1080.1, 12.1151.2, 12.1172.1, 12.1175.2, 12.1182.2 and 12.1187.2, and all of DCXXI.2.175.2 and 10.961.2, had been copied only by the agent that applied the key. An AI agent with no access to the repository, the key or the readings copied them again from the scans (`copy_C_*.txt`; its own notes and caveats in `copy_C_README.txt`). `collate_c.py` compares it group by group with `transcription.txt`; `result_collation_c.txt` is the output of its `--write` run. 1,098 groups compared: 1,010 agree, 10 differ, 75 are doubted in one copy or both, 3 of ours are not in copy C and 3 groups of copy C are not in ours. By the rule of the maintainers (25 Dec 2026, as "Lu ... avec deux copies" above), a word with any such group is a hole: 16 words. Nothing was settled by a look at the image; each disagreement is left for a person. The 11 cipher words of 8.825.1 pages 6, 7 and 9 (`copy_A_p3.txt`, one copy only) are holes by the same rule.
