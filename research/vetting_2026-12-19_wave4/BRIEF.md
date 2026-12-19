# Brief: fourth vetting wave, 19 Dec 2026 (two agents)

Repo root: `C:/Users/dbour/cypher/.claude/worktrees/sad-bun-df3048`. Read `research/VET.md` sections 3-4 and the
docstring of `docs/_check_catalogue.py`. For each lead start with `PYTHONUTF8=1 python research/vet.py --show <id>`:
its `vetting_note`, `access` and earlier blocks say where the ciphertext is and what was tried. You do not solve
anything. Polite rate: one request every 2-3 s per host. Images go to
`C:/Users/dbour/AppData/Local/Temp/claude/s/760802111673/scratchpad/wave4`, never into the repo. No git, no build,
never edit `catalogue.json` or `research/leads.json`. Rewrite your output files after each lead.

Block: the `vetting` block (date "2026-12-19", by "dbourdeau with Claude (wave 4 vetting)", seen.kind "scan") plus
`searches` (at least three {"query", "result"}, each result a full phrase naming what was found). Prior-art text must
be specific to the lead (the checker refuses the same text on several leads). Open only for a bare cipher with no
decipherment on the leaf, filed with it, or printed (edition opened at the item, or shown by search not to exist).
A key in the volume or held here does not block open: record it in `key_in_volume` / `key_held`. A lead that pools
letters in different keys: vet the one you saw and say in `lead_updates` (title, shelfmark, folio_note) that it is
narrowed to it; list the others in your log. If a step cannot be done: `{"unvetted": "<what is missing>"}`.
Check `ls targets` and catalogue.json for the item and correspondents (name it in `duplicates`).
Check with `PYTHONUTF8=1 python research/vet.py --check <your vetting file>` until `result: pass`.

## Agent E (Claude in Chrome) -> `vetting_E.json`, `log_E.md`

One tab of your own; wait out "checking your browser" pages; never click a CAPTCHA, a checkbox or a "verify/continue"
button: mark the lead unvetted. Leads, in this order:
4001, 4002 (siv.archives-nationales.culture.gouv.fr), 3999 (memoirevive.besancon.fr), 3983, 1605 (bnedigital.bne.es),
4006 (archives57.com), 4003, 4004 (diglib.hab.de), 1171, 1176, 1177, 1196, 1197, 1198 (calames.abes.fr and the
library viewer it links to), 1441, 1442, 1297 (Harvard), 1438 (NYPL), 2175 (Staatsbibliothek Berlin).

## Agent F (curl only, no Chrome) -> `vetting_F.json`, `log_F.md`

Leads never attempted, in this order: 7274, 7276 (Nationaal Archief: route in memory note / `research/` folders
named `nationaal_archief*`, zvt EAD API + IIIF), 7049, 7050 (Nationaal Archief 2.01.08), 7046, 7047, 7048 (Gallica,
use `openapi.bnf.fr/iiif/image/v3/ark:/12148/<ark>/f<view>/full/1500,/0/default.jpg`; the IIIF manifest at
`openapi.bnf.fr/iiif/presentation/v3/ark:/12148/<ark>/manifest.json`), 6119 (OeNB, `iiif.onb.ac.at`), 7041 (NARA
M1085: catalog.archives.gov API / fold3 is not allowed; if the frame is not on NARA's own host, unvetted), 11290.

## Agent G (curl only, no Chrome) -> `rows_G.json` (candidates format), `vetting_G.json`, `log_G.md`

1. **Reyes telegrams DLI.25.5406, DLI.25.6603, DLI.25.6727** (the other three of lead 11290, which was narrowed to
   DLI.25.4925.1; images already in the scratchpad `wave4` folder as `cehm_*`, route in `log_F.md`). See each at full
   size; for each bare one write its own row (copy lead 11290's fields from `research/leads.json`... it is now in
   `catalogue.json` as entry 11290: copy its fields, change title/shelfmark/folio_note/date) with a full `vetting`
   block, prior art specific to that telegram (`targets/diaz1886`, `research/issue_leads_2026-12-17_diaz1886_altkeys`).
   Different keys are fine: one row per telegram.
2. **Pisa, lead 11323** (`research/vetting_2026-12-18_wave3/rows_C.json`, the R1924 rows): find the 1940 Bollettino
   storico pisano article said to print 1494-95 Anziani letters (archive.org full text search API
   `https://archive.org/advancedsearch.php`, HathiTrust full-text search `babel.hathitrust.org/cgi/ls?q1=...`,
   Google Books gdata feed `https://www.googleapis.com/books/v1/volumes?q=...`, OPAC SBN). Say whether it prints the
   envoys' letters of 1495 and whether it deciphers anything. Then rewrite the two bare rows (fol. 80, fol. 249) in
   `rows_G.json` with their `vetting` blocks updated (edition field from what you found), or mark them unvetted with
   what is missing. Do not touch the glossed rows.
