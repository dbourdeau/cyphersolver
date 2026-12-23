# Held-out test of key v1 (written before ff. 297r-297v were read)

- Key: `key_v1.json`, built only from the period decipherments on ff. 268r-269r, 274r-275r and 283r-283v (`trans/glossed_build.txt`, 1,855 groups).
- Held-out letter: ff. 297r-297v, Pisa, 23 March 1695 ab Incarnatione (= 1696), whole letter, deciphered between the lines by the recipient. Seen by me before this plan only as a 460-pixel thumbnail for classing. Not used for the key.
- Numbers: transcribed by a second agent that has no key and is told to ignore the small writing above the numbers.
- Decipherment above the line: transcribed by me from the image.
- Rules applied: two dots double a letter; 6 directly after 21 may stand for 16 (joined writing 216); 500 is a null; 30, 31, 33, 34, 2, 3 cover their inflected forms (di/del/dell, da/dal/dall, in/nel, il/la, questo/a, quello/a).
- Measure: share of number groups whose key value equals the period decipherment written above, among groups with a legible one.
- Pass: 90% or more. A group with no key value counts as a miss.
- Control: the same measure with the key values shuffled among the numbers, 1,000 times, with occurrence-blind permutation.
- One run. The result is reported whatever it is.

## Second test: key v2 with the dot rule (written before ff. 311-312 were looked at)
Letter: Pisa, 20 Apr 1696, ff. 311r-v with its enclosure f. 312r, glossed by the recipient; seen only as thumbnails so far.
Numbers: the helper's blind transcription (blindB_311r, 311v, 312r), made without key or gloss. The gloss is read by me from the image, after the freeze.
Count: letter by letter, decoded text (scripts/decode.py, key_v2.json, both unchanged) against the recipient's gloss, aligned per line; every difference is a miss, whatever its cause.
Pass mark: 95% of glossed letters. Control: 1,000 keys with the values shuffled among the numbers.

## Third test (21 December 2026): f. 289r-v, Pisa, 2 March 1695 ab Incarnatione
Frozen before scoring: key_v4.json and scripts/decode3.py (hashes in FROZEN_SHA256_v4.txt). No key value was taken from f. 289.
Limits stated in advance: the transcriber is the same agent who built the key and has seen this leaf; the period decipherment
stands between the lines, so the numbers cannot be read without seeing it. The helper who was to read the numbers separately did not
deliver them. The test therefore measures whether the frozen key and dot rule reproduce the recipient's decipherment, not blind reading.
Pass mark: 95% of the recipient's letters matched. Control: 1,000 shuffles of the key values within type. The result is recorded either way.

## Fourth test (21 December 2026, evening): key v5 on the letter of 11 August 1696, ff. 373r-375v (written before any of it is decoded)
Why this letter: it is the first of the letters still to read and the only one with a decipherment by the recipient between
(some of) its lines, so it can be scored. Key: `key_v5.json` (values identical to v4; rules written out in full) and
`scripts/decode5.py`, hashes in FROZEN_SHA256_v5.txt, frozen before the transcription of ff. 373-375 is opened.
Numbers: blind transcription by helper hB (`helper/hB_373r.txt` ... `hB_375v.txt`), made without key and told to ignore the
glosses; used as delivered except for figures I re-read on the image BEFORE looking at the gloss of that line (logged).
Gloss: read by me from the image after the freeze, line by line, into `trans/gloss_373.txt`.
Count: the same as test 3 (`scripts/heldout3.py` method): on every line that carries a legible gloss, the decoded letters and
word signs against the recipient's, aligned; every difference is a miss, whatever its cause (transcription, dot division,
clerk, glossator).
Pass mark: 95%. Control: 1,000 shuffles of the key values within type (letters among letters, words among words).
The result is recorded either way. If it fails, the key is not changed to pass it; the failure is reported.

## Fifth measure (stated in advance): the first wholly bare letter, ff. 325v-326v
After reading it with key v5 unchanged: share of number groups with a key value (expect at least 98%) and the strict word count
(`scripts/strict.py`; aim at least 95%). This is not a blind test (the reader writes the clean text) and is reported as a measure.

### Addendum to the fourth test (written 21 Dec 2026, before any gloss of ff. 373-375 was read and before hB's transcription of them was decoded)
The new helpers write the digits run-on, as on the page, not divided into numbers, so decode5.py cannot be applied to them as
delivered. Scoring (scripts/heldout5.py, hashed below before use): for each line with a legible gloss, the share of the gloss's
letters (normalised as in strict.py; a word sign counts as its letters) that the frozen key gives from that line's digits under
some division the rules allow (strict2.py alignment; a dot may double its digit). Total = given letters / gloss letters.
Pass mark unchanged: 95%. Control: the same score with key values shuffled within type, 200 times (the division freedom
inflates any key, so the control, not the raw score alone, shows what the key adds). Reported with mean and best of the control.
