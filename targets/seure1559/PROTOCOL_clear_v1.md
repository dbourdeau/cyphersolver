# Protocol: key of the copyist's signs rebuilt from the clear text, one measurement on images 53-55

Written 26 Dec 2026, before the measurement. The manifest `MANIFEST_clear_v1.sha256` fixes every file named here.

**Question.** Does a key learned from the clear text of images 41-45 on cipher images 41 and 47-52 give the clear text
of images 45-46 when applied to cipher images 53-55?

**Inputs.** The two transcriptions of 9 Dec 2026, unchanged. The clear text `clear_no4_f041-f046.tsv`, transcribed from
the images before any comparison. Start values: Angus Robinson's seure1558 key only. No later working key and no
language model enter the fit.

**Split.** Training: 3,112 signs (images 41 and 47-52, without the 25 signs of the copyist's eye-skip on image 41) and the
clear text up to "aultrem|ent ditte Orellana". Held out: images 53-55 (1,394 signs) and the rest of the clear text.
The parameters of `align_key.py` were chosen once; the only trial run left out image 52 (accuracy 0.7479 there).

**What held out means here.** Images 53-55 were decoded and discussed on 21-22 Dec 2026 with another key, and the
person or model writing this protocol has read that decode and the whole clear text. They are held out from the fit,
which is automatic, not from the reader. Issue #3388 already reported that the clear text and the older decode agree.

**Measure.** Accuracy = 1 - edit distance / number of letters in the clear text, letters only, u = v, i = j, no accents.
Signs without a value count as errors.

**Controls.** 200 keys with the values permuted among the signs that occur (one-letter values among themselves, longer
values among themselves); 200 clear texts with the same words in random order. Seed 20261226.

**Criteria, all three needed.** (1) accuracy at least 0.60; (2) at least 0.30 above the best of the 400 controls;
(3) at least 0.02 above `key_frozen_v1.tsv` on the same pages and measure. The scores of `key.tsv` (which was edited
after seeing these pages) and of the seure1558 values alone are reported for comparison.

**One run.** The result is reported whatever it is. A pass supports the key; it is not a share of words read.
