# Brief: vetting leads held by bot walls, through Chrome, 18 Dec 2026

These leads in `research/leads.json` were held only because their image host refused scripts. Use Claude in Chrome
(the user's Chrome). Repo root: `C:/Users/dbour/cypher/.claude/worktrees/sad-bun-df3048`. Read `research/VET.md`
sections 3-4 and the docstring of `docs/_check_catalogue.py`. You do not solve anything.

Leads, in this order (`python research/vet.py --show <id>` for each; its vetting_note names the host and the leaf):

1942 (PARES), 2700, 2701 (PARES: for 2701 also units 5612014 and 5596134), 3985 (Gotha DHB, proof-of-work page),
3998 (Alvin, Anubis check), 1964, 1965 (Polish archives portal, Incapsula), 3945, 2379, 2312 (ASF Florence MAP
viewer), 2201 (DigiVatLib)

Also check `ls targets` and catalogue.json for each correspondent before vetting (a target folder working the same
item is not a reason to stop, but say so in `duplicates`).

## Rules

- Write only `vetting.json` (object `{"<lead id>": block}`) and `log.md` in this folder; rewrite after each lead.
- No git, no build, never edit `catalogue.json` or `research/leads.json`.
- Chrome: one tab of your own (navigate with newTab: true), a few seconds between pages; close it at the end. A
  proof-of-work or "checking your browser" page usually clears by itself after a wait: wait, do not click through
  anything. **If a CAPTCHA appears, never solve it**: mark that lead `{"unvetted": "CAPTCHA at <host>"}` and move on.
- PARES images: open `catalogue/show/<id>`, then in the page run a fetch of
  `/ParesBusquedas20/ViewImage.do?accion=42&txt_descarga=1&dbCode=<dbCode from the page HTML>&txt_id_imagen=<n>&txt_zoom=10&txt_contraste=0&txt_polarizado=&txt_brillo=10.0&txt_contrast=1.0`
  and show the blob as an `<img>` in the page, then screenshot and zoom (max about 915 x 1250 px per leaf).
- See each cipher at legible size; look for anything between the lines, in the margins, and for a decipherment
  filed with it. Open only for bare cipher with no decipherment on, with or printed.
- Prior art for each: DECODE, Tomokiyo's Cryptiana (https://cryptiana.web.fc2.com/code/), Lasry (GL.htm), the
  edition (open it at the item if online), literature; at least three searches recorded in `searches`.
- Block: the `vetting` block (date "2026-12-18", by "dbourdeau with Claude (Chrome vetting)", seen.kind "scan") plus
  `searches`. Check with `PYTHONUTF8=1 python research/vet.py --check research/vetting_2026-12-18_chrome_blocked/vetting.json`
  until `result: pass`.

Report (under 250 words): per lead the verdict and one line of evidence; what blocked.
