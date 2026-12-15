# e2 pre-registration: does a word resemble the word written directly above it? (13 Dec 2026)

Written before any e2 code was run and before any vertical-alignment figure was computed on the manuscript.
SHA-256 recorded in `results/e2.json` at run time.

## Why

Timm (2014) and Timm & Schinner (2020) describe the text as copied and modified from words the scribe could see,
often in the line above (L, from the literature notes in `SOURCES.md`; their papers were not re-read for this).
The self-citation test in a4 measured similarity by distance in tokens on the page, not by where the words sit on
the page. Position on the page separates two accounts that token distance does not:

- **Visual copy-and-modify (meaningless):** the source of a word is a word the eye falls on. A word should resemble
  the word directly above it more than words elsewhere in the line above.
- **Any text composed before it was written (plain, enciphered, or copied from a draft):** where a word lands under
  the previous line is an accident of line width. Similarity to words in the line above can depend on distance in
  the text (nearer words are more alike), not on horizontal alignment. The word above and to the right is nearer in
  the text than the word directly above, so text distance alone predicts no peak at alignment, and if anything a
  higher rate to the right.

## Data

`data/ZL3b-n.txt`, paragraph loci (P*) only, cleaned as in e1 (`[a:b]` first reading, `{..}` kept, `,` and `.`
word breaks, words with `?` or `@nnn;` dropped). A line containing `<->` (text interrupted by a drawing) is
excluded, because its horizontal positions are unknown. Horizontal position of a word = the number of EVA
characters before it in the line, counting one per word space, plus half its length.

## Statistic

Pairs (w, v): w a word of line n, v a word of line m on the same page; both words 3 glyphs or more; neither is the
first or the last word of its line (line-edge words have their own glyph habits). Offset d = pos(v) - pos(w).
Similar = Levenshtein distance <= 1 (exact included).

- p0 = share of similar pairs among pairs with |d| <= 3 ("directly above").
- pR = share among pairs with 6 <= d <= 18 (above and to the right: nearer in the text).
- pL = share among pairs with -18 <= d <= -6 (above and to the left: farther in the text).
- **Adjacent** pairs: m = n - 1, with line n not the first line of a paragraph. **Distant** pairs: m = n - k for
  k = 4..8 on the same page (same position classes, no adjacency).
- **Primary: V = (p0 - pR)_adjacent - (p0 - pR)_distant.** The distant term removes any effect of position in the
  line as such (words at the same place in a line being alike wherever the lines are).
- Interval: bootstrap over pages (2,000 resamples, seed 1), 95%. Also reported: p0, pR, pL for adjacent, k = 2, 3
  and distant; the same with exact matches only and with distance exactly 1 only; Currier A and B separately.

## Controls (same code, same line skeleton)

- Latin (Aeneid), English, Italian, poured in reading order into the manuscript's lines (same number of words in
  each line, the same lines excluded): composed text in an accidental layout.
- Voynich with the word order shuffled inside every line (destroys alignment, keeps each line's words), 200
  shuffles: the distribution of V with no alignment.
- Generators on the manuscript's skeleton: the a4 autocopist (seed 19), b5 G and b5 C at their frozen
  parameters (seed 1). These copy by token distance or not at all, and none knows the layout; they show what V a
  non-visual process gives.

## Readings fixed in advance

- **V1:** V > 0 for the manuscript with an interval above 0 and above the 97.5th percentile of the in-line shuffle,
  and the three languages' intervals include 0 or lie below it. A layout-bound similarity is present that composed
  text does not show. For the meaningless hypothesis: this is the signature of visual copying. It would not prove
  the text has no content (a scribe choosing between cipher variants could be swayed by the form above), and that
  rescue has to be named in the write-up.
- **V2:** the interval of V includes 0. No vertical signature at this resolution. Against "copied from the same
  place in the line above" as a description of how the text was made; silent on other meaningless procedures.
- **V3:** V < 0 with the interval below 0. Similarity follows text distance, as in composed text.
- If a language control shows V > 0 with an interval above 0, the test is not valid as designed and is reported so.

## Known weaknesses

Character count is a rough stand-in for width (glyph widths differ; lines beside a drawing may be indented without
a `<->` mark). Both blur alignment and bias V toward 0. Window widths (3, 6 to 18) are fixed here and not tuned.
