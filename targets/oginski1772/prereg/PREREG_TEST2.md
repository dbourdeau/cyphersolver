# PREREG_TEST2 v1.0: fresh held-out test of key_v2 on ZbPop 317 (written before any candidate letter is looked at closely)

## Fixed before selection
- Key: key_v2.tsv, md5 571cdc7139db77adfe94bc64676fbfcc, with key_v1_RULES.md (nulls: any group with an 8; 1-43, 130-199, 506-539, 577-899, 2045-2399, 2472-2510, 2538-2623, 2632-4124, 4256-5111; letters a, b, c under a group cut 1, 2, 3 letters at the end). No key change during the test.
- Decoder: dec.py md5 7980fe3e843c79341df446eb8c12583b. Control code: controlJ.py md5 52991d121e4e406d5776f25104fefc2f.
- Word-level corpus: corpus/przestrogi.txt (Staszic 1790), md5 1dbdae862d942785a21de0255901dbb7, asserted by the control script before it runs.

## Letter selection rule
Letters of the Polish series already transcribed or decoded are excluded: s160R (No 3tio 1772), s221R (No 4ta 1772), s250R (No 15 1772), s197R (No 2 1774), s300R (No 11 1774).
From the header-strip survey (SERIES.md, HELDOUT.md list), take in ascending scan order:
- the first TWO 1772 letters not excluded: s163R (z Wiednia 11 Maja 1772) and s164R (No 17, 9 Septembra 1772);
- the first ONE 1774 letter not excluded: s199R (No 7, z Wiednia 21 Maja 1774).
If a selected letter's top layer has fewer than 60 legible cipher groups on its scan, it is recorded and replaced by the next letter of the same year in scan order.

## Transcription and scoring
- Text: the first 120 cipher groups of each letter, in page order (all, if fewer, minimum 60). Clear words kept in {}. Transcription frozen (md5 + date -u) and stamped before any decoding.
- Decode once with key_v2. Ledger per group: S (value fits a secured word in context), P (fits only a guessed word or the key status is P), N (fits nothing or no key value). Nulls by rule are excluded from the denominator.
- Strict per letter = S / (S + P + N). PASS LINE: strict >= 65% per letter.
- My ledger is the first-pass figure. A blind judge packet (decoded values only; no key, numbers, readings or scores) is built for each letter; the coordinator's fresh judge gives the figure of record.

## Controls (per letter, same 120 groups)
- Metric J as in CONTROL_PREREG.md v1.0 (junction words from the Staszic lexicon, value boundaries strictly inside), rule-4 end cuts applied.
- 5,000 key shuffles and 5,000 ciphertext shuffles, at seed 20261112 and at seed 7. Control pass = real J rank 1 of 5,001 in all four runs.

## Overall result per letter
PASS only if strict >= 65% (judge figure) AND control pass. Each letter is reported separately; no pooling; failures stay on record.
