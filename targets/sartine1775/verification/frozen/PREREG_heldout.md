# Held-out test plan: the Sartine-La Vallée code of 1774-75 (written before the key is built)

Written 9 Dec 2026 by an AI agent (Claude Opus 5.5), before any key was built from the training set below.

## What is known when this is written
- Three letters of Sartine to La Vallée in 22PO/A/6 use one numerical code (values seen up to about 680):
  24 Oct 1774 (ff. 99v-100r, about 226 groups, with a period decipherment on f. 103r);
  26 June 1775 (the target, ff. 138r-147v, several thousand groups, no decipherment found);
  14 Aug 1775 (ff. 153r-157v, 1,187 groups, with a period decipherment on ff. 158r-159v).
- A trial joint alignment of all eight paragraphs of the 14 Aug pair was run once (work/r1_*). It showed the
  code is syllabic with words (e.g. 222 = de, 109 = qui). That run touched paragraph 8, so paragraph 8 is used
  below only as a secondary test, and its result will be reported with that caveat.
- The 1774 pair was looked at by hand before this plan (a handful of guesses such as 281 = les, 245 = par,
  589 = la); no key was built from it. It is the primary test.

## Training set
14 Aug 1775 paragraphs 1-7 (cipher f153r.1 to f157r.9, plain f158r.1 to f159r.28) only. Key = for each group, its
value in the final alignment (majority over occurrences); groups never seen in training are unknown.
The key file is frozen (sha256) and the hash sent to FreeTSA before the test is run.

## Test sets (never used to build or tune the key)
- T1 (primary): 24 Oct 1774, cipher ff. 99v-100r (226 groups) against the period decipherment on f. 103r.
- T2 (secondary, see caveat): 14 Aug 1775 paragraph 8 (cipher f157r.10 to f157v.2, 77 groups) against plain
  f159r.29 to f159v.4.

## Measure (code/heldout_measure.py, written before the key)
- Decode each test cipher with the frozen key: known group -> its value, null -> nothing, unknown group -> '?'.
- Normalise both texts (lowercase, accents stripped, letters only; '&' = et). Remove the stamp-covered and
  unread spans of the 1774 decipherment from the reference (they are marked [..]).
- S = letters of the reference matched in order by the decode (difflib matching blocks, autojunk off) / length of
  the reference. Unknown groups can only lower S.
- Null: 1,000 keys made by shuffling the frozen key's values among its groups (same groups, same multiset of
  values), each scored the same way. Fixed random seed 1775.
- Also reported: share of test tokens whose group is in the key.

## Pass mark (fixed now)
For each test set: S >= 0.70 and S greater than the highest of the 1,000 null scores.
A miss on T1 is reported as a miss.
