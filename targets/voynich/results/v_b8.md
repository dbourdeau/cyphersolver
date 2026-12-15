# v_b8: independent check of b8 (cipher machinery with a plaintext that means nothing)

13 Dec 2026. Script `v_b8.py` (commands `inspect`, `recount`, `items`, `fair`), numbers in `results/v_b8.json`.
Tables were rebuilt in a private empty cache; no existing file was changed.

## Verdict

The headline counts stand: S1 18 fit / 16 held-out, S2 19 / 16, C7 19 / 16. The code does what the registration
says. No error moves a headline. Three points weaken how much the result says:

1. "No separation" is close to forced by the cipher's design, not by `p_jump`. With sequential reading (`p_jump` = 0)
   ordered and shuffled Latin are still indistinguishable. The NOTES sentence that puts it on `p_jump` is not supported.
2. S1's reading N sits on its threshold (18 fit, with two of those items at exactly 3 of 5 seeds).
3. S2 is not free of Latin words, against the registration's wording. This does not move a count.

## 1. Does `b8_generators.py` do what was registered? Yes

Checked on instances built at seeds 1 to 5 (`inspect`).

**S1 (Shuffled7).** Table, nomenclator and pair list are equal to C7's at every seed. The nomenclator is Pliny's 227
most frequent words. Each stream is a permutation of C7's stream (0.3 to 0.5% of positions unchanged), and replaying
`random.Random(seed * 13 + 5)` over the sorted stream names gives the same order.

**S2 (Invented7).** The monkeypatch works and is undone afterwards (`g5.STREAMS`, `g5.pliny_words`,
`g6._CACHE_DIR` restored).

- Streams are exactly `invented_streams(seed)`; lengths equal Pliny's (76,555 / 17,363 / 7,386 / 15,874), types within
  about 1% (herb 15,932 against 15,991 at seed 1).
- Nomenclator = the 227 most frequent invented words; pair list = the 60 most frequent pairs of the invented words;
  table keys = 24 letters + those pairs + those words. The table differs from C7's.
- No stale or Pliny table is loaded: the author's cached pickles (`b6cache/` for C7, `b6cache/b8_S2/` for S2, seeds 1
  to 5) are equal to fresh builds made in an empty cache.

Departures, none moving a headline:

- **"No Latin words" is not literally true.** About 4% of invented types (1,136 of 28,157 at seed 1) and 8 to 18% of
  invented tokens are real Pliny words, because the trigram chain re-creates short Latin words (`et`, `que`, `ad`,
  `cum`, `quae`). In the nomenclator 38 to 51 of 227 words are real Pliny words, against 26 to 29 expected for
  invented types of the same lengths, and 18 to 22 are in Pliny's own nomenclator. The excess comes from the
  generator (short high-probability words are invented in several streams and their counts add up), not from a leak.
- **The Simon stream is not stationary.** The first invented word of a stream takes a large share: at seed 1 the herb
  stream opens `tatus tatus tatus et tatus et et et mis tatus ...` (20 of the first 40 tokens). Mean token length is
  6.1 to 6.7 letters against Pliny's 5.9, and the nomenclator covers 33 to 35% of tokens against 39.6%. Registered
  as written; noted because S2's "plaintext" is far more repetitive than a text.

## 2. Recount: confirmed

- `FIT` (21), `OLDHELD` (16), `H6` (5), `H7` (5) rebuilt here equal `b7_score`'s lists.
- Marks recomputed from the stored values with `results/b7.json`'s real values and tolerances: 0 differences in 470
  marks. b7's `tol_full` equals the b3 rule recomputed from b7's own values. Parameters in `b8.json` equal
  `b7_params_C.json`; the pre-registration hash matches.

| | fit reached | held-out reached | per-seed fit | per-seed held-out | means |
|---|---|---|---|---|---|
| C7 (b7) | 19 | 16 | 16, 19, 17, 18, 18 | 17, 16, 16, 17, 16 | 17.6 / 16.4 |
| S1 | 18 | 16 | 17, 19, 17, 18, 17 | 16, 17, 14, 16, 16 | 17.6 / 15.8 |
| S2 | 19 | 16 | 16, 18, 17, 18, 18 | 15, 16, 16, 15, 16 | 17.4 / 15.6 |

C7 reaches and S1 does not: adjacent LD<=1 only (3 seeds against 2). Nothing else differs in the reached lists.

**Fragility.** Items at exactly 3 of 5 seeds: C7 `b_len_sd`, `d_adj_exact`, `d_adj_ld1`; S1 `b_len_sd`,
`d_adj_exact`, `h_peak_R`; S2 `b_len_sd`, `c_hapax_types`, `d_adj_ld1`. S1's 18 fit is the registered minimum for
N; one seed flipping on `b_len_sd` or `d_adj_exact` would make it a "fit-only loss". The held-out counts have a
margin of one. Per-seed held-out means are 0.6 and 0.8 items below C7's.

## 3. Five items recomputed with separate code: exact

S1 seed 1 and S2 seed 1 regenerated; type/token ratio, share of types occurring once, mean word length, adjacent
exact-repeat rate and share of types on one page all equal `results/b8.json` to the last digit (for example S1 TTR
0.194427, S2 one-page types 0.619270). The whole pipeline also reproduces the stored C7 seed 1, S1 seed 1 and S2
seed 1 values on all 47 items (largest difference 1e-16).

## 4. Fairness: is "no separation" forced?

**Largely yes, and the cause is the homophone table and the nulls, not `p_jump`.**

Why the plaintext cannot show much:

- One plaintext word becomes about four written words (about 7,550 Pliny words read, plus pool repeats, for 34,774
  written words). So about three quarters of adjacent written pairs lie inside one plaintext word, where S1 leaves
  the order untouched.
- A repeated unit gives the same written word with probability about 0.12 (36 forms, 17% sticky, 22% nulls).
- S2 copies from Pliny exactly what passes through the cipher: letter trigrams (so unit frequencies), stream length
  and types/tokens.

**Which of the 47 items could respond to plaintext order under this cipher.**

- Cannot (27): the six character entropies, the four length items, Zipf, TTR, both hapax items, both slot-grammar
  items, the five line-position items (the cipher does not know where lines are), character 3-gram bits, both JSD
  items, A/B Jaccard, both line-break items.
- Could in principle (20): Heaps, the two adjacency items, the five self-citation items, the two MZ items, token
  prediction, the two page items, class k12 and lags 1, 5, 20, e2 decay, bigram repeat, length autocorrelation.
- Vocabulary (S2) could show only through the shape of the word-frequency curve and the nomenclator's share, since
  letters and types/tokens are copied.

**The battery itself can see order.** Plain Pliny poured into the page skeleton, ordered against shuffled: lag 1
0.288 against 0.003, class k12 0.077 against 0.000, bigram repeat 2.11 against 0.99, MZ peak R 0.130 against 0.005,
token prediction 0.065 against 0.029, adjacent exact 0 against 0.0048, e2 decay 0.77 against 1.05. The cipher erases
all of it.

**Sequential reading, ordered against shuffled Latin, seeds 1 to 3 (`fair`).** "Shuffled (same words)" shuffles only
the words the ordered run read; "whole stream" shuffles as S1 does.

| cipher | fit, ordered | fit, shuffled | held-out, ordered | held-out, shuffled | items whose mark differs in 2+ seeds |
|---|---|---|---|---|---|
| C6 (b6 parameters), same words | 18, 18, 15 | 18, 16, 16 | 16, 16, 16 | 16, 16, 16 | none |
| C6, whole stream | 18, 18, 15 | 18, 17, 16 | 16, 16, 16 | 16, 17, 16 | hapax/types, in favour of shuffled |
| C7 parameters with `p_jump` = 0, same words | 16, 19, 17 | 17, 19, 17 | 17, 17, 14 | 17, 16, 14 | none |

- **No item where ordered Latin beats shuffled Latin on marks**, in either cipher.
- With C7's parameters and no jumps every one of the 20 order-capable items differs by less than its seed spread
  (lag 1 0.067 against 0.068; MZ peak R 0.283 against 0.284; adjacent Jaccard excess 0.050 against 0.047).
  So `p_jump` is not what hides the order.
- With C6's parameters (nomenclator 1,349, 23 forms, 3.5% nulls) a faint order effect exists in the values: lag 1
  0.094 ordered against 0.089 shuffled and bigram repeat 1.179 against 1.157, same direction in all three seeds,
  both toward the manuscript (0.151 and 1.327). Heaps moves too (0.763 against 0.727, a fit item, both in band).
  None is near a tolerance edge: the lag 1 band is 0.113 to 0.189 and both miss it.
- Lag 1 stays at 0.09 after shuffling: the written-word sequence structure comes from spelling inside plaintext
  words, not from syntax.

**What this means for b8's reading.** N is correct as registered, and the claim "the battery cannot tell" is right.
It is a statement about this cipher family (many forms per unit, sub-word units) as much as about the battery: the
same items separate ordered from shuffled plain Latin strongly. The explanation in NOTES ("C7's `p_jump` (0.75)
already scatters the reading position") should be replaced by: the table's 36 forms per unit, the nulls and the
spelling-out of words leave nothing of the word order for these items to measure, with or without jumps.

## Not checked

The 42 other items were not re-implemented (their values were reproduced with the author's functions
only). Three seeds for the fairness runs; small order effects below about one seed spread would not be seen.
