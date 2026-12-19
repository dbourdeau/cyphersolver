# v_b7: independent check of b7 (13 Dec 2026)

Script `v_b7.py`, data `results/v_b7.json`. The five H7 items were re-implemented from the wording of
`b7_PREREG.md` (and of `e2_PREREG.md` and the d1 line-break note it cites); `b7_score.py`, `e2_vertical.py` and
`d1_linebreak.py` are not imported. `b7_score.py` was not re-run. Nothing existing was edited.

## Verdict

- **The arithmetic of b7 is right.** All H7 values reproduce, every stored mark follows from the stored values, the
  recount gives T7 12 fit / 14 held-out and C7 19 / 16, and the "reached by neither" list is correct.
- **The pre-registered reading that applies is "C7 reaches more: against the meaningless hypothesis"** (held-out
  16 against 14, a difference of two, one more than "not separated"). T7 is not a failed build, by the smallest
  possible margin (12 fit items, the floor; one of them reached in exactly 3 of 5 seeds).
- **The comparison is not a fair test of the meaningless family, and the reading should not be given weight.**
  T7 cannot match the vocabulary items whatever its parameters: its three slots allow 2,563 valid words in all,
  the manuscript has 6,986 types, and the TTR band needs at least 3,754. C7 gets its vocabulary from a five-slot
  word form (348,315 possible words) that T7 was not given, although the registration says T7's table is built
  "exactly as C builds its code words". Both held-out items that make up C7's two-item lead (types on one page,
  self-citation cover) are vocabulary items. The headline is produced by this handicap, not by the plaintext.
  NOTES.md's sentence "No tuning of the 7 parameters fixed these together with the entropies" is wrong in its
  implication: no tuning could have fixed them at all.

## 1. H7 items reproduced

Real text = the battery text (`data/ZL3b-n.words.tsv`, locus P, a-z tokens; 207 pages, 4,129 lines, 34,774 tokens),
`<->` flags from `data/ZL3b-n.txt`. Generators laid line for line on that skeleton.

| corpus | item | recorded (b7.json) | reproduced | mark recorded | mark reproduced |
|---|---|---|---|---|---|
| voynich_ZL | h7_e2_decay | 0.99753 | 0.99753 | yes | yes |
| voynich_ZL | h7_lb_within | 0.18648 | 0.18650 | yes | yes |
| voynich_ZL | h7_lb_retained | 0.01278 | 0.01036 | yes | yes |
| voynich_ZL | h7_bigram_repeat | 1.32718 | 1.32954 | yes | yes |
| voynich_ZL | h7_len_autocorr | 0.14002 | 0.14002 | yes | yes |
| T7_s1 | h7_e2_decay | 1.10576 | 1.10576 | yes | yes |
| T7_s1 | h7_lb_within | -0.00058 | -0.00054 | no | no |
| T7_s1 | h7_lb_retained | 4.04241 | 3.99346 | no | no |
| T7_s1 | h7_bigram_repeat | 1.02725 | 1.02810 | yes | yes |
| T7_s1 | h7_len_autocorr | 0.03156 | 0.03156 | no | no |
| C7_s1 | h7_e2_decay | 0.93107 | 0.93107 | yes | yes |
| C7_s1 | h7_lb_within | -0.00126 | -0.00128 | no | no |
| C7_s1 | h7_lb_retained | 1.29024 | 1.53046 | no | no |
| C7_s1 | h7_bigram_repeat | 1.10341 | 1.10345 | yes | yes |
| C7_s1 | h7_len_autocorr | 0.05532 | 0.05532 | no | no |

Seeds 2-5 of both candidates were also run (50 candidate values in all, in the JSON): e2 decay and length
autocorrelation agree to five decimals; the line-break and bigram items differ only by shuffle noise (different
shuffle seeds and counts). **No mark flips in any of the 55 comparisons.**

Differences larger than rounding, none of which moves a mark:
- `h7_lb_retained`: 0.0104 here against 0.0128 for the manuscript (shuffle noise on a 3,386-pair null). For the
  generators the values differ wildly (T7_s5 -77.8 recorded, -136.1 here; C7_s2 140.6 against 76.2) because the
  denominator, the within-line excess, is zero to three decimals. See 4(d).
- `h7_bigram_repeat`: up to 0.011 apart (T7_s3 1.0051 recorded, 1.0157 here), five shuffles there against twenty
  here. T7_s3 sits 0.010 above the lower edge of the band (0.9954) in the recorded run. See 4(e).

## 2. Recount from results/b7.json

| candidate | fit reached /21 | held-out reached /26 | per seed (fit, held-out), seeds 1-5 |
|---|---|---|---|
| G | 5 | 11 | (5,7) (6,12) (5,6) (5,13) (5,10) |
| C | 15 | 15 | (16,16) (15,17) (15,16) (15,13) (15,14) |
| T7 | 12 | 14 | (12,14) (11,12) (13,15) (13,13) (11,15) |
| C7 | 19 | 16 | (16,17) (19,16) (17,16) (18,17) (18,16) |

Confirmed: identical to `results/b7.md`, item lists included. Group sizes are 21 fit (17 + 4), 16 old held-out,
5 H6, 5 H7. Every mark in the file was recomputed from the stored values and tolerances (battery: larger of 10% of
the real value and the autocopist spread; H6 25%; H7 as registered): no inconsistency.

Reached by neither T7 nor C7, confirmed (12): len=1, adjacent-page Jaccard excess, gallows initial, MZ peak
position, h6_class_k12, h6_lag1, h6_lag5, h6_lag20, h6_AB_jaccard, h7_lb_within, h7_lb_retained, h7_len_autocorr.

Items sitting on the 3-of-5 line: T7 `adj LD<=1` (3 seeds, fit; without it T7 has 11 and is a failed build) and
`len sd` (2 seeds); C7 `len sd`, `adj exact`, `adj LD<=1` (3 seeds each, fit) and `h6_lag5` (2 seeds, held-out;
one more seed and C7 has 17). No T7 held-out item is on the line.

Held-out items reached by C7 and not T7: `sc cover` (T7 0.73-0.75, real 0.65) and `types 1 page` (T7 0.14-0.16,
real 0.68). None the other way.

## 3. Decision rule

- Failed build (under 12 of 21 fit items reached): T7 has exactly 12, C7 19. Neither fails. T7's mean per seed is
  12.0 and two seeds (2 and 5) score 11; its tuning-seed score of 14 was a single trial out of 226 (the next best
  were 13) and did not hold at scoring.
- Held-out: C7 16, T7 14. The difference is two, so not "equal, or one item".
- **Reading that applies: "C7 reaches more: the plaintext carries structure the reuse process lacks. Against."**
  As registered. See the verdict for why it should not be relied on.

## 4. Departures from b7_PREREG.md

Already recorded and confirmed here: `SlotCipher7` drops out-of-table plaintext words; `tok` cached; real H7
values 0.9975 / 0.1865 / 0.0128 against 1.03 / 0.186 / 0.010.

(a) **Why the real e2 decay is 0.9975 and not 1.03.** The 1.03 is `results/e2.md` (0.0545 / 0.0530), computed by
`e2_vertical.py` on `ZL3b-n.txt` with the 295 tokens containing `?` or `@nnn;` left in their lines as
place-holders (they take up width and count as line-edge words). b7 scores the battery text, where those tokens
are removed. Reproduced both ways: 1.0296 on the raw layout, 0.9975 once the 295 tokens are dropped, to ten
decimals with either route. The `<->` flags are not the cause (identical by line id and by b7's by-index rule;
0.9959 with no line excluded). The shift is 13 similar pairs out of about 390; the page-bootstrap 95% interval of
the ratio is 0.88 to 1.13, so it is noise-sized. Note that `e2_PREREG.md` says such words are "dropped": the b7
figure is the one that wording gives, and e2's own script is the one that departs.
**Centring.** The candidates are generated on the battery text's skeleton, so the battery-text value is the right
centre; the registration quoted a number from a different tokenisation. Centring on the quoted values instead
(1.03, 0.186, 0.010) flips one mark in the whole file: G_s2 `h7_e2_decay` (0.7624, matched to not matched), which
takes G's held-out count from 11 to 10. **No T7 or C7 mark changes.**

(b) **T7's table is not built "exactly as C builds its code words".** C builds two word forms: prefix+core+suffix
for letters and letter pairs, and prefix+core+prefix+core+suffix for nomenclator words (`fresh(longer)` in
`b5_generators.py`). T7 has only the first. The registration's parenthesis ("prefix, core, suffix") matches the
code, so this is a flaw in the registered design more than a coding departure, but its first clause is false. In
C7 seed 1, 5,343 of 6,795 types and 8,534 of 34,774 tokens are words the three-slot form cannot spell.
**This is the finding that moves the headline** (section 5).

(c) `TableReuse.fresh` returns a duplicate (and unchecked) word after 500 failed draws, without warning. A table
asked for 2,000 words holds 1,378 distinct ones, 4,000 gives 1,643, 8,000 gives 1,834. The tuner's `n_types`
range above about 1,000 is therefore mostly empty, and table builds there take up to 27 s. No effect at the frozen
value (674 distinct of 674). Also: a reuse whose drawn distance exceeds the history falls through to a table draw,
and a modification that fails 20 times is copied unmodified; both negligible.

(d) `h7_lb_retained` is not a usable item when `h7_lb_within` fails: it is a ratio of two noise terms (values from
-78 to 141 in the file). It can only be matched by luck (C7_s5 at -0.108 missed the band by 0.02), and it fails
exactly when `h7_lb_within` fails, so the 26 held-out items contain one line-break item counted twice. As
registered; both candidates fail both; no effect on the difference.

(e) `h7_bigram_repeat` cannot tell the manuscript from a shuffle. The real value is 1.327 and the band is 25% of
it, 0.995 to 1.659; a text with no word-order structure scores 1.00 by construction and is marked "matched". T7
scores 1.005 to 1.04 and gets the mark on all five seeds. On the excess over 1 (0.327 +/- 25%) T7 would fail all
five and C7 all five (0.10 to 0.23). As registered; it would take one held-out item from each (13 and 15), so the
difference stays two.

(f) Warm start not in the registration: the C7 search starts from b6's frozen C6 parameters (17 of 21 at trial 0),
the T7 search from untuned defaults (11 of 21). 226 trials each, not 225. C7 thereby inherits the b5 and b6
tuning. It favours C7 on fit, where C7 leads by seven anyway.

(g) Small: the tie-break distance is capped at 6 per item (not stated); parameters are in two files, not
`b7_params.json`; the tuner's parameter ranges are not in the registration at all.

Checked and sound: fit / held-out membership (21 / 16 / 5 / 5); seeds (tuning 101, scoring 1-5); tolerances; the
3-of-5 rule; the hash check. **No leak of held-out items into tuning**: `b7_tune.py` computes only
`b5_tune.fit_items` and `b6_tune.target_items`, and its reference values and tolerances equal the scoring ones for
all 21 items to nine decimals. The tuner is deterministic: replayed here with every trial logged, it returns the
frozen T7 parameters and 14 of 21 exactly.

## 5. Is T7's vocabulary failure forced? Yes, by the slot inventory; not by n_types and not by a lazy tuner

- Slots: 12 prefixes x 14 cores x 19 suffixes = 3,192 combinations, **2,563 valid distinct words**. Reuse with a
  slot redrawn stays inside the same set.
- The manuscript: 6,986 types in 34,774 tokens (TTR 0.201). The TTR band (tolerance 0.093) needs TTR of at least
  0.108, that is **3,754 types**. T7's ceiling if it used every valid word is 0.074. Only 881 of the manuscript's
  types (21,555 of its tokens) can be spelled in three slots at all.
- Tuner range for `n_types`: 200 to 8,000, log-uniform. Chosen value 674, not at a boundary. The 150 random trials
  covered 202 to 7,827; the 75 refinements stayed between 316 and 1,491. So the range was explored; there was
  nothing in it to find.
- Across all 226 replayed trials: highest TTR 0.064; trials matching TTR 0, hapax/types 0, hapax/tokens 0,
  Heaps 6.

| n_types (random trials) | trials | fit mean | fit max | TTR max | hapax/types max | Heaps max |
|---|---|---|---|---|---|---|
| 200-400 | 38 | 6.8 | 11 | 0.043 | 0.29 | 0.59 |
| 400-800 | 30 | 7.4 | 13 | 0.053 | 0.27 | 0.69 |
| 800-1,600 | 24 | 8.3 | 13 | 0.060 | 0.36 | 0.62 |
| 1,600-3,200 | 31 | 7.9 | 12 | 0.062 | 0.34 | 0.67 |
| 3,200-8,000 | 28 | 7.7 | 13 | 0.064 | 0.39 | 0.67 |
| real (tolerance) | | | | 0.201 (0.093) | 0.679 (0.068) | 0.732 (0.081) |

Fit count does not depend on `n_types`. With the other six parameters frozen (tuning seed 101):

| n_types | fit /21 | TTR | hapax/types | Heaps | distinct words in table A | types in text |
|---|---|---|---|---|---|---|
| 200 | 7 | 0.032 | 0.17 | 0.48 | 200 | 1,101 |
| 400 | 13 | 0.037 | 0.15 | 0.49 | 400 | 1,287 |
| 674 (frozen) | 14 | 0.043 | 0.14 | 0.51 | 674 | 1,503 |
| 1,000 | 11 | 0.049 | 0.13 | 0.53 | 975 | 1,701 |
| 2,000 | 11 | 0.056 | 0.11 | 0.53 | 1,378 | 1,944 |
| 4,000 | 11 | 0.059 | 0.11 | 0.54 | 1,643 | 2,053 |
| 8,000 | 12 | 0.060 | 0.13 | 0.56 | 1,834 | 2,074 |
| 8,000, zipf 0.5, no reuse, overlap 0 | 9 | 0.063 | 0.17 | 0.55 | 1,834 | 2,203 |

- By contrast C7's table (seed 1) holds about 8,500 distinct words per language, 7,488 of them five-slot; the
  five-slot form allows 348,315 valid words.
- Consequence: four fit items (TTR, hapax/types, hapax/tokens, Heaps) and at least one held-out item (types on one
  page), probably two (self-citation cover, which a small vocabulary inflates), were out of T7's reach before
  tuning began. Whether a T7 given C's long word form would reach them was **not tested** here; that needs a new
  registration, since the present one is spent.

## What to change in the record

1. NOTES.md "Where T7 loses": state that the three-slot inventory caps T7 at 2,563 word types against 3,754
   needed, that C7's vocabulary comes from a word form T7 lacked, and that the registration's "exactly as C builds
   its code words" is false. Drop the suggestion that tuning failed to find it.
2. NOTES.md Reading: "evidence against the meaningless hypothesis ... of moderate weight" is too strong. The
   registered reading is "against", but the two-item held-out lead is the vocabulary handicap. Honest statement:
   b7 as built does not separate the families; T7 was a handicapped build at the failed-build floor.
3. Add deviations (c), (f) and the registered-design flaws (d), (e) to the Deviations list.
4. "Not checked. No independent re-implementation of b7 yet" can go: values, marks and counts reproduce.
