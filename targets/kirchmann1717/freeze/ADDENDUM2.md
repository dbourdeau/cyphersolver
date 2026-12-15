# Addendum 2 (round 2, 9 Dec 2026), written before any group of 0060-0062 was decoded

Coordinator's round 2. Same key file (`keys/R5075_key.tsv`, unchanged), same decoder (`scripts/r5075.py`), same
scorers (`scripts/lang_test.py`, `scripts/gt_test.py`), nothing changed.

## Letter N1 continued: 695/05 0060L, 0060R, 0061L, 0061R, 0062L, 0062R (pp. 42v-45)
- Two transcriptions, both by blind helpers that never saw a key, a decode or each other's file (`r2/H2/`, `r2/H3/`).
  The lead did not transcribe these pages (volume: 2,144 groups); this replaces "A by the lead" with a second blind
  reading. Agreement before merging: 2,004 of 2,144 groups.
- Merge rule (`scripts/merge2.py`, fixed now): agreement -> value; where one reader wrote {a|b} and the other a value
  among a, b -> that value; all other disagreements -> holes listing both readings. The lead may then settle holes on
  crops, image only, without decoding; whatever is not settled stays a hole. Catchword runs are dropped.
- Measure and pass mark: `python3 scripts/lang_test.py 1000 1717 <the six settled files>`, strict word cover with the
  round-1 lexicon; nulls: shuffled key and shuffled group order (seed 1717). **Pass: >= 0.80 and above both null
  maxima**, the same mark as N1 on 0059R. Also reported page by page (not graded).

## Item 2 (other R5075 items), planned
- 0050R, 0051L, 0051R (the rest of Kirchmann's 26 Dec 1716 letter; period decipherment 0049L items 3-8) and 0063R,
  0064L (letter "L'ordinaire de Hambourg ..."; period clear 0065-0067). Two blind transcriptions each, merged by the
  rule above. Ground-truth test `scripts/gt_test.py` against the period clear (transcribed by the lead from the image
  before decoding; single reading) with **pass >= 0.80 and above the null maximum**, plus the language test.
  A period clear that the cipher matches only in sense (as 0054R) is reported as a loose version.
