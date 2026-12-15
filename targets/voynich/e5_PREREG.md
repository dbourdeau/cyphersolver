# e5 pre-registration: can the cipher that fits the statistics write a name in one word?

Written 13 Dec 2026 after b8, before `e5_label_capacity.py` was written or run.

## Why

Two cipher shapes are left after e1, b7 and b8.

- **Whole-word code.** One written word stands for one plaintext word. e1 showed that labels then need about 23 to 50
  alternative forms per name to hide the link to their own page.
- **Sub-word units.** One written word stands for one letter, one pair of letters, or one of the N most frequent
  plaintext words (b5 to b8's cipher; N = 227 as tuned in b7, 2,000 the largest value the tuner was allowed). This is
  the shape that fits the character and vocabulary statistics.

In the manuscript 862 of 994 label loci with words hold a single word (v_e1). If labels are names under the second
shape, a name has to fit in one unit.

## Measurements

On the two real herbals of e1 (`data/external/herbal_comparator/`, Macer 77 chapters, Pseudo-Apuleius 131), with the
cipher's unit inventory built from the herbal's own text exactly as b6's `_build` does (the 60 most frequent letter
pairs, the N most frequent words), names folded as in `e1_comparator.py`, the word `herba` dropped:

1. Share of name words that are one unit (a single letter, one of the 60 pairs, or one of the N frequent words), for
   N = 227 and N = 2,000.
2. Number of written words a name needs (fewest possible: every listed pair used), median and range, N = 227.
3. For the manuscript: share of label loci with exactly one word, and with at most two (recomputed from ZL3b-n).

## Readings fixed in advance

- **D (dilemma holds).** At most 10% of names are one unit at N = 227 and at most 25% at N = 2,000, while at least
  80% of manuscript labels are one word. Then under the sub-word cipher the labels are not names: each can only be a
  letter, a pair or a common word. Labels as names need the whole-word code with 23 to 50 forms per name (e1).
  Neither horn says the text is meaningless; D says the cipher that matches the statistics and the reading of labels
  as names cannot both be kept.
- **F (dilemma fails).** At least 50% of names are one unit at N = 2,000. A large nomenclator can hold the names,
  and the argument has no force.
- Between the two: reported with the figures, no claim.

## Limits

A herbal's nomenclator could be built to hold plant names on purpose rather than by frequency; then every name is
one unit, the cipher is a whole-word code for names, and e1's 23-to-50 bound applies to it. Two Latin herbals; the
manuscript's labels include stars, nymphs and jars as well as plants.
