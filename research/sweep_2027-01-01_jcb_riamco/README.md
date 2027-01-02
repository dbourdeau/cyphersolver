# John Carter Brown Library (RIAMCO finding aids) sweep (2027-01-01)

Run by William L. L. Williams V (willwilliams111) with Gemini (searches) and Claude Opus 5.5 (Anthropic; checks and write-up), 1 Jan 2027.
Catalogue searches only: no images were opened or requested. One request at a time, at least 2 s apart, honest
User-Agent; any host that answered 403, 429, 503 or a bot check was left at its first answer (listed below).

The text below is the searcher's report, kept as written apart from formatting; the "Finds" summary and
`candidates.json` / `key_leads.json` are Claude's reading of it, checked against the repo copies of catalogue.json,
research/leads.json, RESULTS.md and the targets/ and research/ folder names.

## 1. Repo Prior-Work Check (dbourdeau/cyphersolver, branch main)

Checked read-only via GitHub raw/API on 2027-01-01:

- catalogue.json (8,503 entries): 0 hits for john carter brown, jcblibrary, riamco.
- research/leads.json (1,685 entries): 0 hits for john carter brown, jcblibrary, riamco.
- RESULTS.md: 0 hits.
- docs/_claims_remote.json: 0 hits.
- targets/ (first 1,000 items returned by GitHub Contents API): only browne1656hyde (substring brown, unrelated).
- research/ (first 1,000 items): 0 prior JCB / RIAMCO sweeps.

## 2. Term-by-Term Hit Count Table — RIAMCO (www.riamco.org, scoped to fq=institution_s|John Carter Brown Library)

*Host status:* *www.riamco.org* *returned HTTP 200 on all 21 queries (2.1s delay, honest UA).* *search.library.brown.edu* *returned HTTP/2 503 on first request (stopped immediately, 0 retries).* *brown.primo.exlibrisgroup.com* *JCB Primo REST API returned HTTP 403 on first request (stopped immediately, 0 retries).*

| **Search Term** | **HTTP** | **Finding Aid / Component Links Returned** | **Notes** |
| --- | --- | --- | --- |
| cipher | 200 | 1 finding aid + 1 item (US-RPJCB-MSAmer, Box 2 Folder 69) |  Total counter text absent in HTML; 2 unique /render?eadid= links |
| cypher | 200 | 1 finding aid + 3 items (US-RPJCB-BFBR02, Box 1091 Folders 6–8) |  All 3 are arithmetic cyphering books (noise) |
| ciphered | 200 | 1 finding aid + 1 item (US-RPJCB-MSAmer, Box 2 Folder 69) |  Stemmed match to Cipher Book |
| "in cipher" | 200 | 1 finding aid + 1 item (US-RPJCB-MSAmer, Box 2 Folder 69) |  Same item |
| decipher | 200 | 0 |  No results |
| deciphered | 200 | 0 |  No results |
| cryptogram | 200 | 0 |  No results |
| "secret writing" | 200 | 0 |  No results |
| "invisible ink" | 200 | 0 |  No results |
| "sympathetic ink" | 200 | 0 |  No results |
| code letter | 200 | 0 |  Split per code rule |
| code telegram | 200 | 0 |  Split per code rule |
| code diary | 200 | 0 |  Split per code rule |
| shorthand | 200 | 1 finding aid + 1 item (US-RPJCB-MSAmer, Box 2 Folder 15) |  Two sermons in shorthand |
| "key to" | 200 | 1 finding aid + 1 item (US-RPJCB-MSAmer, Drawer 1 Folder Unknown) |  Noise (Danish regulations) |
| chiffre | 200 | 0 |  No results |
| chiffré | 200 | 0 |  No results |
| cifra | 200 | 0 |  No results |
| cifrado | 200 | 0 |  No results |
| Ziffer | 200 | 0 |  No results |
| chiffriert | 200 | 0 |  No results |

## 3. Qualifying Cipher Candidates Table (Opened Verbatim)

| **Title** | **Date** | **Shelfmark** | **Exact Catalogue Words** | **Verbatim Link** | **Digitised (Yes/No)** |
| --- | --- | --- | --- | --- | --- |
| Northampton: Cipher Book | 1775-3-16-1775-5-3 | US-RPJCB-MSAmer, Box 2, Folder 69 | Box 2, Folder 69 Northampton: Cipher Book 1 folder 1775-3-16-1775-5-3 *(Warning: may be an 18th-century arithmetic ciphering book rather than cryptographic cipher; no scope note present in inventory.)* | [RIAMCO US-RPJCB-MSAmer Box 2 Folder 69](https://www.riamco.org/render?eadid=US-RPJCB-MSAmer&view=inventory#aspace_050fd6fc095ed34f7594934b65fc8681) | No (no digital links in finding-aid entry) |
| Northampton: Two sermons in shorthand (nos. 699+700) | 1762-11-21 | US-RPJCB-MSAmer, Box 2, Folder 15 | Box 2, Folder 15 Northampton: Two sermons in shorthand (nos. 699+700) 1 folder 1762-11-21 *(Shorthand, not confirmed cipher.)* | [RIAMCO US-RPJCB-MSAmer Box 2 Folder 15](https://www.riamco.org/render?eadid=US-RPJCB-MSAmer&view=inventory#aspace_78ffe4cba3decf870eae4a578cc73822) | No (no digital links in finding-aid entry) |

## 4. Noise Summary

- **US-RPJCB-BFBR02 Box 1091, Folders 6, 7, 8** (December 1791-April 1792, 1785, 1780s; Accounting Records, Moses Brown Cyphering Book / Accounting Records, Cyphering Book): **Confirmed non-cipher noise.** General Note states verbatim: *"Cyphering books contain mathematical exercises done by younger members of a family business as part of their education in accounting principles."*
- **US-RPJCB-MSAmer Drawer 1, Folder Unknown** (1785-06-28; Notte des reglemens, rescripts, avertissemens que a emanés des différens departements [...] de Copenhague): **Confirmed non-cipher noise** ("key to" match only; Danish maritime/trade regulations).

## 5. UNSEEN / GAPS

- **search.library.brown.edu (Brown University Josiah):** Returned **HTTP/2 503** on first request; **STOPPED immediately** (zero retries). Unswept.
- **brown.primo.exlibrisgroup.com (JCB Primo REST API):** Returned **HTTP 403** on first request; **STOPPED immediately** (zero retries). Unswept.
- **americana.jcblibrary.org (JCB Americana digital collection):** Search landing page (https://americana.jcblibrary.org/search/?q=cipher) returned **HTTP 200** once; full term sweep was blocked by a local sandbox command policy denial (POLICY_DECISION_DENY). Unswept.
- **Physical inspection needed:** US-RPJCB-MSAmer Box 2, Folder 69 (Northampton: Cipher Book) has no scope note or scan online; cannot confirm whether cryptographic or arithmetic without reading-room inspection.



## Finds (Claude's reading)

- **No cipher target.** `candidates.json` is `[]`. One key lead (`key_leads.json`): "Northampton: Cipher Book", 1775,
  Box 2 Folder 69, probably an arithmetic ciphering book; unseen. The "cyphering books" in the Brown family business
  records are arithmetic exercises (the finding aid says so). Two sermons in shorthand, 1762: ordinary shorthand.
