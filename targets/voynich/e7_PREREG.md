# e7 pre-registration: can a one-word-per-word code be as unpredictable as the manuscript within its vocabulary?

Written 13 Dec 2026 after e5 and e6, before `e7_wordcode.py` was written or run. Seen beforehand: type counts of the
comparison texts at 34,774 tokens (results/e7_types.json: classical Latin 7,840 to 11,705, Vulgate 6,416, German
6,167, French 5,157 to 6,491, English 3,550 to 6,451) and c1's token predictability for plain languages (0.09 to
0.23 against 0.024 for the manuscript).

## Why

After e1, e5 and e6, "labels are names" needs a code in which one written word stands for one plaintext word, with
many forms for a name. Such a code keeps the plaintext's word order. The manuscript's next word is almost
unpredictable from the word before (b3 item `i_tok_acc` 0.024) and its vocabulary is 6,986 types. Alternative forms
lower predictability but each one adds a type.

## Procedure

Texts: every file in `data/corpora/` named `corp_*` or `bible_*` with enough words, plus `corpus_it.txt`; 34,774
consecutive words starting 20% into the file (letters only, lower case). Budget B = 7,685 types (6,986 plus the
battery's 10% tolerance).

- **Plain.** One form per word. If the text has more than B types it is recorded as over budget and still measured.
- **Homophones.** The F = B - types spare forms go to words in proportion to their frequency (largest remainder,
  every word keeps at least one form); each token takes one of its word's forms uniformly at random (seed 1).
- **Nulls.** Instead of homophones, F meaningless word types; a quarter, and separately a half, of the 34,774 tokens
  are nulls drawn uniformly from them, the rest the plaintext in order.

Each result is poured into the manuscript's page and line skeleton and measured with the battery's own code:
`i_tok_acc` (b3) and lag-1 word mutual information (`d1.lag_test`, as H6). Real values and tolerances: `i_tok_acc`
from results/b7.json (`tol_full`), lag 1 at 25% of the real value.

## Readings fixed in advance

- **X.** No text within budget reaches `i_tok_acc` inside the tolerance under Plain or Homophones. Then a
  one-word-per-word code of any of these languages, with as many alternative forms as the vocabulary allows, is more
  predictable than the manuscript: the shape is excluded for them unless at least a quarter of the text is nulls
  (the Nulls rows say whether even that suffices).
- **S.** At least one text within budget reaches it under Plain or Homophones. The shape stands.
- Lag-1 MI is reported beside it and does not decide the reading (it can be too low as well as too high).

## Limits

One allocation rule for the spare forms; a rule aimed at the predictor could do better. Modern printed texts stand
in for a 15th-century plaintext. Abbreviated or stem-only plaintext would lower the type count and is not tested.
X would not show the text is meaningless: the sub-word cipher of b5 to b8 is untouched by it. With e5 it would mean
that no cipher shape tested here lets the one-word labels be names.
