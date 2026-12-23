# Voynich replica pages: source record for docs/voynich-replicas.html

22 December 2026. Twelve digital imitations of pages of Beinecke MS 408: six text pages in the style of the star section
(quires with starred paragraphs), three plant pages, three sky pages. No physical object was made. The text is generated and
has no meaning. This is not a decipherment, and not evidence about whether the real text has a meaning.

## Files here

- `replica_text.json`: the generated text of the six text pages (EVA glyph units, one list per line).
- `measures.json`: the 20 measures: 95% range and mean over 300 random groups of six real star pages, and the replica value.
- `claims.json`: 21 further checks on language-like claims, run after the text was finished (95% range and mean over 200 random
  groups of six real star pages, and the replica value).
- `pieces_105v.json`: for text page 3 (modelled on f. 105v), each handwriting piece, the real page and text line it was cut from.
- `detectors_heldout.txt`: detector output for the version tuned on half of the real pages.

The generator scripts and the Yale scans are not in the repository (local working folder). `docs/vreplicas/` holds the images.

## How the pages were made

1. Parchment: the writing on a real scan (Beinecke, Yale) was masked and filled from nearby parchment; stars, stains, edges kept.
   Text pages are modelled on ff. 103v, 104r, 105v, 106r, 111v, 112r (three left-hand, three right-hand pages).
2. Text: a generator fitted to the star pages in the ZL transliteration (letter sequences, change along the line, placing of the
   tall letters), then changed one word at a time until the page counts matched the real ones. The number of lines
   and the paragraph breaks are taken from the modelled page. Three-word runs copied from the
   real star pages were blocked in this step.
3. Handwriting: whole words, or two (occasionally three) pieces that join, cut from scans of the real star pages. The page being
   modelled is left out as a source.
4. Layout: each line is planned before it is drawn so that tall letters fall in gaps of the line above.
5. Ink: darkness, colour and grain matched to the scan under it.
6. Plants and sky wheels: outlines drawn by program, filled with paint texture sampled from the scans; all are right-hand pages
   and several share one background.

## Measurements (final pages, text as drawn)

- 22 real star pages are used for the statistics (ff. 103r-108v, 111r-114v, 115v, 116r). F. 115r is left out of them, but some of
  its handwriting is used.
- 2,895 words; 88.1% of them occur somewhere in the real manuscript.
- 19 of 20 measures inside the 95% range of six real pages. The miss is the word above being alike: 0.006, real range 0.007-0.026, real mean 0.016.
- 4 of 2,351 three-word runs also occur on a real star page.
- Text page 3: 626 pieces from 22 real pages (105v itself not among them).
- The final text was tuned on all 22 pages, so 19 of 20 is a fit, not a held-out score.

## Further checks (23 December 2026, final text, not used in tuning)

15 of 21 inside the 95% range. Misses: topic words (page-word mutual information for words seen 3+ times, minus the same after
shuffling: 0.013 bits, real 0.136-0.280); recurring word pairs against shuffled text (1.43, real 1.60-2.42); long-range memory of
word lengths (detrended fluctuation exponent 0.508, real 0.529-0.624); correlation of neighbouring word lengths (0.030, real
0.129-0.216); first word of a line against the mean length (+0.045 letters, real +0.258 to +0.578); n or m before the last letter
(0.0007 of words, real 0.0014-0.0061). Zipf slope (0.801, words seen twice or more) and straightness (R2 0.964) are inside; the
slope is close to a measure that was tuned. Frequency and phrase checks use the first 2,600 words of each group; the others use all.
The real pages compared are the 22 pages the text was tuned on.

## Held-out test (earlier version, tuned on half of the real pages, whole leaves kept together)

Two detectors ranked a replica page against a real page; the figure is the share of pairs put in the right order (chance 50%).

| detector | replica v real, page | real v other real, page |
|---|---|---|
| letter-group naive Bayes | 0.789 | 0.512 |
| logistic regression on letter groups | 0.922 | 0.622 |

That version scored 13 of 20 against the ranges of the unseen half; groups of real pages scored 13.9 on average there.

The same detectors on the final text score 0.139 and 0.272. That is not a fair test: the final text was tuned on those pages.

## Blind tests by AI models (earlier versions)

Picture crops: Opus 14 of 14, Sonnet 12 of 14. Text alone: Opus 14 of 16, Sonnet 11 of 16, Opus 15 of 16. The final pages were
not judged.

## Human tests

One tester (Daniel Bourdeau), blind crops, earlier versions of the pages. Both quizzes 9 of 16 right. Imitations caught: 3 of 6 in
the first, 2 of 7 in the second. Nobody has judged the final pages blind.

Programs written with Claude (Anthropic).
