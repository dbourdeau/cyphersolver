# PREREG v10, English translation (made on 14 Dec 2026 after the run; NOT hashed; the hashed text is PREREG-V10.md)

Title: KEY_v10 (mmcbratney) shifted, measured on 113R L19-L33 (H). Written and hashed BEFORE any decoding of H with this
key (SHA256SUMS-prereg.txt).

## Status of H: ALREADY BURNT
H = 113 right L19-L33 (301 groups, holdout_v1.txt) was measured on 7 Dec with Kvant's System 2 table (PR #1432: 0.748,
not validated). This is therefore a SECOND measurement on a passage already burnt, with a key of different origin
(KEY_v10, frozen on 12 Nov by mmcbratney, md5 f780c0f3, sha256 46298112...); it does not have the value of a fresh test.
It serves to (a) say whether KEY_v10 shifted predicts H as well as Kvant's table, (b) read. I know the result of
Kvant's table (0.748, our measurement) and its detail (PR #1432); I have never decoded H with KEY_v10.

## Key
KEY_v10.tsv unchanged. Mapping rule 113R code -> v10 code, set on training_key.tsv (training key, L01-L18 + 114L,
without H): 9-32: +10; 33-160: +9; 161-169: 168+((n-161) mod 3); other codes without value (212, 216, 218, 220, 224,
243, 246 ...); w -> v. Script: build_key_shift.py. No tuning on H. One rule, no variant tried.

## Measurement
measure.py (cyphersolver-holdout/1, local copy), "char" metric, reference reference_v1.txt (identical to #1432, not
corrected), threshold 0.85 AND margin +0.30 over the best control; 1000 controls (>= 200), seed 1676000; one run only
(result file written once). No commit or push: the order is shown by the file times + SHA256SUMS-prereg.txt [translator's
note: file times are not a proof; see README.md]; to be published later if useful.

## Prognosis (written before)
v10 shifted ≈ Kvant's table on 84/98 shared codes; expected 0.70-0.78; NOT VALIDATED at the 0.85 threshold.
