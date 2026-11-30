# Sultan Hasan complex, Cairo: traced footprint

Not part of the cipher targets. A working folder for a three.js recreation of the Mamluk madrasa-mosque-mausoleum (1356-63).

## Files
- `source/plan_1908_mit_dome_157417.jpg`: ground plan, 3000x2256 px. MIT Dome item 157417, https://dome.mit.edu/handle/1721.3/63994. Public domain, creator "Unknown", dated 1908 by Dome. Looks like a guidebook plan, original publication not identified.
- `walls.json`: traced heavy-wall poche as polygons, metres, x right / z down, origin at the centre of the sahn. 34 polygons, 1,359 vertices, simplified to 0.25 m.
- `walls.svg`: preview of the same polygons.

## Calibration
18.01 px/m. Measured from the 50 m bar (901 px) and the 150 ft bar (823 px = 45.72 m); the two bars agree to 0.2%. Extent of the trace: about 146 x 87 m.
Plan "up" is about 42 deg east of north (read off the north arrow, not measured precisely). Plan right (+x) is then about 132 deg bearing, which is south-east and matches the qibla at Cairo.

## Limits (evidence tier A only for the footprint)
- Ground floor only. No heights, sections, domes, muqarnas or minaret profiles.
- Walls thinner than about 0.4 m (7 px) were removed by the morphological opening, along with dotted vault lines, numerals and hatching. The four madrasa units (key 12) are therefore blocked in, not detailed.
- Door and window openings are not traced.
- No library is marked on the plan. Any library placed in the model is an analogy (Ghawri complex, Dhulster 2024), tier B/C.
- Sahn centre (origin) was placed by eye to about 1 m.

## Viewer
`index.html` extrudes `walls3d.json` (built by `tools/tiers.py` from `walls.json`) into a height-tiered grey-box (three.js 0.170 from the jsDelivr CDN, so it needs a network connection). It must be served over http, because it fetches `walls.json` and the plan texture. A `sultanhasan` entry in `.claude/launch.json` serves this folder on port 8801.
Heights come from `heights.md` (Coste plates XXI-XXIV, +/-0.5 m, all above the floor-slab base, which is about 2.5 m below the interior floors): mausoleum block 40 m, court fronts 36 m, roofs and street wall 31 m, entrance portal 39.4 m (Plate XXIV, datum link to the others unproven), dome crown 55.5 m, minarets 80 m stone / 85 m finial. The tier zones in `tools/tiers.py` are hand-placed rectangles, so a wall near a zone edge may carry the wrong tier. The dome is a pointed lathe and the minarets are a schematic stack; the two minarets are placed at the plan blobs 11a/11b with one height, although Coste's section shows one. The 1908 plan underlay checkbox (off by default) is the quickest alignment check.
`tools/mask.py` and `tools/vec.py` are the trace scripts; they read the scan from a `dl/` folder and write to `out/`, so run them from a folder laid out that way (they were run from a scratch folder).

## Mausoleum (parametric, replaces the traced block)
The traced mausoleum polygons are dropped by `tools/tiers.py` and the block is built in `index.html` (`buildMausoleum`) from Coste XXI/XXII: chamber 20.7 m clear, walls 3.65 m, lower block to 34.5 m (above slab base), drum 22.8 m clear with three lancet windows per side to 40 m, corner pinnacles to 44 m, seven stepped muqarnas hood tiers per corner (about 19.7-28 m) and a frieze band to 34.5 m. A doorway on the west wall connects to the liwan.
Drawn from Coste XXII (east, qibla wall): marble dado, inscription band, mihrab recess, two side niches, two lower windows, rose window.
Assumed, not drawn by Coste (confidence C): the drum windows on the other three sides, the dado and band on the north and south walls, the doorway size and position, the hood leg lengths per tier (only the 2.9 m start and 8.7 m end are read), and the lamp light. Arches are two-arc approximations, not Coste's profiles. The dome is still one smooth shell: no inner shell, no drum ring, no muqarnas below the drum windows other than the hoods.
Viewer controls: "Cutaway along the long axis" clips everything south of z = 0.4 (compare with Coste XXI), "Inside the tomb chamber" puts the camera in the chamber looking at the mihrab wall.
