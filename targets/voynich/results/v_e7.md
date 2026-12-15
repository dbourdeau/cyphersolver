# v_e7: independent check of e7 (one-word-per-word codes of real texts)

13 Dec 2026. `v_e7.py` (own loader, own homophone allocation, own next-word predictor, own lag-1 MI; imports nothing
from the project), `python v_e7.py` then `python v_e7.py --supp`; output `results/v_e7.json`. Checked against
`e7_PREREG.md`, `e7_wordcode.py`, `results/e7.json`, `e7.md`, `e7_posthoc.json`. The Nulls rows were not re-run.

## Verdict

Every number reproduces. The formal reading X is what the pre-registered rule gives, but its wording ("more
predictable than the manuscript with as many forms as the vocabulary allows") is not what happened: full homophony
overshoots, and a partial allocation lands inside tolerance. The post hoc claim is numerically right and weak: it
holds for 4 of the 5 texts on the pre-registered slice, it depends on the slice and on the 300-type cap of the lag-1
measure, and **no word-for-word code tested matches the other token-level items: all fail the adjacent-repeat rate
and the Zipf slope, most fail hapax share and one-page share.**

## (1) Numbers

Manuscript, own code: tok pred 0.02433, lag-1 MI excess 0.1515 (e7: 0.1511), 6,986 types, 34,774 words.

- 29 texts. Types, plain tok pred and full-homophone type counts and tok pred agree with e7.json to every digit
  (max difference 0.0000). Lag-1 agrees within 0.0016 (different shuffles).
- Plain tok pred, texts within budget: 0.060 to 0.251. Confirmed.
- Full homophones: 0.0016 to 0.0141. Confirmed.
- Post hoc rows: all 20 reproduce (types exact, tok pred exact, lag 1 within 0.002). Vulgate phi 0.2: 6,669 types,
  0.0311, 0.165. Italian phi 0.5: 7,300 types, 0.0211, 0.138. Both inside both tolerances.
- Ties in the predictor (b3 takes the first-seen successor): splitting ties evenly changes nothing beyond 0.001.
- `#k` suffix and the vocabulary cap: no bug. Each form is its own token; the 300-type vocabulary is built over forms;
  everything else is one out-of-vocabulary class. What homophony does to the measure is move mass into that class
  (Vulgate: 37% of tokens plain, 50% at phi 0.2, 76% at phi 1; manuscript 38%). The negative values at full homophony
  (to -0.08) are a plug-in artefact (the real table occupies fewer cells than the shuffled one), not anticorrelation.

Not said in e7.md: `corp_la_227` plain has tok pred 0.032 and lag 1 0.113, inside the tok tolerance with no code at
all; it is excluded only by its 11,705 types. So "plain texts are 0.06 to 0.25" is true of the within-budget texts
only. Does not move X (the rule requires within budget).

## (2) Is the comparison fair?

- **Gutenberg boilerplate: not in any slice.** The slices of the five texts end at 26% to 65% of the file; the
  licence text is before and after. No effect.
- **`corpus_it` is noisy OCR of mixed Italian and Latin.** In the slice 3.6% of tokens are single letters (`u`, `s`,
  `r`, `i` fragments beside the real `a`, `e`), words are split ("bri eue", "im periale"), and 22 of 174 200-word
  windows have more Latin than Italian function words. OCR fragments and two languages act as free extra forms and
  inflate the type count (6,915, the highest within budget). Italian is the text that fits best below; that fit is
  not evidence about clean Italian. Moves the weight of the post hoc claim for Italian, not the pre-registered X.
- **The 20% start matters for the post hoc claim, not for X.** Plain tok pred stays 0.056 to 0.165 at every offset
  tried (0 to 60%). Type counts move a lot (Vulgate 6,416 to 7,320; Italian 5,965 to 7,773, over budget at 40% and
  60%). Whether a joint phi exists (grid step 0.05, seed 1):

  | text | offsets with a joint phi | without |
  |---|---|---|
  | bible_lat | 20%, 40%, 50% | 0%, 10%, 30%, 60% |
  | corpus_it | 0%, 10%, 20%, 30%, 50% | (40%, 60% over budget) |
  | corp_en_2701 | 0%, 10%, 20%, 50%, 60% | 30%, 40% |
  | corp_fr_62215 | 10%, 20%, 30%, 40% | 0%, 50%, 60% |
  | corp_de_50285 | none | all six |

  The Vulgate result holds on 3 of 7 slices: the pre-registered 20% slice happens to be one of them.
- **The lag-1 match depends on the 300-type cap.** Manuscript lag 1 is 0.151 at cap 300, 0.152 at cap 1,000, 0.177 at
  cap 3,000. At cap 1,000 or 3,000 the Italian code has no phi inside both tolerances (lag 1 never falls below 0.205);
  English and French lose theirs; the Vulgate keeps one, moved to phi 0.55 to 0.65. Moves the post hoc claim for
  Italian, English and French.
- **The joint match is close to guaranteed in form.** Lag-1 excess falls continuously from 0.5-0.9 (plain) to below
  zero (full), so it crosses 0.151 at some phi for every text; the tok window is wide (Vulgate phi 0.175 to 0.675,
  Italian 0.175 to 0.725). Two curves crossing two bands with one free parameter is a low bar.
- The tokeniser splits at apostrophes (l'homme, don't), which adds predictable function-word pairs in French, Italian
  and English. Small; not corrected.

## (3) Is there a phi with both inside tolerance, and what else holds there?

Tolerances: tok pred 0.0243 +/- 0.0090, lag 1 0.151 +/- 0.038, hapax share 0.679 +/- 0.068, Zipf -1.041 +/- 0.137,
adjacent exact repeat 0.0084 +/- 0.0008, one-page share 0.682 +/- 0.068, types 6,986 +/- 10%. Grid 0.025, five seeds.

| text | joint phi (seeds agreeing) | at phi | types | tok pred | lag 1 | hapax/types | Zipf | adj. repeat | one page |
|---|---|---|---|---|---|---|---|---|---|
| manuscript | | | 6,986 | 0.0243 | 0.151 | 0.679 | -1.041 | 0.0084 | 0.682 |
| bible_lat | 0.175 to 0.25 (4-5 of 5) | 0.225 | 6,701 ok | 0.0281 ok | 0.134 ok | 0.578 **fail** | -0.779 **fail** | 0.0005 **fail** | 0.605 **fail** |
| corpus_it | 0.375 to 0.525 (4-5 of 5) | 0.45 | 7,261 ok | 0.0211 ok | 0.147 ok | 0.612 ok (edge) | -0.747 **fail** | 0.0002 **fail** | 0.624 ok (edge) |
| corp_en_2701 | 0.2 to 0.25 (3-5 of 5) | 0.225 | 6,728 ok | 0.0168 ok | 0.161 ok | 0.568 **fail** | -0.861 **fail** | 0.0007 **fail** | 0.590 **fail** |
| corp_fr_62215 | 0.15 only (5 of 5) | 0.15 | 5,536 **fail** | 0.0178 ok | 0.150 ok | 0.530 **fail** | -0.796 **fail** | 0.0011 **fail** | 0.545 **fail** |
| corp_de_50285 | **none** | 0.15 (nearest) | 6,394 ok | 0.0143 **fail** | 0.178 ok | 0.608 **fail** | -0.900 **fail** | 0.0009 **fail** | 0.625 ok |

Plain texts for reference: Zipf -1.00 to -1.10 (all inside), adjacent repeat 0.0004 to 0.0021 (all fail), hapax share
0.57 to 0.64, one-page share 0.59 to 0.66.

**Plainly: no word-for-word code of any of these texts matches all of them at once.**

- Adjacent exact repeats fail everywhere by a factor of 8 to 40 (0.0002 to 0.0011 against 0.0084). The plain texts
  already fail it and homophones can only lower it.
- Zipf slope fails everywhere once homophones are added (-0.75 to -0.90 against -1.04). This is structural: forms
  given in proportion to frequency, which is what lowers predictability, flatten the head of the distribution. The
  plain texts pass Zipf and fail predictability; the coded texts pass predictability and fail Zipf.
- Checked at every joint phi, not only the one tabulated: Zipf -0.73 to -0.89, adjacent repeat 0.0002 to 0.0011.
  The Italian hapax share drops below the tolerance edge (0.611) from phi 0.475.
- Hapax share and one-page share fall with homophony (hapax words gain no forms, frequent words gain non-hapax
  forms). Only the OCR Italian stays inside, at the edge.
- German has no phi: tok pred is already too low (0.0143) where lag 1 comes into range.

## Effect on the headlines

- **Pre-registered X:** stands by its rule (no within-budget text inside tolerance when plain or with all spare
  forms). Its stated meaning, that such a code is too predictable, is wrong in direction for the homophone arm.
- **Post hoc "Vulgate and Italian inside both tolerances":** true on the 20% slice with the 300-type cap. Not robust
  for Italian (cap, OCR), slice-dependent for the Vulgate (3 of 7 slices). It shows that tok pred and lag 1 do not
  exclude a word-for-word code; it does not show that such a code fits.
- **What does exclude it, from this check:** adjacent repeat rate and Zipf slope, in all five texts, at every phi
  that satisfies the first two.
