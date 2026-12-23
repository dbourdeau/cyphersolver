# Notes for the merge

- backlog_a: copy the whole staged record over the lead, not only `vetting` (1242, 1257, 1262, 2454 were narrowed to one item).
- backlog_b: 2488 is split in three (two records carry `split_from`). Add dell'Orsa (11379, 11380, 11382) to lane italy's Toledo entry. Fold 2489 into catalogue 2475.
- baltic_central and backlog_a: records moved to held at coordinator review; do not restore without new evidence.
- velikie: the two-digit table from TsDAHOU f.1 op.18 spr.37 opens catalogue 9614; test it before anything else is said of 9614.
- uk_india: IOR/L/PS/9/67/88 (Malcolm 1810) belongs with target morier1808, not in the catalogue.
- pending_route.json: Daniel decided on 21 Dec to keep these records; restored to ready.json except the Conde 1792 scan (Archives nationales) and incomplete records.
- letter_dbs: Gustav II Adolf to Oxenstierna, 23 July 1632 reads with the project's 1633 key. Not a new solution: Torpadie solved it in print in 1888 (pp. 376-383; evidence in `hunt_2026-12-22/print/catalogue_corrections.json`). Do not work it as a target.
- Sidónio Pais, Berlin 1916: Nos 17, 22, 23, 24 are printed in the Portuguese White Book (scratch copy, imprensanacional.pt sc-7352). The other eight items are being worked in a side session: do not promote. Check other Portuguese diplomatic items of 1914-16 against the White Book.
- commonwealth_asia: Daniel kept the four National Library of Israel records and left out the Australian War Memorial one (21 Dec).
- DECODE check, 21 Dec evening: views*.jsonl and list.json were missing from this worktree and known.py skips missing files silently. Copied
  from the main checkout (git-ignored) and all staged records matched by shelfmark, names, year: 17 loose hits, none a duplicate. Rerun for later records.
- DECODE 8013 (Brunswick key, 1728) is a candidate key for the germany record NLA Wolfenbüttel 1 Alt 5 Nr. 964.
- north_america: the 28 and 29 May 1888 Joseph F. Smith telegrams are partly read with a plaintext of 12 May 1888; enter them as open with the partial key.
- letter_dbs: three Regesta Imperii records set aside (read in Chrome partly by script after a 403); wait for Daniel.
- germany leads for existing entries: catalogue 568's five "D 4" shelfmarks should read HStAD E 8 B; catalogue 2023: Dieterich printed cipher letters from the 1641 Diet
  in 1891, check first. GLA 309 Nr. 6146 (Orgesch cryptograms, 1921) read with the key phrase in the volume: target write-up candidate, not a catalogue entry.
- movements: the eight IISG records rest on images of inv. 743 and 257; the 403 came later, on inv. 160 (see its README). IISG image host closed.
- digital: held Mexican army telegrams read with Narvaez's tables (15) and by us (4, plus most of exp. 11632, 1876): target write-up candidates. Unopened key files 0020_1061-1067 are on disk.
- Placeholder years: mss_museums smuggler's letter (Dresden police board, year 1920 is a placeholder), italy_north has four estimates, cehm Aguilar y Marocho undated, movements inv. 743 c. 1907. Mark as estimated in the title or date field at merge, never as a fact.
- cehm: catalogue 11345 (DLI.28.5406.1) is from Limantour and DLI.28.5409.1 gives its full text: correct sender and close it after opening both scans. Own readings XXI.9.962.2-2 and XXI.152.17415.1-4, .3-4: write-up candidates.
- pais1916: the diplomatic code is page (last three digits) and position (first two), alphabetical within the page. The colonial-ministry code does not share it
  (tested in the pais1916 side session on 89 glossed values, reported 21 Dec, not rechecked here): of 22 pairs within 40 of each other in number, 20 are in alphabetical
  order and 19 share an initial, so pages look like runs of consecutive numbers, alphabetical inside, with the pages shuffled. Narrow an unglossed group from known
  values close to it in number.
- latam_spain2: three 1932 telegrams to Calles read by key test: write-up candidates. claveenrique1927: New Mexico item 7079 p. 11 is a clear draft matching its Cajeme telegram; its NOTES say none exists, so correct them.
- letter_dbs: Haga 1622 may read with key R2118 (targets/haga1620): test before promoting. DECODE R4282/4284/4294/4306 are ciphertexts, not keys.
