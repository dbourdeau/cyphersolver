# India ciphertext-correspondence sweep, pass 3 (2 Dec 2026)

Six agents searched in parallel under `BRIEF.md`; each wrote its own folder (`a_` to `f_`) with `NOTES.md`,
`candidates.json` and `key_leads.json`. The rows were combined here (`candidates.json`), checked against the leads and
catalogue by `merge.py`, and merged into `research/leads.json` as **leads 3956-3979 (24 rows)**. Three weak rows were held
back (`dropped_weak.json`). `key_leads.json` holds 25 key entries (not merged anywhere).
**Every row is scored from a description; no ciphertext image was seen for any of them** except the printed specimen of 3966.

## Vetted (open, vetting blocks in leads.json)
- **3966** Bentinck to Grenville, 1 Dec 1806: a 40-group specimen of a long figure letter is printed in IHRC Proceedings XVIII
  (text read). Twelve autograph letters in the Imperial Library, Calcutta; at least half a dozen coded. Barlow's 1807 cipher letters
  to Grenville (catalogue 1245, scans online) may share the system; untested.
- **3959** Mornington to Dundas, Mss Eur D623: cipher items with the key at /41. Lead 2153 (Minnesota) holds related decoded copies;
  not compared, so some of these may already be read.
- **3957** Ellis (Patna) to Carnac, Mss Eur F128/31: some letters in code, key at F128/68.
- Not vetted: the other 21 rows. 3973 (Hume, Ostend Company, 1730-33) is known only from a Dutch report page; the cipher letter
  itself is unseen and may not survive. 3963 (Malcolm to Harford Jones, 1800) has images on QDL (Cloudflare).

## What each part found
| Part | Work | Rows | Key leads |
|---|---|---|---|
| a_british_library | 42 queries, 2,777 BL records parsed; 'cypher' 458 hits, 'cipher' 765; capped at 700 results a query | 12 | 10 |
| b_printed_english | about 549 volume texts searched (IHRC, Poona Residency, Nagpur Residency, Fort William-India House, calendars); 138 of 481 titles in the third list | 7 | 4 |
| c_persianate_regional | 72 Metzger pages, Kirkpatrick, Rieu, Ethe, Calendar of Persian Correspondence, Hodgson catalogue; every coded Jaipur item has a reading | 0 | 3 |
| d_european_in_india | Dutch VOC index (55 phrases), DigitArq, Hatalkar French Records, Foster/Hedges/Roe | 4 | 5 |
| e_modern_frontier | 46 IA queries, 16 volumes grepped; almost every modern cipher found was read at the time | 2 | 1 |
| f_browser_portals | about 3,000 requests in Chrome and the pane; bot checks stopped EAP, QDL, vHMML and Abhilekh | 2 | 2 |

## Blocked or not done (next pass)
- **Needs the user once:** EAP "confirm you are human" check in Chrome (then read EAP023/1/1 files 180-199 and 302-480, including
  479 and 480); QDL Cloudflare check (File 3443/1914 Pt 5, IOR/L/PS/9/76/134 images); Fihrist bot check; CUDL WAF (lead 2903);
  vHMML Turnstile. Abhilekh Patal answers in Chrome but 403s after about 270 requests: retry at one request per 3 s
  (`keywords=cipher` pages 41-66, `title=cipher` pages 12-36; about 235 items of 1900-14 not screened).
- **Browser-only catalogues:** ANOM, FranceArchives, BnF NAF 9145-9195, Sri Lanka National Archives, Rigsarkivet Tranquebar,
  West Bengal State Archives Intelligence Branch, Tamil Nadu, Telangana and Maharashtra archives.
- **Not online as far as found:** Rajasthan State Archives catalogues (1992), Poona Residency originals at Maharashtra
  State Archives, the Bentinck papers (Nottingham, Pw Jb).
- **Series leads to check:** Bombay Secret and Political Proceedings (a French cipher letter seized 1778, key never found);
  IOR/L/PS/10/405/1 ff. 375-376 (secret-cipher telegrams, 1913); Hatalkar French Records vols V-VI (de Boigne, Nana Fadnavis
  cipher); La Nerolle cipher original (VOC inv. 8595, 8921, 8922); Danish Chiffernokler 1798; Mss Eur F132/19 and Parliamentary
  Papers 1886 vol. L (Mandalay 1879); Punjab Past and Present vol. 20 pt 2 p. 292 (Ghadr numerical code, Home Political 44/36, 1934);
  Add MS 45435 and the Anderson volumes (leads 3953-3955 batch).
- **Searches that did not work:** IA full-text search ANDs words and ignores phrase quotes (download the text and grep it);
  the BL facet `ssim` is ignored, use `f[collection_area_ssi][]`; NGMCP `allNGMCP:*term*` works but indexes titles only (cipher,
  cypher, code, secret, gudha, guptalipi, ankalipi: 0).
- **Prior art:** DECODE was checked only against the local dump of 19 Sept 2026; Tomokiyo's and Lasry's lists only by name grep.
