# Voynich replica pages: source record for docs/voynich-replicas.html

22 December 2026, text pages redone 23 December 2026. Twelve digital imitations of pages of Beinecke MS 408: six text pages in the style of the star section
(quires with starred paragraphs), three plant pages, three sky pages. No physical object was made. The text is generated and
has no meaning. This is not a decipherment, and not evidence about whether the real text has a meaning.

## Files here

- `replica_text.json`: the generated text of the six text pages (EVA glyph units, one list per line).
- `measures.json`: the 20 measures: 95% range and mean over 300 random groups of six real star pages, and the replica value.
- `claims.json`: 21 language-like claims (95% range and mean over 200 random groups of six real star pages, and the replica value).
- `fresh.json`: 12 checks written after tuning ended and run once; two marked `already_fitted` do not count as untuned.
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
- 2,876 words; 87.4% of them occur somewhere in the real manuscript.
- All 20 measures in `measures.json` and all 21 in `claims.json` are inside the 95% range of six real pages. All 41 were tuned on.
- 0 of 2,332 three-word runs also occur on a real star page.
- Text page 3: 619 pieces from 22 real pages (105v itself not among them).
- The final text was tuned on all 22 pages, so 41 of 41 is a fit, not a held-out score.

## The second round (23 December 2026)

The first finished text (22 December) matched 19 of the 20 measures and 15 of the 21 claims. It missed topic words (page-word mutual
information for words seen 3+ times, minus the same after shuffling: 0.013 bits, real 0.136-0.280), recurring word pairs, long-range
memory of word lengths, linked lengths of neighbouring words, the longer first word of a line, and n or m before the last letter; and
the word above. The tuner was extended with these (plus slow drift in word length and words with two tall letters), run from the old
text, and the pages redrawn. Drawing changes a few words, so the tuner was run once more from the drawn text and the pages drawn again.

## Checks not used in tuning (`fresh.json`)

Twelve checks were written after tuning ended and run once on the final text. Two of them measure things the tuner had been fitted to
(the two-letter link between words, and the spread of mean word length between pages) and are not counted; both are inside. Of the
other ten, 8 are inside. Shared vocabulary and words found on one page only are close to tuned targets, so weak evidence. Misses: words two apart nearly alike
(excess 0.007, real 0.010-0.024) and similar length of words two apart (correlation 0.008, real 0.019-0.082). They were not tuned
afterwards. The ranges come from the same 22 real pages the text was tuned on, so this is not a test on unseen pages.

## Held-out test (earlier version, tuned on half of the real pages, whole leaves kept together)

Two detectors ranked a replica page against a real page; the figure is the share of pairs put in the right order (chance 50%).

| detector | replica v real, page | real v other real, page |
|---|---|---|
| letter-group naive Bayes | 0.789 | 0.512 |
| logistic regression on letter groups | 0.922 | 0.622 |

That version scored 13 of 20 against the ranges of the unseen half; groups of real pages scored 13.9 on average there.

The same detectors on the final text score 0.079 and 0.083. That is not a fair test: the final text was tuned on those pages.

## Blind tests by AI models (earlier versions)

Picture crops: Opus 14 of 14, Sonnet 12 of 14. Text alone: Opus 14 of 16, Sonnet 11 of 16, Opus 15 of 16. The final pages were
not judged.

## Human tests

One tester (Daniel Bourdeau), blind crops, earlier versions of the pages. Both quizzes 9 of 16 right. Imitations caught: 3 of 6 in
the first, 2 of 7 in the second. Nobody has judged the final pages blind.

## Other modern imitations

Two pictures are shown with credit. `docs/vreplicas/other_gaskell_bowern.png`: right half of figure 4 in Gaskell and Bowern 2022
(CEUR-WS Vol-3313, paper 4), CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). `docs/vreplicas/other_timm.png`: top of page 1
of `generated_text.pdf`, https://github.com/TorstenTimm/SelfCitationTextgenerator, MIT licence, Copyright (c) 2019 Torsten Timm, cropped.
The list on the page was compiled from web sources on 23 December 2026; the links are on the page. Papers by Rugg, Rugg and Taylor,
Timm and Schinner, and Greshko were checked through abstracts, repositories or news reports, not read in full. Serafini's 2009
statement is taken from Wikipedia. The Reconstructing Quire 15 entry rests on its maker's own account.

Programs written with Claude (Anthropic).
