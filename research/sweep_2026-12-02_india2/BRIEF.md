# India ciphertext-correspondence sweep, pass 3 (2 Dec 2026): shared brief

Goal: find real, identifiable items of correspondence in or about South Asia, up to 1950, that carry **ciphertext**
(letters, despatches, telegrams, intercepts, memoranda in cipher, code groups, number groups or a secret script) and
are unread or read only in part. Rows go to `research/leads.json` later; this pass only writes candidate rows.

Scope: India, Pakistan, Bangladesh, Nepal, Sri Lanka, Bhutan and the Tibet and Afghan frontier where the letters went
to or from authorities in South Asia; European companies and governments in India (English, Dutch, French,
Portuguese, Danish and others); Indian courts (Mughal, Deccan, Maratha, Sikh, Mysore, Rajput, Nawabi, princely
states); Indian revolutionaries and intelligence services.

Not wanted: the administration of cipher systems (custody, distribution, keywords, staff, "decypher of telegram"
files that carry the clear text) unless a ciphertext sits in the file. Items whose record says the text is deciphered,
or has a clear copy filed with it, are not candidates: list them in NOTES.md under "excluded: read".

## Already done (read first, do not repeat)
- `research/sweep_2026-12-02_india/README.md` (passes 1 and 2 and the vetting of leads 3953-3955), `key_leads.json`.
- `research/asia_india/README.md` (Abhilekh Patal, 28 Oct), `research/qdl/README.md`, `research/asia_anri/README.md`,
  `research/asia_sinica/README.md`, and every India-related line of `research/COVERAGE.md`
  (`grep -n -iE "india|persian|goa|ceylon|VOC|bengal|madras|nepal" research/COVERAGE.md`).
- Check the folder of any archive you are about to sweep (`research/nationaal_archief`, `research/torre_do_tombo`,
  `research/gallica_sweep` ...) so you only add Indian items that are not already leads.

## Evidence levels
`seen` says what you actually saw: `image` or `transcription` (ciphertext looked at), or `catalogue description only`
(a record or edition says "in cipher" and you saw no text). Both can be rows. Never write that you saw a page you did
not open. Never invent a shelfmark, date or name: copy it from the record, or write "not stated".

## Row schema
Follow `research/archive_sweep_2026-10/BRIEF.md` (read it). Fields: year, date, title, correspondents, place,
language, region ("Other"), period (one of: 15th century, 1497-1559, 1560-1589, 1589-1598, 1598-1610, 1611-1650,
1651-1700, 1701-1800, 1801-1900, 1901-1950, unknown), shelfmark, folio_note, cls, status, why, importance,
solvability, difficulty, score_note, verify, links [{href,label}], seen, source, needs_archive_scan ("yes" when only
the archive holds it), prior_art. `source` = `sweep_2026-12-02_india2`. Look at
`research/sweep_2026-12-02_india/candidates.json` for three finished examples.

## Dedupe and prior art
- `python -I -X utf8 research/archive_sweep_2026-10/known.py "<term>"` for the shelfmark, the correspondents and the
  date. Drop what is already a lead or catalogue entry (note it in NOTES.md).
- For every kept row run one or two web searches for a published reading. Tomokiyo's list and Lasry's list are
  `https://cryptiana.web.fc2.com/code/unsolved.htm` and `.../GL.htm` (fetch once, grep). If you did not search, say so in
  `prior_art`. Write "none found in <what you searched>", never "no decipherment exists".

## Output (only your own folder `research/sweep_2026-12-02_india2/<part>/`)
- `candidates.json`: a list of rows (`[]` if none).
- `NOTES.md`: queries run with hit counts, what you read, what you excluded and why, what you did NOT search and why,
  blockers, and routes that worked. Write it as you go so a crash loses nothing.
- `key_leads.json` (optional): keys, code books and decipherments with no ciphertext of interest
  (system, what, where, link, seen).
- `raw/`: data files (not committed).
Touch nothing else. No git commands (no commit, push, checkout, stash, pull). Do not run `merge.py`,
`research/_index.py`, the site build, and do not write `leads.json` or `catalogue.json`. The worktree
`C:\Users\dbour\cypher-india` is shared with other agents working at the same time.

## Tools and etiquette
- Bash is Git Bash on Windows. Run python as `python -I -X utf8`. Keep downloads in your own new folder under
  `C:/Users/dbour/AppData/Local/Temp/claude/1e52951c8aadf967/4d915756-a29c-4851-b3de-ebbad2ccc528/scratchpad/dl2/<part>/`
  and never run code from there.
- Browser tools: only the agent whose part says so may use the built-in browser pane or Claude in Chrome. Everyone
  else writes "needs browser: <url, what for>" in NOTES.md and moves on.
- One request a second per host at most, no parallel floods. On a 403, 429 or bot check stop that host and note it.
  Never solve or click through a CAPTCHA, never log in, never write to an archive, never offer or draft an
  image request or outreach. Do not put the user's name, email or project details in any request; use a plain
  generic user agent.
- Routes known to work: Internet Archive full text
  `https://archive.org/services/search/beta/page_production/?service_backend=fts&user_query=<query>&hits_per_page=20`
  (add `identifier:<id>` inside the query to search one book; examples in `research/sweep_2026-12-02_india/fts.py`),
  book text `https://archive.org/download/<id>/<id>_djvu.txt` (list files with `https://archive.org/metadata/<id>/files`);
  British Library catalogue `https://searcharchives.bl.uk/?search_field=all_fields&q=<q>&per_page=100&page=<n>`
  (HTML; facets such as `f[collection_area_ssim][]=India Office Records and Private Papers`; records at
  `/catalog/<id>`; a test of `/catalog.json` ignored the query); EAP images by curl once the file id is known.
- Known blocked: QDL (Cloudflare), CUDL script queries (WAF 202), EAP item pages (browser only), NGMCP search
  (the Solr query returns 0 for everything), PARES and Hispana (429 at times).
- Stop a source when three consecutive result pages are noise. Prefer ten solid rows over a hundred weak ones, but
  record every weak hit worth a second look in NOTES.md.

## Final message (at most 25 lines)
Counts (queries, rows, key leads), your five best rows with shelfmarks and what is known about the cipher, what you
did not search, and anything the next pass must know.
