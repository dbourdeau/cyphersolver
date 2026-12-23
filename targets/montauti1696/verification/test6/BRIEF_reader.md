# Brief for test 6: copy, divide and read one letter blind to its decipherment

You copy the cipher figures of a letter of Cosimo III (Codex 531 ff. 34r-35r, Florence, 12 May 1696) from line crops, then divide
and read them with the key, by the same rules used for sixteen other letters of the series. On the page a decipherment of the time
is written between the lines; in your crops it is covered. This is a held-out test: you must never see that decipherment.

**What you may open** (folder `output/cosimo_finish_2026-12-21/`):
- the crops in `c531/t6/masked/` (`t6m_<folio>_<line>.jpg`, lines numbered from the top, clear text and figures);
- `key_v5.json` (the key with its `_rules`);
- `helper/BRIEF.md` (figure shapes) and `helper/BRIEF_READ.md` (reading rules and notation);
- `scripts/decode_runon.py` (a proposal of division; it is biased against code numbers, so look for codes yourself);
- your own output files in `c531/t6/`.

**What you may not open:** nothing else. In particular never open:
- any image in `sources/`;
- anything in `crops/`;
- any other file in `c531/` (`CODES.tsv` and `DOTS.tsv` hold parts of the decipherment);
- `helper/t*`, `letters_new/`, `LETTERS*`, `strict_trans/`, `wt/`.

No web.

**Steps**
1. Copy the figures of every line twice, independently: the first time line 1 to the end into `c531/t6/figures_A.txt`, the second
   time from the last line back to the first into `c531/t6/figures_B.txt`, without looking at A. Use the full-page format of
   helper/BRIEF2.md: `<line>: {clear text as written} digits {clear} ...`; `^` after a dotted figure; `?(x)` for doubt; `[..n..]`
   for illegible.
2. Compare A and B. Settle each difference by looking again at the crop. Write the settled copy to `c531/t6/figures.txt`, and
   the differences with your decisions to `c531/t6/figures_diff.tsv`.
3. Divide and read the settled figures by the rules of helper/BRIEF_READ.md:
   - only numbers of the key;
   - a dot as the rules allow;
   - never change a figure;
   - a number not in the key has no value;
   - mark † for letters that make no sure word, [x] for letters the figures do not give, [..] for figures you cannot use,
     and {n} for codes without a value.
   Write `c531/t6/reading.md`: first line `## Test 6. Florence, 12 May 1696 (Codex 531 ff. 34r-35r)`, then the letter in Italian
   with each cipher stretch inside ‹ ›, clear text as in your copy. No translation is needed.
4. Write `c531/t6/reading_notes.md`: the divisions you chose where several were possible, and the figures you suspect.

Do the work yourself; do not start helper agents. Nothing leaves the machine. Final message under 150 words: lines, figures,
differences between A and B, cipher words, † words, and how sure you are of the reading.
