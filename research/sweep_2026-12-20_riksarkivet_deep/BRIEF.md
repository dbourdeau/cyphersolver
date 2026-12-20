# Riksarkivet deep paging (20 Dec 2026)

Strategy: `research/strategy_2026-12-20_deep_paging/STRATEGY.md`. Cipher clusters by volume, so page volumes in full
where cipher is already known.

**Route:** the one in `research/sweep_2026-11_riksarkivet_west/README.md` and `rik_common.py`. Use lbiiif with
`Referer: https://sok.riksarkivet.se/`, about one request a second, by curl or Python. No Chrome. Images go to the
scratchpad (`rik_deep/`), never into the repo.

**Order:**
1. The 9 cipher volumes of the 6 Nov sample, paged in full. They are listed in `sweep_2026-11_riksarkivet_west/README.md`
   (Results) and `findings.md`:
   - Hollandica I/5/7 (R0003234)
   - Maroccana II/I (R0003632)
   - Muscovitica 3/b/602 (R0003225)
   - Muscovitica 1/36/82 (R0000814)
   - Gallica I/A/24/54 (R0003797)
   - Maroccana I/I (R0003619)
   - Hollandica I/26/301 (40006086)
   - Anglica I/26/214 (40006088)
2. The Riksarkivet volumes in `research/strategy_2026-12-20_deep_paging/volumes.json` (host `riksarkivet`, 42 volumes
   that each already hold a catalogue entry): Turcica, Skrivelser till Gustav II Adolf, the Skåne letters and others.
3. If budget remains: the rest of the Diplomatica volumes in `sweep_2026-11_riksarkivet_west/units.json`, in this
   order: Gallica, Muscovitica, Hollandica, Anglica, Italica, Danica.

**Method:**
- Make contact sheets at 600 px a tile (`rik_sheet3.py`) and view them all.
- Open each suspect at 1,200 px or more, and crop each cipher page at 2,400 px or more. Before calling a piece bare,
  look for an interlinear, marginal or underneath decipherment, and for a deciphered copy on the neighbouring images.
- One row per letter or dispatch, never per page or per volume.
- Before writing a row, check the volume and image against `catalogue.json` and `research/leads.json` (grep the
  reference code and the R-number), and run `research/known.py` on the correspondent.
- Cap: about 3,000 images. Stop a volume after 300 images with no cipher. Append to `log.md` as you go: volume, images
  paged, suspects and how each was ruled out, and the resume point.

**Output:** `candidates.json` in the row format of `sweep_2026-11_riksarkivet_west/candidates.json`, plus a `vetting`
block on each row. A row is `open` only if its cipher is bare, at least 12 cipher symbols long and seen at full size.
The block records:
- `searches`: at least 3 `{query, result}` with full-sentence results, covering DECODE, Tomokiyo, Lasry and the
  literature (the correspondent and the date).
- `prior_art`: a text of its own for each row.
- `key_in_volume` / `key_held` where they apply.
- `duplicates`.

Rows with a decipherment get `read` or `partly_read`. Pieces not shown to be cipher get no vetting block. See
`research/vet.py` for the block fields. Do not touch git, `leads.json`, `catalogue.json` or any file outside this folder.
