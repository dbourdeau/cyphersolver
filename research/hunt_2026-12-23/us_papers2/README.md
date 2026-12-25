# Lane us_papers2: ciphers in American newspapers, loc.gov JSON service

**Result: 0 ready, 0 held, 0 attached. Lane closed. 124 newspaper pages were read by script on 23 Dec before the Library's search service failed with 503;
the one agreed retry on 24 Dec brought 5 New York Herald front pages and ended at a broken connection. This is a small trial, not a sweep: it says nothing
about whether these papers hold unsolved ciphers.**

## Retry of 24 Dec 2026 (the only one allowed; it is used up)
`retry_run.py` was started once, by the command in `RETRY_PLAN.md`, and ran from 05:17:33 to 05:20:14 CST. 11 requests, one at a time: 6 for issue JSON on www.loc.gov,
5 for page texts on tile.loc.gov. The first ten answered 200. The eleventh took 52.5 s and broke off:

`IncompleteRead(7608 bytes read, 73736 more expected) https://www.loc.gov/resource/sn83030313/1874-04-20/ed-1/?fo=json&sp=1`

By the stop rules that ended the run. Nothing was sent afterwards, no image was asked for, and STOP files stand here, in the scratch folder and in its `retry_24dec/`.

| New York Herald, page 1 | Read by eye (OCR text) | Personal notices |
|---|---|---|
| 1866-02-04 | first 1,500 characters | none there; the page opens with news |
| 1866-04-02 | first 1,500 characters | none there; the page opens with news |
| 1866-04-18 | first 9,000 characters | none there; the page opens with news |
| 1866-10-05 | first 9,500 characters | whole column, at the head of the page: all in plain English |
| 1874-03-22 | from the heading "PERSONAL" to the end of the column | whole column: all in plain English, some under assumed names (Napoleon and Josephine, Magenta and Solferino) |

`detect.py` gave 13 hits on the five pages. All were looked at: prices, display lettering and OCR noise. The words cipher and cryptogram do not occur. No suspect.

What it settled:
- **The Herald's personal advertisements do stand on the front page**, in 1874 under the heading "PERSONAL" (columns 1 and 2, by the paper's own index), and on 5 Oct 1866 at the top of the page.
- The heading finder missed the 1866 column, because the OCR has no legible heading there. Reading the head of each front page is the safer way.
- `columns.txt` keeps 3,500 characters, less than the whole 1874 column; the cached page text has the rest.
- The issue JSON for sn83030313 has the expected shape, and its text link works.

Not covered: 7 of the 12 sample issues (1874-04-20, 08-12, 11-13 and all four of 1878) and all of steps B to G, so practically the whole plan.
No page image was opened on either day, because no suspect came up in the text.

## First trial: requests (23 Dec 2026, 07:55 to 08:33 CST, User-Agent `newspaper-research/1.0`, one at a time)
`requests.log` lists every one: 151 answered 200 (12 on www.loc.gov, 139 page texts on tile.loc.gov), 3 answered 503, 1 abandoned.
Pause from the end of one request to the start of the next: 6.5 s up to 08:19, then 9 s.

| Time | What happened |
|---|---|
| 08:18:13, 08:19:05 | 503 on two searches with `ops=~10`. The script's stop list did not cover 503, so it went on after the first |
| 08:19:12 | Run killed by the operator, probably with a third such search in flight. Only the first 6,000 bytes of the error pages had been checked for a challenge, and the pages were not saved |
| 08:19 to 08:29 | No requests. Fetcher changed: whole error body saved and scanned, stop at any status other than 200 or 404 |
| 08:33:11 | 503 on an ordinary phrase search ("personals in cipher"). STOP file written, nothing sent since |

The saved error page is the Library's own notice: "We're swamped and our servers are down ... Please try again in a few minutes". No 403, 429, CAPTCHA
or challenge page was met in this lane. Daniel has since allowed one
more try on 24 Dec 2026: see the section above. The two STOP files of 23 Dec were renamed `STOP.23dec` for it.

The page texts came from the word-coordinates URL that each search result gives, with `&full_text=1` added. That form is what the resource JSON lists as
`fulltext_service`; it was read there for one page and applied to the others. Without it the service drops one- and two-letter words.

## Queries and what was read
All with `dl=page`, 50 results a listing. "Read" means the whole page text went through the scripts.

| Query (`ops=PHRASE`) | Hits | Pages read | Dates of pages read | What they were |
|---|---|---|---|---|
| cannot be deciphered | 1,212 | 25 | 1822-1937 | bad handwriting, inscriptions, dead letters |
| mysterious cipher | 1,574 | 25 | 1878-1936 | a syndicated sermon, serial fiction, a film title |
| cryptogram found | 275 | 25 | 1887-1934 | Donnelly's Shakespeare book, fiction, a carved tree in Montana |
| cipher advertisement | 839 | 19 | 1878-1923 | the 1876 election telegrams, cables of 1900 and 1914-17, fiction |
| personal, New York Herald, 1866 / 1874 / 1878 | 386 / 2,114 / 1,562 | 30 (10 a year) | 1866-1878 | mostly the gossip column "Personal Intelligence" |
| personal, New York Herald, 1862 / 1870 / 1882 | 0 / 0 / 0 | 0 | - | empty answers; not established whether they are true zeros |

Not answered: "cipher advertisement personal column" and "cryptogram personal column" (`~10`), "personals in cipher".
Planned in `jobs3.json` and never sent: the Caesar, Atbash and reversed-word probes ("uif boe zpv", "gsv zmw blf", "eht dna uoy"), Herald front pages
1868-1896, and the phrases "following cipher", "following cryptogram", "letter written in cipher" and others.

## What was learned
- The search is loose. "cryptogram found" and "cipher advertisement" stood as adjacent words on none of the pages read for them.
- The 1,000-character extract in the search JSON is the top of the page, not the place of the match, so every hit costs one more request.
- `front_pages_only` was ignored: the Herald results were mostly inside pages. The advertisement column "Personal" was not reached.
- Herald OCR of 1866 is so poor that a letter cipher cannot be told from noise by script. The 1874 and 1878 pages are better.
- A search took about 40 to 60 s to answer, a page text about 1 s.

## Scripts
`locfetch.py` (the only door to loc.gov), `q.py`, `lib.py`, `run.py` (fetch), `ana.py`, `ana2.py` (offline detectors: letter strings unlike English, number runs near
a cipher word, set phrases). They were not tested before the trial. A test made afterwards, offline, shows that they were poor:
`ana2.py` found 12 to 15 per cent of real cipher notices put into held-out pages, with 25 false alarms a page. **So "no suspect" on the 124 pages is weak evidence.** `detect.py` replaces them (`RETRY_PLAN.md`). `index.jsonl` lists the pages read.
Texts are in the scratch folder `h3_us_papers2/cache`.

## Second pass over the 124 pages, offline (23 Dec, after the trial)
`detect.py` gave 312 hits. The 44 highest-ranked were looked at; the other 268 were not. One is real cipher text: a cross of letters and figures in the Evening Public
Ledger, 3 April 1916, p. 9 (sn83045211), which the first pass had missed. It belongs to a detective serial whose characters start to solve it on the same page
("continued tomorrow"), so it is not a lead. The rest were OCR noise, tables and box scores.

## Prior art
Two general web searches (Herald cipher personals; cryptograms in American murder cases) named Debosnys 1882-83, Gun Wa 1889 and an Ohio robbery of 1916. None was
looked for on loc.gov or vetted here.

## Left: nearly everything
All personal columns; spy, prisoner, murder and robbery cryptograms; unread cipher telegrams. `RETRY_PLAN.md` was tried and is closed; no further request is to be made for this lane without
a new decision by Daniel. `jobs3.json` is superseded.
