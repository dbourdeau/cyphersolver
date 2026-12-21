# Brief: DECODE residue sweep, 18 Dec 2026

You are vetting DECODE (de-crypt.org) ciphertext records that no file in this repository mentions, to find
**open (unread) historical ciphers** for `catalogue.json`. You do not solve anything. You write candidate rows with a
complete `vetting` block; the coordinating session merges and promotes them. Repo root (absolute):
`C:/Users/dbour/cypher/.claude/worktrees/sad-bun-df3048`. Your pool is in `pools.json` in this folder (key "A" or
"B", given in your prompt): holder -> DECODE record ids.

## Hard rules

- Write only inside this folder (`research/sweep_2026-12-18_decode_residue/`) and your scratch folder (given in the
  prompt). Page images go to scratch, never into the repository (DECODE images are not public domain).
- No git, no site build, never edit `catalogue.json`, `research/leads.json`, `docs/` or other sweeps.
- About one DECODE request a second. Stop a host at a 403/429.
- **Append as you go.** After each finished row, rewrite your output file `candidates_<A|B>.json` (a JSON list) with
  every row so far, and append one line per record looked at to `log_<A|B>.md` (record id, what is on it, decision).
  If you are cut off, the work done survives.
- A model verdict is a claim: only write `open` for something you actually looked at at full size.

## Access

- Cookie: `C:/Users/dbour/cypher/targets/bordeaux/decode/cookie.txt` (send as the Cookie header, strip newlines).
- Record page: `https://de-crypt.org/decrypt-web/RecordsView/<id>` (with cookie). The page embeds `"API_JWT_TOKEN"`;
  send it as `X-Authorization: Bearer <jwt>` to `https://de-crypt.org/decrypt-web/api/view/Records/<id>` for full
  metadata (`additional_information`, sender, receiver, dates, status: 1 Decrypted, 2 Non-decrypted, 3 Partially
  decrypted, 4 N/A). Cached metadata for most ids: `C:/Users/dbour/cypher/research/catalogue_harvest/decode/views.jsonl`,
  `views_b.jsonl`, `views_c.jsonl` (one JSON per line, key "id" as a string).
- Images: the record page lists files (thumbnails `TH_IMG_R<rec>_I<img>_P<n>.jpg`, PDFs too). Full size:
  `curl -H "Cookie: $(tr -d '\r\n' < .../cookie.txt)" "https://de-crypt.org/decrypt-custom/filesrv/?file=IMG_R<rec>_I<img>_P<n>.jpg"`
  (a 17,947-byte `forbidden.png` means the cookie failed: stop and say so). Many records serve the full image only as
  `IMG_R<rec>_I<img>_P.pdf` (the `.png` beside it is a 100-px thumbnail): fetch the PDF and render it with PyMuPDF
  (`import pymupdf; pg=pymupdf.open(f)[0]; pg.get_pixmap(dpi=200).save(out)`), using `python -I`. Look at images with the Read tool; crop
  with Python (PIL) to see single signs: a whole page under ~1,500 px across is not "seen", and glosses between the
  lines have been missed at 700 px.

## Per record / per group

1. Look at every image of the record. Say: cipher or clear; system (numbers, letters, invented signs, code words);
   extent (lines, groups); and **whether any decipherment is written above, beside or after the cipher, or filed as a
   facing clear copy in the same record**. A glossed or decrypted text is `read` (or `partly_read`), not open.
2. Group records that share **one key** (same correspondent and same sign set/number system). One row per key group
   (George Lasry's rule: never pool different keys in one row). A row lists its DECODE ids in `decode_ids`.
3. Before writing a row, check it is not already in the repo: `python research/archive_sweep_2026-10/known.py
   "<shelfmark>" "<correspondent surname>" "R<id>"` and `grep -rl "<shelfmark fragment>" catalogue.json
   research/leads.json targets/*/NOTES.md`. For Sforzesco cart. 1598, read `targets/sforza1597/NOTES.md` and every
   catalogue entry whose shelfmark has "1598" (`python -c` over catalogue.json): if a record belongs to an existing
   family (same sign hand), do **not** make a row: list it in `family_additions_<A|B>.md` with the entry id.
4. Prior art, each searched and its result written (at least one real search each, saying what you ran):
   - `decode`: the record's DECODE status and any decryption file; also
     `python research/sweep_2026-11-11_german/decode_search.py "<term>"` for the correspondent.
   - `tomokiyo`: Tomokiyo's Cryptiana (`http://cryptiana.web.fc2.com/code/` pages, Shift_JIS; italian.htm, papal.htm,
     GL.htm, and the index) for the correspondent and year.
   - `lasry`: George Lasry's papers / GL.htm list (`cryptiana.web.fc2.com/code/GL.htm`) and `docs/lasry/` in the repo.
   - `edition`: the printed edition or calendar that would cover the letter (e.g. Nuntiaturberichte for nuncios,
     CSP / HMC for British Library papers, the Sforza "Carteggi diplomatici" series, Cerioni 1970). Open its text at
     the item if it is on archive.org/Google Books; if you could not open it, say so: then the row's verdict is not
     `open` but stays unvetted (omit `vetting.verdict`, add `vetting_note` naming the volume).
   - `literature`: a web search (HistoCrypt, Cryptologia, scholar) on the correspondent + cipher.
5. Keys: record any key in the same box/record set (`key_in_volume`) or on DECODE / in the repo / in print
   (`key_held`), and whether you tested it (testing is not required). A key never blocks `open`.

## Row format

Copy the shape of the first row of `research/sweep_2026-11-13_b174_backfill2/candidates.json` (read it). Required
fields: year, date, title, correspondents, place, language, region, period, shelfmark, folio_note, cls (A/B/C),
status, why, importance, solvability, difficulty (1-5), score_note, verify, links (DECODE record links), seen
("image"), source ("DECODE residue sweep, 18 Dec 2026"), prior_art (one-line summary), needs_archive_scan, access_note,
access ("online"), decode_ids (ints), and `vetting` exactly as in the docstring of `docs/_check_catalogue.py`
(`date` "2026-12-18", `by` "dbourdeau with Claude (DECODE residue sweep)", seen.kind "scan"). region must be one of:
England, France, Italy, Spain, Portugal, Low Countries, Central Europe, Germany, Scandinavia, Poland-Lithuania,
Papacy, Americas, Other. period one of: 15th century, 1497-1559, 1560-1589, 1589-1598, 1598-1610, 1611-1650,
1651-1700, 1701-1800, 1801-1900, 1901-1950, 1951-2000, unknown.

Check each open row with:
`python -c "import sys,json;sys.path.insert(0,'docs');from _check_catalogue import vetting_problems as p;[print(i,p(r)) for i,r in enumerate(json.load(open('research/sweep_2026-12-18_decode_residue/candidates_A.json',encoding='utf-8')))]"`
(run from the repo root with PYTHONUTF8=1). Every open row must print `[]`.

Rows whose verdict is not open (read, partly_read, not_cipher, duplicate) are useful too: write them with the
verdict and the evidence, so nobody re-checks them.

## Report back (under 300 words)

Records looked at, rows written by verdict, family additions, what blocked (cookie, editions you could not open),
and the records left unlooked at.
