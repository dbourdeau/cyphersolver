# Liliencron v1.1.0

Count cipher words only. A word counts as sure only when the entire word is sure. Each probable, restored or unresolved word counts as one hole, including a word with a single letter in one of those classes.

The counter reads [the v1.1.0 word ledger](../evidence/round-5/word_ledger.tsv), using its final `grade` column. Each row identifies a dispatch and a sign span in its `documents/<dispatch>/alignment.tsv`. The ledger gives the earlier grade and the basis of the review. The counter checks each dispatch against [coverage.tsv](../documents/coverage.tsv) and pools the words across dispatches. The two all-clear dispatches contribute zero words. The 16 February dispatch has one hole in thirteen cipher words and qualifies under the short-text exception.

From the repository root, run `python3 counts/count.py`. Expected output follows.

```text
1675-01-05: 113/140 (80.71%)
1675-01-12: 139/165 (84.24%)
1675-01-19: 124/150 (82.67%)
1675-01-26: 148/181 (81.77%)
1675-02-09: 167/200 (83.50%)
1675-02-16: 12/13 (92.31%)
1675-02-23: 113/125 (90.40%)
1675-03-02: 23/36 (63.89%)
1675-03-09: 13/18 (72.22%)
1675-03-15: 0/0 (all clear)
1675-03-16: 172/200 (86.00%)
1675-03-30a: 196/236 (83.05%)
1675-03-30b: 0/0 (all clear)
1675-04-06: 131/148 (88.51%)
1675-04-13: 44/47 (93.62%)
1675-04-20: 93/105 (88.57%)
1675-04-27: 49/62 (79.03%)
1675-05-04: 37/45 (82.22%)
1675-05-11: 64/85 (75.29%)
1675-05-22: 101/118 (85.59%)
1675-05-25: 54/60 (90.00%)
1675-06-01: 40/56 (71.43%)
1675-06-08: 185/229 (80.79%)
1675-06-11: 169/224 (75.45%)
1675-06-21: 228/286 (79.72%)
1675-06-24: 59/88 (67.05%)
All dispatches: 2474/3017 (82.00%)
```
