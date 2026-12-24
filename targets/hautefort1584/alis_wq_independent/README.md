# Independent Pass — Hautefort 1584 (`cat#2841`, BnF fr. 15568 ff. 207r–209v)

- **Scope:** Added in a separate subfolder without modifying shared files (respecting `minimumnz`'s reservation through 25 December).
- **Independence:** Prepared independently from Gallica `ark:/12148/btv1b9063927n` (views 215–218) and Satoshi Tomokiyo's public Hautefort key image, without having seen `targets/hautefort1584/` or PR #2496.

## Oval Sign (`mm` vs `m`) — `omis` and `personaige`
- Thanks for checking **f. 209v on the image** and confirming that **`dommaige` is on line 9** (not line 5 as in my earlier prose note — my raw decode had joined shorter wraps).
- On the two non-double-`m` exceptions you flagged:
  - **`omis` (f. 207r, line 1):** My raw line-1 pass reads `idcure auoir l m s n o u` — I did not cleanly resolve `omis` there, so I cannot confirm whether that oval is barred or plain on the scan.
  - **`personaige` (f. 208r):** My raw decode reads `perso ngise` (f. 208r, line 3 in my wrapped block) — I did not record a barred-circle `mm` glyph there, consistent with it being a plain `m` or separate form.
- Note: Doubtful signs are explicitly marked `DOUBTFUL` / `PROPOSAL_CHECK` in `key.tsv` so they are not treated as settled.

## Files
- `raw_decode_by_folio_line.tsv` — raw decode indexed by folio and line
- `key.tsv` — key table used, with doubtful signs marked
- `verify_hautefort_6pages.py` — 1,000-trial random-key French 4-gram verification script
