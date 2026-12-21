# Kurrent reader exam for the prague1611 decipherer's hand: plan (written before any reader saw an exam line)

Written 18 Dec 2026 by the exam agent (Claude Opus 5.5). Hashed with `exam/EXAM_GT.tsv`, `scripts/score.py`,
`scripts/cut_lines.py` and `scripts/trocr_common.py` into `EXAM_PLAN.sha256` before any reader read an exam line.
Nothing below is changed after a reader has run; any later deviation is written in `RESULTS.md` as a deviation.

## Why
Four blind readings of letter 3's German (one model family) failed at the same ten places. No reader has been tested
on this clerk's hand where the answer is known. Letters 1 and 2 are in the same hand, and their text is secure (the
cipher key above each line gives it independently, and Hurter printed both in 1853). So: examine readers on letters 1
and 2 first; only a reader that passes reads letter 3.

## The exam set
41 whole lines (`exam/EXAM_GT.tsv`, crops in `exam/lines/E01.png` ... `E41.png`, cut by `scripts/cut_lines.py` from
`sources/raw/rudolf1608_2026-11-28/img03.jpg` and `img07.jpg`): letter 1, 16 lines (E01-E16); letter 2, 17 lines
under the cipher (E17-E33) and 8 short lines of its continuation in the left margin (E34-E41).
- Ground truth = the ink, in the clerk's spelling (dess, vnnd, alless, genelar), not Hurter's print (see
  `exam/GT_NOTES.md` for where Hurter normalised or departed from the ink). Letters in parentheses are an editor's
  expansion of an abbreviation stroke; a reader is right with or without them. One word I could not settle on the
  image (E35, the clerk's word for code 6, `?Kayser`: "Kayser" or "König") is not scored, and E35 is not used for
  training.
- Struck words are painted out on the crop (paper colour, x ranges in the table) and are not in the ground truth.
  The same will be done for letter 3's struck words.
- Crop geometry: rows y-80 to y+75 around the line's body (y-55 to y+50 for the smaller margin lines), columns from
  the first to the last ink. Neighbouring lines' ascenders and descenders stay in the crop, as they will in letter 3.

## Folds
Four folds, interleaved by line number: fold k holds E-lines whose number n has (n-1) mod 4 = k (10 or 11 lines each,
mixing letter 1, letter 2 and the margin). Every line is read by a reader that never saw its text: for fold k the
reader is trained on, or shown as examples, only the lines of the other three folds.

## Readers
(a) **Bern model as downloaded** (`dh-unibe/trocr-kurrent-XVI-XVII`, revision c599751f, weights from
model.safetensors only): each line read alone; beam search, 8 beams, 8 returned, max 96 new tokens. No training,
so it is scored on all 41 lines; results also given per fold.
(b) **Bern model fine-tuned per fold** on the other three folds' lines (E35 excluded from training). Fixed recipe,
chosen now and not tuned on the exam:
- trainable: the whole image encoder (86.7 M parameters) and the decoder's cross-attention blocks with their layer
  norms (44.1 M); decoder self-attention, feed-forward and embeddings frozen;
- AdamW, learning rate 3e-5, weight decay 0.01, batch 4, 12 epochs, 10% linear warm-up then linear decay, seed 1611;
- labels: the ground truth with expansions written out, parentheses removed;
- modest augmentation, training only, fresh each epoch: rotation ±1.5°, height scale 0.92-1.08, shift ±10 px,
  brightness and contrast ×0.85-1.15, Gaussian blur radius 0-0.8 with probability 0.3;
- the model after epoch 12 is the one scored. Held-out CER after epochs 4 and 8 is logged only to report whether it
  helps or overfits; it is not used to pick an epoch.
- memory: process kept under 6 GB (measured and reported).
(c) **Baseline: Opus helpers reading blind**, as the 18 Dec reader did: for each fold a fresh helper agent (Claude
Opus 5.5), run one at a time, gets only a folder with the other folds' line crops and their text as examples and
the held-out lines under neutral names, and writes its reading of each held-out line. No web, no other files. One
helper cannot do all four folds blind (after fold 1 it would have seen the other folds' text), so it is four fresh
helpers in sequence; never more than one at a time.

## Measures (scripts/score.py, frozen)
- **CER**: Levenshtein edits / reference length over the line folded for characters (lower case, accents and umlaut
  dots dropped, ß and long s to s, v to u, j and y to i, punctuation dropped, spaces kept and collapsed); best of the
  two ground-truth variants (expansions written out or left out). Pooled over all lines (sum of edits / sum of
  lengths).
- **Word accuracy**: reader words aligned to ground-truth words by dynamic programming; a ground-truth word is right
  when the aligned reader word, folded exactly as in `finish_prague1611_2026-12-18/PREREG.md` (lower case; ä ö ü to
  a o u; v to u; j and y to i; ß and long s to s; doubled letters single; hyphens and marks dropped; dz/ds = das),
  equals it. A split or joined word counts as wrong.
- **Short-word accuracy**: the same over words of 2 to 6 folded letters (most of letter 3's open words are short).
- Also reported: the share of words within the PREREG tolerance (up to 3 letters exact, 4-6 letters 1 edit, 7 and
  more 2 edits), since that is the rule the 12 places will be judged by.
- **Size and ink**: for each line, letter height (rows of the dense ink band, px) and ink contrast (paper median minus
  the 5th percentile of the line's grey values). Word accuracy is reported for the lower and upper halves of each, and
  compared with the same measures on letter 3's lines and open words.

## Pass mark
A reader qualifies if, pooled over its held-out lines, **all three** hold:
1. word accuracy ≥ 0.90;
2. short-word accuracy (2-6 letters) ≥ 0.90;
3. CER ≤ 0.08.
Reason: the decision at stake is 12 single words, most of 2-6 letters, each a call between the ink and a
shape-neighbour (kein/bey, Von/Dan). A reader that gets fewer than 9 in 10 short words of this hand right on lines
that are larger and darker than letter 3's would, on its own errors alone, be expected to miss one or more of the
twelve, and its agreement or disagreement at any one place would not tell ink from its own error. 0.90 is the lowest
rate at which a single call is more likely right than wrong by a wide margin even after the drop expected on
letter 3's smaller, paler writing. CER ≤ 0.08 keeps a reader from passing on word counts alone.

## Letter 3 (only if a reader passes)
- Cut all 16 lines of letter 3's German (`img11`, fol. 5r; the line positions of `finish_prague1611_2026-12-18/
  scripts/make_places.py`, rows y-80 to y+75, columns 1150 to the last ink), whole lines, in order, no boxes, struck
  words painted out. The reader gets the line images only: no decode, key, reading or expected word.
- A fine-tuned model reads letter 3 after a final fine-tune on all exam lines except E35, same recipe. The zero-shot
  model reads as is. A helper reader would get all exam lines with text as examples.
- For a model: 8 beams, all 8 kept with total log-probabilities (each returned sequence re-scored by a forward pass).
- Scoring: each reader line is aligned word by word (same aligner) to the post-decode reading of that line
  (`target/prague1611/transcriptions/decipherment_letter3.txt`, struck words dropped, bracket choices taken as the
  first). The reader's word at each of the 12 open places (n1 Von, n9 gemütlicher, n10 versöhnung, n20 kein, n26
  Herrn, n28 darbey, n30 code 15 Malart/Molart, n58 gern, n73 solcher, n80 zu dienen, n83 einer, n110 differirt) is
  judged by `PREREG.md` route (b) unchanged: folded, within its distance rule, and confidence medium or high. A two-word
  place ("zu dienen") or a place the reader joins or splits is taken as the reader tokens aligned to it, joined.
- **Model confidence**: the share of beam probability (softmax of the 8 total log-probabilities) whose aligned word
  at the place folds to the top beam's word: high ≥ 0.80, medium 0.50-0.80, low < 0.50. A model has no "context"
  flag; its decoder uses context, and this is said with every call.
- **Second check**: the same reader's agreement (PREREG tolerance) on letter 3's 92 words already counted as read. If
  it is below 0.80 the reader's calls at the 12 places are reported but not used to close any place.
- A place closes only if the qualified reader agrees by route (b) and the second check is met. Counting rule
  (`scripts/words.py`) unchanged.

## If no reader passes
Stop. Report what limits the reading, with the exam evidence (accuracy by letter height and ink contrast; errors by
letter class), the image's resolution in pixels per millimetre, and whether a better scan of fol. 5r would plausibly
change the result.
