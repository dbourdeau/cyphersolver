# Retry of lane us_papers2: 24 Dec 2026, about 05:17 CST

Prepared offline on 23 Dec. Nothing was sent to any host for it. Daniel allowed one more try; this is a single run.

## Command
Both STOP files stay in place until the start. The run refuses to open while either exists, and before 05:00 local time on 24 Dec.
```bash
cd C:/Users/dbour/cypher-hunt500b/research/hunt_2026-12-23/us_papers2
S=C:/Users/dbour/AppData/Local/Temp/claude/s/588975942831/scratchpad/h3_us_papers2
mv STOP STOP.23dec && mv $S/STOP $S/STOP.23dec
PYTHONUTF8=1 python retry_run.py > $S/retry_24dec.log 2>&1        # in the background, once
```
Output goes to `$S/retry_24dec/`: `pages.jsonl` (every page, with hits and links), `columns.txt` (the personal columns, to be read by eye), `requests.log`, `cache/`, and `STOP` if it was stopped.
To have a page image fetched, add a line such as `1874-04-20 1` to `images.txt` there while the run is going (25 images at most).
If it stops, **do not start it again**, whatever is left.

## Stop rules (`retry_fetch.py`, the only code that sends anything)
- The first answer that is not a 200 of the expected type ends the program: 403, 404, 429, 503, any other status, a redirect, HTML, bad or incomplete JSON, a non-image.
  So does any timeout (60 s) or connection error. It writes STOP; every later start sees it and sends nothing. No retries.
- One process (lock file), one request at a time, `newspaper-research/1.0`.
- From the end of one request to the start of the next: 8 s; 240 s between searches. **The plan sends no search.**
- At most 3 hours and 900 requests. Reaching either ends the run quietly, without STOP.
- Only Herald issue JSON on www.loc.gov, and page texts and JP2 images on tile.loc.gov. Any other URL is refused before sending.

## URLs
- **Issue JSON:** `https://www.loc.gov/resource/sn83030313/<date>/ed-1/?fo=json&sp=<page>`. This form is printed in the cached answer for the Sun of 17 Oct 1887 (its page list,
  next and previous issue), and that page was fetched on 23 Dec with the same two parameters.
- **The `/item/<lccn>/<date>/ed-1/?fo=json` form asked for is not used.** The cache shows such an address only as an identifier, without `fo=json`, and it was never tried.
- **Text and image:** taken from each issue JSON itself (`fulltext_service`, `.jp2`), so nothing is constructed. Two requests a page.

## Order (`retry_plan.json`, written by `make_plan.py`)
| Step | What | Requests at most |
|---|---|---|
| A | Front page of 12 issues, four a year, different seasons and weekdays: 1866-02-04, 04-02, 04-18, 10-05; 1874-03-22, 04-20, 08-12, 11-13; 1878-02-24, 06-10, 09-06, 10-18 | 24 |
| B | Where a year's front pages have no column headed "Personal": the other pages of one issue (1866-04-18, 1874-08-12, 1878-09-06), up to page 12 | 66 |
| C | The page where it turned up, on all other known dates of that year (42 in 1866, 46 in 1874, 48 in 1878) | about 250, or 500 if it is not page 1 |
| D | Three issues before and after each suspect inside a personal column (first 12 suspects), by the links | 144, or 288 |
| E | Images asked for | 25 |
| F | 40 issues on from 1878-12-30 and from 1874-12-29, by the next-issue links: into 1879 and 1875 | 160 |
| G | 44 unverified dates, a Wednesday and a Sunday a year, 1867-73, 1875-77, 1879-90 | 88 |

At 10 to 12 s a request, 700 requests take about 2 to 2.3 hours. The dates in A to C appeared in the search answers of 23 Dec, so those issues exist. G comes last because one missing issue
gives a 404 and ends the run.

## Tests of the fetcher (server on 127.0.0.1; `mock_test.py`)
30 of 30 passed (`mock_result.txt`). Each stop case sent a good request, then the bad one: exit code 9, STOP written, no further request, and a second start sent nothing. Cases:
- status 204, 301, 403, 404, 429, 500, 503; 503 and 404 on a page text; 503 on a search;
- 200 with HTML, HTML labelled as JSON, a JSON list, missing keys, an empty body; a text or search answer without its key; a false image;
- timeout, body cut short, connection dropped, connection refused.

Also passed: refusal before the date, refusal with today's STOP files, four forbidden URLs, the time cap, and the whole plan (630 mock requests, none twice, no search).
Real waiting times (`mock_gap.txt`, 3 of 3): 8.02 to 8.05 s between items and texts, 240.09 s between searches.

## Tests of the detector (`detect.py`; `detect_test.py`, `detect_test2.py`)
Notices were put into the 124 cached pages with OCR-like errors in 0, 4, 10 or 18 per cent of characters. The letter score was fitted on half the pages and half the notices
(`detect_fit.py`). The table is the other half of each (62 pages, 16 of them Herald).

| | Old `ana2.py` | New `detect.py` |
|---|---|---|
| Real notices found, noise 0 / 4 / 10 / 18 | 13 / 13 / 15 / 12 % | 95 / 94 / 94 / 88 % |
| Made-up notices found, code words included | 73 / 75 / 71 / 56 % | 93 / 93 / 93 / 92 % |
| Herald pages only, noise 10, code words left out | 38 % | 94 % |
| False alarms a page, mean / median / worst | 25.1 / 11 / 236 | 3.1 / 2 / 56 |
| False alarms a Herald page | 45.4 / 29 / 166 | 1.7 / 2 / 5 |

Other types on the held-out pages, 36 tries each unless given: Caesar 35 / 35 / 33 / 34, Atbash 36 throughout, groups of five 36 throughout, page.line numbers 36 throughout,
**reversed text 33 / 32 / 26 / 16**, Times notices without vowels 16 / 15 / 17 / 16 of 18.

Limits of these figures:
- **Notices in real words used as code are not found (0 of 6).** Only reading `columns.txt` can find them.
- The check for reversed and shifted words was added after a first test on these same pages found reversed text in only 27 / 16 / 8 / 4 of 36. Those types therefore have no untouched test.
- The Écho de Paris items are not whole notices: only the first and last 14 characters are on file, joined here. The FIDES items have 4 pairs each. The two halves share series, so the real notices are not fully independent.
- The noise is invented. The worst real 1866 print may be worse than 18 per cent.
- A first run of the test read empty pages through a path error and showed no false alarms. It was thrown away; the script now refuses empty pages.

On the cached pages themselves it found the one printed cipher known there, in a detective serial of 1916 that `ana2.py` had missed (README).

## Uncertain
- That the Herald's personal advertisements stand on the front page. No cached page shows the column, so its heading in the OCR is a guess: the finder accepts "PERSONAL" with up to two wrong letters
  and leaves out "Personal Intelligence". It was tested only on a made-up column. If it fails, C, D and most of the value of the run are lost; read the step A and B texts in `cache/` early to check.
- That sn83030313 answers in the same shape as the Sun page. If a key is missing, the run stops at the first request.
- Which years are digitised. Searches for 1862, 1870 and 1882 came back empty, which may mean gaps.
- Whether the service is well again. If it is still overloaded, the first 503 ends the try.
