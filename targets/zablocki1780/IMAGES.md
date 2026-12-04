# Images

No image is committed. All scans are AGAD Warszawa, Zbiór Popielów (zesp. 12), on szukajwarchiwach.gov.pl, free to view
with no login. The record pages block scripts (an Incapsula check; the unit pages were opened in the contributor's Chrome);
the image files themselves download directly. The rights field of the units reads "Brak danych" (no data), so copies are
kept out of git, as the catalogue entries ask.

Image URL: `https://photos.szukajwarchiwach.gov.pl/<hash>_max` (full size, about 2,800-3,500 px) or `<hash>_mid` (800 px).

| unit | catalogue | unit page id | scans | scan list (scan number, image hash) |
|---|---|---|---|---|
| ZbPop 423 | 425 | 17716214 | 573 | `record/scan_lists/zbpop423_scans.txt` |
| ZbPop 13 | 424 | 17715850 | 428 | `record/scan_lists/hashes_13_14_19_21.txt` |
| ZbPop 14 | 426 | 17715851 | 423 | `record/scan_lists/list_14.txt` |
| ZbPop 19 | 423 | 17715856 | 147 | `record/scan_lists/list_19.txt` |
| ZbPop 21 | 427 | 17715858 | 298 | `record/scan_lists/list_21.txt` |
| ZbPop 372 | none (clear copies, 1790) | 17716181 | 928 | `record/scan_lists/list_372.txt` |
| ZbPop 373 | none (clear copies, 1791 to Apr 1792) | 17716182 | 613 | `record/scan_lists/list_373.txt` |

Unit page: `https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/<unit page id>`.

- ZbPop 14 scans 1-4: the first list (`hashes_13_14_19_21.txt`) has them rotated (old 1, 2, 3, 4 = site 4, 1, 2, 3);
  `list_14.txt` follows the site's order (RUN_LOG 3 Dec 2026, 06:50Z).
- Hashes of the files actually used: `record/scan_lists/MD5SUMS_max423.txt` (the 13 ZbPop 423 cipher scans at full size);
  `transcriptions/targets_1792/freezes/read_b1/img_sha256.txt` and `hashes_used.txt` (the scans of batch 1; the other batches name their scans in each transcription header only);
  the FREEZE.txt of each training pair (`transcriptions/training/pairs/P*/FREEZE.txt`) lists the md5 of its images, which
  were deleted after the freeze; the held-out FREEZE files in `transcriptions/heldout/` list theirs.
- Page labels in the transcriptions: `s334R05` = scan 334, right page, line 5 (L = left page; S = a slip).
- Which scans hold which despatch: `record/INVENTORY_14_cipher_headers.tsv`, `record/INVENTORY_372_373_clear_headers.tsv`,
  `record/PARALLEL_TEXTS.tsv`, `record/READING_TARGETS.tsv` (most rows from header strips of 800 px thumbnails; 26 of 235
  rows were seen at full size).
