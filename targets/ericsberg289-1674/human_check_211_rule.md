# Tie-break rule for `human_check_211.tsv`

**This rule was written after the person's answers and the overall counts were known** (equal to A 6, to B 6, compatible with both 7, neither 1; controls 7 of 7). It is therefore not blind on those points. It was written and hashed before its effect on the glosses and on the table was computed. This is an English rendering of the French original (SHA-256 `9dcf4b21272f680892f89d53e26406ebda7286b48074a75564c326a11e10cc1a`, not in this repository).

## The check

One person was shown 27 positions on image crops: 20 where readers A and B differ (images 123-132, letters of 30 October and 18 November 1674) and 7 controls where they agree, mixed in and not identified as controls. For each, the offered choices were candidate numbers in shuffled order, not attributed to a reader (for a disagreement, taken from the readings and notes of A and B), plus "other" and "illegible". No choice was preselected, and the person reported not having seen the expected control readings. All 7 controls were read as A and B had read them.

## Voices

Three voices per position: reader A, reader B, the person. Controls are not voices. A transcription of A or B counts for a number v if it writes v, or lists v among its alternatives `{a|b}`, or writes v with an added doubt mark `?` (removing the `?` gives exactly v: `10?8` counts for 108). A `?` written **in place of** a digit counts for no digit (`2?5` does not count for 215; `?66` does not count for 366).

## Status

- The person's number plus at least one of A or B (2 of 3): **probable**. Never "certain".
- Otherwise: **doubtful**, no number retained.

Result: 18 probable, 2 doubtful (Q5, image 123: the person reads 1283, A 1280, B 1288; Q23, image 132: the person reads 215, which neither A nor B writes).

The overall counts above treat a `?` standing for a digit as compatible with any digit; the status rule does not count it as a voice. That is why Q23 is counted as matching B there and is still doubtful here.

## Scope

Positions outside these 20 are unchanged. The check does not cover the letters of 21 October or 2 December, and it says nothing about the glosses or about the parts of the transcriptions that were not shown. The transcriptions, `disagreements.tsv`, `key.tsv` and the measurements are left as they were.
