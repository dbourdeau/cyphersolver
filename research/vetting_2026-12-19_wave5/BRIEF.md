# Brief: fifth vetting wave, 19 Dec 2026 (two agents)

The general rules are those of `research/vetting_2026-12-19_wave4/BRIEF.md` (top section): read it first, and use
date "2026-12-19", by "dbourdeau with Claude (wave 5 vetting)". Images to the scratchpad folder `wave5`. Each lead's
`vet.py --show` gives what was tried; do not repeat a failed route, try the one named here. Prior-art text specific
to each lead. Check with `vet.py --check <file>` until `result: pass`.

## Agent H (curl only) -> `vetting_H.json`, `log_H.md`

Hosts that answered on 19 Dec after failing before:
- 6119 (OeNB fragment; `iiif.onb.ac.at` now 200: find the manifest from the ÖNB record id, see `research/` notes on the
  ÖNB IIIF REPO route), 2887 (Orient-Digital `orient-digital.staatsbibliothek-berlin.de` now answers),
  2958 (DARA Alcort D/0004; `dara.aragon.es` answers: find the image URLs inside the viewer HTML),
  2217 and 1553 (BNCF Teca by curl, `research/sweep_2026-12-18_internetculturale/teca_get.py`; for the edition
  Lettere di Lorenzo de' Medici, check archive.org and the Florence-printed volumes' indexes for the letter's date),
  3644 (USC IIIF host for the Laurens letter; Papers of Henry Laurens vol. 15 via archive.org full text).

## Agent I (Claude in Chrome) -> `vetting_I.json`, `log_I.md`, `rows_I.json`

One tab of your own; never click a CAPTCHA, checkbox or "verify" button (wait out automatic checks only).
- 2219, 2220, 2221, 2222: Teleki Mihály levelezése (Gergely, 1905-26): try HathiTrust full view in Chrome
  (catalog.hathitrust.org "Teleki Mihály levelezése"), Hungaricana / MEK / REAL-EOD / Google Books in Chrome. Find
  whether the edition prints the cipher or a decipherment at the cited pages; the ciphertext itself may only be in
  the edition (then seen.kind "facsimile" or "transcription" with the page).
- 3644: Papers of Henry Laurens vol. 15 at the item (HathiTrust or Google Books in Chrome), then the USC image.
- 1441: Elias Mann's diary at Harvard: page through all digitised spreads to find the coded name.
- Pisa, lead 11323: HathiTrust full-text search in Chrome for the 1940 Bollettino storico pisano article on the
  Anziani's letters of 1494-95 (and OPAC SBN). If found, say whether it prints the envoys' cipher letters of 1495 and
  any decipherment, and update the fol. 80 and fol. 249 rows of `research/vetting_2026-12-18_wave3/rows_C.json`
  into `rows_I.json` (blocks complete), or leave them unvetted with what is missing.
