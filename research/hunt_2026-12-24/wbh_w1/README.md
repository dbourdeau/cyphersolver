# Lane wbh_w1: CAW-WBH I.301.8, never-paged and sampled parts (25 Dec 2026)

Vetted by Claude Opus 5.5 swarm, lane wbh_w1. `check.py wbh_w1`: `result: pass`.

## Route and terms

- The WBH PDFs were fetched only from web.archive.org `id_` captures (timestamps from the earlier wbh2 index), one request
  at a time, 5 s apart, User-Agent `archive-research-script/1.0`. No 403, 429 or challenge was met. No other host was used
  except WebSearch (two prior-art queries). Downloaded: 664/5, 663/1, 635/5, 653/6, 664/3 (and a partial 639/2, stopped
  by its PID). The WBH and Wayback terms of use were not opened by this lane; the route was the one set by the task.
- Pages were rendered locally with PyMuPDF (contact sheets at 420 px, details at 1,500-1,800 px). All downloads and renders
  were deleted at the end. The 48 PDFs in `scratchpad/pdf/` were not touched.

## Pages seen

- **664/5**: all 109 pages on contact sheets; pp. 1-2, 16-40, 52, 58-65, 97 at 1,600-1,800 px.
- **663/1**: all 140 pages on contact sheets; pp. 22-25, 30, 42-49, 56-60, 64, 77-82 in detail.
- **653/6**: pp. 9-12, 56-59, 129-131 (the pages the coverage table named), pp. 9, 10, 59, 130 in detail.
- **635/5, 664/3**: downloaded, **not paged** (no time left).

## Records

- `ready.json` (5): Korkin 664/5 pp. 58-65; "Kommunist" 664/5 p. 97; two non-Koza systems in the Koza folder
  (664/5 pp. 22, 28; pp. 19, 23, 30, 32, 38); Moscow–Kabul (Raskolnikov) "Piat" folder 663/1 pp. 22-25.
  `messages.json` lists the messages of the three multi-message records.
- `attach.json` (7): Perun 371/s (radio 1447) → 6785; Pallada Kopp no. 1253 (663/1 pp. 80-82) → 9231; four further
  REBUS copies in 653/6 → 6599, 6349, 9510, 10636; ROSSIA radiogram 849 to Litvinov (653/6 pp. 130-131) → 10638.
- `held.json` (6): glossed folders, a Koza message belonging to targets/koza1920 (K6), a weak Korma fragment, a typed
  Perun-file fragment, and a SOBOL sheet already catalogued (6769).
- No held key was applied (none fits a ready record); nothing was solved. WWI-era rule: the site's deciphered lists were
  not consulted. Tomokiyo and GL.htm were not checked for these records (stated in each record).

## What is left, best first

1. 635/5 and 664/3 (p. 141 cited) — not paged.
2. 639/2-5, 644, 633, 642/1-2 (see `coverage.md`), then 634-637 press radio.
3. Collate the copies of the ready records group by group; read 664/5 p. 61; find parts 2-4 of "Kommunist" no. 15.
4. 663/1 p. 59 fragment: collate with the Perun copies of 6787/6788.
