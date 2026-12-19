# Brief: vetting the BNCF Ginori Conti leads and three held rows, 18 Dec 2026

Repo root: `C:/Users/dbour/cypher/.claude/worktrees/sad-bun-df3048`. Read `research/VET.md` sections 3-4 and the
docstring of `docs/_check_catalogue.py`. You do not solve anything.

## Leads

1. **11291-11299**, BNCF Ginori Conti 29 (Michelozzi papers), 1486-1515. They are not yet in `research/leads.json`
   on this branch (they come with PR #2752); their full rows are in `leads_11291_11299.json` in this folder, and the
   sweep that found them is described in `research/sweep_2026-12-18_internetculturale/README.md` and its
   `teca_get.py` (BNCF Teca images answer curl; IC's own search is behind a CAPTCHA: do not use it). Work in this
   order: 11296, 11291, 11297, 11292, 11298, 11294, 11293, 11299, 11295.
   Prior art for these: Tomokiyo italian.htm; Lasry (his Acciaiuoli 1478 and Florentine work); the ASF MAP and
   Mediceo sweeps here (`research/sweep_2026-11_asf_florence_2/` holds Acciaiuoli's glossed Amiens pair of 23 Oct 1513
   and Rucellai's glossed 1482 letter: these are *keys held*, they do not close a lead); editions: Machiavelli's
   Legazioni e commissarie (Ridolfi, Acciaiuoli 1510-13 appear in Machiavelli's French legations), Desjardins,
   Négociations diplomatiques de la France avec la Toscane vols 1-2 (archive.org: prints Florentine orators'
   despatches from France 1486-1515, sometimes with cipher passages deciphered), Lettere di Lorenzo (for 11292),
   Kristeller/Ridolfi on the Michelozzi papers; literature search.
   Also check `targets/` for each correspondent (e.g. `ls targets | grep -i acciaiuoli`).
2. **Pool A rows held for editions** (in `research/sweep_2026-12-18_decode_residue/candidates_A.json`, no verdict):
   the Pisa R1924 row (Rome 1495, 11 pp.; DECODE) and the Sibiu/Benigni rows. Open the edition or literature the row
   names, or show by search that none exists; if a row then passes, give it a full block.

## Rules

- Write only `vetting.json` (object `{"<lead id>": block}` for 11291-11299) and `log.md` in this folder; for the
  pool A rows write `pool_a_rows.json` (the full row objects, updated, in the candidates format). Rewrite after each
  lead.
- No git, no build, never edit `catalogue.json` or `research/leads.json`.
- Images to `C:/Users/dbour/AppData/Local/Temp/claude/s/760802111673/scratchpad/ginori`, never in the repo. One
  request every 2-3 s per host. DECODE cookie: `C:/Users/dbour/cypher/targets/bordeaux/decode/cookie.txt` (see
  `research/sweep_2026-12-18_decode_residue/BRIEF.md`, Access).
- See each cipher at full size (crop to read single signs, look for anything between the lines or in the margins,
  and for a decipherment on the next leaf). Open only for a bare cipher with no decipherment on, with or printed.
- Block: the `vetting` block (date "2026-12-18", by "dbourdeau with Claude (Ginori Conti vetting)", seen.kind "scan")
  plus `searches` (at least three, each with what was searched and the result).
  `vet.py --check` cannot run on 11291-11299 here (not in leads.json); check each block yourself with
  `python -c "import sys,json;sys.path.insert(0,'docs');from _check_catalogue import vetting_problems as p;v=json.load(open('research/vetting_2026-12-18_ginori_conti/vetting.json',encoding='utf-8'));[print(k,p({'vetting':b,'access':'online'})) for k,b in v.items() if 'unvetted' not in b]"`
  (PYTHONUTF8=1): each open block must print `[]`.

Report (under 250 words): per lead the verdict and one line of evidence; what blocked.
