# Brief: vetting online leads, 18 Dec 2026

Read `research/VET.md` (sections 1, 3, 4) and the docstring of `docs/_check_catalogue.py`, and follow them. Repo root:
`C:/Users/dbour/cypher/.claude/worktrees/sad-bun-df3048`. You do not solve anything.

Leads (online scans, held for lack of a look at the leaf or of prior-art searches), in this order:

7054 7053 7045 7044 3985 3973 3949 3948 3945 2958 2727 2507 2379 2312 2222 2221 2220 2219 2201 2172 1977 1966 1965
1964 1942 3644

For each: `python research/vet.py --show <id>`; one `gh api -X GET search/issues -f q='repo:dbourdeau/cyphersolver
is:open <id>'` (skip a lead an open issue or PR names); the four steps of VET.md section 3 (duplicates, prior art in
DECODE / Tomokiyo / Lasry / the edition / the literature with at least three searches recorded in `searches`, see
the cipher at full size, keys); then the verdict. A printed edition that would cover the item must be opened at the
item (archive.org full text, Google Books, Gallica); if it cannot be opened, the block is
`{"unvetted": "<volume> not opened"}`. Typical editions: Akkerman's Correspondence of Elizabeth Stuart (7053);
Falgairolle 1897, Jean Nicot ... sa correspondance diplomatique (7045); Letters and Papers Henry VIII (7044);
CSP Foreign (3949); the Lettere di Lorenzo (2379, 2312); Teleki Mihály levelezése (Gergely Samu, 1905-26; 2219-2222);
Archivum Rákóczianum (1964-1965).

Rules: write only `research/vetting_2026-12-18_online_leads/vetting.json` (object `{"<lead id>": block}`) and
`log.md` in this folder; rewrite vetting.json after each lead. No git, no build, never edit `catalogue.json` or
`research/leads.json`. Page images in `C:/Users/dbour/AppData/Local/Temp/claude/s/760802111673/scratchpad/online`,
never in the repo. Polite rate (one request every 2-3 s per host). If a host needs a browser, mark the lead unvetted
with the reason (do not use Chrome: another agent is using it). Block: the `vetting` block (date "2026-12-18", by
"dbourdeau with Claude (online leads vetting)") plus `searches`. Check with
`PYTHONUTF8=1 python research/vet.py --check research/vetting_2026-12-18_online_leads/vetting.json` until
`result: pass`.

Report (under 250 words): per lead the verdict and one line of evidence; what blocked.
