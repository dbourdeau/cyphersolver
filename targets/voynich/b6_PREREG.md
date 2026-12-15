# b6 pre-registration: mechanisms for the three page-level failures of b5 (written 29 Nov 2026, before any b6 code or score)

Question. b5 left three structures that neither generator reached under any seed: (1) adjacent repeats
(exact 0.0084, LD<=1 0.0422), (2) adjacent-page vocabulary overlap (Jaccard excess 0.0370), (3) first-half
against second-half glyph-bigram drift (JSD 0.0624). Do small, declared mechanisms for exactly those three
reach them without losing what b5 reached, and do they carry the structures b5 and b6 never targeted?

Honesty about what is still held out. Every one of the 37 battery items was scored in b5, so none is untouched.
b6 therefore uses three tiers:
- **Target items (4):** d_adj_exact, d_adj_ld1, j_jacc_excess, k_jsd_halves. The new parameters are tuned on these.
- **Guard items (17):** the b5 fit items. The b5 parameters are frozen and not re-tuned; a b6 candidate that
  falls more than 2 below its own b5 fit count (G 5-6/17, C 15-16/17) at the tuning seed is rejected.
- **New held-out items (H6, 5), never computed before tuning and not in the 37-item battery:** word-class
  structure and word-level MI at distance (`d1_wordclass.py` code: k=12 class-bigram excess; lag-1, lag-5, lag-20
  word-MI excess) and A-versus-B vocabulary sharing (Jaccard of word types, 10,000-token samples). Match rule for H6:
  within 25 % of the real value. The other 16 old held-out items are reported but, having been seen, are not
  interpreted as a test.

## Candidates (same two families, b5 parameters frozen at b5_params.json)

Allowed inputs as in b5: glyph grammar of a4, page skeleton, each page's scribe, Currier language and section. No
Voynich word types or frequencies. At most **3 new free parameters** per candidate.

**G6 (meaningless).** b5's DriftCopist plus:
1. `w_prev`: when the source is not the current page, probability of drawing it from the previous page's lines
   (the scribe copies from the facing page). Targets (2).
2. `p_stay`: probability that the eye stays on the source token just copied (same line and position), so the same
   source is morphed again. Targets (1).
3. `p_lang`: probability that a substitution follows the language's habitual replacement table (one fixed random
   table per Currier language, drawn once, as the per-scribe `habit` already is). Targets (3).

**C6 (meaningful).** b5's SlotCipher plus:
1. `p_pool`: at a word boundary, probability of re-emitting a word from the last 200 plaintext words of the
   stream (across page boundaries) instead of the next word of the text: the page-level recurrence of a name or a
   property that real topical prose has and a sequential excerpt lacks. Targets (2).
2. `p_sticky`: probability that a homophone choice repeats the previous choice for that unit (scribe habit).
   Targets (1).
3. `ab_rot`: language B's fresh slot groups are drawn with the slot-weight ranks cyclically rotated by `ab_rot`
   places (an integer 0-6), so the two tables favour different prefixes, cores and suffixes. Targets (3). It does
   not say which glyphs.

## Tuning and scoring

Random search then local refinement at tuning seed 101 on the target items, with the guard rule above; parameters
written to `b6_params.json` together with the SHA-256 of this file, **before** `b6_score.py` runs (it refuses to
run if the hash differs). Scoring seeds 1-5, b3 battery and match rule unchanged, H6 added, G and C of b5 re-scored
beside G6 and C6, voynich_A and voynich_B as calibration.

## What each result would mean (written now)

- A target is **reached** by a candidate if at least 3 of 5 seeds match it.
- Target items reached, guard held, H6 mostly matched: the mechanism is a sufficient description of that structure
  for this family; says nothing about meaning.
- Target items reached, H6 not: the mechanisms are patches that fit their own targets and nothing else.
- Target items reached only by a candidate that breaks the guard (e.g. sticky homophones wreck Zipf): the family
  cannot hold both; report which.
- Neither reaches: report which target and the best value any parameter setting gave.
- A candidate matching all four targets and at least 4 of 5 H6 items is "reproduces"; the family that does so
  with fewer parameters is the more economical. That is not evidence for or against meaning: both are known to
  fit by construction on the items they were built for.

## Deviations

(none yet)
