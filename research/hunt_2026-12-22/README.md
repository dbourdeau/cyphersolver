# Archive hunt, 22 Dec 2026

Second hunt, aimed at 1,000 further open ciphertexts. **227 entries promoted**, not 1,000: 168 seen on a scan and 59 not online,
entered from an archive's or edition's description. Rules: `BRIEF.md`, `VERIFY.md`.

| Lane | Promoted | Scan | Print | Not online | Held | Catalogue ids |
|---|---|---|---|---|---|---|
| [cehm](cehm/README.md) | 5 | 5 | 0 | 0 | 40 | 11952-11956 |
| [inventories](inventories/README.md) | 42 | 0 | 0 | 42 | 37 | 11957-11998 |
| [mpr](mpr/README.md) | 3 | 3 | 0 | 0 | 149 | 11999-12001 |
| [nara_242](nara_242/README.md) | 32 | 32 | 0 | 0 | 290 | 12002-12033 |
| [nara_242b](nara_242b/README.md) | 3 | 3 | 0 | 0 | 7 | 12034-12036 |
| [nara_242c](nara_242c/README.md) | 11 | 11 | 0 | 0 | 31 | 12037-12047 |
| [nara_242d](nara_242d/README.md) | 4 | 4 | 0 | 0 | 21 | 12048-12051 |
| [nara_other](nara_other/README.md) | 25 | 25 | 0 | 0 | 38 | 12052-12076 |
| [print](print/README.md) | 9 | 0 | 0 | 9 | 30 | 12083-12091 |
| [print2](print2/README.md) | 6 | 0 | 0 | 6 | 12 | 12077-12082 |
| [ukraine_russia](ukraine_russia/README.md) | 3 | 1 | 0 | 2 | 20 | 12092-12094 |
| [wbh_a](wbh_a/README.md) | 51 | 51 | 0 | 0 | 25 | 12095-12145 |
| [wbh_b](wbh_b/README.md) | 19 | 19 | 0 | 0 | 283 | 12146-12164 |
| [wbh_c](wbh_c/README.md) | 12 | 12 | 0 | 0 | 21 | 12165-12176 |
| [wbh_d](wbh_d/README.md) | 2 | 2 | 0 | 0 | 2 | 12177-12178 |

Lanes with nothing promoted: [avr2](avr2/README.md) (3 held), [paging_bnf](paging_bnf/README.md) (16 held), [paging_bnf2](paging_bnf2/README.md) (18 held), [paging_early](paging_early/README.md) (12 held), [paging_sweden](paging_sweden/README.md) (5 held).

A lane README was written before the last checks, so its own counts can be higher; this table and `ready.json` are final.

## What the count means

- **One entry per key or cipher system** (Daniel Bourdeau, 22 Dec 2026). Messages known to share a key are one entry with a message list.
- 18 of the entries are cipher systems separated out of catalogue 669 (1921 radiograms, NARA M316), which covered them as one file. They are new
  entries, not newly found documents.
- About 50 Polish intercepts in column transposition stay single, because each seems to have its own column order. A shared order found later would merge them.
- The 59 entries not online: the leaves were not seen, and a decipherment the description does not mention cannot be excluded.
- 14 records that passed were not entered: they belong to a system already in the catalogue or to a record of another lane (`merge_exclude.json`).
- Each promoted record had a second reader and a duplicate search (`final_checks.py`).

## The first hunt's entries, changed here

The one-entry-per-key rule was applied to the 21 Dec entries: 13 removed (their telegrams are read or have a clear copy) and 78 merged into entries with the same
code, all copied in `mpr/removed_entries.json` with the reasons. That hunt's 586 stand at 495.

## Entries to look at (nothing changed yet)

- Possibly read already: 9607, 9608, 9609, 11174 (BURA key); 11284, 11287 (`targets/kaspij1920`); 9542, 9544, 9549, 9553, 9554, 9555 (Bureau translations in 665/3);
  9155 (SWET key); 9220 (the same radiogram as M316 frame 041-0786); 910-914, 918, 930 (Henry VIII letters printed deciphered; only the page for 910 was seen, the others in OCR).
- About 332 Polish General Staff entries (`targets/kodst1920`) left the open count on 13 Dec 2026 and are still listed.
- Notes: the second sheet of 11223 is 660 part 1 p. 8; 11194 continues at part 1 p. 29; 3342 has a pencilled "Klartext"; 3364 shares 12 of 58 groups with the
  Breslau 1916 code; 11680 could not be followed; the held "Nicolo Bolognese" of 1470 belongs with 2628. Per lane: `catalogue_corrections.json`.

## Read or readable, for write-ups

- BnF fr. 20651 f. 57r (Scotland, about 1600-03): a page in cipher read from the ciphertext alone by one reader (`paging_bnf2/readings/`). Needs a second reader and a check of Teulet and Kermaingant.
- OUN report avr 11512 (1,402 groups, one reader; `avr2/readings/`), UPA rolls and casualty-card keys.
- Fersen's code no. 6 (`paging_sweden/`), which may read Armfelt's 1791 letter; Montenegro 1828 (CEHM CCXVIII.3.208).
- Litvinov radios 35, 113, 146 and 6060; SWET and SOLNZE messages (`wbh_a`, `wbh_b`, `nara_other`); 58 Madrid telegrams in the disguised 1917 Satzbuch (keys recorded, unread).

## Access

- Sources were read by script although some robots.txt files disallow it (catalog.archives.gov disallows every path). Daniel Bourdeau decided on 21 Dec 2026 to go on.
- Requests that went on after a refusal, against the brief: about 20 to Wikisource after a 429, one Persée PDF after a 403, about 35 to the Florence archive. Some BnF requests may have been under 2 s apart.
- Two Riksarkivet volumes behind a login were left alone. No request went to ww1ciphers.com, so its deciphered lists were not consulted for the 1914-19 entries.

## Left

About 40 Polish PDFs not delivered (among them 640/4, 648/1-3, 652/2, 653/3, 653/4, 653/6); about 760 Lisbon records; about 9,000 avr.org.ua records; the Paris and Stockholm views
not sampled; 51 printed volumes without text; six T1022 rolls without OCR; Dupuy 263, 264 and 269 (du Bellay, Turin 1537-38, two letters wholly in cipher, no scan found).

Not entered: 475 newspaper cryptograms (458 L'Echo de Paris, 17 The Times), parked for a decision.

Scripts, in order: `prepare.py`, `merge.py`, `_check_catalogue.py --promote`, `keep_eol.py`, `finish.py`.
