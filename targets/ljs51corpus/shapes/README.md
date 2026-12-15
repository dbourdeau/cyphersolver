# LJS 51 signs grouped by shape across ciphers

Builds `docs/ljs51-signs/shapes.html` (data `shapes.json`): the 3,986 signs of the reviewed sign list grouped by shape
across all the ciphers, whatever letter each stands for. Run from the repository root, in order:

    python targets/ljs51corpus/shapes/crop.py --jobs 12      # 13,713 occurrence images from output/ljs51/signs_v3 (git-ignored)
    python targets/ljs51corpus/shapes/features.py hog        # baseline features + the two scores
    python targets/ljs51corpus/shapes/train.py --epochs 30   # the CNN (about 18 min on CPU), feat_cnn.npy
    python targets/ljs51corpus/shapes/cluster.py --feat cnn --thr 0.6 --prune 0.70 --sheet
    python targets/ljs51corpus/shapes/page.py --feat cnn     # docs/ljs51-signs/shapes.json and shape_of.json
    python tools/ljs51_key_tables.py                          # then the key tables, whose Shape column reads shape_of.json
    python targets/ljs51corpus/shapes/embed.py --name cnn    # after crop.py when the sign list changed: re-embed, no training
    python targets/ljs51corpus/shapes/review.py              # output/ljs51/shapes/review/index.html, the local review page
    python targets/ljs51corpus/shapes/review_make.py <export.json> targets/ljs51corpus/shapes/review_<date>.json
    python targets/ljs51corpus/shapes/merge_suggest.py       # output/ljs51/shapes/merge/index.html: small shapes -> bigger ones
    python targets/ljs51corpus/shapes/merge_apply.py <merges.json> targets/ljs51corpus/shapes/review_<date>.json

cluster.py applies every `review_*.json` in this folder after pruning (`--no-review` to leave them out). A review is
read against the build the reviewer saw: run review_make.py before rebuilding review/index.html.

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
  similarity, stop at 0.6, and a cannot-link rule: two different signs of one cipher are never merged. 20r.8+47r.1 and
  47r.1 (one cipher, two catalogue entries) are pooled by `features.sign_key`: 3,966 signs from the list's 3,986.
- **Pruning** (review of 1 Dec 2026): a sign whose fit to the rest of its group is under 0.70 (0.76 in groups of 2-3)
  is taken out, worst first; it joins the group it fits best if that fit is 0.75 and every member still fits, else
  stands alone. Before this, review by eye of the 120 worst-fitting signs found most of those under 0.66 wrong and many
  under 0.70 in small groups. After it, the 40 worst-fitting are mostly variants; a few groups still mix two forms.
- **Gold** (`gold.json`): seven shapes checked by eye (8, T, H, stick figure, scissors, the 100r-101r caret and 4;
  37 signs, 117 pairs). CNN at 0.6 before pruning: 72/117 pairs in one group; after pruning 66/117; no group mixes two
  gold shapes. HOG at its best setting (0.6, no pruning): 50/119. The 8s fall into two groups (three alone), the Ts four.
- **Result** (after pruning): 284 groups shared by 2+ ciphers, 229 by 3+ (holding 3,392 signs), 109 by 10+, 34 by 30+.
  The commonest shape is in 63 ciphers as 19 different letters. Groups of two ciphers are looser and the page hides
  them by default. Tiles show the occurrence nearest each sign's mean.
- **Families** (`page.py`): rough, from median stroke counts (closed loops, stroke ends after pruning spurs of about
  two stroke widths, small separate dots); wrong for some shapes, and said so on the page.

## Review by eye (1 Dec 2026, `review_2026-12-01.json`)

The repository owner marked 580 signs in 159 shapes as not belonging, with notes on 17 shapes, on the local review page
(review.py). review_make.py turns the export into explicit sets per shape (members at review time, keep, new groups);
the notes read by hand are in its INTERPRET table (marked signs as the shape for 65, 102, 116, 40; split 36; dissolve 89;
the last five of 112; 103's marked signs are word-divider dots; 258 merged with 259; 65v.2 S18 moved to the V-hooks).
Applied: 575 signs taken out, all 162 decided shapes found again. After it: 251 groups in 2+ ciphers, 195 in 3+
(2,803 signs), 87 in 10+, 30 in 30+; gold 65/117. The marked signs' fit had a median of 0.84: the fit score does not
find them. The reviewer separates variants the network joins (dots, extra or missing strokes, a box inside a sign), so
a next step is to retrain with the review as supervision (marked pairs as negatives).

Five catalogue signs are word-divider dots, not signs: 7r.5 S10, 43r.1 S4, 43r.6 S14, 44r.10 S16, 103v.2 S9. Checked
against the page and the plaintext on 1 Dec 2026 and confirmed: the sign list drops their letter and gives it to the
unlettered box beside each (sign_relabels.json round 5), and 7r.5 S10 is gone from it. The clusters were not rebuilt:
the four remaining labels still have the dots' crops in occ.json and stand alone; the next run from crop.py on picks up
the real signs.

## Second pass (1 Dec 2026, `review_2026-12-01b.json`, build 20261201-101651)

79 signs in 32 shapes marked; notes on 15, 19, 65 ask whether slanted / upright and open / closed forms differ (marks
applied as made, unmarked variants left together); 71's unmarked rings moved into the ring shape (9 of 11; 12v.11 S11
and 59r.2 S9 are blocked because their cipher already has a ring sign there: 12v.11 S13, and 59r.2 S3 = ha' against
S9 = fa'. Two ring signs in one cipher, or one sign split in two in the sign list: open). review_make.py now refuses an
export whose build stamp is not the review page's, and keeps one INTERPRET table per build. After both passes (before the sign-list round 5 refresh below): 250
groups in 2+ ciphers, 189 in 3+ (2,712 signs), 83 in 10+, 30 in 30+.

## Retraining with the review (1 Dec 2026, `train_review.py`, `review_eval.py`)

Fine-tuned cnn.pt with the first review as pairs across ciphers (36,141 together, 4,551 apart; 20% of reviewed shapes
held out, 27 shapes). Held-out AUC of fit to the kept signs, marked vs kept: old 0.930, after 12 epochs 0.925-0.943.
Grouping without the review applied, on the held-out shapes (kept pairs left together / marked-kept pairs split):
cnn 0.6/0.70 1.000/0.000 (the reviewed build), cnn 0.6/0.80 0.945/0.372, cnn 0.7/0.70 0.960/0.286, cnnr 0.6/0.70
0.933/0.399, cnnr 0.75/0.80 0.931/0.439: the retrained network lies on the same trade-off as the old one at a stricter
setting. Not adopted: the page uses cnn with the reviews applied as decisions. `feat_cnnr.npy` and `cnnr.pt` are kept in
output/ (git-ignored).

## Sign list round 5 (1 Dec 2026) and `review_2026-12-01c.json`

After the sign list dropped the five divider dots (sign_relabels round 5), the occurrences were re-cut (crop.py) and
re-embedded with the same network (embed.py), and the groups rebuilt with all reviews: 158 of the 162 shapes of the
first review come back exactly, three nearly, and old shape 103 (the divider shape) has come apart, so cluster.py reports
it as not found again. Its four other signs had joined the hook shape; `review_2026-12-01c.json` (by hand, from the
reviewer's note "the other 4 fall into 2 different signs") pulls 77r.10 S13 and 89r.4 S9, a stroke with a loop at each
end, out as a shape of their own and leaves the two hooks. cluster.py now also finds a reviewed shape that has partly
come apart, when the group it lies in is made only of reviewed members. Result: 251 groups in 2+ ciphers, 189 in 3+
(2,714 of 3,965 signs), 83 in 10+, 30 in 30+.

## Third pass (1 Dec 2026, `review_2026-12-01d.json`, build 20261201-105050)

22 signs in 11 shapes marked, no notes; all applied as made (among them 20r.8+47r.1 GH, which the follow-up in
`review_2026-12-01c.json` had left in the hook shape). review_make.py reads a build with no table as marks only. After
it: 250 groups in 2+ ciphers, 189 in 3+ (2,693 of 3,965 signs), 83 in 10+, 29 in 30+.

## Merges of small shapes (1 Dec 2026, `review_2026-12-01e.json`, build 20261201-110251)

merge_suggest.py offered every shape of at most 5 signs with its two nearest bigger shapes (at least 6 signs; a sign is
blocked from a target that already has its cipher or that a review put it apart from). The reviewer approved 12 merges
(32 signs moved; blocked signs stayed), kept 39 small shapes apart (recorded, not offered again) and left notes read by
hand in merge_apply.py: 1r.2 S5 moved into the shape of 26r.12 S8 / 77r.10 S5 / 77v.9 S20, 51r.5 S18 into that of
29r.4 S8 / 67v.9 S7 / 68r.6 S8, and shape 224 (1r.2 S9, 28v.1 S16) dissolved. cluster.py applies `moves` after the
shape decisions. After it: 237 groups in 2+ ciphers, 181 in 3+ (2,694 of 3,965 signs), 83 in 10+, 29 in 30+; 5 small
shapes left with a candidate at 0.6 or more.

## Fourth pass (1 Dec 2026, `review_2026-12-01f.json`, build 20261201-111939)

21 signs in 7 shapes marked (notes on 27, "some are just a line, some have a hook", and 76, "tall vs short?": applied as
made). Shapes 149, 151 and 206, a T on two legs ("149 and 151 are the same", "also the same as 149 151"), joined into one
shape of 8 signs. 24r.7 T and 58r.11 S21 stay apart: their ciphers already have a T-on-legs sign under another label
(24r.7 Pm, 58r.11 S9), so either each cipher has two such signs or the sign list split one in two (open, as for the
rings of 59r.2 and 12v.11).

## Shapes on the keys (1 Dec 2026)

page.py writes `docs/ljs51-signs/shape_of.json` (cipher/label -> [shape id, ciphers]) for every sign-list row in a shape
of 2+ ciphers. It is read by the key table on each cipher page (tools/ljs51_key_tables.py, a Shape column; rerun it after
page.py), the sign list (signs.js), the 3D book (tools.js: key drawer and the sign panel) and the visual keys (keys.js,
cards whose label is a sign-list label). shapes.js shows two-cipher shapes when a link points at one. The sign list
merged 24r.7 Pm into T the same day; after it the first review's shapes 103 and 180 are reported as not found again
(both have come apart; their decisions still hold: 180's two marked signs stand alone).
