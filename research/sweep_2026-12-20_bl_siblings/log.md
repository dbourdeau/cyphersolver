# BL sibling paging, 20 Dec 2026 (wave 3)

## Step 1: triage (done)
- Input: 220 BL-host rows of `research/strategy_2026-12-20_deep_paging/volumes.json`. They resolve to 160 distinct British
  Library shelfmarks (ranges such as Add MS 61137-61141 split into volumes; item-level rows folded into their volume;
  `vols_distinct.json`). About 15 of the 220 rows are not BL at all (Torino, Kansas, Bodleian Nalson, Longleat, St Petersburg,
  NAI, Fribourg, CSP/HMC printed refs): they are outside this brief and untouched.
- Route: `searcharchives.bl.uk/?q="<shelfmark>"&per_page=100`, browser User-Agent, 1 request a second (160 searches run
  twice: once for the viewer link, once for the "Digitised Content" facet). Scripts: `triage.py`, `triage2.py`. Results in `triage.json`.
- Control: `Cotton MS Caligula C II` shows a `bl.digirati.io/iiif/ark:/81055/vdc_100162985756.0x000001` viewer link and its
  manifest returns 200 (2.5 MB), so the detector and the route work.
- Digitised-content facet values on this catalogue: `No`, `Yes (available)`, `Yes (unavailable)`. The record page of an
  "unavailable" item gives `Digitised Content: http://access.bl.uk/item/viewer/ark:/81055/vdc_... (digital images currently
  unavailable)`.

## Result
- **158 of 160 shelfmarks: Digitised Content = No.** No manifest, no images. Probing the MDARK/LARK ark of an undigitised
  record at bl.digirati.io gives 403 (AccessDenied).
- **2 shelfmarks are digitised but their images are currently unavailable** (the interim catalogue after the BL cyber-attack):
  - Add MS 18981 (Royalist correspondence to Prince Rupert, 1643-1644; catalogue 8839, 8840, 8841; the target `rupert`
    already covers it). LARK ark:/81055/vdc_100176984506.0x000001; manifest 403.
  - Stowe MS 174 (Edmondes papers, 1613-1614; catalogue 8678). LARK ark:/81055/vdc_100163024543.0x000001; manifest 403.
  Retry both when the BL restores its image service (re-run `triage2.py` logic on those two shelfmarks).
- IOR/E/3/16 shows "Yes (available)" for one hit, but it is an Adam Matthew link (eastindiacompany.amdigital.co.uk,
  `BL_IOR_E_3_16`), a paid platform with no IIIF. Not pageable here.
- Volumes already covered by a target (NOTES mention): Add MS 32499 (wallis1653), Add MS 18981 (rupert), Add MS 78204 and
  78221 (eaton1649), Add MS 61574 (chateauneuf1691). No catalogue entry says a volume was paged in full.

## Step 2: paging
Nothing to page. 0 volumes and 0 images paged; 0 candidates (`candidates.json` is `[]`). No row has a verdict from this sweep.

## Resume point
Only if the BL restores images for Add MS 18981 / Stowe MS 174 (or a newer catalogue marks others "Yes (available)").
Then use the manifest route in memory note `bl-iiif-access` (full/400, contact sheets; 1024-px tiles for suspects).
A cheap re-check of the whole list: the facet query `q="Add MS"&f[url_non_blank_si][]=Yes (available)` pages through the
available Add MS volumes (100 a page); compare against `triage.json`.
