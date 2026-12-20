# British Library sibling paging (20 Dec 2026)

Strategy: `research/strategy_2026-12-20_deep_paging/STRATEGY.md` (wave 3). Cipher clusters by volume. 220 BL volumes
in `research/strategy_2026-12-20_deep_paging/volumes.json` (host `bl.uk`) each already hold at least one catalogue entry.
Find which of them are digitised, and page those in full for further bare cipher letters.

**Step 1: triage (cheap).** For each BL volume, in the volumes.json order:
- Search `https://searcharchives.bl.uk/?q="<shelfmark>"`, for example `"Add MS 32499"`, with a browser User-Agent.
- Look in the record page for a `bl.digirati.io/iiif/ark:/81055/...` manifest link.
- Write `triage.json`: shelfmark, catalogue ids, digitised yes/no, manifest URL, number of canvases.
- Also read the catalogue entries of each volume: if an entry already says the volume was paged in full, skip it.
- `ls targets` and grep the targets' NOTES for the shelfmark, and skip volumes already covered by a target.

**Step 2: page the digitised volumes.** Start with the volumes of diplomatic and state correspondence (Add MS
letter-books, Egerton, Cotton, Stowe, Sloane, Harley), the dense ones first.
- Route: memory note `C:/Users/dbour/.claude/projects/C--Users-dbour-cypher/memory/bl-iiif-access.md`. The IIIF v3
  manifest's image service at `bl.digirati.io/images/...` returns 403 for any output larger than about 1024 px. For
  contact sheets fetch `full/400,/0/default.jpg`. For a suspect, stitch 1024-px region tiles at scale 1 (see
  `targets/norfolk1570/region.py`).
- Use curl with a browser User-Agent. Make about one request a second, in sequence. No Chrome.
- Images go to the scratchpad `bl_sib/`, never into the repo.

**Method**
- View every contact sheet.
- Open each suspect at high resolution. Before calling a piece bare, look for an interlinear or marginal decipherment,
  or a deciphered copy on nearby leaves.
- Write one row per letter.
- Check each row against `catalogue.json` and `research/leads.json` (grep the shelfmark and folio), and run
  `research/known.py`.
- Cap: about 3,000 images. Stop a volume after 300 images with no cipher.
- Append to `log.md` as you go.

**Output:** `candidates.json`, with the fields of a full lead (copy the field set of catalogue 3787: year, date,
title, correspondents, place, language, region, period, shelfmark, folio_note, cls, status, why, importance,
solvability, difficulty, score_note, verify, links, seen, source) and a `vetting` block (see `research/vet.py`).
- A row is `open` only when its cipher is bare, at least 12 symbols long, and seen at full size.
- Each vetting block needs at least 3 `searches` `{query, result}`, each result a full sentence, covering DECODE,
  Tomokiyo, Lasry and the literature: the calendars (CSP Foreign/Domestic, HMC), and Hardwicke for 18th-century items.
- Each row gets its own `prior_art`, plus `key_held`/`key_in_volume` and `duplicates`.
- Glossed pieces get `read` or `partly_read`.

Do not touch git, `leads.json`, `catalogue.json` or anything outside this folder.
