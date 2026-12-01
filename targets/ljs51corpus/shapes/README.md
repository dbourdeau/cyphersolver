# LJS 51 signs grouped by shape across ciphers

Builds `docs/ljs51-signs/shapes.html` (data `shapes.json`): the 3,986 signs of the reviewed sign list grouped by shape
across all 206 ciphers, whatever letter each stands for. Run from the repository root, in order:

    python targets/ljs51corpus/shapes/crop.py --jobs 12      # 13,713 occurrence images from output/ljs51/signs_v3 (git-ignored)
    python targets/ljs51corpus/shapes/features.py hog        # baseline features + the two scores
    python targets/ljs51corpus/shapes/train.py --epochs 30   # the CNN (about 18 min on CPU), feat_cnn.npy
    python targets/ljs51corpus/shapes/cluster.py --feat cnn --thr 0.6 --sheet
    python targets/ljs51corpus/shapes/page.py --feat cnn     # docs/ljs51-signs/shapes.json

Working files go to `output/ljs51/shapes/` (git-ignored): `occ/`, `occ.json`, `feat_*.npy`, `cnn.pt`, `clusters_*.json`,
`sheet_*.png` (one row per shape, for review by eye).

## Method and scores (30 Nov 2026)

- **Images**: the segmenter's 64-px crops (`signs_v3`, the crops of the site's glyph sprites), specks dropped, centred.
  The `signs.json` boxes are in the viewer's page frame, not the master TIFFs: do not crop the masters with them.
- **CNN** (`train.py`): SupCon loss in which an anchor's negatives are only the other signs of its own cipher, so the
  same shape in two ciphers is never pushed apart. 36 ciphers held out (gold ciphers kept in training).
  Within-cipher 1-NN label accuracy on the held-out ciphers: CNN 0.950, HOG 0.904. Torch is not seeded: a rerun gives
  slightly different groups.
- **Grouping** (`cluster.py`): one prototype per sign (mean of its occurrences), average-linkage agglomeration on cosine
  similarity, stop at 0.6, and a cannot-link rule: two different signs of one cipher are never merged.
- **Gold** (`gold.json`): seven shapes checked by eye (8, T, H, stick figure, scissors, the 100r-101r caret and 4;
  38 signs, 119 pairs). CNN at 0.6: 74/119 pairs in one group, no group mixes two gold shapes. HOG at its best
  setting (0.6): 50/119. The 8s and Ts are split over two to four groups each.
- **Result**: 358 groups shared by 2+ ciphers, 260 by 3+ (holding 3,624 signs), 113 by 10+, 36 by 30+. The commonest
  shape (a caret) is in 65 ciphers as 20 different letters. Groups of two ciphers are looser (some pairs are wrong on
  the sheets) and the page hides them by default.
- **Families** (`page.py`): rough, from median stroke counts (closed loops, stroke ends after pruning spurs of about
  two stroke widths, small separate dots); wrong for some shapes, and said so on the page.
