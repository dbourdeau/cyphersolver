# Prior-art search — `kopp1920no694` (SALAMBO Key 10, catalogue 6636)

Target:
- **Catalogue 6636**: Viktor Kopp (Berlin) to Georgy Chicherin (Moscow), Funkspruch no. 694 of 9 December 1920 (relayed 10/12), indicator `10484` (484 cells), CAW-WBH NDWP Division II, `I.301.8.660`, part 5, PDF pp. 96–98 top (Toruń 5062, fols. 656–658).

## Prior cryptanalytic work (key reused)
- **SALAMBO Key 10 (`W = 24`)** was first recovered and published by **Andrew Beling (`ajbeling`), 13 December 2026**, in `targets/kopp1920/supplement-771-772/data/772.key` (on Berlin dispatch no. 772 of 17 December 1920, indicator `10264`).
- The same unchanged order was subsequently confirmed on `targets/kopp1920no565` (dispatch no. 565 of 24 November 1920, indicator `10443`, catalogue 11188, issue `#4291`, 26 December 2026, Vincent Johansson).
- The SALAMBO 5-digit indicator rule (`KKLLL`: first two digits = key number, last three = cell count) was formulated by **Feng-Yi (Hamilton) Wang (`agp1p7`)** in PR `#3206`.

## Sources searched for catalogue 6636 (2026-12-27 and 2026-12-28)

| Source | Query / check | Result |
|---|---|---|
| Cyphersolver repository (`upstream/main` `6c8abc958b`) and open catalogue / `research/` sweep notes (`wbh_a`, `wbh_d`, `wbh660_05`) | Searched for `6636`, `10484`, `no. 694`, `kopp1920no694` | `6636` listed only as `open` with no prior transcription or reading (`10484` appears only as an unrelated 5-digit group in a SWET key-test file). |
| CAW-WBH `I.301.8.660/5` scans (pp. 76–140) | Inspected pp. 96–98 and adjacent sheets | No contemporary Polish Cipher Bureau decipherment survives on or beside Toruń 5062. Preceding dispatch no. 693 (`6635`, indicator `21486`, pp. 94–96) remains unread. |
| *Dokumenty vneshnei politiki SSSR* (`DVP SSSR`, Vols. II & III, Moscow 1958–1959, full OCR texts) | Searched dates `9–10 декабря 1920`, `694`, `Эйдук`, `Копп`, `разные заказы`, `покупки Эйдука`, `172 миллион`, `девяносто миллион`, `дезорганизует работу`, `критическое положение` | **0 matches** to dispatch 694 (1 unrelated hit for `критическое положение` in an earlier Entente note). |
| Google Books volume feed (`https://www.google.com/books/feeds/volumes`, sequential queries, 2026-12-28) | `"разные заказы и платежи" "миллионов марок"`, `"покупки Эйдука" "миллионов"`, `"покупки Эйдука"`, `"дезорганизует работу" "критическое положение" "марок"`, `"разные заказы и платежи" "Копп"`, `"Копп" "694" "декабря 1920"`, `"Nowik" "694" "Kopp"`, `"salambo" "68752" OR "10484" OR "68226"` | All HTTP 200; **0 matches** to dispatch 694. (Georgy Solomon's memoir *Среди красных вождей* mentions Eiduk's Berlin purchasing role in general terms, not this telegram.) |
| Polish print index (`PRINT_INDEX.tsv`), DECODE, Cryptiana (Tomokiyo), `ww1ciphers.com` (its Soviet lists, 1919–1922, opened again in review on 28 December 2026: no reading of this radiogram in the list of transposition messages), Zenodo, GitHub, public web searches | Checked for `6636`, `10484`, and decoded Russian phrases | No prior reading or printed text located. |

## Unchecked archives (why `prior_solution.exists` stays `"unknown"`)

- UK National Archives `HW 12` (GC&CS diplomatic decrypts, December 1920) — offline, not digitized.
- Moscow archives (AVP RF / RGASPI outgoing or received file copies of Berlin no. 694) — offline, unchecked.
- Unindexed print monographs in Russian or Polish.
