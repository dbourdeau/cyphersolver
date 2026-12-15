# e1 pre-registration: do the labels and the drawings connect to the text? (13 Dec 2026)

Written before any e1 code was run. Only label counts by locus type and the list of "Same plant as" comments
in `data/ZL3b-n.txt` had been looked at; no overlap between labels and text had been computed.
The file's SHA-256 is recorded in `results/e1.json` by `e1_labels.py` at run time.

## Why

The goal of the e series is to push the "meaningless text" hypothesis as far as tests that could also refute it
will go. Tests a1-d1 measure the text against itself and against generators. e1 uses the one thing outside the
text that the manuscript gives: drawings, and labels placed next to drawn items. A text with content should tie
words to the things drawn. A text made by a local copy-and-modify procedure ties words only to nearby words.

## Data

`data/ZL3b-n.txt` parsed with the locus pattern of `parse_ivtff.py` (10 Dec 2026 version), keeping the two-letter
locus type. First reading of `[a:b]`, `<->` and `,` as word breaks, `{..}` kept as glyphs. A word with `?` or an
`@nnn;` code is dropped. Running text = loci P*, C*, R*. Labels = loci L*. Page metadata from the page header
(`$I` illustration type, `$L` language, `$H` hand, `$Q` quire). Stratum = (I, L, H).

## T1. Same-page label-to-text link, calibrated against ordinary words

For every page with at least one label and at least 20 running-text tokens:

- **Hit** for a label token w on page p against a text T: w is a word type of T (exact). Secondary: some type
  of T within Levenshtein distance 1 of w.
- **Statistic** S = total hits of all label tokens against the running text of their own page.
- **Null**: permute which page's text each page's label set is compared with, among pages of the same stratum
  (10,000 permutations, seed 1; strata with one page are left out and listed). p = share of permutations with
  S_perm >= S. Locality ratio R = S / mean(S_perm).
- **Calibration (pseudo-labels)**: split each page's running text by line into half A (1st, 3rd, ... line) and
  half B (2nd, 4th, ...). For each real label on the page take, without replacement, the half-A word type whose
  frequency in all running text is nearest the label's (ties: length nearest, then seed-1 random). Score the
  pseudo-labels against half B of their own page and of permuted pages: R_pseudo. Score the real labels against
  half B the same way: R_label(B). Compare log R_label(B) - log R_pseudo with a bootstrap over pages (2,000
  resamples, 95% interval).
- Reported for all pages together and for the sections separately: pharmaceutical (I=P), biological (B), zodiac
  (Z), astronomical and cosmological (A, C), herbal and text (H, T). Primary: labels of 2 glyphs or more, exact
  hits, all sections. Secondary: labels of 5 glyphs or more; distance-1 hits; each section.

**Readings fixed in advance.**
- O1: R_label(B) not above 1 (p > 0.05) while R_pseudo is (p < 0.05), and the interval of the log difference is
  below 0. The labels are detached from the text of their own page, while ordinary words are not. Against "labels
  name things the text talks about"; for the meaningless hypothesis only as far as the comparator (below) shows
  that real labelled manuscripts behave otherwise.
- O2: both above 1 and the interval includes 0. Labels share page vocabulary like any other word. Does not
  discriminate: copying and naming both predict it.
- O3: interval above 0. Labels recur in their page's text more than ordinary words of the same frequency do.
  Against the meaningless hypothesis as modelled so far (no generator here places labels).

## T2. Repeated drawings: herbal page against the pharmaceutical page that redraws its plant

Pairs: every `# Same plant as fX[..]` comment in `data/ZL3b-n.txt` (13 comments; credited there to Petersen, FSG,
Stolfi, GL). The comment sits under a herbal page h and names a pharmaceutical page q (cell reference ignored: the
cells cannot be mapped to label loci reliably). `f89v[1,4]` is taken as f89v1 and f89v2 together. A target with no
labels or no page of that name is dropped and listed. Pairs marked `?` are "uncertain", the rest "certain".

- A (labels to herbal text): number of label tokens of q (3 glyphs or more) that are word types of h's running text.
- B (text to text): Jaccard overlap of word types between the running text of h and of q.
- Null: h replaced by a random other page with I=H and the same language and hand as h (10,000 draws, seed 1).
  Statistic summed over pairs; p one-sided. Reported for all pairs, certain pairs only, and with the three herbal
  pages that sit in the pharmaceutical quires (f90v1, f90v2, f96v) left out.
- Secondary: distance-1 hits for A.

**Readings.** p < 0.05 on A or B (all pairs): the drawing predicts the words, at a distance in the book that local
copying does not reach. Against the meaningless hypothesis. Otherwise: no link found; with 13 pairs and labels that
are mostly rare words this is weak support at most, and is to be reported with the number of hits a real naming
link would give (one per pair, if the plant's name were both the label and in the herbal text).

## T3. Herbal first words against pharmaceutical labels

F = the first word of each herbal page (I=H; first running-text locus), 3 glyphs or more. Also F' = F with an
initial p, t, k or f removed (the ornamental-gallows reading). L = label types on pharmaceutical pages (I=P).

- Statistic: number of words of F (and of F') that are in L. Secondary: within distance 1 of a member of L.
- Controls: (i) the second, third and fourth words of the same first lines against L; (ii) F against the label
  types of the other sections (B, Z, A, C), as a rate per label type.
- Reading: F in L at more than twice the rate of every control and at least 5 matches: herbal first words and
  pharmaceutical labels share a vocabulary of their own (names). Against the meaningless hypothesis. Otherwise no
  shared name vocabulary found.

## What e1 cannot show

A null on all three does not prove the text is meaningless: labels need not be names, the text need not mention
them, and the matched plants are a judgement by eye made by others. The comparator sets how much a null is worth.

## Comparator (to be found, not yet in hand)

A transcribed 15th-century or earlier illustrated manuscript with labelled drawings and running text (a herbal with
captions, or a star catalogue with labelled figures), scored by T1 as it stands. If none is found this session the
e1 result is reported without it and the item goes to Still open.

## Next tests in the e series (not part of this registration)

- e2: the line as a unit where the line length is set by a drawing, not by metre (herbal pages), against verse
  and prose recut into the same layout.
- e3 (b7): the bake-off items b6 lists as not tried (per-page topic pool and table drift for the cipher, joint
  tuning, more trials), with the rule that the meaningless family gains only if it passes held-out items the best
  cipher still fails.
- e4: Gaskell and Bowern's human gibberish samples on the b3/b5 battery at their own length.
