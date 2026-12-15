# v_e8: independent check of e8 (labels as single units of cipher C7)

14 Dec 2026. Script: `v_e8.py` (`PYTHONUTF8=1 python v_e8.py --extra-seeds`, prints JSON, writes nothing; about
5 minutes with the ten extra seeds because their tables are built fresh). Written from `e8_PREREG.md`. It imports the
generator (`b7_generators.SlotCipher7`) and nothing from `e8_label_units.py`. The manuscript side is parsed twice, with
a parser written here and with `e1_labels.clean`; both give identical counts. The class values are computed exactly
(every unit x form x table enumerated) and, separately, by redrawing the script's 20,000 draws with its seed rule.

## Verdict in short

1. The numbers reproduce exactly.
2. The script follows the pre-registration on the generator side. On the manuscript side it deviates once (text =
   P + C + R loci, the registration says paragraph text); the reading does not change.
3. The registered reading is "between", and that is right. But NOTES understates it: the "10.3% miss" exists only
   because the mixture was forced to reproduce the share exactly. The registration asks whether some mixture meets
   **both bands**, and a wide family does (about a quarter of the simplex).
4. Two things the reading does not say and should: (a) the class "list word by frequency" is itself a mixture, 32%
   of its weight being 1- and 2-letter Latin words written with short forms; (b) restricted to loci that hold one
   label word, which is what the registration's argument is about, that class meets both bands, which is reading U.
5. The share measure for list words is mostly produced by the generator's null tokens and the text length, so it
   says little about list words as such.

## 1. Reproduction

Redrawing the script's Monte Carlo (rng `seed*17+3`, 20,000 draws) gives every per-seed value in `results/e8.json`
to 1e-12. Exact enumeration agrees within Monte Carlo error.

| class | share in text, e8.json | exact | length ratio, e8.json | exact | sd over seeds 1-5 (share / ratio) |
|---|---|---|---|---|---|
| L letter (24) | 0.9867 | 0.9868 | 0.8693 | 0.8700 | 0.004 / 0.008 |
| P pair (60) | 0.9138 | 0.9128 | 0.8714 | 0.8720 | 0.004 / 0.010 |
| W list word (227) | 0.4246 | 0.4235 | 1.3677 | 1.3655 | 0.005 / 0.021 |
| Wf list word by frequency | 0.6083 | 0.6069 | 1.2246 | 1.2260 | 0.006 / 0.015 |

Manuscript, as the script computes it (labels = all L loci, text = P, C and R loci): 1,159 label tokens, 37,458 text
tokens, share 0.6230, lengths 5.270 / 4.978, ratio 1.0588. Reproduced with both parsers.

Seeds 6 to 15 (not registered, fresh tables): L 0.987 / 0.867, P 0.911 / 0.869, W 0.424 / 1.350 (range 1.334 to
1.370), Wf 0.608 / 1.213 (range 1.188 to 1.236). No seed changes any band decision for the script's observed point.
The result does not depend on the seed.

## 2. Script against pre-registration

| point | registration | script | effect |
|---|---|---|---|
| manuscript text | "the paragraph text" | P, C and R loci (37,458 tokens) | share 0.623 instead of 0.601; ratio 1.059 instead of 1.056. NOTES says so. No band decision changes |
| generated text | 34,774 words | 34,774 (P lines of the TSV skeleton) | matches. The script's manuscript text is 7.7% longer than the generated one; the registered one is the same length |
| classes L, P, W, Wf | letters; the 60 pairs; the list words uniform and by Pliny frequency | `c.table['A']` 1-letter keys (24), `c.bigrams` (60), `c.nomen` (227), frequency over all four streams | as registered |
| form | language A or B table, half each | `rng.choice('AB')` | as registered |
| band (b) | "within 10% of it" (the class mean) | `<= 0.10 * b` | as registered |
| reading string | U, V, or "between" | writes `'V or between'`; the choice is made by hand in NOTES | the json does not record the reading; the mixture arithmetic in NOTES is in no script |
| `prereg_sha256` | | d733818c... matches the file today | cannot show from the json that the file predates the script (untracked in git) |

No other deviation found. Two things the registration left open and the script settled silently:

- **The list holds short words.** 19 of the 227 list words have one or two letters (a, ab, ac, ad, at, de, e, ea, eo,
  et, ex, id, ii, in, ne, ob, se, si, ut). The table gives them short forms like letters and pairs, and 11 of them
  are the same table entry as a letter or one of the 60 pairs. They are 8% of W and 32% of Wf's weight. Split:

  | sub-class | share in text | length ratio |
  |---|---|---|
  | list words of 3+ letters (208), uniform | 0.373 | 1.415 |
  | list words of 3+ letters, by frequency | 0.431 | 1.412 |
  | list words of 1-2 letters (19), uniform | 0.973 | 0.828 |
  | list words of 1-2 letters, by frequency | 0.989 | 0.822 |

  So Wf's 0.61 / 1.22 is not "a list word" in the sense of a long form: it is 68% long forms (0.43 / 1.41) and 32%
  short forms that are in the text anyway. The table row "a list word, by frequency: share yes" is a mixture of
  the short and long classes already, the thing the registration said would not be fitted.
- **All tokens of all L loci.** The registration's argument is about one-word labels, its Observed line says "all L
  loci". 170 of 1,029 label loci hold more than one word and give 300 of the 1,159 tokens. See section 3.

## 3. Is the comparison fair

**Same measure on both sides?** Mostly. Both are exact-match shares against a set of text types and mean lengths
in EVA characters over the text's mean token length. Differences:

- Manuscript labels are tokens (833 types among 1,159 tokens; by type the share is 0.466 against P text and the
  length ratio 1.17). Simulated labels are independent draws, closer to types than to tokens. Using types moves
  the manuscript point to (0.47, 1.17), toward the long list words: W uniform then meets the share band (0.42) and
  misses length by 14%.
- Generated text mean length is 5.29 characters against the manuscript's 4.99, so the ratios hide a 6% difference
  in the denominator. In characters: labels 5.27; L forms 4.60, P 4.61, W 7.22, Wf 6.49.
- The generated text is 34% language A, 66% B, the label forms are drawn half and half. Share by table: W 0.35 (A)
  and 0.50 (B); Wf 0.54 and 0.67. Requiring the form to occur in text of its own language changes little (W 0.32 /
  0.49). A label set drawn in the text's proportions would put W near 0.45 and Wf near 0.63.

**What "occurs in running text" depends on.**

| manuscript definition | share | length ratio |
|---|---|---|
| script: tokens against P + C + R | 0.623 | 1.059 |
| registered: tokens against P | 0.601 | 1.056 |
| against P text of another folio only | 0.600 | |
| types against P | 0.466 | 1.172 |
| loci with one word only (859 tokens) against P | 0.542 | 1.126 |
| tokens of multi-word loci (300) against P | 0.770 | 0.858 |
| bootstrap over loci, 95% (registered definition) | 0.573 to 0.630 | 1.034 to 1.081 |

By label sub-type the spread is wide: L0 0.66 / 0.88, Lz 0.58 / 1.13, Lf 0.56 / 1.14, Ln 0.81 / 1.02, Lc 0.08 /
1.39 (36 tokens). "The labels" are not one population on these two measures.

**One-word loci.** With the registered text and one-word loci only, the observed point is (0.542, 1.126). Wf is
then 6.4 points off on share and 8.2% off on length: **both bands met, reading U**. (This rests on Wf's short
words, see section 2, and on my definition of a one-word locus: one dot-separated word in the locus, readable.)
The registered definition (all tokens) gives "between". The choice of definition decides between U and "between".

**Text length.** The share is not a property of the class, it grows with the text:

| generated tokens | L | P | W | Wf | long list words (3+) |
|---|---|---|---|---|---|
| 5,000 | 0.79 | 0.66 | 0.13 | 0.33 | 0.07 |
| 10,000 | 0.94 | 0.78 | 0.20 | 0.41 | 0.13 |
| 20,000 | 0.98 | 0.86 | 0.30 | 0.51 | 0.24 |
| 34,774 | 0.99 | 0.91 | 0.42 | 0.61 | 0.37 |
| 69,548 (skeleton twice) | 0.99 | 0.96 | 0.62 | 0.76 | 0.59 |

The manuscript share grows too (random subsamples of P text: 0.42 at 5,000 tokens, 0.49 at 10,000, 0.56 at
20,000, 0.60 at 34,774). At equal length the comparison is fair for the registered definition; the script's
P + C + R text is 7.7% longer than the generated text, worth about one point.

**Nulls.** 21.7% of generated tokens are nulls, a random form of a random unit. Counting only the non-null text,
the shares are L 0.98, P 0.87, W 0.17, Wf 0.44, long list words 0.10. So about 60% of W's 0.42, and nearly three
quarters of the long words' 0.37, comes from null tokens that happen to use a list word's form, not from the list
word being written. The W share measures (null rate x text length / table size) more than anything about list
words. This is a property of the tuned instance, and the registration's Limits paragraph only mentions the number
of forms.

**Tolerances.** 10 points and 10% are wide against seed noise (0.5 point, 1 to 2%) and against the sampling error
of the manuscript point (about +-3 points, +-2.3%), so no decision is a noise artefact. They are narrow against
the definitional spread above (0.47 to 0.62 on share, 1.06 to 1.17 on length).

## 4. The mixture and the 10.3% miss

NOTES: "about 38% letters and pairs with 62% list words gives the share and a length ratio of 1.18, which misses
1.06 by 10.3%". Reproduced: letters and pairs half each against W uniform, weight solved so the share equals 0.623
exactly: 37.9% short, length ratio 1.178, miss 10.1% of the mixture's value with exact class values (10.3% with
the Monte Carlo values is plausible; the arithmetic is in no script). Relative to the observed value the miss is
11.3%.

The construction is the problem. The registration's test for "between" is whether some mixture would meet **both
bands** (share within 10 points, length within 10%), not whether a mixture that reproduces the share exactly also
meets the length band. Under the registered bands:

- Same two components (L+P half each, W): every short weight from **38.3% to 56.8%** meets both. At 45% short the
  mixture gives 0.66 / 1.14, off by 3.5 points and 7%.
- Over the whole simplex of L, P, W, Wf on a 0.02 grid: **6,043 of 23,426 mixtures meet both** (script's observed
  point), 4,219 with the registered paragraph text. Best: 48% pairs, 48 to 50% list words: 0.67 / 1.12, off by 5
  points and 5%.
- Even with the share forced exact, a pairs-only short component passes: 40.8% P, 59.2% W gives 1.164, a 9.1% miss;
  letters and pairs in proportion to their number (24:60) gives 9.7%. Only letters-heavy or Wf-based exact-share
  mixtures miss.
- With the registered paragraph text (0.601 / 1.056) the exact-share miss is larger (11.9%), the both-bands
  interval is 38.9% to 52.8% short.

So "a mixture all but fits" is wrong in the cautious direction: mixtures fit, within the registered rules, and
"between" is the registered reading without any appeal to a near miss.

## 5. What the reading overstates and understates

- **Understated: the mixture.** See section 4. The condition for "between" is met outright.
- **Understated: Wf and one-word loci.** Under a defensible reading of "one-word labels" the registered rule gives
  U through Wf. NOTES does not report this split.
- **Overstated: "labels are shorter than this cipher's list words".** True of the 208 long list words (7.5
  characters against 5.3). But the list as registered includes the 19 short words, and Wf is only 14% too long.
  NOTES already says form length is a design choice of b5's table; with that, the length half of the test carries
  little.
- **Overstated: "labels are not single letters or pairs (those forms would nearly all be in the text)".** Holds
  for the pooled labels (0.60 against 0.91 to 0.99, far outside the band at every text length above 10,000). It
  does not hold by sub-population: tokens in multi-word loci are 0.77 / 0.86 and Ln labels 0.81 / 1.02, within
  about 14 points of P on share and at P's length. The pooled statement hides that.
- **The mixture explains nothing specific.** Any two-component account with one short frequent class and one long
  rare class lands on the line between them. Manuscript labels that occur in the text average 0.88 of the text mean
  length and those that do not 1.33; the mixture predicts 0.87 and about 1.42. That looks like a fit, but ordinary
  text does the same (types of the manuscript's own paragraph text average 1.28 of the token mean), so it does not
  separate the cipher account from labels being ordinary words. Length spread: observed sd/mean 0.39, a 45/55
  letter/list-word mixture 0.36; no contradiction, no support.
- **Scope.** One tuned instance; the W share is set by its null rate. A mixture reading has two free weights
  against two measured numbers, so "between" could hardly have failed once the classes straddle the observed point
  on both axes. The test could reject single classes; it had no power to reject mixtures. "Weak" in NOTES is the
  right grade; "not V" should rest on section 4, not on 10.3% being close to 10%.

## Numbers to carry

- Reproduction: exact (per-seed values identical to 1e-12).
- Registered manuscript point: 0.601 / 1.056 (script: 0.623 / 1.059). One-word loci: 0.542 / 1.126.
- Mixtures meeting both registered bands: 26% of the simplex grid; L+P against W from 38.3% to 56.8% short.
- Forced-share mixture: 37.9% short, 1.178, miss 10.1% (NOTES 10.3%).
- Wf = 32% short words (0.99 / 0.82) + 68% long words (0.43 / 1.41).
- Long list words in text: 0.37, of which 0.10 without null tokens; 0.07 at 5,000 tokens, 0.59 at 69,548.
