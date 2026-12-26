# Merging the tables of the Vienna code, 1796-1809: rules fixed before any decision

Written on 26 December 2026, hashed in `FREEZE-1.txt` on our machine (no third-party time stamp) before `merge.py` was run.

**Known beforehand.** `disagreements.tsv` (the list only); the notes of `../spaen1804/` and `../vienna1808/`; the verdicts of PR #4303 on the 31 values that differ from v4; issue #3908; its remark that `485+` would be *hof*; the share of v4 on the five letters of 1808-1809.

## 1. Same code or not (`same_code.py`)

Tables are merged only if they are the same code. Two tests, each against controls:

- shared codes with the same value, against 10,000 shuffles of the values of one table. Needed: more than the best shuffle and at least 5;
- the table of one set applied to the letters of the other, sure values in place, against 200 permuted tables. Needed: more than the best permutation, and at least 0.60.

When the marks of two sets are not matched already, the best of the 120 matchings is taken, in the controls too.
Passing the first test, or the second, is enough. A set that passes neither is **not merged**.

## 2. Values on which the sources agree

A code whose sources give one value (after `hae.norm`) takes it. It is sure if a source has it sure (class X of Team CIARA counts as sure). It becomes sure also if Team CIARA and one of our tables, made apart, give the same probable value.

## 3. Disagreements

Candidates: every value given by a source, and *hof* for `485+` (PR #4303). All 151 disagreements go through the same rule, spelling and cuts included.

- Letters: the 20 training letters of `sources.py`. **N° 27 (1809) and N° 48 (1808) are left out of everything until the test.**
- The training letters are aligned with the undisputed sure values only. Around each place of the disputed code, a window of 12 groups on each side is kept with its slice of the clear copy.
- For each candidate, the windows are aligned again with the candidate as a sure value. n = places where it falls exactly (state `match`); N = places; S = sum of the alignment scores.
- A candidate is **eligible** if n is at least 2 and at least two thirds of N.
- The eligible candidate with the highest S wins if (a) its S is at least 1.0 above that of every other candidate, and (b) its S is above the 99th percentile of 200 witnesses: values drawn from the sure values of the same length, other than the candidates.
- Otherwise the code is **open**: all its values stay listed, none is used as sure. A code met once is always open.

No value is changed by hand. Where the result looks wrong, it is said, not corrected.

## 4. Joint extension

`hae.extend`, unchanged, on the 20 training letters together, starting from the table of parts 2 and 3. Open codes start without a value, and what the extension proposes for them is discarded. This gives values to codes met once in 1798, once in 1804 or 1808.

## 5. Test

One run, on N° 27 and N° 48, after `merged_key.tsv` and the scripts are hashed (`FREEZE-2.txt`). Tables: v4, v5, the union (parts 2 and 3), the merged table (with part 4). For each: groups with a sure value; sure values in place; words of the clear copy whose every letter falls in the slice of a sure value in place.

**Main test:** the sure values that the merged table adds to v5. Passed if at least 0.60 of their occurrences are in place, and more than the 99th percentile of 200 permutations of the added values among themselves.

**Second measure**, for the letters of 1804 and 1808 that are in the training set: each is left out in turn, v5 is extended by `hae.extend` on all the other training letters, and the same figures are taken on the letter left out.

## 6. Limits known in advance

The two test letters have 383 groups. Their clear copies are known and were in the repository. The transcriptions of 1808-1809 are Team CIARA’s, read once. Nothing here is a new reading: every letter has a clear copy of the time.
