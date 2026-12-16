# Settlement of the two blind letter transcriptions (12 Dec 2026, before the freeze)

- B1 and B2 (blind AI helpers, Claude Opus 5.5) wrote the same shapes in different conventions; `normalize.py` maps them to one
  (B2 `X+` = `X 4`; `X {eq}` = `X=`; a tail with a dot below = `X,`; `{bar-stem}` = `- j`; `{slash}` on o = `o/`).
- A second pass (`normalize_pass2.py`, reconstructed by the cold check of 12 Dec 2026, which reproduces the session's file)
  applies the last three of these and drops `4,` commas and a bare `{flourish}`: `normalize.py`, `normalize_pass2.py`,
  `compare.py` and `settle_apply.py` run in that order rebuild `transcription_f348.txt` byte for byte.
- After that, 882 of 970 aligned tokens agreed (90.9%); 69 difference blocks remained (`diffs2.tsv`).
- Each block was settled by the building agent (Claude Opus 5.5) on enlarged crops of the full-resolution image,
  shape only, before any decoding. The decisions are the table `D` in `settle_apply.py` (block number -> settled tokens);
  eight are marked doubtful (`?` in the settled file). Recurring decisions:
  - a dot at the end of the tail of `x 4` is written on the body (`x' 4`), as B2 did;
  - a p whose head runs into a long horizontal tail is `p 4`;
  - an upright crossing after e or c is `t`; a slanted loop-and-diagonal is `4`;
  - the sign shaped like a stem with a bar to its right is `i -` (key d), distinct from `- j` (bar to the left);
  - the closing minim of R06_2 and the first `n` of R06_3 are one `m`.
- These scripts read the work files of the session (paths relative to the work folder); they are a record of work.
  The verdict rests on `../freeze/inputs/settled.txt`.
