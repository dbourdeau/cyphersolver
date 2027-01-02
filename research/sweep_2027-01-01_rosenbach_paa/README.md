# Rosenbach Museum and Library (Philadelphia Area Archives) sweep (2027-01-01)

Run by William L. L. Williams V (willwilliams111) with Gemini (searches) and Claude Opus 5.5 (Anthropic; checks and write-up), 1 Jan 2027.
Catalogue searches only: no images were opened or requested. One request at a time, at least 2 s apart, honest
User-Agent; any host that answered 403, 429, 503 or a bot check was left at its first answer (listed below).

The text below is the searcher's report, kept as written apart from formatting; the "Finds" summary and
`candidates.json` / `key_leads.json` are Claude's reading of it, checked against the repo copies of catalogue.json,
research/leads.json, RESULTS.md and the targets/ and research/ folder names.

## 1. Repo Prior-Work Check (dbourdeau/cyphersolver, branch main)

Checked read-only via GitHub raw/API on 2027-01-01:

- catalogue.json (streamed via curl, exit 0): **2 hits** referencing Rosenbach:

- Line 17768: *"Rosenbach Telegraphic History holds Maury-Taylor telegrams of Nov 1864-Feb 1865"*
- Line 17792: *"The Rosenbach Maury-Taylor telegrams are different, Nov 1864-Feb 1865 plain transcripts."*
- RESULTS.md (streamed via curl, exit 0): **2 hits** referencing Rosenbach:

- Line 1675: targets/maury1864b/ — notes 22 Nov 1864 telegram is a later copy of Rosenbach **AMs 434/16** (published 2014).
- Line 1683: targets/maury1864/ — Dabney H. Maury -> Gen. G. T. Beauregard, 13 Nov 1864, **The Rosenbach, *The telegraphic history of the Civil War, 1861–1865*, AMs 434/16** (deciphered with COMPLETEVICTORY).
- research/leads.json (streamed via curl, exit 0): **1 hit** mentioning "Rosenbach" (line 7577 — **different person/context**: Queen Christina's 1668 letters to Rosenbach, H 258, not the Philadelphia museum).
- docs/_claims_remote.json: **0 hits**.

## 2. Term-by-Term Hit Count Table

Both direct Rosenbach catalogues stopped on first probe:

- **Rosy (Library Catalog):** https://rosenbach.kohacatalog.com/ -> HTTP 200, <title>Making sure you're not a bot!</title> (bot-check — **STOPPED after 1 req**).
- **Phil (Object Catalog):** https://rosenbach.catalogaccess.com/ -> **HTTP 403** (PastPerfect - Error Page — **STOPPED after 1 req**).

Fallback swept cleanly: **Philadelphia Area Archives** (https://findingaids.library.upenn.edu/records.json, facet f[endpoint_ssi][]=Rosenbach, which covers **12 Rosenbach finding aids**, including Rosenbach_RML.THURLOE John Thurloe papers, Rosenbach_RML.NEWSPAIN, Rosenbach_RML.PERU, Rosenbach_RML.GRATZ, Rosenbach_RML.CONRAD, Rosenbach_RML.LENNIG, Rosenbach_RML.MCD, Rosenbach_RML.ACOSTA, Rosenbach_RML.RCO, Rosenbach_RML.ROFAM, Rosenbach_RML.RUSH, Rosenbach_RML.OREGON).

| **Term** | **Search URL** | **HTTP Status** | **Hit Count** | **Notes** |
| --- | --- | --- | --- | --- |
| cipher | [PAA Rosenbach cipher](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=cipher&search_field=all_fields&per_page=25) | 200 | 0 |   |
| cypher | [PAA Rosenbach cypher](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=cypher&search_field=all_fields&per_page=25) | 200 | 0 |   |
| ciphered | [PAA Rosenbach ciphered](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=ciphered&search_field=all_fields&per_page=25) | 200 | 0 |   |
| "in cipher" | [PAA Rosenbach "in cipher"](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=%22in+cipher%22&search_field=all_fields&per_page=25) | 200 | 0 |   |
| decipher | [PAA Rosenbach decipher](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=decipher&search_field=all_fields&per_page=25) | 200 | 1 | Peruvian and other South American manuscripts — paleography noise (see Section 4). |
| deciphered | [PAA Rosenbach deciphered](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=deciphered&search_field=all_fields&per_page=25) | 200 | 0 |   |
| cryptogram | [PAA Rosenbach cryptogram](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=cryptogram&search_field=all_fields&per_page=25) | 200 | 0 |   |
| "secret writing" | [PAA Rosenbach "secret writing"](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=%22secret+writing%22&search_field=all_fields&per_page=25) | 200 | 0 |   |
| "invisible ink" | [PAA Rosenbach "invisible ink"](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=%22invisible+ink%22&search_field=all_fields&per_page=25) | 200 | 0 |   |
| "sympathetic ink" | [PAA Rosenbach "sympathetic ink"](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=%22sympathetic+ink%22&search_field=all_fields&per_page=25) | 200 | 0 |   |
| code letter | [PAA Rosenbach code letter](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=code+letter&search_field=all_fields&per_page=25) | 200 | 0 |   |
| code telegram | [PAA Rosenbach code telegram](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=code+telegram&search_field=all_fields&per_page=25) | 200 | 0 |   |
| code diary | [PAA Rosenbach code diary](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=code+diary&search_field=all_fields&per_page=25) | 200 | 0 |   |
| shorthand | [PAA Rosenbach shorthand](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=shorthand&search_field=all_fields&per_page=25) | 200 | 0 |   |
| "key to" | [PAA Rosenbach "key to"](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=%22key+to%22&search_field=all_fields&per_page=25) | 200 | 2 | New Spain and Early Independent Mexico manuscripts and Peruvian and other South American manuscripts (phrase not present in rendered top-level HTML — likely inside unrendered sub-index/PDF). |
| chiffre | [PAA Rosenbach chiffre](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=chiffre&search_field=all_fields&per_page=25) | 200 | 0 |   |
| chiffré | [PAA Rosenbach chiffré](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=chiffr%C3%A9&search_field=all_fields&per_page=25) | 200 | 0 |   |
| cifra | [PAA Rosenbach cifra](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=cifra&search_field=all_fields&per_page=25) | 200 | 0 |   |
| cifrado | [PAA Rosenbach cifrado](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=cifrado&search_field=all_fields&per_page=25) | 200 | 0 |   |
| Ziffer | [PAA Rosenbach Ziffer](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=Ziffer&search_field=all_fields&per_page=25) | 200 | 0 |   |
| chiffriert | [PAA Rosenbach chiffriert](https://findingaids.library.upenn.edu/records.json?f%5Bendpoint_ssi%5D%5B%5D=Rosenbach&q=chiffriert&search_field=all_fields&per_page=25) | 200 | 0 |   |

## 3. Qualifying Cipher Candidates Table

**Empty result** in the 12 Rosenbach finding aids indexed in Philadelphia Area Archives (findingaids.library.upenn.edu). No qualifying cipher item was returned (direct catalogues Rosy & Phil are UNSEEN).

## 4. Noise Summary

- Peruvian and other South American manuscripts (Rosenbach_RML.PERU, hit on decipher): refers strictly to paleographic reading of names/abbreviations: *"verify signatures, or decipher names"* and *"where place names have been abbreviated, and I cannot decipher or ascribe a location"*.
- "key to" hits on Rosenbach_RML.PERU and Rosenbach_RML.NEWSPAIN: exact phrase "key to" returned 0 matches in the rendered top-level HTML of both pages (unverified inside linked PDF collection guides).

## 5. UNSEEN / GAPS

- Request counts & stops:

- www.rosenbach.org: **1** request (HTTP 200, link discovery).
- rosenbach.kohacatalog.com: **1** request (HTTP 200, Making sure you're not a bot! — **STOPPED**, zero retries).
- rosenbach.catalogaccess.com: **1** request (HTTP 403 — **STOPPED**, zero retries).
- findingaids.library.upenn.edu: **31** requests (all HTTP 200, 0 stops; includes 21 Rosenbach term queries + collection/detail/Hagley checks).
- **UNSEEN:** All of Rosy (rosenbach.kohacatalog.com) and Phil (rosenbach.catalogaccess.com), plus Rosenbach's PDF collection guides hosted on rosenbach.org/s/*.pdf, civilwar.rosenbach.org, and pabweb.philadelphiabuildings.org:8080 (MO: Manuscripts Online). Note that Rosenbach_RML.THURLOE (John Thurloe papers) returned 0 hits for all 21 terms at the finding-aid level, which does not exclude item-level ciphers inside Rosy/Phil.



## Finds (Claude's reading)

- **No cipher target.** `candidates.json` is `[]`. In the 12 Rosenbach finding aids on
  Philadelphia Area Archives, 19 of the 21 terms returned 0; "decipher" (1) and "key to" (2) are noise (section 4). Rosenbach's own catalogues (Rosy, Phil) stopped at the first request (bot check, 403).
  The known Rosenbach cipher material (the Maury-Taylor telegrams, AMs 434/16) is already in `targets/maury1864/` and
  `targets/maury1864b/`.
