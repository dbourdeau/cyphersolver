# CEHM-Carso letter-book paging (20 Dec 2026)

Strategy: `research/strategy_2026-12-20_deep_paging/STRATEGY.md` (wave 2). The earlier CEHM sweeps of 13 Dec
(`sweep_2026-12-13_reyes_letterbooks`, `_limantour_*`, `_cehm_telegrams`) took items from the CEHM catalogue
descriptions only. The letter-books themselves were never paged. Cipher clusters within a letter-book, so page the
volumes that already hold catalogue entries.

**Units, in this order**
1. José Y. Limantour, CDLIV Copiadores Ministro: Ministro-I.1.Libro2, where catalogue 10820-10824 and 10828-10829 are
   items 342, 343, 387, 420, 426, 427 and 441 (Aug 1893). Then Ministro-II.3.Libro5 (10825, item 516), then the other
   Libros of the same series that respond.
2. Bernardo Reyes letter-books, DLI-1: volumes 7 (10753), 17 (10750), 35 (10746, 10754, 10755), and those named in
   `sweep_2026-12-13_reyes_letterbooks/README.md` (1, 7, 17, 35, 39).

**Route**
- The image URLs are predictable. Take the pattern from the links of the catalogue entries above, for example
  `https://visor.cehm.org.mx/assets/docx/fondos/jzd/CDLIV/Copiadores/Ministro-I/1/Libro2/387/CDLIV.Copiadores.Ministro-I.1.Libro2.387.0001.jpg`.
  Step through the item numbers (and .0002, .0003 for continuation pages) by curl.
- Treat a 404 as an end or a gap. Stop a volume after 30 consecutive missing items.
- About one request a second, sequential. No Chrome.
- Images go to the scratchpad `cehm_lb/`, never into the repo. CEHM reserves the image rights, so commit only text.

**Method**
- Make contact sheets at about 400 px a tile. In these press-copy books, cipher shows as runs of digit groups or code
  words inside a letter.
- Open each suspect at full size. Look for a decipherment beside it or above it, and for a clear copy of the same
  letter on a neighbouring page, before calling a piece bare.
- One row per letter.
- Check each row against `catalogue.json` and `research/leads.json` (grep the full item shelfmark), and run
  `research/known.py`.
- Cap: about 3,000 images. Stop a volume after 300 images with no cipher.
- Append to `log.md` as you go.

**Output:** `candidates.json`, with rows shaped like catalogue 10820 or 10753 and a `vetting` block (`research/vet.py`
fields).
- A row is `open` only if its cipher is bare, at least 12 symbols long, and seen at full size.
- Each block needs at least 3 `searches` `{query, result}` with full-sentence results, covering DECODE, Tomokiyo,
  Lasry and the literature (CEHM synopsis, published Limantour or Reyes correspondence).
- Each row gets its own `prior_art` text, plus `key_held`/`key_in_volume` and `duplicates`.
- Glossed pieces get `read` or `partly_read`.
- If a code book or key turns up in a volume, record it in `key_in_volume`. It does not block open.

Do not touch git, `leads.json`, `catalogue.json` or anything outside this folder.
