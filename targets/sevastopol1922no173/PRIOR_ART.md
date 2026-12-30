# Prior-Art Search: `sevastopol1922no173` (Catalogue `6961`, 7 February 1922)

**Dates checked:** 29 December 2026
**Result:** **Prior key and decipherment by the Cyphersolver maintainers' own hunt of 23 December 2026 (`wbh_x3`, replayed in `wbh_x4`), derived from the Polish Cipher Bureau's interlinear gloss on [CAW-WBH I.301.8.654/6 p. 117](https://web.archive.org/web/20200703135532id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_654_6.pdf#page=117).** This package claims no new break; it contributes only an independent blind double-pass copy, strict word count, two scan corrections, and target packaging.

---

## 1. Cyphersolver repository, catalogue, and research sweeps

- **Cyphersolver `upstream/main` (`6d4110ae16`, 29 December 2026):** Catalogue entry `6961` (*"Five-digit Soviet cipher radiogram no. 173 naming Sevastopol, 7 February 1922"*) remained marked open pending an independent check and target folder.
- **Maintainers' hunt of 23 December 2026 (`research/hunt_2026-12-23_wbh_x3` and `wbh_x4`):**
  - `wbh_x3` extracted 26 values from the Polish Cipher Bureau's interlinear gloss on `654/6` p. 117 (Sevastopol no. 503, 17 Feb 1922), supplied 7 values from context (`15=б, 18=н, 25=ж, 56=ш, 62=ы, 64=ь, 68=ю`), and recovered the 5-column parity-class shift vector `(0, -1, 1, 2, 4)` reading Catalogue `6961` (`sevastopol1922_pairs.txt`).
  - `wbh_x4` independently replayed the decipherment with a shuffled control (`-3.03` vs `-3.49` to `-3.53` across 4 shuffles) and flagged it for checking and packaging.

---

## 2. Archival and print search

- **CAW-WBH `I.301.8.654/6`:** Inspected native scans of p. 98 (Catalogue `6961`, carrying only a few incomplete pencil trial letters over the opening groups, no Bureau reading) and p. 117 (confirming all 26 ink gloss values). Searched 78,968 local CAW OCR and transcription files for shared five-figure groups: zero duplicate receptions of `6961` found.
- **External print and databases:** Checked `PRINT_INDEX.tsv` (0 matches), David Oranchak's SWET page (0 matches), and web searches for `"благополучно доставил американский миноносец"`, `"машина требует срочной переборки и ремонта" "Севастополь" 1922`, `"I.301.8.654" "173" "1922"`, and `"USS Overton" "DD-239" "Odessa" "1922"`. Naval histories confirm USS *Overton* (DD-239) served with the U.S. Black Sea Detachment from October 1920 to July 1922; no prior publication of Soviet radiogram no. 173 was found.
- **Unchecked offline sources:** RGAVMF (Russian State Naval Archive, St. Petersburg) and George Lasry's WWI Cipher Repository (not checked).
