# Log, Agent H (curl only), 19 Dec 2026

Images in the scratchpad `wave5` folder. File: vetting_H.json (build_H.py).

Routes that worked
- OeNB: `api.onb.ac.at/iiif/presentation/v3/manifest/<hex id>` answers again; images from the manifest's image service
  (`/full/1600,/0/default.jpg`). `iiif.onb.ac.at` REPO needs a 7-digit DTL id, so it does not take hex viewer ids.
- DARA: item pages return a maintenance page, but the PDF host works: `opacaraimagenes.aragon.es/<aa>/<bb>/FHB_CD_ALCORT_D_<nnnn>.pdf`
  where aabb = first 4 hex chars of SHA-1 of the stem (no extension); verified on D_0041, D_0045, D_0040, used for D_0004.
- USC IIIF (`digital.tcl.sc.edu/iiif/2/amerrevsc:<n>/full/1800,/0/default.jpg`) works.
- BNCF Teca `teca_get.py` works for Ginori Conti (idr BNCF0003827870). internetculturale.it `jmms/magparser` answers by curl
  (page list, shelfmark, date) but its image store returns 404 placeholders; Teca idr for Autografi Palatini VI/62 unknown.

Blocked: Orient-Digital (security check page, not passed); archive.org lending copy of Lettere VI (no text); Google Books API (quota).

- 6119 open (bare grids, may not be a cipher). 2958 read (marginal decipherment pp. 2-3). 3644 open (vol. 15 not on archive.org).
- 2887, 2217, 1553 unvetted (reasons in the file).
