# Criterion 2, written AFTER the result of criterion 1 (27 Dec 2026)

Why: "Clave E" (servin1923) fills 100 % of the groups of 4.370.1 and 6.593.2 and scores 0.694 and 0.579, but fails point (3)
of criterion 1 (best shuffled 0.611 and 0.648). The key holds whole words (para, este, como...); shuffling them still
prints lexicon words, so the control measures the word list, not the key. The failure stays on record.
Criterion 2 is therefore post hoc and does not count as a blind test.

Score 2 = letters that come from single-letter groups and lie inside a lexicon word of 4+ letters spanning at least three
single-letter groups, divided by all letters from single-letter groups. Shuffle: single-letter values among single-letter codes, longer
values among longer codes, 200 times. Accepted if score 2 >= 0.40 and >= best shuffled + 0.20.
Applied to: servin1923 key on 4.370.1 and 6.593.2; the same score is also printed for 3.272.2 with the Ariza key and for
3.324.2 with key_charles.tsv, for comparison.

Test B of criterion 1 (key_charles.tsv, built from 3.320.1 only, on 3.324.2) runs with test.py unchanged.
