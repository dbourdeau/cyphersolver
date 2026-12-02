# Voynich manuscript (Beinecke MS 408): data for the 3D page-turner (round 2)

Source: Yale Beinecke Rare Book & Manuscript Library, MS 408, 213 IIIF canvases (open access / public domain).
Scripts: `targets/voynich/book3d/` (`seg2.py`, `stage1.py` .. `stage4.py`, `finalize2.py`, `faces.py` = hand-made table of leaves,
faces, crops and fold data, `holes.py`). Everything here is generated; a rerun overwrites the files.

## Files

| file | content |
|---|---|
| `pages/<id>.jpg` | every face, 720x1040, q85. Ids `v<canvas>`; faces cut from a spread/foldout canvas get a letter (`v125a`, `v125b`). |
| `detail/<id>.jpg` | same box, 1500x2160, light blur, q52. None for covers, `v001`, `v212`, `v211`. |
| `leaf-meshes.json` | `{ "<front id>": {vertices:[[x,y,bx,by]...], indices, borders:[outer loop, hole loops...]} }`, 103 leaves. |
| `pages.json` | one entry per leaf (shape as before) plus the new `fold.panels` / `fold.foldOrder` (below). |
| `fold/<id>.jpg` | unfolded composites, max 2800 px wide, q82. |
| `fold/<id>.mask.png` | one 8-bit mask per composite, same size as the jpg, 255 = vellum, 0 = black background / see-through hole. |
| `stack-left.jpg`, `stack-right.jpg`, `config.json` | unchanged in shape (config gained `leafWidthMeasuredPx`, `leafHeightMeasuredPx`). |

Total size 120 MB (detail 51, pages 35, fold about 24, meshes 10).

## Orientation and the back mapping (unchanged conventions)

Rectos are photographed spine-LEFT, versos spine-RIGHT (left-hand page of an open book). Mesh vertices are `[x,y,bx,by]` in the
450x650 box, y down, gutter at x=0 (opposite to LJS 51). The back image is stored as photographed and is sampled mirrored by the viewer;
because both face crops are now cut to ONE physical leaf frame, **bx = x and by = y exactly** (in round 1 bx came from a bounding-box mapping).

## Real leaf outline

1. **Segmentation of the top leaf** (`seg2.py`, `stage1.py`): per face, at 1/6 scale, GrabCut in Lab colour. Seeds: core of the old box
   = sure leaf; black pixels (<34) = sure background; the old box = probable leaf; a 4% ring beyond the old box on the top, bottom and
   fore-edge sides = probable background (this ring contains the stepped lower leaves, so GrabCut learns their darker brown as
   background). Faces cut from a spread are limited to their panel columns. Largest component; small or bright enclosed holes filled.
2. **Gutter edge** straight: the median extreme of the central rows; everything beyond it is removed (recto: left, verso: right; the verso
   neighbour strip and tape beyond the sewing line are cut there).
3. **One physical frame per leaf** (`stage2.py`): global box 3564 x 2610 master px (height = 75th percentile of measured intact leaf
   heights, width = 75th percentile of measured widths; medians 3528 and 2544), aspect 0.732, mapped to the 450x650 box (a constant
   5.5% horizontal squeeze, identical for every leaf; the viewer's W = 0.689 H is kept). The camera scale is constant over the standard
   shoot (leaf height 3528 px median, p5-p95 3469-3648), so the box has the same size on every leaf and tears show as missing area.
   Canvas 129 was shot smaller (scale 0.782, measured on its own faces). Box position: anchored at the gutter line, vertically centred on
   the mask rows. The back face is registered to the front by exhaustive search of a shift (+-96 px sideways, +-18 analysis px vertically)
   maximising the IoU of the front mask and the mirrored back mask (median IoU 0.97, minimum 0.82). Typical sideways shifts are 0 or
   -13..-50 analysis px: on many versos the neighbour strip beyond the sewing edge inflates the back mask, so it is the free edge that aligns the
   faces. Both images are cropped to their registered box.
4. **Outline = intersection** of the front mask and the registered back mask (over-segmentation by lower leaves and neighbour strips
   is the common error, under-segmentation is rare). Polygon: 2x supersampled mask, `approxPolyDP` (eps 1.2 px at 2x, raised until the
   outer loop has at most 260 points), sharp corners kept. Median 252 boundary vertices (191-337).
5. **Mesh**: boundary densified to <=12 px, interior grid 12.5 px, boundary clearance 5 px, Delaunay; a triangle is kept only if its
   centroid and its edge midpoints are inside the outline (+0.6 px). Median 1925 vertices (1582-2039), 9.99 MB. Winding as LJS 51.
   `borders[0]` is the outer loop; further loops are holes (only f72r1 has one).
6. **No foreign fringe**: pixels outside the outline (eroded by 2 px at 720, 4 px at 1500) are replaced by the colour of the nearest pixel
   inside (distance-transform nearest fill) on both faces. The hole in f72 is filled the same way.

Median outline area is 92% of the box (minimum 78% on the narrow attached panels, about 83% on trimmed leaves such as `v206`, `v146`, `v010`).
Torn or trimmed corners and irregular fore-edge/head/tail edges are real in the outlines.

### What was hand-corrected, what was not
All 103 leaves (206 faces) were reviewed on nine overlay sheets (outline drawn on the photograph). No outline polygon was edited by hand.
Hand corrections went into the inputs: (a) the verso-gutter rule (`stage1.py`) for six faces whose label did not read as a verso
(`v121a v123a v126a v131 v162 v207a`); (b) crop columns re-measured from crease profiles for the attached panels `v120a v121a v122a v123a v126a
v161b v162 v169b v179b` (before, `v161b` lost 3.5% of its panel and `v126a` had the wrong width); (c) the f89 verso uses the right-hand panel
of canvas 162 instead of the whole canvas; (d) see-through holes: only `v129b` (f72r1; the matching hole in f72v1 is on canvas 131) is a real
hole. The 39 automatic "holes" in 25 leaves of the first run were dark pigment and were dropped; all nine dark-blob candidates found by
`holes.py` were looked at, none but f72 was a hole. No worm holes were found.

### Known flaws
* Dark pigment touching an edge can make GrabCut bite a small bump into the outline (seen on `v064`, `v065`, `v096`); not corrected.
* Registration is by silhouette; leaves with a plain rectangular outline are only aligned to a few px.
* Tape lying on the leaf is kept, tape beyond it is cut. The vellum between the sewing line and the fold is not visible and not modelled.
* Heads and tails of leaves taller than the 3564 px box are cut by 0.5-1.5%.
* The composite masks (below) are brightness thresholds (black background removed, big dark enclosed holes kept), so they still include thin
  lower-leaf strips along the head/tail of some composites and the left strip of spreads.

## Foldouts

`fold` keeps `cols, rows, attach, attachBack, colEdges, front, back (composite {id,label,file,mask,size}), confidence, note` and adds:

```
"panels": [ { "id":"f72-p1", "index":1, "col":1, "row":0,
              "widthLeaf":0.85, "heightLeaf":0.99,       // multiples of the measured leaf width 2544 px / height 3528 px
              "hingeTo": 0 | "leaf", "hingeEdge": "fore" | "head" | null,
              "foldAngleDir": 1,                           // +1: folds forward over the face it is hinged on (recto to recto), -1: back under it
              "additionalFold": false,                     // true = outer sub-panel of a "wider than normal" panel
              "front": {u0,u1,v0,v1,file,mask} | null,     // texture rectangle in the front composite, normalised, v down
              "back":  {u0,u1,v0,v1,file,mask} | null,     // same in the back composite (as photographed, spine at right)
              "maskFile": {"front": ..., "back": ...} } ],
"foldOrder": [3,2,1]    // panels in the order they are folded up, outermost first; panel 0 (attached) never moves
```
`front`/`back` are null where that side was not photographed unfolded (hidden or partial scan). The composite masks carry the torn edges
and the f72 hole (`fold/v129c.mask.png`). `col`/`row` are grid positions in the sheet seen from the recto (f85/86 use the grid of canvas 157).
All panels are hinged along the fore-edge (vertical crease) unless `hingeEdge` is `head`. f85 now has a `fold` too (its unfolded side is its
verso: `fold.front` is null, `fold.back` is `v157c`).

### Per foldout: what is established

Sources: voynich.nu quire pages [q09](https://voynich.nu/q09/index.html), [q10](https://voynich.nu/q10/index.html), [q11](https://voynich.nu/q11/index.html),
[q14](https://voynich.nu/q14/index.html), [q15](https://voynich.nu/q15/index.html), [q17](https://voynich.nu/q17/index.html), [q19](https://voynich.nu/q19/index.html) and
[descr.html](http://www.voynich.nu/descr.html) (panels numbered away from the binding on both sides; Yale scan captions). Crease positions
are measured on the composites by me (dark vertical dips of the column profile, `creases.py`), widths follow from them. I found no panel
widths in other primary descriptions (Zandbergen, Reeds, Pelling) that I could read; none are used.

| folio | panels (recto) | widths in leaf widths | attached | confidence and basis |
|---|---|---|---|---|
| f67 | r1, r2 | 0.93, 0.91 | r1 (left on recto; v1 right on verso) | medium: count and order from q09 (verso f67v2, f67v1 as photographed) |
| f68 | r1, r2, r3 | 0.86, 0.80, 1.31 (r3 = 0.78 + 0.53, additional fold) | r1 | medium: q09: r3 "wider than normal, basically square" with an additional fold; my creases give that fold, the verso mirrors it |
| f70 | r1, r2 | 0.89, 1.32 (r2 = 0.83 + 0.49, additional fold) | r1 | medium: q10 names f70r1, r2, v1, v2, r2 and v2 almost square with an additional fold; the verso scan (canvas 126) shows v1 and only the outer 0.49 of v2 |
| f72 | r1, r2, r3 | 0.99, 0.85, 1.37 (r3 = 0.77 + 0.60) | r1 (its verso v1 faces f71r, q11) | medium: "triple fold-out", q11; the extra fold in r3 comes from the creases and the verso mirror, q11 does not mention it; hole in r1 and v1 (modelled) |
| f85 | left column of the 3 x 2 sheet: bottom-left (attached) and the panel above, hinged along the head | 1.05, 0.96 | bottom-left | medium: q14 puts one panel left of the binding (f85), f85r has two pages |
| f86 | the other four panels: bottom-middle (attached), bottom-right, top-middle, top-right | 1.03, 0.76, 0.96, 0.86 | bottom-middle | low: q14: two panels right of the binding; horizontal crease (y 0.498 of canvas 157) and verticals (0.39, 0.71) measured, the hinge tree of the top row is inferred |
| f89 | r1, r2 (r2 wider, vertical fold in the middle) | 1.02, 0.76 + 0.54 | r1 | low: q15; the verso is only a partial scan (162) |
| f95 | r1, r2 | 0.93, 0.81 | r1 | low: q17: two panels per side; caption 94v, 95r1, 95r2 |
| f101 | r1, r2 | 0.85, 0.87 (crease eyeballed) | r1 | low: q19 |
| f102 | r1, r2 (r2 wider, additional fold) | 1.01, 0.76 + 0.31 (torn) | r1 | low: q19: r2 and v2 "wider than normal, additional fold", a piece torn off the bottom |

Not established, guessed:
* **Fold direction** (`foldAngleDir` = 1 everywhere) is inferred from the pagination: the folio numbers sit on versos of outer panels
  (f68v2, f70v2, f86v5, f95v2, f102v2), which is what one would see from outside if outer panels fold forward over the recto of the
  next one. It is not observed.
* **Fold order**: outermost first. For the 3 x 2 sheet I assume right column onto left column, then top row down onto bottom row; q14 is silent.
* **Whether the extension panels of the "wider" panels (f68r3, f70r2, f72r3, f89r2, f102r2) fold in half** onto themselves: q09-q19 say so
  for f68, f70, f89 and f102; for f72r3 I infer it. They are modelled as two sub-panels hinged along the extra crease (`additionalFold`).
* f90 is described by q15 as a four-panel foldout too (r1, r2, v1, v2); canvases 163-165 show it but contradict each other (164 shows a plant
  that is not on 163), so f90 is still a plain leaf here.
* The verso composites for f70, f72, f86, f89, f95, f101, f102 are the library's partial scans, stored as photographed; they are not stitched
  and several panels have no `back` rectangle. Which of f85/f86 each face of canvases 155 and 156 belongs to is not settled (I attach 156a as f86v).

## Measurements (all from the photographs)

* Leaf: 2544 x 3528 px median (aspect 0.721; p5-p95 height 3469-3648). `leafAspect` 0.689 (nominal) stays in `config.json`.
* Cover / leaf 1.06 (height), 1.09 (width), cover aspect 0.728; closed book 0.30 of leaf height thick, text block about 0.28 (estimate),
  boards 0.010 (estimate). Unchanged from round 1.

## Licence and credit

Beinecke Rare Book & Manuscript Library, Yale University, MS 408. Digital images released by Yale as open access / public domain.
