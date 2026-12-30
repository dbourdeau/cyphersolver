# Verification of George Lasry's readings: kwadrat1921no1445 (30 December 2026)

Message: Second Army relay 1445, 19 November 1921, CAW-WBH I.301.8.664/3 p. 109 (ww1ciphers m/2926).

Checked with: `decode.py` (the bureau's rule, pairs (b-a)(c-f) and (d-a)(e-f)) and `key.tsv` (the kwadrat1921
table, unchanged) on our `transcription.txt`; the bureau's glosses in `gloss_607_600.txt`; the clear header of the
sheet. Unit: cipher pairs (the target reads no words yet).

| | pairs |
|---|---|
| ours before | 61 of 72 with a value; no words read |
| his claim | 36 of 41 groups read |
| verified | 2 more: 62 = 4 (glosses), 43 = 9 (clear date 19/11) |
| plausible | 3 places: 92 = е once, 11 = ы twice |
| rejected | 3 places: 80 = о twice (glosses give е, а); 05 = в on his 533394 (ours 533594) |

His group 533394 differs from our 533594; ours is kept. All his other letters agree with our key output. State stays
decoded, not read; class not read; no fraction_read is measured for this target.
