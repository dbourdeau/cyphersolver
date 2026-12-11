# RESULT s160R (held-out draw 2 under CONTROL_PREREG.md v1.0), first pass = figure of record
Letter: ZbPop 317 scan 160R, No 3tio, z Wiednia 25 Aprilis 1772, odebr. 5 May (mixed clear and cipher). Key_v1 unchanged (md5 64614a03...). Transcription md5 48dc3d03d9139da35a6975dd0027d803 (stamp_tx_s160 962241c5...).

## Ledger (first 120 cipher groups, lines 1-11)
S 58 + P 51 + N 3 + NULL-by-rule 8 = 120.
Strict = 58/120 = 48.3%. S / non-null = 58/112 = 51.8%. S+P / non-null = 109/112 = 97.3%.
P = key value used, but its sense in context not secured (names and words in lines 4-7 and 9 not resolved) or key status P (Krol 1422, punctuation, single-copy P).

## Pre-registered control J (word-level, lexicon = Staszic 1790 only, 9,899 types)
Real J = 0.2557. Seed 20261112: key-shuffle rank 1/5001 (max 0.1126), ct-shuffle rank 1/5001 (max 0.2290). Seed 7: key-shuffle rank 1/5001 (max 0.1045), ct-shuffle rank 1/5001 (max 0.2290).
Implementation note: the runner (runJ_s160.py) strips the {clear} words and applies the rule-4 end cuts (_N) to whatever value the key, or the shuffled key, gives; controlJ.py itself is unchanged from the stamp.

## Verdict under the pre-registered pass rule
Rule 2 (rank 1 at both seeds, both shuffles): MET. Rule 1 (strict >= 65%): NOT MET (48.3%). **Page FAILS the pre-registered test.**
The control shows the key is real (the decode builds Polish words across code values far beyond any shuffle). The strict figure is low because many syllable runs are not yet resolved into words by one reader, not because groups decode to nonsense (3 N of 112 non-null).

## Disclosed extra (post-hoc, not part of any pass rule)
Metric J run afterwards on s221R (draw 12): real J 0.2439; rank 1/5001 for key and ct shuffles at both seeds (result_s221_posthocJ.txt). s221R's recorded result is unchanged: strict 57.5%, fail.
