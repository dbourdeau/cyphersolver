# Lane print6: printed letter editions on archive.org (25 Dec 2026)

Claude Opus 5.6 swarm, lane print6. Follows print5 (its unfetched queue of 255 volumes and 425 phrases).
Host: archive.org only (advancedsearch, full-text search, `/metadata`, `_djvu.txt`, page images). WebSearch for prior art.

## Terms, conduct and the two runs

- robots.txt (read 25 Dec, 10:13): disallows only `/control/` and `/report/`; not used. `/about/terms` returned the
  2,394-byte script shell again (as for print3-print5); the terms text was not read.
- One requesting process behind a lock (`gate.py`), at least 3.5 s apart, User-Agent `archive-research-script/1.0`.
- **First run, block at 10:29:07**: archive.org was closed to this lane at its first 403:
  `https://archive.org/download/countingonesbles0000eliz_e9b4/countingonesbles0000eliz_e9b4_djvu.txt` (a lending-library
  item). The gate wrote a STOP file and the worker exited. 111 requests in all: 84 x 200, 19 x 404, 4 x 400 (full-text
  search), 1 x 401 (`lawmiscellaneous0008unse`), 1 x 500 (`letterspapersill01gair`), 1 timeout, 1 x 403.
- **Reopening, 25 Dec 2026 ~11:57**: Daniel Bourdeau reopened archive.org for **public items only** (coordinator message).
  The resumed worker (`worker2.py`) read `/metadata/<id>` before every item and skipped it, with no djvu.txt or image
  request, if `access-restricted-item` was true, if a collection began `lending` or was `inlibrary`, `printdisabled` or
  `browserlending`, if any file was private, or if the item was dark.
  **Skipped as restricted (7 ids)**: `reportonmanuscri0003bick`, `supplementaryrep0000grea`, `countingonesbles0000eliz_e9b4`,
  `countingonesbles0000eliz`, `lettersofqueenel0000eliz`, `lettersofqueenel0000gbed` (all `access-restricted-item`), and
  `scriptoresrerum02histgoog` skipped once when its metadata call was reset by the server (connection error), then read
  on the one retry after its metadata showed it public.
- Resumed run 11:57-13:02: 528 requests: 488 x 200, 22 x 404, 12 x 500, 3 truncated image reads (`IncompleteRead`, the
  same 96,112 bytes each time on CSP Spain V leaf n63 at 1000 px; the full-size image then loaded), 2 connection resets,
  1 x 400 (the full-text search, tried once). **No 403, 429 or challenge in the resumed run.** The 500s were retried once
  each (not a 403/429 retry); `dli.ministry.01132` still answered 500.
- Downloads were in the scratchpad (`h4_print6/`) and were deleted at the end. No other host, no browser, no rule breach known.

## Units read

273 volumes read whole as OCR (`units_read.txt`: 76 in the first run, 197 in the resumed run) and scanned with print5's
`find2.py` (number runs, letter groups, nonsense words) and a widened `cue` pass (English, French, Italian, Spanish and German
"no key / not deciphered / lines of cipher / sans traduction" phrases). `sparse.py` was run but its hits were index pages.
- First run: CSP Venice (13 scans), CSP Spain (8), CSP Scotland IX, Sadler, Winwood, Louis XIV to Briord, Louis XI (Vaesen),
  Duplessis-Mornay, Gairdner, Mémoires de Condé 1743 (16th c.). No Condé 1792 item was fetched.
- Resumed run (the print3/print4/print5 queue, HMC first): HMC Polwarth (all scans), Stopford-Sackville, Fortescue/Dropmore,
  Finch, Mar and Kellie, Franklin-Russell-Astley, Egmont, Ormonde new series, Bath III, Denbigh, Various Collections and
  others; CSP Foreign Edward VI, Mary and Elizabeth (1559-61, 1564-65, 1569-71, 1572-74), Carew calendars, Sadler State Papers and
  the Miscellaneous State Papers of 1778; Lettres de Catherine de Médicis (10 vols), Mazarin (Chéruel, 9 vols + 1836), Richelieu, Sourdis, Jeannin,
  Mignet's Succession d'Espagne, Négociations sous François II (L. Paris 1841), Charrière's Négociations dans le Levant,
  Maximilian/Margaret correspondence, Hurmuzaki, Scriptores rerum polonicarum and Polish gtu_ volumes, CSP Spain supplement.
- 29 queued volumes were not read (`volumes_left.txt`, with the reason): 6 restricted, 22 x 404 (dli.ministry and other
  copies with no djvu.txt; two Mazarin/Louis XI scans; Thorpe CSP Scotland vol. I; Monumenta Hungariae; Cioranescu), 1 x 500.
- Full-text phrase search: tried once in the resumed run (`"lines of cipher"`); it answered 400 again, so the 425 phrases were left.

## Ready (2, both not online; editor's notes checked on the page images)

1. **Hieronimo Ferrufino, Ferrara's envoy in London, to Alfonso I d'Este, 1528-29** (CSP Venice VI pt III, 1884, Appendix, pp. 1611-1624; second reader: not vol. IV):
   nine despatches with about 178 lines of cipher by the editor's counts, "without any key" in two of the notes; the cipher is
   not printed; originals in ASMo. The page images (leaves n254-n274, pp. 1605-1625) corrected the OCR: nine notes, not seven
   (nos. 100 and 101 added; no. 94, not 95; no. 98, not 99; no. 107 dated 20 Oct; second reader: the first note is no. 84, 13 June 1528, not no. 85). One record; messages in messages.json.
2. **Chapuys to Granvelle, 11 Feb 1534** (CSP Spain V pt 1, no. 12, pp. 37-38; the OCR had no. 17): two lines in a private
   cipher, unlike the embassy cipher, left undeciphered (footnote checked on the image of p. 38); Wien, Rep. P.C., Fasc. 229, No. 16.

## Held (12)

First run: the Briord letters 1700-01; Louis XI to Maletta 1465; a short Mornay passage of c. 1595; the CSP Spain III "No
deciphering appended" letters; De Puebla 1500. Resumed run: Percivall to Inchiquin 1647 (HMC Egmont prints the key);
Nottingham/Blathwayt to Robinson 1693 (HMC Finch V: key found in BL Add. MS 35105); the Sourdis passages (printed in clear by
the editor); Prior/Manchester/Jersey 1698-1700 (HMC Bath III, editor's readings; the one passage left in numbers is 8705);
Francis II to the bishop of Rennes, 3 Sept 1560 ("Ici huit lignes de chiffres", pp. 501-505, checked on the images; the same
letter as BnF fr. 3158 f. 1, read with the Rennes key, targets/rennes1563, item 11); Longford to Ormond 1681-82 (HMC Ormonde
NS VI prints the key).

## Met again, already catalogued (not re-entered)

949, 948, 2912, 371 (first run); 371 again (Du Maurier 1593 figures, Mornay vol. V p. 470); 8705 (Prior, Bath III p. 274);
12208 (Nicholas to Ormond 1651, HMC Ormonde NS I); 2913 and 2914 (Mazarin to Lumbres and to d'Avaugour, "chiffré sans
traduction", Mazarin vols VII-IX); 942, 943, 944, 947, 1001, 1002 (CSP Foreign Elizabeth); 2925 (Randolph 26 Feb 1561);
934-936, 940, 999, 2924 (CSP Foreign Edward VI and Mary).

## Left

- `volumes_left.txt`: 29 ids (restricted, 404, one 500).
- The 425 phrases of print5's list: the full-text backend still answers 400.
- Not tried: the Este cifrari in ASMo and Ferrufino's originals; the present Vienna call number of the Chapuys holograph;
  Cryptiana pages (one domain-limited search only).
