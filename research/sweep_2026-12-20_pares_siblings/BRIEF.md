# PARES sibling paging (20 Dec 2026)

Strategy: `research/strategy_2026-12-20_deep_paging/STRATEGY.md`. Cipher clusters by archival unit, so page in full
the PARES units that already hold one catalogue entry.

**Route (corrected 20 Dec):** curl gets 403 from this network (a geo block, see `log.md`). Use **Claude in Chrome** (the user's Chrome, which goes out through a Spanish VPN): one tab only, pages read with get_page_text / read_page, images fetched from inside that tab (javascript_tool fetch of the ViewImage.do URL, saved via a data URL, or the viewer's own image), at a polite pace. Never solve a CAPTCHA or click a verify box; if one shows, stop and report. The URL pattern of the curl recipe still applies: Open `catalogue/show/<id>` with a fresh cookie
jar for each record, read `dbCode`, then fetch `ViewImage.do ... txt_zoom=10`. A different zoom returns a thumbnail.
One request every 1-2 seconds, never in parallel. On a 429 or 403, stop at once, log it and report: it is an IP-wide limit.

> PARES memory note: catalogue/show/<id> -> dbCode= ; ViewImage.do?accion=42&txt_descarga=1&dbCode=<dbCode>&txt_id_imagen=<n>&txt_zoom=10&txt_contraste=0&txt_polarizado=&txt_brillo=10.0&txt_contrast=1.0 ; ViewImage serves the images of the last show page opened in the session.

Images go to the scratchpad (`pares_sib/`), never into the repo.

**Units:** the `pares.cultura` volumes in `research/strategy_2026-12-20_deep_paging/volumes.json`. **Skip AHNOB TORENO
and AHNOB SANTA CRUZ**, which were worked deeply by the scans1000 sweeps. Order of work:
1. Archivo General de Simancas, Estado.
2. AHN Estado / Diversos-Colecciones.
3. AHNOB other than Toreno and Santa Cruz.
4. The rest. The Centro Documental de la Memoria Histórica (Civil War) comes last.

Each catalogue entry's `links` give its PARES `show` id. Page every image of that unit. When the unit is a single
document, try the description page and the neighbouring `signatura` values (whole shelfmarks only) for sibling
documents of the same legajo.

**Method:**
- Make 24-up contact sheets and view them all.
- Open each suspect at full size (about 915x1250), and crop and upscale it 2.5-4x. Look for an interlinear or marginal
  decipherment, or a deciphered copy nearby, before calling a piece bare.
- One row per letter.
- Check every row against `catalogue.json` and `research/leads.json` (grep the shelfmark and the PARES id), and run
  `research/known.py` on the correspondent.
- Cap: about 2,500 images. Stop a unit after 300 images with no cipher.
- Append to `log.md` as you go: unit, images, suspects ruled out, resume point.

**Output:** `candidates.json`, with rows in the format of the existing PARES leads (see a `pares` lead in
`research/leads.json`) and a `vetting` block on each row. A row is `open` only if its cipher is bare, at least 12
cipher symbols long and seen at full size. The block records:
- `searches`: at least 3 `{query, result}` with full-sentence results, covering DECODE, Tomokiyo, Lasry and the
  edition or literature.
- `prior_art`: a text of its own for each row.
- `key_in_volume` / `key_held`.
- `duplicates`.

Rows with a decipherment get `read` or `partly_read`. Use one Chrome tab only, no tab floods. Do not touch git, `leads.json`, `catalogue.json` or any file
outside this folder.
