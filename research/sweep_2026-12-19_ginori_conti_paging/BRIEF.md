# Brief: visual paging of BNCF Ginori Conti 29 (Michelozzi papers), 19 Dec 2026

Goal: find cipher passages that the Manus descriptions do not mention, in BNCF Ginori Conti 29 (the papers of Niccolò
Michelozzi and Medici-chancery correspondents, 1470s-1520s). Repo root:
`C:/Users/dbour/cypher/.claude/worktrees/sad-bun-df3048`. Read first:
`research/sweep_2026-12-18_internetculturale/README.md` (sections 2-5), its `teca_get.py` (BNCF Teca images by curl),
and the method of `research/sweep_2026-11-11_riksarkivet_paging/README.md` (contact sheets, then full size).

1. Enumerate the Ginori Conti 29 units on Teca (Manus records name each unit's Teca `idr`; the sweep's script and
   the dump give the route). Write `units.json` (unit, idr, image count) first, and report the total before paging.
2. Page every image at thumbnail scale on contact sheets (e.g. 24 a sheet at about 250 px each) and view every sheet.
   Cipher in this fondo looks like: lines of invented signs or Greek-like letters, letters with superscript digits,
   runs of numbers inside Italian text. Open each suspect at full size (Teca serves 825-1,160 px; crop and enlarge).
3. Already known (skip, but note if seen): 29.79, 29.111, 29.91.d c. 40r, 29.91.e c. 62r, 29.140, 29.137 cc. 13r,
   16r, 96r, 29.107 c. 10r, 29.105.b c. 27, 29.104, 29.125bis, 29.132, 29.136, 29.141, 29.114.a, 29.18, 29.125,
   29.10.h (see the README's section 4). Also `python research/archive_sweep_2026-10/known.py '<shelfmark>'`.
4. For each new cipher piece with no decipherment on it or beside it: one row per letter (one key per entry) in
   `candidates.json`, in the format of `research/sweep_2026-12-18_internetculturale/candidates.json`, with a full
   `vetting` block (date "2026-12-19", by "dbourdeau with Claude (Ginori Conti paging)", seen.kind "scan", searches
   at least three, prior art specific to the letter: DECODE, Tomokiyo italian.htm, Lasry GL.htm, the editions the
   wave of 18 Dec used (Desjardins, Lettere di Lorenzo, Machiavelli Legazioni), web search). Glossed or deciphered
   pieces: a row with verdict read or partly_read and `closed` saying what shows it.
5. Rules: no git, no build, never edit `catalogue.json` or `research/leads.json`; images to the scratchpad folder
   `C:/Users/dbour/AppData/Local/Temp/claude/s/760802111673/scratchpad/ginori2`, never the repo; one request every
   1-2 s; write `candidates.json` and `log.md` after each unit; stop after about 3,000 images or 3 hours and report
   where you stopped. Check each open row with
   `PYTHONUTF8=1 python -c "import sys,json;sys.path.insert(0,'docs');from _check_catalogue import vetting_problems as p;r=json.load(open('research/sweep_2026-12-19_ginori_conti_paging/candidates.json',encoding='utf-8'));[print(x['title'][:50],p(x)) for x in r if x.get('vetting',{}).get('verdict')=='open']"`
   (each must print `[]`).
