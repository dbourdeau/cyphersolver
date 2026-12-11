# f_browser_portals (pass 3, 2 Dec 2026): browser-only portals

Work in progress; written as I go.

## Route status (what opened, what did not)

| Source | Pane | Chrome | Notes |
|---|---|---|---|
| EAP `eap.bl.uk/search?...` and `/search-results?...` | AWS WAF "Let's confirm you are human" (HTTP 405, a "Begin" CAPTCHA) | same | Stopped there; not clicked. Search is closed to me. |
| EAP `eap.bl.uk/project/EAP023` and `eap.bl.uk/archive-file/EAP023-1-1-<n>` | opens, text readable | not needed | **Route that works:** file pages (reference with dashes) answer a same-origin `fetch` at 1 request / 0.9 s. Used to read every EAP023/1/1/n title and description (see below). |
| Abhilekh Patal `www.abhilekh-patal.in/Category/Search/AdvanceSearchV3?...` | 404 for `/jspui/...`; correct route is `/Category/Search/...` | **answers** (no bot check today) | Use a same-origin `fetch` inside the Chrome tab, `PaginationScroll?...&number=N&viewtype=list` with header `X-Requested-With: XMLHttpRequest`. The year filter parameter is unknown (a guessed `specificFromYear` gives HTTP 500). `sort=dc.date.issued,asc` works, but it sorts as a string, so pre-1915 items are scattered through the pages: the whole query must be paged. A javascript_tool result containing a URL or GUID is blocked ("Cookie/query string data"): strip ids before returning. |
| QDL `www.qdl.qa` | Cloudflare "Just a moment" (403), did not pass in 8 s | see below | Not clicked. |
| NGMCP `catalogue.ngmcp.uni-hamburg.de` | opens; form search works | - | The home-page form builds `allNGMCP:*term*` (wildcards both sides needed; the pass-1 plain query returned 0). |
| vHMML | home opens; `/readingRoom/search?q=` 403 "Turnstile validation failed" | not tried | Blocked. |
| jainqq.org | opens (Jain canon text search only) | - | No manuscript catalogue; not searched. |
| kobatirth.org (Koba) | home opens | - | No item search seen on the home page; not searched. |
| Digital South Asia Library | opens | - | Site search is a Google CSE; not item-level; not searched. |
| Kerala State Archives | opens | - | No catalogue or search link found; not searched. |
| Tamil Nadu Archives `tnarch.gov.in`, Telangana `tsarchives.telangana.gov.in`, Maharashtra `abhilekh.maharashtra.gov.in` | navigation denied/failed in the pane | not tried | Unreachable from here. |
| Roja Muthiah (rmrl.in) | opens | - | Tamil printed-heritage digital library; no cipher search; not searched. |
| IGNCA | home opens | - | Not searched. |

## Results by task

### 1. EAP
- Search (`/search?...`, `/search-results?...`) answers only an AWS WAF "Begin" check in the pane and in Chrome: not clicked. 0 searches run.
- File pages `https://eap.bl.uk/archive-file/EAP023-1-1-<n>` opened and a same-origin fetch read titles and the first 700 characters of descriptions for 316 of the 515 EAP023/1/1 files (1-179, 200-301, 481-515; 516 and up are 404). Then the site began to answer HTTP 202 (a challenge) with no body; the fetchers were killed and the host stopped. **Unread: files 180-199 and 302-480** (this includes 479 and 480, so the other Mahanubhava volumes there were not checked).
- Hits among the 316: none. A regex for cipher, cypher, secret, crypt, code(d), unidentified, undecipher, encrypt, sakala, sundari, anka lipi, shunya, riddle, unknown/special script, illegible, kut/gudh gave 0 matches in the descriptions. No title named Mahanubhav in the read ranges (the Mahanubhav files are 479/480 and probably in the unread block).
- EAP023/1/1/480 (Mahanubhav texts, 192 images, read in the pane before the block): a bound volume of 12 texts, first six "unidentified Mahanubhav texts", then Bhagavadgita, Dattastotra, Jnanabhaskar, Jnanakalanidhi, Narvilap, Kasturi Tilak. Script listed as Devanagari. No cipher stated. Images not viewed (page images are fetched by curl per the brief; not done here).
- Next pass: needs a human to clear the EAP check once in Chrome, then read 180-199 and 302-480 (3 requests/s was too fast: the 202 came after about 300 requests at 5 parallel workers; use one worker, 1.5 s apart).

### 2. Abhilekh Patal (answers in Chrome, no login; pane gets 404 only because I used the old /jspui route first)
- Harvested by same-origin fetch in Chrome, sort `dc.date.issued,asc` (a string sort: pre-1915 items are scattered through all pages, so the early-stop I used was wrong for K2/T2).
  - `keywords=cypher`: 1,660 hits, all 166 pages read, 1,658 rows; 285 are pre-1915, 50 pre-1900.
  - `keywords=cipher`: 662 hits, pages 0-40 of 67 read (409 rows, 43 new pre-1915 not in the first set); pages 41-66 blocked.
  - `title=cipher`: 365 hits, pages 0-11 of 37 read (65 rows); pages 12-36 blocked.
  - `title=cypher` (4,508): not repeated (pass 1 read to 1915); a fetcher started on it was killed after about 32 pages.
  - The portal then answered **403** to PaginationScroll (WAF rate limit, about 270 requests at 1 per second plus 3 test calls). Stopped, as the brief says. A year filter parameter was not found (guesses give 500).
- Pre-1900 items checked: all but those below were already leads/candidates (Secret Consultations 1779-1813, 1853 Russian letters, etc.) or are cypher-code administration (Indian Cypher Code acknowledgments 1883-1888, 1895 revised code, 1880 telegraph code, 1855 telegraph letters, 1872 safe custody).
- **New rows:** NAIDLF03365925 (1871, "telegram from Colonel Herbert cannot be translated here") and NAIDLF03113588 (1867, message held by the Atlantic cable as code or cypher). Description only.
- **Key leads:** 1857 copy of Macnaghten's secret cipher code (NAIDLF01985337, Hyderabad Resident, Cons. 30 Oct 1857 No. 54); 1857 telegraph vocabulary papers (NAIDLF00856640, NAIDLF03901073).
- Weak, not rows (keyword Cypher only, no sign of ciphertext): NAIDLF00579212 (1879 Herat, Foreign Secret Supplementary Progs 493-95, 4 pp); NAIDLF02686917 (1857 Bombay Secretary letter, Foreign Secret Cons. 28 Aug 1857 No. 320, 5 pp); NAIDLF00573671 (1886 "Russians in possession of English Cipher Code", 8 pp, administrative but notable); NAIDLF00573111 (1886 Afghan Boundary Commission cipher code); NAIDLF01230812 / PR_000006129335 / PR_000004229704 (1857 Home Public Proceedings, 686 pp, keyword Cipher, a whole-year volume); NAIDLF01012910/-11 (1843-44 "20 Division Out", telegram-form keywords); NAIDLF03366847 (1879 News from Teheran), NAIDLF00579372 and NAIDLF00579700 (1879-80 Kabul telegram files; plain telegrams likely). 1900-1914 pre-1915 items (about 235) were not screened beyond the count: Cypher Bureau and telegraph administration dominate by title.
- Not done: Foreign/Secret/Political restriction by department for the 235 post-1900 items; 'Press Lists' queries; remaining K2/T2 pages.

### 3. QDL
Cloudflare "Just a moment" in both the pane and Chrome (403): not passed, not clicked. 0 queries. Web search results show QDL has 1870-71 India abstract volumes that mention cypher telegram rates; no ciphertext found there.

### 4. Other portals (opens / searchable / terms / hits)
- NGMCP Indic catalogue: opens; form search works with `allNGMCP:*term*`; searchable on titles and metadata only. Terms (hits): cipher 0, cypher 0, code 0, coded 0, secret 0, cryptic 0, cryptograph 0, encrypt 0, undeciphered 0, gudha 0, guptalipi 0, ankalipi 0, gopya 0, kuta 0, sandhya 0 ; koda 9 (kodanda etc.), gūḍha 5 (Nirgūḍhajñānasadbhāva, Viṣṇugūḍhaprayoga: titles of tantric/ritual works, not ciphers), mudra 24, kūṭa 33, varṇamālā 26, gupta 53 (Transitional Gupta script and Citragupta titles), script "unk." 0. Control `tantra` 6,082. Conclusion: no cipher indexing by name; the earlier "0 for everything" was the query form.
- vHMML: opens; search 403 "Turnstile validation failed". Blocked.
- jainqq.org, kobatirth.org, DSAL, Roja Muthiah, IGNCA, Kerala State Archives: home pages open; no manuscript or record search for cipher found or used; not searched.
- Tamil Nadu Archives, Telangana State Archives, Maharashtra Abhilekh: navigation failed from the pane (not tried in Chrome). Rajasthan Bikaner, Punjab State Archives: not tried (time). Jain Heritage Centres, eGangotri: not tried (eGangotri is on the Internet Archive full-text route).

## Needs the user
- eap.bl.uk (Chrome tab): clear the "Let's confirm you are human" check once, then the remaining EAP023 files and any EAP search.
- www.qdl.qa (Chrome tab): Cloudflare check.
- abhilekh-patal.in: rate-limit 403 now; try again after some hours at one request per 3 s.
