# PREREG_TEST3 v1.0: held-out test of key_v3 on ZbPop 317 (written before any candidate letter is looked at; NOT to be run until the coordinator decides)

## Fixed
- Key: key_v3.tsv md5 c8c077cdbc9fe0c7920d0245c170defd, rules key_v1_RULES.md (unchanged). No key change during the test.
- Decoder dec3.py md5 85f5f16f4a7e823792405e5b6519f31a; control code controlJ3.py md5 be1254ae1d9c9a50e105580c6b302963; corpus/przestrogi.txt md5 1dbdae862d942785a21de0255901dbb7 (asserted by the control runner).
- Glyph rule for the 1774 'ʒ' hand as frozen in tx/TX_s197R_v2_partial.txt (undotted loop = 3, dotted = 5).

## Letter selection rule
Excluded (already transcribed, decoded, judged or fit-tested): s60R, s160R, s163R, s164R (No 5to slip), s197R (No 2 1774, both blocks), s199R (No 7 1774, top layer), s208R (No 8 1774), s221R, s250R, s300R.
Selection uses ONLY the header strips of the 800-px thumbnails (sheets/hdr_*.jpg, already made); no full-size image of a candidate is opened before the choice is written to SELECTION_TEST3.md and stamped.
- 1772: the first TWO letters of the Polish series in ascending scan order from s165 onward whose right-page header (No / z Wiednia / 1772) is visible and not excluded.
- 1774: the first ONE letter in ascending scan order from s209 onward whose header reads 1774 and is not excluded.
- A letter with fewer than 60 legible cipher groups on its top layer is replaced by the next of the same year in scan order (recorded with the group count).

## Transcription, scoring, pass line
- First 120 cipher groups per letter (all if fewer, minimum 60); clear text in {}; frozen (md5 + date -u) and stamped before decoding. One decode with key_v3.
- Ledger per group: S (value fits a secured word in context), P (guessed word, or key status P), N (fits nothing / no value). Nulls by rule excluded.
- Strict = S/(S+P+N). PASS LINE: strict >= 65% per letter.
- First-pass ledger by me; blind judge packet (decoded values only, no key, numbers, scores, scan names or score words in file names) for the coordinator's judge, whose figure is the figure of record.

## Controls
Metric J (CONTROL_PREREG.md v1.0, Staszic lexicon), rule-4 end cuts applied; 5,000 key shuffles and 5,000 ciphertext shuffles at seeds 20261112 and 7. Control pass = rank 1 of 5,001 in all four runs.

## Result
Per letter, no pooling: PASS only if judge strict >= 65% AND control pass. Failures stay on record. TEST2 (fail) is unaffected.
