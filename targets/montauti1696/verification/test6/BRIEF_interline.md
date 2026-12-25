# Brief for test 6: copy the interlinear decipherment of Codex 531 ff. 34r-35r, twice

Pages: Penn Oversize Ms. Codex 531, ff. 34r, 34v, 35r (letter of Cosimo III, Florence, 12 May 1696). Full-size images:
`sources/raw/cosimo_c531_2026-12-22/531_34r_full.jpg`, `531_34v_full.jpg`, `531_35r_full.jpg` (under the Historical Ciphers
folder). Over the lines of cipher figures, the recipient wrote a decipherment small between the lines. Your job is to copy that
decipherment exactly.

Tools, run from `output/cosimo_finish_2026-12-21/`:
- `python3 scripts/fcrop531.py <folio> page [width]` shows a page with a coordinate ruler.
- `python3 scripts/fcrop531.py <folio> x0 y0 x1 y1 <name> [scale]` cuts any box.
- `python3 scripts/fline531.py <folio> <y> [pieces] [x0] [x1] [half_height]` cuts one written line.

Name your crops `crops/t6i_*`.

**Steps**
1. **First copy.** Copy the interline of every cipher line, line by line, into `c531/t6/interline_A.txt`. Copy every letter
   as written. Do not correct, complete or expand abbreviations. Mark a letter you cannot read as `?` and a gap as `[..]`.
   Number lines by the written line they stand over, counting all written lines from the top of the page (clear lines too).
   Format: `<folio>:<line>: <letters, spaces where the writer leaves them>`.
2. **Second copy.** Copy it again on your own, from the last line back to the first, into `c531/t6/interline_B.txt`, without
   looking at A.
3. **Settle.** Compare A and B. Settle each difference by looking again at the image, zooming 2-3x. Write the settled copy to
   `c531/t6/interline.txt` and the differences with your decisions to `c531/t6/interline_diff.tsv`.

**Rules**
- Do not copy the cipher figures and do not decode them.
- Under `output/` open nothing but the scripts named above, this brief and your own files. In particular do not open:
  - `c531/t6/reading*`, `c531/t6/figures*` (the test result must stay unseen by you);
  - `c531/CODES.tsv`, `c531/DOTS.tsv`;
  - anything about these letters elsewhere.
- No web.
- Do the work yourself; do not start agents.

Final message under 100 words: lines, letters, differences between A and B, doubtful letters.
