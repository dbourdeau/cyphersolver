# b7 pre-registration: table-and-reuse against the cipher with its untried mechanisms (13 Dec 2026)

Written before any b7 code. SHA-256 is stored in `b7_params.json` by the tuner and checked by `b7_score.py`.

## Question

b5 and b6 left the two families unseparated, with the cipher ahead on character and vocabulary items and the
copy-and-modify generator able to buy page-level structure only by losing character fit. b6 lists what was not
tried: joint tuning of old and new parameters, more tuning trials, a per-page topic pool for the cipher. b7 does
those for the cipher, and gives the meaningless family a generator that does not inherit the autocopist's morph
rules.

**Rule fixed now.** The meaningless family gains from b7 only if its candidate reaches strictly more held-out
items than the cipher's and no fewer fit items. If the cipher reaches more, that counts against the meaningless
hypothesis and is reported as such. A tie on held-out items is "not separated".

## What the designer has already seen (so this is not blind)

All 37 battery items and the five H6 items for G, G6, C, C6, and the e2 figures for G, C and the a4 autocopist
(13 Dec). T7 below was designed knowing that C's fit comes from its slot table and that page-level word MI is
where C fails. The H7 values for the manuscript other than the two e2 and line-break figures already in NOTES.md
have not been computed. No T7 or C7 output has been generated.

## Candidates

Allowed inputs as in b5: the glyph grammar of a4, the slot inventory of b5 (`PREFIX`, `CORE`, `SUFFIX`), the page
skeleton, each page's scribe, Currier language and section. No Voynich word types or frequencies.

**T7 (meaningless): table and reuse.** A table of `n_types` slot words is built exactly as C builds its code
words (prefix, core, suffix drawn with weights 0.6^rank). Language B's table keeps a word of A with probability
`overlap`, otherwise draws a fresh one with the slot ranks rotated by `ab_rot`. There is no plaintext. Each token:
1. with probability `p_reuse` a source token is taken from the tokens already written, at a distance back drawn
   from an exponential with mean `tau` tokens (the stream runs on across pages of the same language);
   with probability `p_mod` one of its slots is redrawn, otherwise it is copied as it stands;
2. otherwise a table word is drawn with weight rank^(-`zipf`).
Seven parameters: `n_types`, `zipf`, `p_reuse`, `tau`, `p_mod`, `overlap`, `ab_rot`.

**C7 (meaningful): b6's C6 plus a page topic pool, all parameters tuned together.** C6 as it is (b5's five
parameters `nomen`, `p_single`, `homo`, `overlap`, `p_null`; b6's `p_pool`, `p_sticky`, `ab_rot`) plus
`p_jump`: at the start of a page, with this probability the plaintext cursor jumps to a random place in the
section's books (a new subject for the page). Nine parameters.

## Tuning

Seed 101. One objective for both: the number of matched items among the 17 b5 fit items (groups a, b, c, f) and
the four b6 targets (adjacent repeats exact and LD<=1, adjacent-page Jaccard excess, first/second-half JSD), 21
items, b3 match rule; ties broken by summed distance in tolerance units. 150 random trials then 75 local
refinements for each candidate (b6 used 80 and 40). Nothing else is computed during tuning. Parameters are written
to `b7_params.json` with this file's hash before scoring.

## Scoring (once, seeds 1-5)

- **Fit (21):** the tuning items.
- **Old held-out (16):** the other battery items. Seen before for other candidates, never tuned on.
- **H6 (5):** class-bigram MI k=12, word MI at lag 1, 5, 20, A-versus-B Jaccard. Match within 25% of the real value.
- **H7 (5), new:**
  1. `h7_e2_decay`: p0 three lines up divided by p0 one line up (e2; real 1.03). Within 25%.
  2. `h7_lb_within`: edge-glyph MI excess within lines (d1_linebreak; real 0.186). Within 25%.
  3. `h7_lb_retained`: share of that excess retained across line breaks (real 0.010). Within 0.10 absolute.
  4. `h7_bigram_repeat`: share of adjacent word pairs whose pair occurs more than once in the text, divided by the
     same share after a global shuffle. Within 25%.
  5. `h7_len_autocorr`: correlation of the lengths of adjacent words. Within 25% of the real value or 0.02 absolute,
     whichever is larger.
- An item is **reached** if at least 3 of 5 seeds match. **Held-out = old held-out + H6 + H7 (26 items).**
- voynich_A and voynich_B are scored against the whole text as calibration; G and C of b5 are re-scored beside
  T7 and C7.

## Readings fixed in advance

- T7 reaches more held-out items than C7 and at least as many fit items: a table and a reuse rule with no
  plaintext describe the measured structure better than a cipher of Latin given the same table and more
  parameters. For the meaningless hypothesis; it shows sufficiency of a meaningless process and insufficiency of
  this cipher, not absence of content.
- C7 reaches more: the plaintext carries structure the reuse process lacks. Against.
- Equal, or the difference is one item: not separated.
- Either candidate reaching fewer than 12 of the 21 fit items is reported as a failed build, and the comparison is
  not interpreted.
- Items no candidate reaches are listed: they are what neither family explains.

## Deviations

(none yet)
