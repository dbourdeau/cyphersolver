# e8 pre-registration: if the labels are not names, are they units of the cipher that fits?

Written 13 Dec 2026 after e7's verification, before `e8_label_units.py` was written or run. Known beforehand: 59.2%
of manuscript label tokens are word types that occur somewhere in the running text (v_e1); the label and text mean
word lengths have not been compared.

## Why

One meaningful account is left for a European-language plaintext: the sub-word cipher of b5 to b8 (one written word
per letter, letter pair or frequent word), with one-word labels that are not names. Under that cipher a one-word
label can only be one unit: a letter, a pair, or one of the frequent words in the list. Each kind predicts how
often a label's written form also turns up in the running text, and how long it is.

## Procedure

C7 with its frozen parameters (`b7_params_C.json`), seeds 1 to 5. For each seed the 34,774-word text is generated
and the table read. A simulated label is one unit of a class with one of its forms (language A or B table, each
half the draws), 20,000 draws per class and seed:

- **L** a letter, uniformly; **P** one of the 60 pairs, uniformly;
- **W** one of the list's frequent words, uniformly; **Wf** the same, in proportion to its frequency in Pliny.

Predicted for each class: (a) share of simulated labels whose form occurs in the generated text; (b) mean length of
the form in EVA characters divided by the mean token length of the generated text.
Observed, from ZL3b-n with `e1_labels.py`'s cleaning: (a) share of label tokens (all L loci) whose type occurs in
the paragraph text; (b) mean label token length over mean paragraph token length.

## Readings fixed in advance

- **U (labels can be units).** For at least one class the observed (a) is within 10 percentage points of the
  class's mean over seeds and the observed (b) within 10% of it. Labels are compatible with being that kind of
  unit, and the account stands.
- **V (labels are not units of this cipher).** No class meets both. Then under the one cipher that fits the
  statistics the labels are neither names (e5) nor single units, and the account needs a second system for labels.
- Mixtures of classes are not fitted. If the observed pair lies between classes so that some mixture would meet
  both, that is said and the reading is "between".

## Limits

One tuned instance of the cipher (36 forms per unit, 227 words); a table with fewer forms would put more of each
unit's forms into the text. Labels might be abbreviations of several units, which this does not test. V would not
show the text is meaningless; it would remove the last European-plaintext account tested here that needs no
separate label system.
