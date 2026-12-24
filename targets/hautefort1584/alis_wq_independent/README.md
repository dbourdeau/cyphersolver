# Independent Decode — Hautefort 1584 (`cat#2841`, BnF fr. 15568 ff. 207r–209v)

- **Status:** Submitted as an **independent decode** (not a sign-level transcription).
- **Scope:** Separate subfolder only; no shared files touched (respecting `minimumnz`'s reservation through 25 December).
- **Independence:** Prepared independently from Gallica `ark:/12148/btv1b9063927n` (views 215–218) and Satoshi Tomokiyo's public Hautefort key image, without having seen `targets/hautefort1584/` or PR #2496.

## Honest Scope Notes
1. **No saved raw-sign file:** I did **not** save a separate sign-by-sign raw token file for these six pages, so `raw_decode_by_folio_line.tsv` should be treated as a **decode**, not a transcription.
2. **Line count corrected:** `raw_decode_by_folio_line.tsv` has **70 wrapped decode rows** (the earlier script header mistakenly said "136 lines"). `verify_hautefort_6pages.py` has been updated to match and to use the repository's `fr-1530-despatches` model.
3. **Key table scope:** `key.tsv` lists the **9 additions/proposals and nomenclators** we tracked explicitly on top of Satoshi Tomokiyo's published Hautefort key image (`henryiii.htm`); I did not encode the full base key table as a separate TSV.
4. **Verification score (`fr-1530-despatches`, order 4, without spaces):** **`−2.66` per letter** vs **`−4.40`** for the best of 1,000 shuffled alphabets.

## Oval Sign (`mm` vs `m`) — `omis` and `personaige`
- **`dommaige`** is on **f. 209v, line 9** on the scan (confirmed by maintainers; wrapped row 5 in our TSV).
- **`omis` (f. 207r, line 1):** Raw decode reads `idcure auoir l m s n o u` — not cleanly resolved.
- **`personaige` (f. 208r):** Raw decode reads `perso ngise` (wrapped row 3) — no barred-circle `mm` glyph recorded there.

## Files
- `raw_decode_by_folio_line.tsv` — 70 wrapped decode rows indexed by folio
- `key.tsv` — 9 non-standard/proposed/nomenclator additions over Tomokiyo's published key
- `verify_hautefort_6pages.py` — scoring script using `lang.lm.load('fr-1530-despatches')`
