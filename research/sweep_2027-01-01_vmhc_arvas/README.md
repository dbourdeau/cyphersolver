# Virginia Museum of History and Culture (ARVAS) sweep (2027-01-01)

Run by William L. L. Williams V (willwilliams111) with Gemini (searches) and Claude Opus 5.5 (Anthropic; checks and write-up), 1 Jan 2027.
Catalogue searches only: no images were opened or requested. One request at a time, at least 2 s apart, honest
User-Agent; any host that answered 403, 429, 503 or a bot check was left at its first answer (listed below).

The text below is the searcher's report, kept as written apart from formatting; the "Finds" summary and
`candidates.json` / `key_leads.json` are Claude's reading of it, checked against the repo copies of catalogue.json,
research/leads.json, RESULTS.md and the targets/ and research/ folder names.

## 1. Repo Prior-Work Check (dbourdeau/cyphersolver, branch main)

Checked read-only via GitHub raw/API on 2027-01-01:

- catalogue.json (8,503 entries): 0 hits for VMHC / Virginia Historical Society.
- research/leads.json (1,685 entries): 0 hits.
- RESULTS.md: 0 hits.
- docs/_claims_remote.json: 0 hits.
- targets/ (first 1,000 items returned by GitHub Contents API, truncated alphabetically at targets/figaro1879dia): 0 hits.
- Prior repo research notes checked: research/sweep_2026-11_us_blocked/README.md (3 Nov 2026: ARVAS covered; vmhc.catalogaccess.com returned an error page) and research/sweep_2026-11-14_us_gaps/README.md (not re-run).

## 2. Term-by-Term Hit Count Table

Source: ARVAS (formerly Virginia Heritage, search.arvasarchive.org), filtered strictly to f[repository][]=Virginia+Historical+Society (1,440 indexed finding-aid records).

| **Term** | **Search URL** | **HTTP Status** | **Hit Count** | **Notes** |
| --- | --- | --- | --- | --- |
| cipher | [ARVAS cipher](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=cipher) | 200 | 0 | All-ARVAS unfiltered cipher = 82 hits (mostly UVa/W&M) |
| cypher | [ARVAS cypher](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=cypher) | 200 | 0 |   |
| ciphered | [ARVAS ciphered](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=ciphered) | 200 | 0 |   |
| "in cipher" | [ARVAS "in cipher"](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=%22in%20cipher%22) | 200 | 0 |   |
| decipher | [ARVAS decipher](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=decipher) | 200 | 0 |   |
| deciphered | [ARVAS deciphered](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=deciphered) | 200 | 0 |   |
| cryptogram | [ARVAS cryptogram](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=cryptogram) | 200 | 0 |   |
| "secret writing" | [ARVAS "secret writing"](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=%22secret%20writing%22) | 200 | 0 |   |
| "invisible ink" | [ARVAS "invisible ink"](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=%22invisible%20ink%22) | 200 | 0 |   |
| "sympathetic ink" | [ARVAS "sympathetic ink"](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=%22sympathetic%20ink%22) | 200 | 0 |   |
| code letter | [ARVAS code letter](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=code%20letter) | 200 | 1 | vihi_vih00017 |
| code telegram | [ARVAS code telegram](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=code%20telegram) | 200 | 1 | vihi_vih00017 (same record) |
| code diary | [ARVAS code diary](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=code%20diary) | 200 | 1 | vihi_vih00017 (same record) |
| shorthand | [ARVAS shorthand](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=shorthand) | 200 | 0 |   |
| "key to" | [ARVAS "key to"](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=%22key%20to%22) | 200 | 0 |   |
| chiffre | [ARVAS chiffre](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=chiffre) | 200 | 0 |   |
| chiffré | [ARVAS chiffré](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=chiffr%C3%A9) | 200 | 0 |   |
| cifra | [ARVAS cifra](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=cifra) | 200 | 0 |   |
| cifrado | [ARVAS cifrado](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=cifrado) | 200 | 0 |   |
| Ziffer | [ARVAS Ziffer](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=Ziffer) | 200 | 0 |   |
| chiffriert | [ARVAS chiffriert](https://search.arvasarchive.org/catalog.json?f%5Brepository%5D%5B%5D=Virginia+Historical+Society&per_page=100&q=chiffriert) | 200 | 0 |   |

## 3. Qualifying Cipher Candidates Table

| **Title** | **Date** | **Shelfmark** | **Exact Catalogue Words** | **Verbatim Link** | **Digitised (Yes/No/Unknown)** |
| --- | --- | --- | --- | --- | --- |
| A Guide to the Wickham Family Papers, 1754-1977 | n.d. (within 1754–1977 collection; adjacent items dated 1863 and 1886) | ARVAS ID vihi_vih00017 (VMHC Mss shelfmark not shown on finding-aid HTML; UNSEEN) | "a code book, n.d., used for messages between Wickham and C. T. Dabney" | [ARVAS vihi_vih00017](https://search.arvasarchive.org/catalog/vihi_vih00017) | Unknown |

## 4. Noise Summary

Only 1 distinct VHS/VMHC record matched any of the 21 terms (vihi_vih00017), and it is listed as a qualifying candidate above. No arithmetic ciphering books, monograms, or printed telegraph codes were returned in the VHS/VMHC ARVAS slice.

## 5. UNSEEN / GAPS

- **Requests made:** search.arvasarchive.org = 30 requests (1 initial probe with IncompleteRead, 1 unfiltered catalog.json?q=cipher, 1 facet check repository_ssim.json, 1 repository.json, 2 prefix checks, 21 term queries, 3 fetches of vihi_vih00017). virginiahistory.org = 2 requests (/ and /research, HTTP 200). virginiahistory.lucideahost.com = 1 request (/librarycollections/final/portal.aspx, HTTP 404).
- **VMHC own library/museum catalogue:** virginiahistory.lucideahost.com/librarycollections/final/portal.aspx returned HTTP 404 (not found). VMHC's internal library catalogue outside ARVAS was not searched (UNSEEN).
- **Wickham Family Papers (vihi_vih00017):** Exact VMHC Mss call number not present in the rendered ARVAS page; not invented. Whether the code book is manuscript or printed and whether any coded messages survive alongside it is UNSEEN.



## Finds (Claude's reading)

- **No cipher target.** `candidates.json` is `[]`. One key lead (`key_leads.json`): the Wickham Family Papers list
  "a code book, n.d., used for messages between Wickham and C. T. Dabney". Unseen.
- Earlier note: `research/sweep_2026-11_us_blocked/` (3 Nov 2026) found VMHC's own catalogue unreachable; that is still so
  (portal 404). ARVAS answered normally this time.
