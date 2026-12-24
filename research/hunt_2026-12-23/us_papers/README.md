# Lane us_papers: American personal columns on loc.gov

**Result: not swept. loc.gov returned a bot challenge at the setup stage and the lane stopped. No newspaper page, page image or full OCR text
was read. The empty JSON files say nothing about whether these columns hold ciphers.**

## Requests made (23 Dec 2026, about 01:31 to 01:34 CST, User-Agent `newspaper-research/1.0`, 5 s pause after each scripted call)

| # | URL | Answer |
|---|---|---|
| 1 | www.loc.gov/robots.txt | 200 |
| 2 | chroniclingamerica.loc.gov/ocr.json (old bulk OCR index) | 308 to www.loc.gov/chroniclingamerica/ocr.json, which is 404 |
| 3 | www.loc.gov/apis/json-and-yaml/working-within-limits/ | 200 |
| 4 | www.loc.gov/collections/chronicling-america/?q=personals+cipher&dl=page&fo=json&c=5 | 200, route test only |
| 5 | www.loc.gov/apis/additional-apis/chronicling-america-api/ | 200 |
| 6 | www.loc.gov/collections/chronicling-america/datasets/ | **403, Cloudflare "Just a moment..." challenge** |
| 7 | www.loc.gov/collections/chronicling-america/titles/?q=new+york+herald&fo=json | 200, 212 titles, empty result list |

**Breach:** request 7 went out after the 403. Both calls were in one shell command with no check of the status between them. Nothing was sent
to any loc.gov host afterwards, and no browser, mirror or other host was tried.

Request 4 returned 5 of 12,520 pages (Vermont, Iowa, Alabama and Delaware papers), with an OCR extract of about 1,000 to 1,200 characters each.
They were not examined for ciphers. One web search was made for the bulk OCR location.

## Conditions the site states
- robots.txt: `Crawl-Delay: 5`; `/search` disallowed for all agents, `/collections/` not listed.
- Limits page: JSON API 20 requests a minute; text and image services 150 a minute; an hour's block when exceeded, restarted by any request
  made during the block. It warns that 429s and CAPTCHA pages can appear below those rates under heavy load.
- The same page carried a notice that the Library's sites are slower than normal.

## What a later run needs
- The old `ocr.json` index is gone. A 2026 Library presentation, as summarised by the web search, puts batch and bulk OCR on the `/datasets/` page, the one that
  gave the challenge. What it lists is not known.
- The JSON API answered before and after the challenge, so the block may cover only HTML pages. This was not tested; reopening the host is the
  coordinator's or Daniel's decision.
- Simplest route: a person opens the datasets page in a browser and saves the file list or the OCR batches for the wanted titles.
- Any script must check the status after every request and exit on the first refusal.

## Left: everything
New York Herald, Sun, Evening World, San Francisco Call, Chicago and St Louis papers, all years. Which of them Chronicling America holds, and for
which dates, was not established. Spy, prisoner and murder-case cryptograms: not searched. No finder script was written or tested.

**Decision, 23 Dec 2026:** Daniel allowed the JSON data service only, slowly, stopping for good at a refusal. Lane `us_papers2` runs under that rule.
