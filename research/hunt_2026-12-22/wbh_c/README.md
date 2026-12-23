# Lane wbh_c: CAW-WBH I.301.8.654-672 (except 660), 22 Dec 2026

## Route
The coordinator's downloader put the finished PDFs in the scratchpad (`wbh2/`, from web.archive.org `id_` captures). This lane made no web.archive.org requests of its own. I paged every delivered part on contact sheets and enlarged each candidate. `page_ledger.json` accounts for every page by range: catalogued, continuation or repeat, clear, read by the Bureau, read by a key in the repo, too short, or new.

Parts paged (2,199 pages): 654/3, 655/1, 655/2, 655/4, 657/2, 657/3, 658/1, 658/3, 661/1-4, 662/1, 665/3, 666/3, 668/1, 670/1.

## Checks per item
- Group lookups (first and last groups) over catalogue.json, research/leads.json, every research candidates and vetting file, and targets/.
- known.py on the shelfmark and serial.
- DECODE dumps: they hold no CAW-WBH record.
- Key tests where a repo key could apply: BURA (`targets/burja1921`), Kaspij (`targets/kaspij1920`), Oreol (`targets/oreol1920`, plus a table I built from the 666/3 interlinears), and the KARMEN exclusion note (`targets/karmen1922`).
- Web search for a few items; for the rest the record says "not checked".

## Finds
`ready.json` holds 13 records after the second reading (`verified.json`):
- 657/2: p. 128; pp. 130-135 + 118 (the last sheet is glossed by the Bureau).
- 657/3: pp. 9-10.
- 658/1: pp. 7-8, 87, 81-84, 21.
- 658/3: p. 117 (about 12 of 91 groups carry the Bureau's trial gloss, which makes no sense).
- 665/3: pp. 7-8, 35, 74-76, 78, 79.

`held.json` holds 20 entries (666/3 pp. 37 and 41-46 were moved there by the second reader): key-readable traffic, office-read traffic, fragments, and possible duplicates of material held elsewhere.

## For the coordinator
- Catalogue 9607, 9608, 9609 and 11174 (listed open) decode to Russian with `targets/burja1921/key.tsv`.
- Catalogue 11284 and 11287 have readings in `targets/kaspij1920` (126.txt, 9559.txt).
- 9553 is translated on 665/3 pp. 124-127, and 9554, 9555, 9549, 9544 and 9542 have Bureau interlinears in 665/3. 11285 may be the message read on p. 99 (not verified).
- Ali Fuad key A (6915 and the telegrams of 24 and 27 March and 11-12 April) and key D (6912, 6913) exist only as candidates outside the repo. The three key-A-family messages of 658/1 are held on that ground.
- 666/3 pp. 37 and 41-46 are Oreol messages not in `targets/oreol1920`. The table there opens them once the typist's slips (o typed or read as e, b and h confused) are allowed for; only parts have been decoded.

## What is left
- 665/3 p. 59-60: Karabin nr 1 is not yet compared with Kyiv No. 4 (665/2 pp. 38-40).
- 665/3 p. 35: compared with the Bureau translations on pp. 88-128 only on low-resolution contact sheets.
- In these headings 'X de Y', 'X ä Y' and 'X iz Y' mean to X from Y (658/1 p. 21 has a Polish note saying so).
- Parts not delivered: 654/1, 2, 4, 5, 6; 655/3, 5; 657/1, 4; 658/2; 663/1-2; 664/1-5; 665/1, 2, 4; 666/1-2; 667/1-2; 668/2; 669/1-2; 670/2; 671/1-2; 672/1-3. Also any parts of 656 and 659, and 662 after part 1 (no capture link known).
