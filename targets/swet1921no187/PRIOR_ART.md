# Prior art

- The `SWET` Russian dinome substitution table (`key.tsv`), decimal indicator table (`decimal.txt`), and transposition order pool (`pool.tsv`) were recovered and validated in `targets/swet1921/` (115 dispatches, April–August 1921).
- Dispatch 187 (CAW-WBH I.301.8.660 part 1, PDF pp. 64–65; catalogue 11201) is **absent** from `targets/swet1921/catalogue.tsv` and `targets/swet1921/texts/`.
- Applying the existing `swet1921` indicator extraction (`a=050, c=e=634`), order `050` (width 30), and fixed dinome table directly reproduces 316 of 317 pairs (1 unknown pair `4?` from omitted leading digit of `-2164`) with zero search or refitting.
