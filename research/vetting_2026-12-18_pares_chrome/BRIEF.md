# Brief: vetting the PARES leads through Chrome, 18 Dec 2026

PARES (Spanish state archives) refuses scripts (403 to curl, and an IP-wide 429 on earlier days). On 18 Dec 2026 it
opens in Claude in Chrome (the user's Chrome, over a Spanish VPN). These leads in `research/leads.json` were held
because PARES could not be reached:

7275 7043 7042 4409 2710 2709 2707 2706 2705 2704 2703 2702 2701 2700 2699 2692 1941 1938 1438 1530 1531

(skip any that `python research/vet.py --show <id>` shows already has a verdict, or that is not a PARES item).

Repo root: `C:/Users/dbour/cypher/.claude/worktrees/sad-bun-df3048`. Read `research/VET.md` sections 3-4 and the
docstring of `docs/_check_catalogue.py` (the `vetting` block). You do not solve anything.

## Rules

- Write only `research/vetting_2026-12-18_pares_chrome/vetting.json` (a JSON object `{"<lead id>": block}`) and
  `log.md` in this folder. Rewrite vetting.json after each lead, so finished work survives a cut-off.
- No git, no build, never edit `catalogue.json` or `research/leads.json`.
- Chrome: one tab, one page at a time, a few seconds between pages (the user's own session is on the line). If
  Chrome shows a CAPTCHA, stop and report; never solve it. Close your tab at the end.
- PARES routes: `https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/<id>` (record text),
  `.../catalogo/show/<id>` (image viewer). In the viewer, use the zoom and screenshots (`computer` zoom action) to see
  the cipher at legible size: say whether any decipherment is written between the lines, in the margin, or filed as
  a clear copy in the same unit. A lead's record id may be in its `links` or `shelfmark`; otherwise search PARES for
  the shelfmark (`.../catalogo/find?texto=<words>`).

## Per lead (VET.md section 3)

1. Duplicates: `python research/archive_sweep_2026-10/known.py "<shelfmark>" "<surname>"` and
   `python research/sweep_2026-11-11_german/decode_search.py "<surname>"`.
2. Prior art: DECODE; Tomokiyo's Cryptiana (`http://cryptiana.web.fc2.com/code/`, Spanish pages, Shift_JIS); Lasry
   (GL.htm, `docs/lasry/`); the edition (for AHNOB Osuna/Frías letters: any printed correspondence of the duke or the
   writer; for 16th-century Spanish royal letters, CODOIN and Galende Díaz); literature (web search: correspondent +
   cifra). At least three distinct searches for the lead, recorded in a `searches` list of strings in the block.
3. See the cipher (above). For a unit of many documents ("44 documents hit carta cifrada"), open them until you
   know which carry cipher and whether glossed; an open verdict names the documents seen.
4. Keys: in the unit (`key_in_volume`) or held in the repo / DECODE / print (`key_held`); testing not required.
5. Verdict: `open` only if ciphertext was seen and no decipherment is on or with it and none is printed. A glossed
   text is `read` (with `closed`: exactly what shows it). If a step could not be done, write
   `{"unvetted": "what is missing"}`.

Block format: the `vetting` block of `docs/_check_catalogue.py` (date "2026-12-18", by "dbourdeau with Claude
(PARES Chrome vetting)", seen.kind "scan"), plus `searches`. Check the file with
`PYTHONUTF8=1 python research/vet.py --check research/vetting_2026-12-18_pares_chrome/vetting.json` until it prints
`result: pass`.

Report (under 250 words): per lead the verdict and one line of evidence; what blocked.
