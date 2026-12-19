# e9: the cost of the surviving cipher against keys actually used (pre-registration)

Written 14 Dec 2026 before `e9_cost.py` exists or is run. A cost comparison, not a test of meaning: it cannot show
the text has no content. It asks whether the one cipher shape still standing (C7, `b7_params_C.json`) needs a key of
a size anyone is recorded as having used.

## Measures

1. **T**, the number of (unit, form) entries in C7's table for one language (table A), and **T2**, the number of
   distinct forms over tables A and B together. From `b7_generators.SlotCipher7(seed, **params)`, seeds 1 to 5, mean.
2. **U**, the number of distinct table forms that occur in a manuscript-length run (`generate` on the real
   skeleton), seeds 1 to 5, mean; and the share of T2 never used.
3. **Period key sizes** from this repository's own records: every `targets/*/profile.json` whose
   `system.distinct_symbols` is a number, with the earliest `documents[].year`. Bands: year <= 1500 (P15), and
   year <= 1700 (P17). For each band: count, median, 95th percentile, maximum, and the names of the three largest.
   Also `system.nomenclator.entries` where it is a number, same bands.

`distinct_symbols` counts the signs seen in the ciphertext, so it is a lower bound on the key. Where a key sheet
survives the number is the key's. This bias makes period keys look smaller than they were; it is stated with the
result and the three largest records are opened and checked by hand before the reading is written.

## Readings, fixed now

- **Within period practice:** T <= 2 x max(P15).
- **Large, but within later practice:** T > 2 x max(P15) and T <= max(P17).
- **Outside recorded practice:** T > max(P17) and T >= 10 x max(P15).
- Anything else: **between**, reported with the numbers.

Whatever the reading, it bears on cost only. A scribe could use a rule to make forms instead of a table; then the
table size is not a cost, and the question moves to whether such a rule is a cipher that can be read back. That
caveat goes with the result.
