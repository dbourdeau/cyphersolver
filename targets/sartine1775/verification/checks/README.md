# Cold check, 9 Dec 2026 (an AI agent of ours, Claude Opus 5.5, that built none of the reading)

- `PLAN_checks3_4.md` (sha256 in `PLAN_checks3_4.sha256`, written 10:03 GMT before the builder's alignment or tables
  were opened): the samples. The checker had read the builder's `build_key.py` (its 85 hand corrections) beforehand.
- `my_alignment.txt` (hashed 10:17 GMT): 237 groups aligned by hand to the period French. `compare.txt`: against the
  builder's pairs key 212/234 agree (0.906); against the training key 186/199 (0.935).
- Disagreements, settled on every occurrence in the three letters: the builder was right on 628, 243, 338, 431/337,
  139 (the checker's 'proposition' copied the decipherer's expansion: the code has 'propos'); the checker was right on
  645, 447, 19, 287 (twice), 13 (twice), 234, 649, 415, 455; undecided 552, 82 (the name Frazer). The checker's
  "283" at f. 100r.3 was copied from reader A's file; the settled text and the image have 483 (= comp, compter).
- `refit_log.txt`: the boundary review (scripts/refit.py) of the whole pairs key against both decipherments, total
  edit distance 304 -> 226. Each proposed change was judged on all its occurrences, including the 26 June letter.
  Accepted: the rows of `key/corrections_after_check.tsv`. Rejected: 128 (a null), 168 tarm (armement wants arm),
  193 affadnt (the value is affaire), 311 lafer (fer stays; the 589? before it is a transcription doubt), 400/61
  min/a (vingt mille and ménagements want mi and na), 450 iter, 485 sism, 651 espagnols (the target is singular),
  649 it, 447 present (both copy the period decipherer's misreading), 171 ieons (the value is intention), 237, 261,
  526, 646 taken in the corrected forms as, grea, volont, devant.
- `K_sample_transcription.sha256`: the checker's own reading from the images of 39 lines (361 groups) of the 26 June
  letter (`transcriptions/1775-06-26_cipher_sample_K.txt`): 361/361 agree with the settled text. Decoded with witnessed
  values only, 309/361 groups have a value and the lines read as continuous French.
