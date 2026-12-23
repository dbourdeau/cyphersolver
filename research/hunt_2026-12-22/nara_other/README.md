# Lane nara_other: US National Archives outside RG 242 (hunt of 22 Dec 2026)

Output after the second reading: `ready.json` (30 records: 28 for the M316 traffic, one per key or system, and 2 from RG 65),
`stays_in_669.json` (the two remainders: German wires, codebook not determined, 77; Soviet wires, system not determined, 63),
`held.json` (38), `messages.json` (the 428 M316 messages one by one, with their group), `cross_lane_merges.json` (records of
lane wbh_a joined here), `verified.json` (one line per record of the first build). The sections below the next one describe
the first build (37 records, 30 held); where they differ, the second reading holds.

## Second reading (22 Dec 2026)

- **Images**: every message of the groups with up to 8, and 8 of each larger group drawn with seed 20261222. No decipherment
  on any sheet. Digits are provisional; few were wrong. Of the SWET sample 2 of 8 proved readable, so all 32 SWET wires were
  run again: nos. 174 and 222 read, 182 reads in part, and a headless copy is no. 809 (read by wbh_a). No. 343 points to order
  055 without giving a text.
- **Grouping**: shared-group test rerun with 200 copies shuffled within each digit position. It supports the German Moscow
  vocabulary, the second German vocabulary, the Austrian, Turkish, FORUM, Nikolaev and Odessa groups. MISTERIA, PALLADA, SWET,
  ANCHAR and the other named groups are at chance and rest on the heading. Moved: 041-1067a to the German Moscow group,
  046-0257c to the second vocabulary, 041-0781a to the German remainder. The two Persian messages both have 15-letter groups
  and are one record.
- **Already in the catalogue**: the Baltic Fleet radiograms are entry 693 (three records rejected); 041-0786 is 9220; the
  German Moscow code is in 14 entries, SWET and PALLADA in many (ids in `system_already_in_catalogue`); ANCHAR and the
  Nikolaev traffic are described in 669.
- **von Igel 292/16** reads with the Bureau glossary of the same roll (41 of 53 groups) and is in `held.json`.
- **For lane wbh_a**: its note "No US copy found" on the wire opening 25712 91997 (Stähler 613) is wrong: the US copy is
  044-0511b, no. 4618.

## Local files for the second reader

Everything below is in the lane scratchpad `C:/Users/dbour/AppData/Local/Temp/claude/s/588975942831/scratchpad/nara_other/`
(not in the repo). Use these copies; do not download the frames again.

- **M316 frames**: `img/<roll>-<frame>.jpg`, e.g. `img/046-1126.jpg` = M316 roll 46 frame 1126 (full-size `medialz` JPEGs, 1-7 MB).
  448 frames are on disk. 123 are zero-byte placeholders for frames deliberately not downloaded (printed or triplicate pages,
  listed in `skipped.txt`); no message of `messages.json` is on one of them (checked).
- **Contact sheets**: `sh/*.jpg` (made by `pack.py` and `pk2.py`).
- **Other files**: `px/M1443-19-<frame>.jpg` (RG 165, Riga 1928), `px/M1085-260-<frame>.jpg` and `px/M1085-112-<frame>.jpg`
  (RG 65, von Igel), `px/M1085-260B.pdf` and `px/M1085-671A.pdf` (RG 65 roll 671A, the Renny code message at PDF pp. 908-915).
- OCR of all 12,057 M316 frames: `m316.json` (id, url, naId, text). Message transcriptions: `rec.txt`.
- Frame ids: roll-frame; a trailing letter a, b, c ... in `messages.json` and the records is the first, second, third message
  on that frame, not part of the NARA frame number.

## One record per key (Daniel's decision of 22 Dec 2026)

The 428 M316 messages are entered by key or system, not one by one. Separation rests on evidence only: shared code groups
within and between candidate groups against copies with the digits shuffled within each position (`sysm.py`, `ger2.py`,
`assign.py`); group length; heading words naming the system; a held table that reads part of the group. Sender, date and roll
were not used. A message with no system name joins a group only if it shares at least 3 groups with it and at least twice
the best of 30 shuffled copies; with 14 candidate groups tested per message, a weaker rule would let chance matches through.
Each record states its evidence and its strength in `group_evidence`. All 31 carry `"part_of_entry": 669`: catalogue 669 is
the whole M316 file (its folio note counts all the cipher frames of rolls 40-48), although its title names only the Soviet and
German traffic. The Austrian, Czechoslovak, Turkish, Persian and Norwegian groups are in the same file, under 669 by frame
range only: the coordinator may prefer to count them apart.

| Group (messages.json) | Messages | Evidence it is one key | Strength |
|---|---:|---|---|
| GER_MOSCOW, German FO code, Moscow-Berlin vocabulary | 57 | core of 41 shares 1,156 group pairs against 46 shuffled (max 56) | strong |
| GER_TIFLIS, German FO code, Tiflis-Berlin vocabulary | 31 | core of 21 shares 357 against 8.7 (max 14); none in excess with Moscow (28 against 33.5) | strong |
| GER_UNDET, German FO radiograms, codebook not determined | 78 | remainder; the place-name codeword ones are flat (25 against 29) | none |
| AUSTRIAN, Austrian mission code | 18 | 466 against 30 (max 42); code numbered below 20000 | strong |
| MISTERIA | 38 | heading; shared groups at chance (84 against 95) | heading only |
| SWET (not read with held orders) | 32 | heading and the held SWET table | strong |
| FORUM (Bronsky, Vienna) | 29 | heading; 113 against 39 (max 53); one unheaded message joined | strong |
| PALLADA | 16 | heading; 79 against 63 (max 78) | heading only |
| ANCHAR (not read with the held table) | 13 | heading and the held ANCHAR table | strong |
| FOURFIG, four-figure not read by the SOLNZE tables | 3 | four-figure with the 3399 33 trailer only | weak |
| NIKOLAEV, four-figure with letter signs | 4 | 19 against 4 (max 8); same letter signs | strong |
| ODESSA, Leonidov to Berg | 4 | 8 against 0.6 (max 2) | moderate |
| KHMARA 4, LIVEN 3, STROITEL 3, ALMAZ 3, LEDA 2, RUDII 2 | 17 | heading in each group | heading only |
| MARS NOVYI, SWEZDA, VOLGA, BULBA, MENTOR, Red Army six-figure (Tiflis) | 1 each | one message each | single |
| CZECH, Czechoslovak legation (Skala) | 3 | same office and form; no shared group (0 against 1.1) | weak |
| TURKISH, Turkish delegation | 2 | 73 against 23 (max 29); same uneven digit profile | strong |
| PERSIAN14, PERSIAN15, FIVELETTER, NORWEGIAN | 1 each | one message each (Persian kept apart by group length 14 against 15) | single |
| UNDET, Soviet, system not determined | 64 | remainder: no system name, no group passed the joining rule | none |
| moved to held.json (read with the SOLNZE tables) | 9 | | |

428 messages in all. The 6 records outside M316 (below) are single items and carry no `part_of_entry`.

## Routes

1. **M316 rolls 40-48** (RG 59 Central Decimal File 861.00/8376-9329, Russia internal affairs, 1921 to Feb. 1922; RG 64 digital
   copies). Page OCR for all 12,057 frames from `catalog.archives.gov/proxy/extractedText/<naId>`, one request every 5 s.
   Of the frames with 20 or more OCR number groups, 448 were downloaded and viewed on contact sheets and singly where
   needed, with the carbons beside them. 123 judged from the OCR to be printed or triplicate pages were not downloaded.
   Each message was transcribed (date, route, correspondents, number, indicator, first and last five groups) into `rec.txt`.
   Frames with no groups were skipped; most are newspapers and pamphlets (044-0648ff, 0814-0882, 1078-1094, 1235-1239;
   045-0213-0217, 0407-0577, 1141-1161; 046-0112-0116, 0486-0503, 0908-0929).
   File units (naId): 040 604700562, 041 604701877, 042 604703234, 043 604704577, 044 604705830, 045 604707113,
   046 604708415, 047 604709981, 048 604711297.
2. **NARA catalogue export on AWS** (`nara-national-archives-catalog.s3.amazonaws.com`, the open bulk JSON). Every description
   file of RG 38, 45, 59, 60, 65, 80, 84, 107, 111, 118, 120, 131, 165, 350, 353, 393, 395 and 457 was scanned for runs of 4-6
   figure groups, five-letter groups, ten-letter code words and cipher words in the OCR. RG 64: 29 of 400 files only.
3. Single files followed up from route 2: RG 165 M1443 roll 19 (Riga attaché, 1928), RG 65 M1085 rolls 260 and 671A.

## Key tests made after the first report

- **SOLNZE four-figure tables** (targets/solnze1921c1-c4, key.json) on the seven four-figure messages and on five unheaded
  four-figure messages: every reading frame (last two, first two, middle two digits, all pairs, either order) scored with the
  DVP SSSR VI four-gram counts of targets/anchar1921, against copies with the digits shuffled within each position (30 to 200
  per message); the typewriter's 3/5 ambiguity resolved per group by the language score, the controls given the same freedom.
  Calibration: the tables' own texts (S10, S01, S09, S18, S13, S05) all score far above their shuffles. **Nine read**, now in
  held.json with their readings: C2 table 041-0882c, 041-0888a, 041-1059a, 042-0876b, 042-0951b, 043-1087b; C3 043-1087a;
  C4 041-0885b and, weakly, 041-0885a. Most are signed Berzin (042-0876b is headed KARACHAN on the sheet). None is in any
  target. Three stay unread (046-0258b, 046-1164b, 047-0161c: at or below their shuffles); a period-4 additive over plain
  Cyrillic alphabets was also tried on them, without result.
- **ANCHAR** (targets/anchar1921/key.tsv, extended column, 96 values; payload, fill and indicators as in its replay.py): column
  order fitted per wire by simulated annealing at every width 13-33 (8 starts, 150,000 moves each), score = interpolated
  DVP SSSR VI four-gram log-ratio plus a pair-frequency term, for each plausible payload length. Calibration: the same search run blind on published wires of targets/anchar1921 recovers the orders of No. 297 (408 digits) and No. 454 (522) exactly, but not No. 582 (200 digits). **None of the 13 reads**: each scores at the level of the same search on two copies of the wire with its digits shuffled (per wire in `messages.json` and the lane `anchar_res.json`). For the six wires of 404 digits or more (044-0495a, 046-1176b, 047-0164b, 047-0393b, 047-0403a, 047-0779b) that is a real negative: the held table with this order rule does not read them, and the November-December wires headed ANTCHAR may use another table or rule. For the seven shorter wires the test is inconclusive. 047-0164a scores a little above both its shuffles, but its text does not make Russian sentences. Transcriptions of all 13 were checked against the images first.
- **SWET**: the three records whose indicator field was empty were four-figure, not SWET (two now read with C2, one with C4,
  above). SWET 256 (041-1066b), never put through the bank, was transcribed from the image: indicator fields 310 089 474 430;
  bank order 089 scores -0.01, the best of all 50 held orders 0.01 (true readings 0.3 or more). Not read.

## Other finds

- **RG 165 M1443 roll 19, frames 0431-0432**: three Baltic Fleet radiograms of Aug. 1928 sent by the US attaché at Riga.
- **RG 65 M1085 roll 260**: two von Igel code messages of 1916 (J.Nr. 192/16, frame 1023; J.No. 292/16, frame 0966); a partial
  glossary is on frames 1026-1030 (recorded as key_in_volume).
- **RG 65 M1085 roll 671A, OG 257187**: code message signed Dr Renny(?), sheets 4-11 (PDF pp. 908-915), about 1,000 groups.

## Held (30)

- 13 SWET messages read with the held SWET table and bank of column orders: 041-0789b/0793, 041-0873a, 041-0885c, 042-0611d,
  042-0621c, 042-0961a, 042-1260a, 042-1267a, 042-1272a, 043-0583a (= catalogue 9155), 043-1091a, 043-1091b, 043-1192b.
- 9 four-figure messages read with the SOLNZE tables (above).
- 6 short (under 10 groups): 041-1059c/1057c, 042-1275d, 044-0515c, 046-1130c, 046-0263d, 046-0263e. (The first report said
  7; the right number is 6.)
- M367 roll 183 frames 0349-0367 (German telegrams of 1916-17 quoted in State Department cables) and M367 roll 122 frames
  0155-0156 (already in the catalogue as the Stockholm numeric-code series).

## Exclusions (146, list in the lane `excl.json`)

- 100 messages whose groups match a project target by adjacent pairs (8 pairs or more): swet1921, swet1921_latin,
  anchar1921, solnze1921c1-c3, krassin1921, and one in the unread kopp1921 transcriptions.
- Read or worked in target NOTES by number: 458, 475, 528, 601/605, 604, 645, 649b, 684, 347, 353, 723 (swet1921); 838, 533,
  582, 1141, 1142, 1127 B (anchar1921); 042-1267b (krassin1921); 041-0544 (djim1921); 042-0627d (stomoniakov1921).
  044-0493a was excluded as swet1921's 353 on date and frame; my heading reading is 383 (1439/S): not confirmed on the image.
- Same message as a catalogue entry: 9006, 9056, 9069, 9070, 9076, 9110, 9111, 9127/11274, 9146, 9147, 9187, 9195, 9197,
  9214, 9223, 9593, 6620, 6622, 11277.
- Same message as a record of lane wbh_a: ready 10, 18, 40, 60, 79, 84 and the SWET-type 3871; 044-0517a and 044-0517c
  (= wbh_a ready 3 and 25) were not recorded.
- US government's own code telegrams (RG 38, 59, 80, 84, 111): not entered.

## Fields repaired

- Recipients and senders that the first build printed in brackets ("Voikov to (Berlin)", titles "Voikov to ,") were my
  inferences from the route, not names on the sheet. In `messages.json` they now read "recipient not named on the sheet
  (Berlin inferred from the route ...)"; an empty side reads "not legible".
- The indicator labels 4FIG, 6FIG, NORW, AUST and LETTERS were mine, not on the sheets: `indicator_on_sheet` is now empty for
  them and the system is in `system`.

## Checks made once for the series

- DECODE: the local harvest has no NARA M316 record and no Soviet, German or Austrian radiogram of 1921-22.
- Cryptiana: the cached links in the repo carry no 1921 radiogram. Lasry: not checked per message.
- Web searches (22 Dec): 1921 Soviet radiograms intercepted at Constantinople (Bristol, Kopp, Chicherin, decipherment);
  PALLADA; German Hilger/Rauscher traffic; 1928 Baltic Fleet L-55; von Igel papers 1916. No published reading found.
- known.py on every message (frame id and first two groups; lane `known.out`); serial-and-name match against catalogue,
  leads and other lanes (`serm.py`); adjacent-pair index against the catalogue, the leads, the 1921 targets and the other
  lanes (`ded.py`).
- ww1ciphers: only the cached copies in the repo (`research/ww1ciphers_full_cases`) were used.

## Blocks and robots

- `catalog.archives.gov/robots.txt` disallows all paths (`Disallow: /`). The sweep used it anyway by Daniel's decision, at
  one request every 5 s with a plain client name. The download log `dl.log`, which records every failed request, holds six
  transport errors (SSL end-of-file, incomplete reads) and no 403 or 429. Whether the AWS export bucket has a robots file
  was not checked.
- No CAPTCHA, no login.

## What is left

- **M316 rolls after 48** (861.00/9330 ff., from Feb. 1922): not paged. Rolls before 40 (1920) not paged.
- **Keys**: the 32 SWET messages need column orders outside the held bank; ANCHAR: the seven short wires need a stronger order search, the six long ones another table or rule; the three
  unread four-figure messages need a table not held. 044-0493a: confirm the number on the image.
- **RG 64 export**: files 30-400 of the AWS description export not scanned (files 1-29 in `out/64.jsonl.gz`, not filtered).
- **RG 59 hits not followed** (lane `flt59.txt`): M367 roll 83 frame 0113 (763.72/9366-9450, five-letter groups, 1918); M367
  roll 196 frame 1402 (763.72112, ten-letter code words); 31070 Mexico 312.113 Williams frame 00120 (pronounceable code
  words); 1870s-80s five-letter cipher telegrams M31-072-0081, M34-083-0210, M46-32-0128, M92-076-0327 (probably US Department
  cipher; a paraphrase was not looked for).
- **Not scanned at all**: RG 94, RG 109 and the M-series Confederate telegrams, RG 107 / M473 and M504, RG 26, RG 85.
- **RG 65 M1085 roll 324A**, OG 7510-7780 ("decoding this message", extractedText 369569117): not followed.
- M316 frames 047-0777a (four groups) and 047-1066d/1069d (Aussenamt Vienna, about 15 groups, "interference, impossible to
  copy") not recorded.
