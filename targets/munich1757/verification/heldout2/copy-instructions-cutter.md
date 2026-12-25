# Cutter
Each image is a scan of two facing pages, about 4,700 pixels wide. Half L is the left page, R the right one. Lines hold numbers (groups of 1 to 4 figures separated by points) and clear French words; above the numbers a smaller French text was written between the lines.
Work: find every line that holds numbers, on every page. For each write one line of SPEC for `mask.py` (see its header), then run it.
- Label NNNh-LL: image, half, LL = 01, 02 ... from top to bottom, counting ONLY lines that hold numbers. Margin notes with numbers: labels from 81 up, in order.
- The cut follows the slope of the line. Everything above and below the figures becomes white: the small text above it, and the small text that belongs to the next line. If the two touch, keep the figures whole; a few stray strokes of the small text may stay, but no word that can be read.
- Look at every cut line. Correct it until all figures are whole and no word between the lines can be read.
- Also make, for each half page, one overview at full size or in overlapping parts, not masked, with the label of each line drawn in the margin beside it, away from the ink.
- Do not copy, note or report any word or number. Do not say what the letters are about.
