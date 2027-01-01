# CoMMA visual (31 Dec 2026)

The scripts behind `docs/comma/`, the interactive picture of the CoMMA database (https://comma.inria.fr, data CC BY 4.0).

1. `hop.py 24 30` reads only the catalogue fields of each record of `comma-project/comma-jsonl` (27 GB) with range requests: it jumps most
   of the way over each text and looks for the start of the next record. Writes `meta/*.json`.
2. `gaps.py` recovers the short records that a jump passed over. The files hold 5,000 records each and the last one 2,763, 32,763 in all; it stops when they are all there. Writes `meta_extra.json`. 32,743 of the 32,763 were recovered; the page says so.
3. `pack.py <docs/comma>` writes `books.js` (dates, language, town, words) and `names.js` (shelfmarks and links).

The 21 finds in `docs/comma/finds.js` come from `research/comma_pilot_2026-12-28/`. Languages are CoMMA's own classes ("Truly" and "Massively" Latin
together, and so on). A manuscript with a date range stands at the middle of it. Towns are placed roughly and pushed apart so that the circles do not overlap.

## Page images (31 Dec 2026)

`docs/comma/img/` holds crops for 11 finds; 9 more use crops already in `docs/`. Avranches 229 has none: only ff. 17, 24 and 118 are online and the
coded notes come later. IRHT images are CC BY-NC 3.0, St John's College 17 is CC BY-NC 4.0, Munich is public domain, the rest are Gallica. Pages: Latin 8318 f. 13v,
Valenciennes 59 f. 181v, Latin 17868 f. 17r, Boulogne 189 f. 120r, Latin 12711 view 162, Phill. 1689 f. 94r, St John's 17 f. 5v, Français 571 f. 122r,
Clm 14499 f. 1r, Latin 7161 f. 88v, Latin 1306 f. 319r.

What the images added to `research/comma_pilot_2026-12-28/finds.json`, which was written from machine text for these:

- **Latin 1306**: `kphbnfs df sbnctp lbxrfnckp` = *Iohanes de Sancto Laurencio*. The clear colophon above it names the same scribe. No longer "probable". A web search found no mention of the cipher; the printed catalogues were not checked.
- **Valenciennes 59**: `qxk lfgks prb prp scrkptprf xt mfrfbs hbbfrf dm prptfctprfm`, the reading Mangeart printed.
- **Phill. 1689**: `sprtfs ut ppssknt cokrf ukr 7 f:m:nb`; *vir et femina* is in the cipher on the page.
- **Boulogne 189**: `undfr ... clxdxm` = *under ... cludum*, over *subfragosis rupibus* (Prudentius).

## Second version: 3D, the Ark and the only copies (31 Dec 2026)

- `gl.js` draws the lights in 3D (WebGL2, HDR, bloom). `ink.py` and `works_ink.py` turn page crops into 20,000 points each (`docs/comma/ink/`).
- **The Ark.** `ark.js` writes `docs/comma/ark.js` from `research/comma_ark_covenant/app/lib`. The 81 passages of the noisy Rome group were read one by one; an
  independent check then moved six entries: Rome 34, second Ark 39, Messiah 30 (four of its books never mention the Messiah). The Rome count is a minimum: the claim
  also stands in books outside the group (e.g. Français 155, 159, 160; Latin 13959, 6489, 14278).
- **The only copies.** `solo.js` writes `docs/comma/solo.js` from `stage2/runs.jsonl` of `research/comma_lost_texts_2026-12-28` (branch `comma-lost-texts`, not on main).
  2,043 of its 2,044 manuscripts have a light (Clm 608 has two records with one name). The cards were checked against the sources by a second reader.
  One lead of that search is left off the page on purpose, because a specialist is considering it.
- New images: Arras 184, Charleville 171, Assemblée nationale 3 and Cambrai 930 are CC BY-NC 3.0 (IRHT); Clm 14159 is public domain (view 8); the other Ark crops are Gallica. Troyes 862 is view 171 (f. 88r), Latin 2627 view 11 (f. 3r).
