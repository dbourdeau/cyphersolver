# Lane wbh_b: CAW-WBH I.301.8.640, 646, 648, 652, 653 (22 December 2026)

Claude Opus 5.6 swarm, lane wbh_b. Source: scans of the Central Military Archive (WBH) on the Wayback Machine,
`https://web.archive.org/web/<ts>id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_<vol>_<part>.pdf`.

- `ready.json`: 23 vetted records of new unread messages (12 Chicherin–Litvinov transposition dispatches, 7 REBUS
  telegrams of the Moscow–Angora link, an Odessa MINERVA telegram, Kozlowski to Karakhan, Pera to Frumkin, a Moscow
  five-figure telegram of 4 October 1920).
- `held.json`: 279 items that are not open: 255 Polish General Staff outgoing telegrams (Kod St I series), 2 Litvinov
  dispatches read here with held orders, Oreol messages, short or clear-text sheets, parts of existing entries.
- `order_test/`: the column-order test (transcriptions in `lit.py`/`lit2.py`, held orders and scorer in `orders.py`,
  drift-fitted decryption in `drift.py`). Transcriptions are provisional and were made from 1,000-px page images.

## Parts paged (13 of 21; 1,738 pages)

640 parts 1, 2, 3, 5, 6, 7; 646 parts 1, 2, 3; 652 part 1; 653 parts 1, 2, 5. Every page was assigned to one of:
cover/divider/blank, clear text, catalogued entry or its copy, Kod St I telegram (held), Oreol message, new unread
message (ready), other held. The per-page account is in the lane's scratch log; the main points:

- **640 and 652/1** are Polish General Staff telegrams (Rozwadowski, Kuliński, Haller, Naczelne Dowództwo) to
  attachés and missions, 1919–1921. About 332 of them are already in the catalogue. The 255 sheets not catalogued were
  all **held**: the audit of 13 December 2026 (`research/audit_2026-12-13_kodst`, `holds.tsv`, 263 records) withdrew
  this series from the open count because the project codebook `targets/kodst1920` partly reads it. 205 of the 255
  match a withdrawn ID by page; the other 50 are the same series and form. Fit tests with `targets/kodst1920/fit.py`
  passed on ten sheets (e.g. 652/1 61/II, 624/II, 62/II; 640/6 36920, 36982). The catalogue still carries the ~332
  older entries of this series; that is the audit's business, not this lane's.
- The only non-Polish messages in 640 are 640/1 pp. 12 (Pera) and 23 (Moscow), both ready.
- **646** (all three parts) is Red Army radio of May 1920 in the OREOL syllabic cipher, key held in
  `targets/oreol1920`; much of it is glossed in the volume. No open message; unglossed ones are held.
- **653/1, 653/2** hold the Chicherin–Litvinov Copenhagen radio of December 1919 – July 1920 received by Polish
  stations, plus Angora items. **653/5** is the REBUS Moscow–Angora traffic of 1922–1923.

## Held-order test on the Litvinov dispatches

The 20 distinct column orders in the project (ROSSIA `keys.json` and the key.json of the chicherin/moscow targets)
were scored against 14 transcribed dispatches with a transliterated-Russian bigram model that lets column lengths
drift. Two read: radio 35 (no. 50 of 6 January 1920, the repeated last parts 61650/61557 of dispatch 1694) with the
no. 1576 order, and radio 113 (series 162, part 87810, 27 January 1920) with the no. 53 order. Both texts are new to
the project and go to a target folder, not to the catalogue. Part 95949 probably also uses the no. 53 order. The
others gave nothing above shuffled-order controls; this is stated on each ready record.

## Prior art (series-wide)

Local DECODE harvest: no I.301.8 record. Catalogue, leads, other lanes and target notes searched by indicator,
dispatch number and opening groups. Web searches on 22 December 2026 (Chicherin–Litvinov radio, Kremenitskii/Aralov
REBUS, Rozwadowski and Karnicki telegrams, Frumkin at Constantinople, Kozlowski–Karakhan) found background only
(Grajek, HistoCrypt 2021; Lenin's letters to Frumkin, June 1921). Soviet foreign-policy editions were not compared
text by text.

## What is left

- Eight parts were not available from the Wayback Machine during this run: 640/4, 648/1–3, 652/2, 653/3, 653/4,
  653/6. 653/3 may hold the start of no. 369; 653/4 and 653/6 may hold other copies of the REBUS tails.
- The two Litvinov dispatches read here need a proper target write-up (collated transcription, reading, translation).

## Second reader, 22 December 2026

All 23 records checked against the scans at 1,600 px (`verified.json`). The held-order test was rerun with every column order in
`targets/*/key*.json` (86, with inverses) and 170 shuffled controls (`order_test/second_reader/`). It reads two dispatches the first
test missed: no. 146 part 93737 (no. 53 order) and no. 6060 (ROSSIA 9472 order), both moved to `held.json`. The Kremenitskii no. 1402
record was a second copy of catalogue 6617 (radio 686) and was also moved. 20 records remain. No REBUS key or reading is held in the project.
REBUS was claimed for three sheets that do not carry the word (nos. 171, 312/2, 31/ch). That claim has been removed. Directions, counts and closing groups were corrected (see `verified.json`).
