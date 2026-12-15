# Blind recheck of the de call (6 Dec 2026), protocol v1.0, written before any crop was cut or viewed

Question: where the second-pass image reader changed a first-pass ARW (g) to SIG + SEVEN (de), is that a two-sign de on the image,
or one connected g? Same design as the SIGNCHECK of 5 Dec 2026, with the limits stated below.

- Targets: every row of `second_pass_2026-12-05/{I,P1,N}/IMAGE_CHECK_*.tsv` with old in {ARW, ARW?} and new = `SIG SEVEN`
  (de calls of batches I, N, P1), pooled; 40 drawn with `random.Random(20261206).sample` from the pooled list sorted by page, line, idx.
- Controls: rows of `{I,N,G}` with new = ARW (reader label ARW or SIG, image-confirmed or changed to ARW: a g on the image), pooled,
  40 drawn the same way. A control is excluded when it is also a target. Six further controls and six further targets, drawn by the
  same seed after the 40, make the reference sheet and are not judged.
- Crops: a window of 205 x 180 px of the full-size scan, centred on the centre of the first region the batch's `crops/regions.tsv` lists for
  the row, fetched by IIIF region URL, cut by script, no label on the image. Order shuffled by seed 20261207; ids `c01`..`c80`.
- Judge: one judge (the session of 6 Dec 2026, an AI model), who has not seen the id map, the labels or which crops are targets. Options per crop:
  `de` (an o with a rising tail and a separate 7, two signs), `g` (an o joined by a level bar to a flat 7-hook, one sign), `x` (cannot tell).
  The answers are written to `ANSWERS_DE.tsv` before the id map is opened.
- Verdict, fixed now: the de call is CONFIRMED if at least 32 of 40 targets (80%) are answered `de` and at least 34 of 40 controls (85%)
  are answered `g`; NOT CONFIRMED otherwise. `x` counts as a miss.
- Limits stated beforehand: one judge, not three; the judge is the same model family as the readers; the crops are centred by the
  second-pass reader's own regions, so a crop's centring is itself the reader's call; no person has judged any crop. A confirmation here
  is weaker than the SIGNCHECK's and does not replace a three-judge or a human recheck.
