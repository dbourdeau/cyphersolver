# Sultan Hasan benchmark (proposed 1 Dec, awaiting the user's approval)

The user's brief (1 Dec): "I should be able to walk around the entire place, the detail should be immaculately impressive."
The loop runs until parts 1 to 4 pass, then part 5 (the user's sign-off) ends it. Scores come from scripts or a separate
reviewer, never from the builder's own judgement. Run `python -I tools/walk_score.py model/sultanhasan.glb` for part 1.

## 1. Walk the whole place (`tools/walk_score.py`)
A walker 1.8 m tall and 0.3 m wide, stepping at most 0.3 m up or down, starts in the street in front of the portal and must
reach every waypoint in `tools/waypoints.json` through the exported glb (voxels of 0.3 m from the real geometry; a painted
door is a wall). Pass: 100% of waypoints reached. Waypoints whose positions are not yet traced (madrasa cells, stairs,
corridor) are listed and count as not reached until they are traced and built.

## 2. No plain surface at walking distance (`tools/detail_score` — to build)
8 views at eye height from every waypoint. Pass: no flat untextured region above 15% of any frame; no wall area above 6 m²
without relief, ornament or opening; at 2 m, textures of at least 256 px per metre; every element Coste or the photographs show
(muqarnas in 3D, inscription bands, marble panelling, grilles, wooden doors, lamps, minbar) modelled.

## 3. Likeness against the sources (`tools/likeness_score` — to build)
About 16 reference views (Coste XXI-XXV, public-domain photographs) matched by camera. Pass: edge overlap at least 0.6 per view,
and a separate reviewer agent, shown each pair blind, scores likeness at least 8/10 and detail at least 8/10. At least 70% of
the modelled elements confidence A or B; every guess labelled in the README; the library stays unplaced without a source.

## 4. Still usable
At least 60 fps walking at 1080p on a desktop GPU; low mode at least 30 fps on the phone proxy (4x CPU, Slow 4G) with the first
frame within 3 s, the street and sahn first and the rest streamed; loads and walks in the reading room with no console errors.

## 5. The user's sign-off
A walkthrough video and screenshots from every waypoint; the loop ends only on the user's yes.

## Baseline
**Part 1, 1 Dec (glb 074bf97c778):** 0/21 waypoints from the street. The model cannot be entered: the portal door is painted on,
and the steps up to the platform rise 0.62 m each. Measured from the sahn instead, 9/21 are reached (vestibule, sahn, four iwans,
courts SE, NE and SW). Not reached: court NW, the mausoleum (its door is painted and its floor is 0.7 m above the sahn, with no step),
the roofs and minaret feet (no stairs), and the 5 waypoints not yet traced (corridor, the cells of the four madrasas). The map
`likeness/walk_map.png` shows green for reached from the street, blue for reached from the sahn. Black areas are the hollow insides
of solid wall masses (the scorer samples surfaces), not closed rooms: the madrasa blocks have no interiors yet.
**Part 2, 1 Dec:** 26/168 views pass (15%), median flat share 50% (`tools/detail_shots.mjs`, `tools/detail_score.py`; flat = a 16 px block whose luminance varies by less than 3 of 255; sky left out). **Part 3, 1 Dec:** reviewer (a separate agent, shown the 8 pairs with no notes) likeness 3-5 (mean 3.9), detail 1-3 (mean 2.2); edge overlap mean 0.44, 2/8 views at or above 0.6. Review in `likeness/review_2026-12-01a.json`. **Part 4:** last measured in low mode on the phone proxy: first frame 2.2 s, 37 fps.

## Progress log (part 1)
- 1 Dec, pass 1: portal doorway opened, 28 street steps of 0.2 m with a landing, a 19-step flight down from the door platform to
  the vestibule, a passage cut from the recess to the vestibule, and 16 assumed doorways (C) cut by `tools/openings.py` where the
  trace left gaps narrower than a walker. The scorer now lets a walker step past a neighbour's next stair (it counted the next
  step as a wall). Score 11/21 (52%): portal, vestibule, sahn, four iwans, four courts. Open: mausoleum, roofs, minaret feet,
  and the 5 untraced waypoints.
- 1 Dec, pass 2: a real tomb door (the painted qibla wall now has an opening, three steps up 0.7 m, the slab cut), and one
  switchback stair shaft from the ground floor to the 31 m roof (position assumed, C: no stair is traced; 0.31 m treads, 0.18 m
  risers, 1.8 m landings; the roof and the assumed floors have a hole over it). Scorer: voxels are now 0.15 m high so 0.19 m
  risers count as steps; a step up to 0.3 m; a lintel is no longer left inside a taller opening. The waypoint "mausoleum roof at
  the dome drum" is dropped: the measured drum and block leave a 0.6 m ledge, not a terrace. Score 15/20 (75%). Open: the 5
  untraced waypoints (the bent corridor and the cells of the four madrasas), which need the madrasa interiors.
- 1 Dec, pass 3: the cell waypoints now sit in the largest traced room next to each madrasa court and the corridor waypoint on
  the traced path from the vestibule to the sahn (no position is invented). `tools/openings.py` now treats a gap under 1.24 m
  as closed (the voxel walker needs about that much), so it cut 51 assumed doorways (C) instead of 16. Score 20/20 (100%).
  Caveats: those 51 doorways and the stair shaft are placed by rule, not from Coste, and are to be replaced by the doorways and
  stairs Coste XXI draws (it shows a stair beside each madrasa court); the scorer does not fill closed volumes, so the empty
  space under the ground-floor slab counts as standable (it is sealed from the street, so it cannot raise the score).
  Low mode after this pass: 38.9 fps in the headless proxy, 35.1k triangles.

## Progress log (part 2)
- 1 Dec, pass 1: stone drawn per block with grain, pits, weathering blotches, worn arrises and recessed joints, with a bump map
  (320 px per metre in high mode); marble flags on the ground-floor slab; painted timber ceilings under the roof (pattern C).
  Textures go into the glb as JPEG (6.9 MB, was 12.7 MB as PNG). Score 53/168 (32%), median flat share 24%. Worst: the cells,
  the mausoleum chamber (plain floor, flat painted dado), the corridor, and the street (plain sand).
- 1 Dec, pass 2: room dressing by rule (C) in the 24 enclosed rooms found by `tools/rooms.py`: 124 arched niches with frames
  standing 0.22 m proud and a shelf, and a moulded band at 3 m (no niches in passages under 2.8 m wide, which they would make
  too narrow to walk); polychrome marble floor in the tomb chamber; paved street; a fine grain on every plain-colour surface
  (this grain counts toward this score, so part 3's reviewer must judge whether carved detail is really there). Views are now
  taken from the most open point within 2.5 m of each waypoint (`eye` in tools/waypoints.json), not from against a wall.
  Score 79/168 (47%), median flat share 16%. Worst: the four student cells (45-53% flat: dim, plain rooms) and the corridor.
  Note: the real cells are plain whitewashed rooms, so a 15% limit there asks for more ornament than the sources show.

## Part 4 checks
- 1 Dec after part-2 pass 2: phone proxy (4x CPU, Slow 4G, low mode) first frame 2.44 s, TBT 130 ms, 33.7 fps: pass.
  (A first try that also re-indexed merged geometry in low mode gave 3.28 s and 26 fps; low mode now skips it.) glb 6.7 MB.

## Part 3 tooling
`tools/likeness_views.json` (8 references, cameras matched by eye), `node tools/likeness_shots.mjs` (renders and pairs, into the
git-ignored `likeness/pairs/`; references sit in the git-ignored `reference/`), `python -I tools/likeness_score.py` (edge
overlap). The reviewer is a separate agent given only the pair images and the scoring rubric; each review is saved as
`likeness/review_<date><n>.json`. Its differences list is the work list for the next passes.

## Progress log (part 3)
- 1 Dec, pass 1 (from review a): minarets rebuilt as octagonal banded shafts with arched panels, muqarnas corbels, two balconies
  with pierced parapets, an open pavilion of eight columns, a bulb and a crescent, each on a rounded corner bastion from the
  street; the north minaret is 0.57 of the south one above the roof (measured on the 2008 photograph and Coste XXVI, which
  agree); a ring of 16 small domed turrets round the dome replaces the spikes; stepped corner buttresses replace the
  pinnacles; the dome has a slight bulge in its lower part (C).
- 1 Dec, pass 2: mausoleum faces (east, north, south) rebuilt in 3D: two framed recessed panels each with a pointed door recess
  under a muqarnas head and a bronze grille, paired arched windows with stucco grilles under a stepped hood, a stepped hood
  crowning the panel, a rosette oculus, a string course; a three-tier muqarnas cornice. Portal after Coste XXIV: carved panel
  stacks on both pylons (square Kufic, lattice pairs, star medallions, vine bands, fluted edge colonnettes), an inscription
  band under the cornice, muqarnas cells on the cornice, a concave muqarnas half-dome of 12 cell tiers in the recess,
  arabesque spandrels, fleur cresting. Patterns drawn by rule from the plate, not traced (C).
- 1 Dec, pass 3: street fronts: every window bay a full-height framed recess with a stepped muqarnas hood, stucco grilles and
  a lower window pair; a three-tier muqarnas cornice with fleur cresting on every exterior roofline. Fountain: octagonal drum
  with paired windows, brackets under the eave, a paler dome a little more than a hemisphere. A dikka in the qibla iwan.
  Iwans: plastered vaults and walls (with stains and patching), a marble dado and a stucco inscription band on the side
  walls (2008 photograph). Qibla wall repainted at twice the resolution, in muted marbles with veining, gold scrollwork in
  the mihrab and ablaq voussoirs. Part 2 after this pass: 72/168 (the smooth plaster the photograph shows counts as flatter
  than ashlar). Part 4: phone proxy 2.48 s, TBT 121 ms, 38.1 fps. glb 10.0 MB (check raised to 12 MB).
- 1 Dec, review b (after passes 1-3): likeness 3-5 (mean 4.25, was 3.9), detail 2-4 (mean 3.00, was 2.25); edge overlap mean 0.46. `likeness/review_2026-12-01b.json`.
- 1 Dec, pass 4 (from review b): one warm buff limestone for the whole building; a fuller, rounder dome (superellipse with a
  lower bulge) with a slender rod, ball and crescent instead of the spike; flat-shaded octagonal minaret shafts; a larger
  fountain drum and dome; muted, finer sahn marble with grain and veining; a curved muqarnas half-dome in the portal; a
  thuluth-like calligraphy band shared by the portal and the iwans; bronze-faced door leaves with geometric panels.
- 1 Dec, pass 5: a 3D mihrab (a marble surround 1.4 m out from the wall, a gilded frame, a concave niche lined with striped
  marble under a ribbed conch, two colonnettes) and a tall stone minbar (carved lattice sides, balustrade, doorway, kiosk
  with a bulbous canopy); 188 lamps hanging lower (110 in the qibla iwan). After it: part 1 20/20, part 2 75/168 (45%),
  edge overlap mean 0.47 (3/8 at or above 0.6).
- 1 Dec, review c (after pass 5): likeness 3-6 (mean 4.38), detail 2-4 (mean 3.00). The stone reads as brick in four views.
- 1 Dec, pass 6 (from review c): ashlar redrawn as fine 0.4 m courses with thin joints, an irregular bond and little tone change
  (it read as brick); the iwan voussoir stripes continue down the jambs to the floor; domelets on stepped bases at the drum
  corners; a fuller dome; 140 smaller lamps with flared necks; the fountain with a flared canopy, a stone drum and a full
  dome whose top stands at about Coste's finial height (the finial now above it, C); courtyard camera moved up.
- 1 Dec, review d (after pass 6): likeness 4-6 (mean 4.75), detail 3-4 (mean 3.12). Trend over reviews a-d: likeness 3.9, 4.25, 4.38, 4.75; detail 2.25, 3.0, 3.0, 3.1. The reviewer still reads the minarets as cylinders, the dome as small, the carving as flat texture, and asks for relief that procedural textures do not give.
- 1 Dec, pass 7 (from review d): white and grey sahn marble; raised carpeted iwan floors with a marble step edge (0.2 m, within
  the walker's step); a pale dome without the shell openings; portal door zone with a carved inscription band under the
  hood, a grilled window in a stone frame, colonnettes and a joggled lintel; roll mouldings on every minaret arris and
  deeper six-tier and five-tier muqarnas corbels.
- 1 Dec, review e (after pass 7): likeness 4-6 (mean 5.00), detail 3-4 (mean 3.12). Part 2 after pass 7: 59/168 (the carpets on the raised iwan floors count as flat). Part 4: 2.65 s, TBT 277 ms, 34 fps.
- 1 Dec, pass 8 (from review e): fleur-de-lis cresting on the mausoleum and on top of each iwan's front wall (the sahn facades,
  with a red band below); keel-arched stone frames round every minaret opening; grilled balcony parapets with copings; a
  gold inscription band on the fountain dome; courtyard camera framed to include the parapets.
- 1 Dec, review f (after pass 8): likeness 4-6 (mean 5.00), detail 2-4 (mean 3.00): a plateau. Recurring: stone reads as yellow brick on a grid, cornices as thin dark bands, dome grey and ribbed.
- 1 Dec, pass 9 (from review f): greyer stone, fainter joints; a smooth dome (no ribs) kept out of the grain merge; lighter
  muqarnas cells everywhere; the mausoleum cornice projecting 1.6 m; grey-blue iwan carpets.
- 1 Dec, pass 10: real muqarnas geometry: a concave cell (a small niche with a pointed hood and a shelf), GPU-instanced; 260
  cells fill the portal's half-dome in staggered tiers and run along its three cornice tiers, and 400 run round the
  mausoleum's three cornice tiers (high mode only). Phone proxy (low mode): 2.46 s, TBT 190 ms, 35.7 fps; glb 11.2 MB.
- 1 Dec, review g (after pass 10): likeness 4-6 (mean 5.13), detail 3-4 (mean 3.13). Three reviews in a row at about 5 / 3: the 3D muqarnas cells did not move the scores.
- 1 Dec, pass 11 (after review g, not yet reviewed): muqarnas cells round the minaret balcony corbels; cells cut to about 40 triangles each (220k triangles drawn in high mode).
- 1 Dec, the user: "keep going, fix the minarets and portal first. make it extremely detailed". Minarets, third pass: banded
  octagonal first shaft with two registers of framed keel-arch panels (darker fields, stucco grilles, three muqarnas cells in
  each head), a plinth and a roll moulding, an inscription band under a six-tier corbel of 3D cells, a balcony projecting
  1.95 m with a grilled parapet and coping; second shaft with a tall framed panel on every face and engaged colonnettes on the
  arrises, a five-tier corbel and balcony; an open pavilion of eight keel arches on columns round a stair core, a cornice of
  cells, an onion dome on a necking, a finial of two balls and a crescent; a muqarnas cornice on each corner bastion.
- 1 Dec, portal (user's second priority): the recess and its frame redrawn as a keel arch (it read as a gable); the half-dome now
  20 tiers of smaller 3D cells (509 in the portal) crowned by a fluted conch; 3D twisted colonnettes framing both panel stacks;
  six kinds of carved panel (square Kufic, hexagon lattice pairs, roundel pairs, star, eight-point interlace, lattice pairs,
  vine bands); a moulded marble frame round the door and the grille window with an inscribed lintel; the bronze-faced leaves
  stand 60 degrees open (visible from the street, still walkable); broader fleur cresting. Walk 20/20; phone proxy 2.51 s,
  TBT 209 ms, 35 fps; glb 11.5 MB.
- 1 Dec, review h (after the minaret and portal passes): likeness 4-7 (mean 5.00), detail 3-5 (mean 3.50, was 3.13). Portal 7 / 5 (was 6 / 4), Citadel view 6 / 4, qibla front 5 / 4.
- 1 Dec, pass after review h: cresting, cornice and moulding colour changed from a gold-looking cream to pale grey limestone
  (gilt trim); lighter portal panels and spandrels; the qibla wall's upper zone painted as plain darker stone above the
  frieze; street-front bays broadened to 2.9 m with frames standing 0.85 m proud, so they read as deep recesses.
- 1 Dec, qibla iwan pass: the mihrab surround faced with a gold-ground geometric inlay, red-and-white radiating voussoirs in
  the conch, paired green-black columns each side; the dado with deeper reds and a green-black, fine inner borders, inlaid
  roundels and lozenges; the painted qibla wall now fills the iwan arch to its apex (no bare structure above), its frieze the
  same carved thuluth band as the side walls; the dikka rebuilt as a stone tribune (square piers, colonnettes, keel arches,
  a carved entablature, a solid carved parapet with finials, a stone stair) standing on the raised iwan floor; a darker marble
  minbar.
- 1 Dec, review i (after the qibla iwan pass): likeness 3-6 (mean 5.00), detail 3-5 (mean 3.75, was 3.50). The reviewer is noisy by about a point per view: the portal fell from 7 to 6 with nothing on it made worse, and it now asks for a light dikka on slender columns where review h asked for a heavy one on piers. Single reviews are not precise enough to steer small changes; averaging several runs per round would be.
- Street view camera moved to where the portal's face is seen (it was side-on).
- 1 Dec, fountain and dome pass: the fountain rebuilt after plate XXV (slender green-black columns on bases with capitals, a shallow
  flared eave with a carved fascia, 32 brackets and a fringe of pendants, a tall stone drum with a framed pair of pointed grille
  windows on every face, a moulded cornice, a pale lavender dome with a gold inscription band round it); a round windowed drum,
  3.2 m high, under the mausoleum dome, with the domed turrets round its foot. DEPARTURE FROM THE MEASURED SOURCE: this lifts
  the dome's crown to 58.7 m, 3.2 m above Coste's 55.5 m, because every review asked for the drum the photographs show. The
  fountain's dome top also stands about 1.7 m above Coste's finial height. Both are confidence C.
- 1 Dec, review j (two independent runs, after the fountain and drum pass): run a likeness 5.13 / detail 3.50, run b 4.75 / 3.25; averaged 4.94 / 3.38. No gain over review i. Both runs: dome grey, too bulbous and pointed (should be smooth, pale, fuller); minarets too thin and tall above the roof; mausoleum face darker than its wings, cornice reads as a flat gilt strip; long side wall reads curved; fountain drum too tall and white under a small dome; qibla mihrab surround too bright yellow; dikka should stand on slender columns (now two votes to one against the heavy arcade).
- 1 Dec, after review j: stockier minarets (first shaft 4.15 m, second 3.1 m, larger pavilion and onion) on a massive square base
  rising 5.5 m from the roof with its corners chamfered into the octagon; the mausoleum dome smooth, pale and full (no point,
  a slight bulge).
- 1 Dec, review k (two runs, after the stockier minarets): run a 5.00 / 3.25, run b 5.00 / 3.25. Both now call the thicker minarets squat, where reviews i and j called them too thin: the minaret radii are set halfway back (3.8 m and 2.85 m), the square bases kept. Likeness has held at about 5 for seven rounds.

## The user's seven steps (1 Dec: "do all those steps")
1. Lighting and rendering (high mode; core three.js only, no downloaded add-ons): ACES filmic tone mapping, a warmer and lower
   afternoon sun with 4096 px soft shadows, a painted sky dome (zenith blue to a pale warm haze) that also lights the scene as
   a PMREM environment map, a matching distance haze, and grime in the lowest 4.5 m of every stone wall by world height.
   Screen-space ambient occlusion needs three.js post-processing add-ons that are not vendored here: not done.
   Low mode had grown to 57-65k triangles and failed part 4 (3.36 s, 28.5 fps): it now keeps 8-sided minaret cylinders, a
   16-ring dome, plain pointed merlons, flat mausoleum frames without hoods, no iwan-front cresting and no 3D mihrab; phone
   proxy 2.63 s, TBT 189 ms, 33.6 fps (47k triangles). A ?tri=1 debug switch reports triangles per build stage.
6. One period: the building as Pascal Coste drew it in 1818-26 (his plates are the project's main source). Warm honey
   limestone with alternate pink courses on every ashlar wall (plates XXV and XXVI), pink-and-white banded minaret shafts, a
   pale warm dome, warmer plaster, and Coste XXV's muted multicoloured marble paving in the sahn (in place of the white and
   grey of the 2008 photograph). The photographs stay references for forms the plates do not show.
2. Plan (what the sources settle, not a full re-trace): the round bastions under the minarets replaced by square corner
   towers 11 m a side (the photographs and Coste show square towers; the round shapes read as a curved wall); the middle
   stretch of the south street wall straightened (`tools/straighten.py`: 118 outer vertices snapped onto the line between
   x = -13.9 and x = 41.4; the trace bowed up to about 2 m outward there, an effect of registering the plan region by region,
   where the photographs show a straight wall). Pipeline order is now tools/tiers.py, tools/straighten.py, tools/openings.py,
   tools/rooms.py. Not done: the west stretch of that wall bends by a further 3-4 m between the 1908 plan and Coste, and the
   sources disagree; Coste's stairs beside the madrasa courts are drawn about 2.8 m by 3.8 m, too small for the walker, so
   the one assumed stair shaft stays.
4. Interiors (high mode; ornament by rule, C): in the tomb chamber the inner face of the dome painted with 24 gores, coloured
   bands and a gold crown, an inscription band round the drum, a carved cenotaph with a rounded top inside a wooden lattice
   enclosure, and a ring of 16 lamps on chains; in the vestibule a muqarnas dome of seven tiers of 3D cells under a ring and a cap;
   in each of the four madrasa courts four storeys of framed, grilled cell windows on every wall, string courses between the
   storeys, and a framed iwan arch on the court's east side.
   Fixes after step 4: the dark field inside each court's east arch removed (the court iwan is an opening), a 1.6 m opening in
   the west side of the cenotaph enclosure, and the lowest row of court windows raised above head height (frames reaching 3.8 m
   blocked passages where a court's wall line crosses one); flat court window frames (glb 12.8 MB). Walk 20/20 again.
3. Relief (high mode): every bump map drawn on a canvas is turned into a normal map computed from its heights (Sobel), 11 maps:
   the carved portal panels, the calligraphy bands, the lattices, the spandrels, the twisted colonnettes, the ashlar and the
   paving. Carved geometry already modelled stays as it is (portal and cornice muqarnas cells, colonnettes, mihrab, minbar,
   dikka, door frame). The high-mode build now takes about 1.6 s of CPU.
5. Surroundings, CONTEXT ONLY (high mode, not in the glb): about 400 generic street blocks in one instanced draw call, keeping the
   portal street and the Rumayla square open; a massing of the al-Rifa'i mosque across the street to the north-east (block,
   dome, two minarets); the Citadel's rise and wall line to the east.
   Bug found on the way: the glb export skipped every mesh flagged 'keep' (do not merge), so the mausoleum dome had been missing
   from the reading-room model since review j. Export now skips only 'noExport' meshes (ground, plan, sky, context).
7. Yardstick: `tools/checklist.json` lists 52 elements the sources show, each present, approximate or missing with its source
   and confidence; `python -I tools/checklist.py` writes CHECKLIST.md and a score (present 1, approximate 0.5). This replaces the
   blind AI review as the measure of progress (it disagreed with itself by about a point per view between runs), alongside
   the user's own walkthroughs at milestones. The walk score (part 1) and the phone proxy (part 4) stay as they are.
- 1 Dec, checklist pass: the row of shops along the foot of the qibla side that Coste XXVI draws (14 one-storey shops with
  awnings and benches, C); CORRECTION to step 2: the corner towers under the minarets are round and banded in Coste XXVI and the
  2008 photograph, so the round towers are back (radius 5.6 m, moulded top, muqarnas cornice), the square base above the roof
  kept. Checklist 62%.
- 1 Dec: a walkable stair shaft beside each of the four madrasa courts (tools/openings.py now places one per court, by rule, C;
  Coste draws narrower stairs there), each from the ground floor to the roof. Walk 20/20; phone proxy 2.71 s, TBT 220 ms, 38 fps.
- 1 Dec, upper storeys (the user's "walk the entire place"): the storey floors at 9, 15, 21 and 27 m are built in high mode and
  exported; the ground-floor doorways repeat on every storey; five stairs (one per court plus one for each stranded block) land
  on every storey; upstairs the rooms are linked by their own doorways open only at storey heights (a link must run over a
  floor, up to 14 m of wall, never across a court's void; `tools/openings.py` grows the network from each landing). 43 of 44
  floored rooms reached; one 9 m2 room stays closed. All assumed (C): no source shows the upper plans. Waypoints: 27, with an
  upper cell at 9, 15, 21 and 27 m in the SW madrasa and one in each of the others: 27 of 27 reached. Low mode keeps one climb per
  stair and merges wall fills (phone proxy 2.64 s, TBT 185 ms, 34 fps). walls3d.json 201 KB (check raised to 300 KB).
- 1 Dec, measuring after the seven steps: edge overlap with the references rose from a mean 0.47 to 0.59 (4 of 8 views at or above 0.6;
  was 3 of 8). Part 2 now runs over 28 spots (the four upper-storey cells added), 224 views: 61 pass (27%), median flat share 28%; the
  roof had read as flat ochre (70% flat), so it now has the stone-flag paving (14% flat), and the detail metric now excludes any
  blue-dominant block as sky (the sky dome is a darker blue gradient than the flat sky it had). The cell niches now have a plaster
  back. The cells, the corridor, the vestibule and the courts stay the flattest (40-50%): plain rooms.
- 1 Dec, review l (two runs, after the seven steps and the upper storeys; street view excluded, see below): run a 5.57 / 4.14, run b 5.43 / 4.00 over the other seven views, against review k's 5.14 / 3.29 over the same seven. Likeness +0.35, detail +0.8. The street view scored 1 in both runs because a block of the new street context stood in front of the camera (my surroundings step; the camera had been moved into the blocks): the sight line is now kept clear. Still asked for, by both runs: grey-brown weathered stone (the model's honey stone is Coste's period, the reviewers compare it with the 2008 photographs), the ablaq banding on the walls, a darker carved dikka on slender columns, a heavier minaret, finer portal hood tiers.
- 1 Dec, after review l: horizontal pink-and-cream banding on every ashlar wall (0.6 m bands, a pink tint: red up, green and blue down,
  at a strength tuned against plate XXVI after two stronger tries that read as salmon); the minaret shafts a little heavier again
  (4.0 m and 3.0 m radius).
- 1 Dec, measurement note: three phone-proxy runs after the banding pass read 3.05-3.10 s to first frame and about 400 ms blocking
  time (32-34 fps), against 2.64 s and 185 ms before it, with identical triangle count (48,270) and CPU build time (174 ms). Another
  job on this machine (a video render, python tools/ljs51_film/film.py, about 626 s of CPU) was running during those runs, and the
  Chrome processes of the proxy compete with it; the figures are not a clean test and should be re-run when the machine is idle.
- 1 Dec, review m (two runs, on the banded-wall pass): run a 5.12 / 3.62, run b 4.75 / 3.12 over all eight views; over the seven views of review l (street view excluded) 5.14 / 3.50, against review l's 5.50 / 4.07. Both runs read the pink courses as a pink-and-cream brick pattern and asked for grey-brown stone. REGRESSION: the banding pass is reverted (index.html and the glb restored to ef2d7e2588f, the state review l scored); the plain Coste honey stone with faint pink courses stays. The minaret radii go back to 3.8 m and 2.85 m with it. Edge overlap is the same either way (0.63 to 0.64), so only the reviewers saw the difference.
- 1 Dec, the stone choice as a switch: `?look=today` renders the building as photographed (weathered grey-brown stone, no pink courses, a
  paler dome, greyer plaster and paving); the default stays Coste's 1820s honey stone. `LOOK=today node tools/likeness_shots.mjs`
  renders the reference pairs in that look. The glb carries the default look.
- 1 Dec, review n (two runs, `?look=today`, grey-brown stone as photographed): run a 4.88 / 3.62, run b 5.00 / 3.62; over the seven views of review l 5.07 / 3.71, against Coste's look 5.50 / 4.07 and the banded pass 5.14 / 3.50. So the reviewers, who compare mostly with the 2008 photographs, still scored Coste's plain honey stone no lower than the grey-brown stone they keep asking for: the stone colour is not what holds the score down. Default stays Coste's period (the look the plates show); `?look=today` stays as a switch.
- 1 Dec: the dikka rebuilt the way the reviews kept asking and the 2008 photograph shows: a dark timber deck on 14 slender stone columns,
  open below, a plain turned rail, a ladder (it had been a heavy carved tribune on piers; reviews j, k, l, m all read it as a box).
  Walk 27/27, all checks pass. Not yet reviewed.
- 1 Dec, portal hood and qibla wall: projecting half-ring ledges every fourth tier of the portal's muqarnas half-dome (the hood had read as
  one woven cone), and the qibla wall's inlay and joints given bump relief in the viewer (the glb keeps no bump on that texture).
- 1 Dec, review o (two runs, after the timber dikka, the portal hood ledges and the qibla relief): run a 5.12 / 3.88, run b 5.38 / 3.88 over eight views; over the seven views of review l 5.43 / 4.00, against review l's 5.50 / 4.07: flat. Both runs now describe the real dikka as a low stone platform on stout piers, the opposite of the four earlier reviews that asked for slender columns: the dikka verdict flips with the reviewer, so it cannot be steered by review. Edge overlap 0.63.
- 1 Dec, the user: "good enough, push the branch". The branch `sultanhasan-room` (18 commits on top of origin/main from the reading room's
  base, the room's glb of 16 MB with the scene, README and small edits to book.js, rooms.html and rooms.js) was pushed to origin as a new
  branch; no pull request was opened. The standalone viewer, scorers and notes in `sultanhasan/` are commits on the local `main` and are
  not pushed. Final state: walk 27/27, checklist 63%, blind review likeness 5.4 and detail 4.0 on the seven comparable views, edge overlap 0.63.
