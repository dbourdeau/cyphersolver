# Held-out test v1: letter of 11 Nov 1759 (ANOM COL C2 95), page f095 against the frozen partial key

English rendering of the protocol written and hashed on 19 Dec 2026, 13:21 CET, before f095 was read at full resolution (hash of the original French text: 607ddca9d0429fc178d8aa706e2047852f1aaf1dcb9954ea294f737230a7dc42; the French file is not published). Only what is stated below is in the frozen set.

## What is tested
Whether the frozen partial key `key_v1.tsv` (34 groups), built only from pages f092, f093 and f094, predicts the interlinear glosses of f095 better than keys with the same codes but shuffled values. A pass would show that the code-to-word assignment is far from random on this page. It would not show that every value is right, and it would not make the letter read.

## Frozen key
15 groups graded sure in the transcription, 16 groups confirmed by an independent human reading (reading sheet 203b, validity restored a posteriori), 3 groups confirmed by an independent human reading (sheet 203c). The threshold of 60 pairs is reached with pairs confirmed by human reading, 16 of them with validity restored a posteriori; counted strictly, the sure pairs alone number 36. Where one code carries two glosses (926: "que" and "qui") the key holds one value ("que"). No reading of f095 was used for the key.

## Held-out passage
All of f095. The right margin is cut off in the available view; truncated numbers are marked `?` and nothing is reconstructed.

## Transcription of f095
Made after the key and this protocol were hashed, by a reader who knew neither the key nor the readings of f092-f094. `holdout_v1.txt`: one token per group, a group being the numbers written under one glossed word, joined by dots; other numbers are single tokens; `|` marks a line of clear text; `?` an illegible number. `reference_raw.txt`: the same tokens, aligned one to one, each with the glossed word as read, or `?` where no gloss is visible or it is illegible. `reference_v1.txt`: `reference_raw.txt` with a mechanical filter, `filter_reference.py` (the filter looks only at the codes, never at the words): every reference token whose code is not in `key_v1.tsv` becomes `?`. The test therefore counts the groups that the key covers and whose gloss is legible.

## Measurement (one only)
`tools/holdout/measure.py`, metric `group`, threshold 0.85, margin 0.30 above the best of 200 controls (values shuffled among the codes present in f095), seed 20261219. Pass: score >= 0.85, score >= best control + 0.30, and at least 8 counted groups. With fewer than 8 counted groups the outcome is "inconclusive", neither a pass nor a fail. A failure is reported as it is. No second measurement on f095; the key and transcription are not edited after the measurement.

## Status at freeze (added after the transcription, before the measurement; not part of the original protocol)
Transcription of f095: 151 tokens, 124 groups, 34 groups with a gloss read. Of these, 14 groups carry a code that is in the key, and 6 of them have a legible gloss: 6 counted groups. By the rule above the outcome is therefore already fixed as "inconclusive" whatever the score. The measurement is still run once, for the record and for a descriptive score on 6 groups.

## Limits
Bitonal microfilm; pale and incomplete glosses; very few counted groups; 27 of the 34 groups rest on a human reading rather than on the transcription alone; the human readings are independent of the transcription but not of each other (one reader for 203b and 203c).
