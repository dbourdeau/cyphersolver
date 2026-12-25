# Held-out test, 23 December 2026

Working files as they were hashed (French names and protocol). Local times are in each `HEURE.txt`. The freeze was not posted on #1023, so the
order rests on our own files.

1. `gel7/`, `GEL-7.sha256`: key from f. 6 (cipher) and f. 5 (period clear text), and protocol. `18` and `48`, once each, are slips for 19 and 49 and are left out.
2. `gel8/`, `GEL-8.sha256`: cipher of f. 28, transcribed and hashed before the clear text f. 27 was opened.
3. `mesure/MESURE-3.txt`: longest common subsequence between decode and clear text, over the longer of the two; 200 shuffled keys, seed 1878.
4. `cible3/`, `GEL-9.sha256`: the two target copies, hashed before decoding.

| | |
|---|---|
| Numbers (without a value) | 109 (0) |
| Score | **0.908** |
| Best, mean of 200 shuffled keys | 0.413, 0.306 |
| Bar, fixed before | 0.85, and 0.25 above the best control |

Passed. Descriptive only, share of letters in dictionary words: f. 1 0.971 (best control 0.723), f. 2 0.957 (0.705).

**Limits.** The test is short. The rule of the key was already known from the sweep of 21 December, so this confirms it rather than discovers it.

**Second copy of the period clear texts.** After the measurement another Claude agent transcribed the two clear texts used here (f. 5 and f. 27) in full from the images,
without the first copy or the cipher (`second_copy/`, in French headers). On the 84 cipher words the two copies
differ twice. *Megrate* (f. 5, first copy *Negrate*): the image gives the second copy right, and the cipher spells it so. *Benitez* (f. 27, first copy
*Benites*): the last letter is not clear on the image; the cipher has z. With both corrected no value of the key changes and the score goes from 0.908
to 0.917 (best control 0.404). The hashed files were left as they were; the corrected ones are in `second_copy/`.


Run: `python3 outils/measure_pair.py gel7/key_charles.tsv gel8/holdout_9923_f28_cipher.txt mesure/clair_9923_f27.txt 200 1878`.
