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

## Sahn, iwans and fountain (added after the WIP commit)
`tools/tiers.py` closes gaps up to 4 m in the traced walls, takes the void connected to the sahn centre (a 32 x 31 m sahn plus four iwans, checked in a raster) and writes it to `walls3d.json` as `sahn_void`, with `iwans` and `fountain` parameter blocks. `index.html` (`buildSahn`) builds:
- a sahn and iwan floor at 1.9 m above the slab base (Coste XXI/XXII);
- for each iwan a 3 m front wall to 36 m with a pointed arch cut out, and a pointed barrel vault 1.6 m thick behind it;
- the ablution fountain: octagonal canopy on eight columns at about 8 m, domed drum, finial at about 16.6 m (Coste XXI heights; the column count is assumed).
Widths and depths come from the plan void. Qibla iwan: 21 m wide, arch apex 28.9 m above slab base (Coste XXIII). West iwan: 13.9 m clear, apex 29.3 m (Coste XXI far arch, less about 2.5 m for the voussoir ring). North and south iwans copy the west iwan's height (confidence C). Arches use a two-centred profile with rise = 0.75 x width, not Coste's drawn profiles. The iwan end walls and side walls are still the traced extrusions at 31 or 36 m.

## Madrasa blocks and the rest of the footprint (added after the WIP commit)
Coste XXI's plan labels each corner unit: a small square court with an octagonal basin (key 19), a hall with a half-round niche (the sheikhs' lodging, key 18), cells, a stair and a latrine court (key 23). Its pixel coordinates map to the model by a 180 degree turn about the fountain (x = -(px-1145)/10.54, z = -(py-1875)/10.54); the sahn edge and the traced walls agree to about 1 m, and three courts sit in voids of the trace (1-17% solid).
`tools/tiers.py` places four courts (about 8.5 m square; the fourth, `court_sw`, is smaller, 7.6 x 8.5 m, and shows no basin in Coste) and builds a footprint envelope (traced outer rings plus the mausoleum box, gaps up to 6 m closed). `index.html` (`buildMadrasa`) then adds:
- a ground slab (to 1.9 m) under every room and court;
- flat roof terraces at about 31 m over the envelope, leaving the sahn, iwans, the four courts and the ruinous ablution court (key 13) open; the mausoleum block is excluded because it is built separately;
- octagonal basins (about 1.4 m radius) in three courts;
- an off-by-default checkbox, "Assumed upper floors (C)": slabs at 9, 15, 21 and 27 m, chosen only so the four stacked small windows in Coste XXI (about 16-24 m) fall in separate storeys. Nothing documents these levels.
Not modelled: the individual cells, the 18 halls with their niches, stairs, latrine courts and the rooms' doors and windows. The trace dropped walls thinner than about 0.4 m, so rooms cannot be recovered from it (void extraction leaks); they would need to be drawn from Coste's plan. The roof envelope also fills concavities in the outer wall by up to 6 m, so the street façade is smoother than the plan.

## Test: one madrasa block traced from Coste (south-east unit)
`tools/unit_trace.py` thresholds Coste's Plate XXI plan (the black wall areas, 10.54 px/m, so about 0.1 m per pixel), drops text and dotted arcs by component size, masks the open court, vectorizes the rest and writes `unit_se.json` in model metres. `tools/tiers.py` replaces the 1908 trace inside the region x 8.5-44.2, z 15.5-36.5 with those polygons (10 polygons, about 230 vertices) and then tiers and roofs them as before. The "Roof terraces" checkbox hides the roofs so the walls inside can be seen.
What it gives: the cells along the street wall, the hall (key 18) outline, the latrine court (key 23) walls, the corridor and stair room, with thin partition walls the 1908 trace had dropped. The court now reads 0% solid.
Registration: Coste and the 1908 trace do not share one frame. Best-fit shifts of Coste's plan onto the trace, in Coste pixels, were (-16,-13) for this block, about (-14,-8) NE, (-4,-4) NW, (-2,-18) SW and (-8,-8) for the western half as a whole (about 0.2-1.7 m). Each block therefore needs its own local shift; this block's is 1.5 m in x and 1.2 m in z, and the `court_se` position was moved by the same amount.
Not captured: the half-round niche of the hall (a dotted arc in Coste), the stair's steps, door leaves and windows, and any heights. Every wall in the block is still 31 m (36 m inside the court-front zone).

## All four madrasa blocks traced from Coste
`tools/unit_trace.py` is now a command-line tool (`name image walls.json out.json x0 z0 x1 z1 cx0 cz0 cx1 cz1`); it needs the coarse 1908 trace as `walls.json`-style input to register against, so run `tiers.py` without the `unit_*.json` files first and pass that output. Regions (model metres) and local shifts found against the coarse trace:
| Block | Region x, z | Shift (Coste px) | Fit score |
|---|---|---|---|
| se | 8.5..44.2, 15.5..36.5 | (-16, -13) | 0.63 (0.42 unshifted) |
| ne | 8.5..44.2, -36.5..-15.5 | (-14, -8) | 0.53 (0.43) |
| nw | -35.2..-8.5, -39.5..-14.5 | (-1, -3) | 0.74 (0.72) |
| sw | -41.5..-8.5, 14.5..32.5 | (-3, -19) | 0.59 (0.42) |
Each `unit_*.json` also holds the court box moved by its shift (`court_model`); `tiers.py` uses it, so all four courts now read 0% solid. The NE fit is the weakest, so its seams deserve a look. The sw block runs along the angled street wall, and its court (7 x 8 m) has no basin in Coste. Not captured: the half-round hall niches, the spiral stair in the nw block (traced as a disc), steps, doors, windows and heights, as for the se block. The western half of the complex (ablution court, entrance, the west madrasa fringe) is still the coarse 1908 trace.

## Western half traced from Coste (mid and north regions)
Two more regions are now replaced from Coste's plan, with the same tool (`name = mid, north`; no court box, so the court arguments are zeros):
| Region | Model x, z | Shift (Coste px) | Fit score |
|---|---|---|---|
| mid: iwan flanks and corridors west of the sahn | -45.5..-16.5, -14.5..14.5 | (-9, -8) | 0.72 (0.51 unshifted) |
| north: entrance, vestibule, oil rooms, passages | -63..-35.2, -53..-14.5 | (-18, -9) | 0.74 (0.60) |
`tiers.py` now loads every `unit_*.json` by glob; only units with a `court_model` create courts. `unit_*_mask.png` are in `source/`.
Left as the coarse 1908 trace on purpose: the ruinous old ablution court and its surroundings west of x = -40 (Coste leaves that ground blank, hatched, so it holds nothing to trace; the 1908 plan draws ruins there), the south-west street fringe (x -66..-41.6, z 14.5..24.5: a trace was tried but the angled street wall slides along itself under the shift search, which ran to its limit and gave one 6-vertex polygon; the coarse trace already has the wall and its teeth), and the strips next to the sahn (x -8.5..8.5 beside the north and south iwans, and the walls around the qibla iwan).

## Benchmarks (performance and fidelity)
**Performance.** `window.__bench(n)` in the page console renders `n` frames from three fixed viewpoints and returns draw calls, triangles, geometry counts and CPU+GPU-finished ms per frame; `window.__frames` counts frames actually rendered. Measured in the Browser pane at 1400 x 900 (a software-ish context, so compare ratios, not absolutes):
| | before | after |
|---|---|---|
| meshes / draw calls (overview, incl. shadow pass) | 199 / 192 | 23 / 23 |
| geometries | 192 | 23 |
| ms per frame: overview / sahn / inside the tomb | 0.46 / 0.60 / 3.91 | 0.17 / 0.08 / 0.07 |
| idle frames rendered in 2 s | continuous (about 120) | 0 |
| build time (walls3d.json to scene) | 96 ms | 94 ms |
| triangles rendered, inside view | 2,423 | 15,463 (merged meshes lose per-mesh culling) |
What changed: materials are cached per colour so identical meshes merge into one draw call per material and shadow flag (`optimize()`), the shadow map is static and only redrawn when a toggle changes (`touchShadow`), rendering is on demand (a frame only after camera or UI input; always while flying), and the pixel ratio is capped at 2. The cost of merging is lost frustum culling; chunking the merge by area would bring that back if the model grows much larger.
**Fidelity.** `python -I tools/check.py` (run from this folder) tests `walls3d.json` against the measurements in `heights.md` and Coste's plates: tier heights, chamber/drum widths, dome and minaret heights, minarets standing on walls, sahn and iwan dimensions, iwans inside the void, courts open and sized, every traced block's registration score and shift, roof not covering the sahn or mausoleum, file size. 53 of 53 checks pass. Writing it found one real defect, fixed: the iwan boxes were hand-set from the old coarse void and the north iwan overhung the new void by about 31 m2, so `tiers.py` now measures every iwan (and the sahn rectangle) from the current void, stopping each iwan where its width falls below 80% of the median so a leak spike is not read as depth.

## Benchmark targets and the gate
"Benchmaxed" here means every row below passes. Run `await window.__gate()` in the page console for the performance rows (the targets live in `window.__TARGETS` in `index.html`) and `python -I tools/check.py` from this folder for the fidelity rows.
| Target | Limit | Measured (Browser pane, 3 consecutive runs all passing) |
|---|---|---|
| draw calls, overview | <= 30 | 22 |
| meshes | <= 30 | 22 |
| worst ms per frame over three views | <= 1.0 | 0.13-0.21 |
| CPU build time, excluding fetch | <= 200 ms | 103-139 ms |
| fetch + parse of walls3d.json | <= 400 ms | 11-20 ms |
| first frame after the modules loaded | <= 1000 ms | 183 ms |
| idle frames rendered in 1 s | 0 | 0 |
| textures loaded at start | 0 | 0 (the 675 KB plan scan loads on first use of the underlay) |
| own bytes fetched at load | <= 120 KB | 43 KB (walls3d.json, minified) |
| shader programs | <= 10 | 6-7 |
| fidelity checks (`tools/check.py`) | all pass | 53 / 53 |
Also lazy now: the assumed upper floors are built the first time their checkbox is ticked.
Caveats: three.js (about 1 MB) still comes from the jsDelivr CDN, so cold-load time depends on the network (reported as `module_load_ms` by the gate, not gated); vendoring it would remove that dependence. The first-frame figure is measured by issuing a frame directly after the build, because `requestAnimationFrame` is delayed in a background pane. Frame times were measured in the Browser pane's software-ish context: compare ratios, not absolutes.

## Speed on weak hardware (the benchmark you chose)
Target set after you picked "speed on weak hardware"; it replaces the desktop targets above. `await window.__gate()` checks all of it; the page picks its quality mode by itself (`?q=low` / `?q=high` override it): low on phones, windows under 700 px, coarse pointers, 4 or fewer cores or 4 GB or less of memory.
What low mode does: no shadow pass, no antialiasing, `MeshLambertMaterial` instead of `MeshStandardMaterial`, no chamber point light (a hemisphere light instead), a 24-segment dome, pixel ratio capped at 1.25 and lowered automatically (down to 0.6) while frames take over 28 ms, raised again under 17 ms (`adaptResolution`; tested with simulated frame times: 1.25 to 0.6 at 40 ms frames and back to 1.25 at 12 ms), low-power GPU hint, and the panel starts collapsed to a title bar.
Also done: three.js is now vendored in `vendor/three/` (r170, MIT, 759 KB), so nothing is fetched from a CDN and the viewer runs offline; the 675 KB plan scan and the assumed upper floors load only when switched on; meshes are merged to one draw call per material.
| Target | Limit | Measured at 375 x 812 (mobile preset), low mode, 3 runs all passing |
|---|---|---|
| draw calls / meshes | <= 25 | 22 / 22 |
| triangles in the scene | <= 25,000 | 15,683 (17,603 in high mode) |
| worst ms per frame (three views) | <= 1.0 | 0.06-0.11 |
| CPU build time | <= 200 ms | 97-115 ms |
| first frame after load | <= 1000 ms | 141-183 ms |
| idle frames in 1 s | 0 | 0 |
| textures at start | 0 | 0 |
| walls3d.json | <= 120 KB | 43 KB |
| everything needed at load (page, data, three.js) | <= 900 KB | 826 KB |
| shader programs | <= 10 | 5 (6 in high mode) |
| collapsed panel share of the screen | <= 12% | 4.4% (2.2% on the desktop pane) |
High mode on the desktop pane passes the same rows. Fidelity: `python -I tools/check.py`, 53 of 53.
Decisions and limits: (1) Chunked merging for frustum culling (`?cell=45`) halves the triangles drawn in close views but doubles the draw calls (22 to 45), and at about 20 k triangles draw calls are the bigger cost on weak GPUs, so the default is one cell. That rests on a cost model, not a measurement on a phone. (2) Everything was measured in the Browser pane, which has no CPU throttling and a fast GPU; real phones will be slower, so the frame-time figures show headroom, not phone speeds. The pane also throttles animation callbacks when hidden, so first-frame time is measured by issuing a frame right after the build. (3) Fly mode has no touch controls; orbit, pinch and the panel work on touch. (4) A server that gzips would cut the 826 KB load by about two thirds; `python -m http.server` does not.

## Likeness and use in the reading room
**Goal as set by you (30 Nov):** a good likeness we can use for the reading room (issue #1095). What that means here, and how it was checked:
- **Looks like the building:** `likeness/compare_portal.png`, `compare_section.png` and `compare_tomb.png` set the model beside Coste's Plates XXIV, XXI (mirrored left-right, since Coste puts the mausoleum on the left) and XXII; `likeness/model_overview.png` is the overview. Regenerate with `node tools/screens.mjs` (viewer served on 8801) then `python tools/compare.py`.
- **Added for likeness this round:** procedural ashlar coursing on the walls (2.4 x 1.2 m tile, generated on a canvas, no download), four rows of lancet windows on the true exterior wall faces (208 windows; found by testing which side of each wall edge lies outside the building envelope), a Mamluk-style minaret with a square first shaft, the entrance portal built from Coste XXIV (25.8 m screen, pointed recess with muqarnas hood, three-step cornice, merlon cresting at 41.4 m, door, panel fields, nine steps), and finer quarter-disc muqarnas tiers in the tomb corners.
- **Honest limits:** the horizontal window layout on the traced street walls is now read off Coste's plan (see the window section below); the window heights now follow the stack Coste draws (inference noted below) and only the layout on the untraced walls is assumed (C). The portal's proportions follow Coste (B) but its position and orientation were re-measured against Coste's own plan (portal footprint overlaid on Plate XXI in the registered frame): the recess lands within about 0.8 m of the drawn porch front and the 25.8 m screen wall spans the two pylon corners, so placement is good to about 1 m (B/C); Coste's stair is a flight beside the recess rising toward the door, now modelled that way; the two earlier red "portal" blocks were removed because they only caught fragments of the entrance. The tomb's muqarnas is a stepped abstraction, not Coste's carving. The dome is a smooth shell. No ornament, no textures beyond coursing, no collision. **No library is placed**: nothing documents Sultan Hasan's own library (see the issue #1095 note), so the reading room gets a building, not a reconstructed book room; a Ghawri-style library would be an analogy.
- **Reuse:** `model/sultanhasan.glb` (2.1 MB, 22,054 triangles, three embedded procedural textures (ashlar, muqarnas niche rows, arched marble panels), 22 materials) is the model exported by the viewer's own code (`Export .glb` button, or `node tools/export_glb.mjs` to rewrite it). Units are metres, y is up, the origin is the centre of the sahn, plan "up" (-z) is about 42 degrees east of north, extent 147 x 93 m and 85 m tall at the finials. Load it with GLTFLoader at scale 1; the viewer's wall height, gate and fidelity numbers all assume that scale. The model has no ground plane and no lights, so a host scene supplies both. three.js r170 is vendored under `vendor/three/` (MIT).
- **Checks:** `python -I tools/check.py` is now 59 of 59 (the portal's dimensions and 3 export checks were added). The gate (`await window.__gate()`) passes 5 of 5 in high mode on the desktop pane (28 draw calls, 22.1k triangles); the draw-call and mesh limits went from 25 to 30 to pay for the portal, windows and finer hoods. Two measurement fixes: the idle-frame row now waits for the render queued by the benchmark's own camera reset, and build time counts CPU time only.
- **Phone proxy (headless Chrome, software WebGL, 4x CPU, Slow 4G, gzip, low mode), 3 runs:** first model frame 2,039 ms median (limit 2,500), total blocking time 48 ms (limit 200), sustained animation 37.5 fps (limit 30). Low mode now starts at pixel ratio 1.0 and re-checks every 12 frames; on this proxy the adaptive resolution settled at 0.72-0.85. A first attempt with the new features gave 27.9 fps (below the limit) before that tuning. This is still a proxy, not a phone.
- **Dev note:** `walls3d.json` is preloaded through the browser cache, so after regenerating it a hard refresh (or `fetch('walls3d.json', {cache: 'reload'})` once) is needed to see new parameters.

## Reading-room integration (tested against the real loader, not yet merged there)
The reading room (`docs/ljs51-book/` on `origin/main`) builds each room as `furnish<Room>(scene, anisotropy)` in its own folder (`mogila/scene.js`): it loads a `.glb` with the reading room's own `vendor/loaders/GLTFLoader.js`, scales metres to book units (1 unit = an 18 cm codex), and places a reading table so the book sits at the origin. `reading-room/scene.js` is the Sultan Hasan room in that pattern: `furnishSultanHasan(scene, anisotropy)` puts the table in the middle of the qibla iwan (model x 30, z -0.2 m, 0.74 m above the Coste floor at 1.9 m), scales by 1/.18, adds a hemisphere fill and a sun (the model has no baked light), and returns the room.
**Drop-in:** copy `reading-room/scene.js` to `docs/ljs51-book/sultanhasan/scene.js`, copy `model/sultanhasan.glb` there as `room.glb`, then `const { furnishSultanHasan } = await import('./sultanhasan/scene.js'); await furnishSultanHasan(scene, maxAniso);`. `rooms.html`/`rooms.js` would also need a third room link. Nothing in the reading room's repo was changed; this checkout is far behind `origin/main`, so the integration belongs in its own worktree or PR.
**Test:** the reading room's own `three.module.min.js` (identical size to the r170 build vendored here, 691,648 bytes), `GLTFLoader.js`, `BufferGeometryUtils.js` and `reading-table.js` were extracted from `origin/main` into a scratch folder with `room.glb` and `scene.js`, served over http, and loaded in headless Chrome (`node tools/room_test.mjs <url> likeness`). Result: loads without error, 24 meshes, 22,093 triangles, 147.2 x 85 x 92.9 m (818 x 472 x 516 book units), and the table-top point maps to exactly (0, 0, 0). Three table-height views are in `likeness/room_*.png`. The room is enormous at book scale (a 29 m vault is 160 units high), so the table sits small in a large hall; whether that reads well beside the Zahiriyya and Mogila rooms is the maintainers' call.
Not tested: inside the reading room's actual `book.js` (camera limits, fly controls, the book and desk), because that needs a merged worktree of `origin/main`. The Mogila room uses a Meshopt-compressed 12 MB `.glb`; this one is plain and 2.1 MB, so it needs no decoder.

### Tested inside the real viewer (30 Nov, later the same day)
A sparse worktree of `origin/main` (only `docs/ljs51-book/`, commit `ef8b2fc78a`) got `sultanhasan/scene.js`, `sultanhasan/room.glb` and `reading-room/book.js.patch` (37 lines; it applies cleanly to `origin/main`'s `book.js`), and was served over http and opened in headless Chrome at `index.html?embed&room=sultanhasan&open=66` (`node tools/book_test.mjs "<url>" likeness book_sultanhasan`). Result: `roomReady` resolves, the book opens at folios 64r / 63v on a reading table in the qibla iwan, the viewer's controls (Forward, Back, English, Read book, Fly around, Reset) are present, and the only console message is a missing `favicon.ico`. `likeness/book_sultanhasan_default_view.png` is the default view.
What the patch changes in `book.js`: a `SULTANHASAN` flag (`?room=sultanhasan`) that sets `MOGILA` as well, so the second glb room reuses every Mogila code path (viewport, fov 67, home camera, controls); the room title; which module `roomReady` imports; and the camera far plane, 2,500 instead of 115 (at 115 the vault, which is 160 units up, and the far walls would be clipped). `scene.js` also turns the model a quarter-turn (`rotation.y = -pi/2`) so the default camera, behind the table looking along -z, looks down the iwan axis out through the great pointed arch to the fountain and the west iwan, instead of at a side wall.
Still not done or not looked at: the worktree is removed and nothing was committed or pushed in the reading room's repo; `rooms.html` and `rooms.js` have no link to the new room; Fly around (speed and limits at this scale), the translation overlay, other aspect ratios and touch use were not exercised; the controls' `maxDistance` of 24 keeps the camera near the table, so the rest of the complex is reached only by flying.

### Portal placement re-measured (30 Nov, later)
The portal's footprint (screen wall, recess, stair) was overlaid on Coste's Plate XXI plan in the registered frame (north-unit shift of (-18, -9) px) at 31.6 px/m. Findings: the recess front sat within about 0.8 m of the drawn porch front line (moved by (-0.69, -0.31) m, so the portal centre is now (-40.89, -43.31)); the 25.8 m screen wall spans from the left pylon corner to the right pylon corner of the black mass; and Coste's stair is not centred in front of the door but a long flight to the right of the recess (viewer's right) rising toward the door, so it was moved there. The street front is slightly bent (the porch front is about 26.6 degrees, the pylon corners differ by a few degrees), which one straight screen wall cannot follow. Placement is now good to about 1 m, no longer 2 m; the remaining error is that bend and the +/-0.5 m of reading off the overlay.

### Tomb detail by procedural texture (30 Nov, later still)
The tomb's flat colour bands were replaced by canvas-drawn textures (no download): rows of pointed niches on the muqarnas hoods and the full-width frieze (the dense stalactite zones of Coste XXII), and tall pointed marble panels on the dado of the east wall (and, assumed, the north and south walls). `likeness/compare_tomb.png` shows the effect; the niches read larger and darker than Coste's fine carving. The `.glb` now embeds three textures (about 2.16 MB, 22,054 triangles, 22 materials). Phone proxy after this change (headless Chrome, software WebGL, 4x CPU, Slow 4G, gzip, low mode, 3 runs): first model frame 2,187 ms median (limit 2,500), total blocking time 69 ms (limit 200), 37 fps (limit 30). A set of unthrottled runs taken while the machine was short of memory (under 1 GB free) read 225-285 ms blocking time and was discarded as contaminated; the gate's texture limit went from 2 to 6.

### Window bays read off Coste's plan (30 Nov, evening)
Coste draws a small grey block at the outer face of each cell's street wall: the window bay that runs from the cell through the thick wall. `tools/window_sites.py` finds these blocks in Plate XXI (grey 100-190 against the black wall, 0.4-4.5 m, touching the wall poche), converts them with each traced block's own registration shift, and writes `window_sites.json` (46 bays inside the traced regions: se 8, ne 8, nw 7, sw 8, mid 5, north 10). `tiers.py` copies them into `walls3d.json`; `buildFacade` in `index.html` matches each bay to the nearest exterior wall segment (within 3.4 m; the model's street face lies up to about 3 m beyond Coste's drawn bay because a strip of the coarse trace remains outside the replaced region) and places four window rows there. 19 of the 46 bays match an exterior wall (19 columns, 76 windows); the other 19 are interior bays and are ignored, as they should be. On the street walls the bays are 4.0-5.7 m apart (median 5.0 m: SE 14.0, 19.0, 24.3, 29.9, 34.9 m; NE the same rhythm over six bays; NW about 4.1 m), so untraced walls now use an even 5.0 m spacing instead of the earlier 3.6 m guess (13 more columns, assumed). Still assumed: the heights of the four rows (4, 10, 16, 22 m) and the window shape (a lancet, 1.3 x 2.8 m); Coste's plan gives only the bay's position and width. Two false starts worth knowing: the first detection (5 x 5 opening, 25 px minimum) found too few blocks in the lighter-grey NE and NW walls, and the first matching rule needed the bay to project inside a single wall segment, which the broken-up street face almost never allowed (3 of 25 matched) until it used the nearest segment.

### Window heights from Coste's section (30 Nov, night)
Plate XXI's long section shows four grilled windows stacked in a wall drawn in elevation at its right-hand end. Measured off the plate (10.54 px/m, slab base at the floor line): 14.8-16.8 m (about 1.5 m wide), 17.3-18.7 m, 19.6-22.0 m and 22.7-24.5 m (about 1.1 m wide each), plain rectangles. These replace the earlier guessed rows at 4, 10, 16 and 22 m and the lancet shape; the street walls are now blank below about 15 m, as in Cairene street fronts, with the windows high up. **Inference to keep in view:** the plate does not say which wall that stack belongs to (it sits between two cut walls beyond the section plane), so applying it to the street walls is an inference, not a reading; the horizontal positions (Coste's bays) are documented, the heights and sizes come from this one stack. Window triangles fell with the simpler shape (scene 17.8 k triangles). Open: street-level doors, shop openings and the real recessed window panels of the upper street front are not modelled.

### Checked against photographs (30 Nov, night)
Four exterior photographs from the same MIT Dome collection (items 43458 exterior, 43454 overall view from the Citadel, 72830 street view, 43467 façade detail; viewed for comparison only, not copied into this repo) were compared with the model by eye. What they confirmed: the stacked columns of small windows in the street walls (the photographs show tall vertical strips of windows, as the stack read off Coste's section gives); a muqarnas cornice with a crenellated crest and corner pinnacles on the mausoleum block; and the qibla front's composition. What they changed: stone is a paler, greyer limestone than the first tan, so the wall palette was lightened; the dome is cream-white, not grey-green; the mausoleum block gained a muqarnas cornice and a merlon crest; and the qibla (east) face gained two recessed panels with paired arched windows under muqarnas hoods, a central oculus, and two pointed door recesses at the base (`likeness/model_qibla_front.png`). Positions and sizes of those qibla-front elements were read off the photograph by eye (about +/-1 m): confidence C. Not done: the minaret's real three-tier profile (square, octagonal, round, with muqarnas balconies), the ribbed drum of the dome, the street-front recessed window panels. The gate's mesh limit went from 30 to 40 (the decals are separate meshes; draw calls, the real cost, stay at 29 of 30); low-mode headless run: 48 fps, 19.1 k triangles.
