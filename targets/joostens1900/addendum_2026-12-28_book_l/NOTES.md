# joostens1900/addendum_2026-12-28_book_l: Ten new Book L table mappings for telegram #12351 (30 May 1900)

Status: in progress

## Scope and prior work

- **Catalogue ID**: `#12351` (`PAAA RZ 201/18497, images 533–537`, 30 May 1900, No. 229, Peking to Hankow).
- **Correspondents**: Maurice Joostens (Belgian Minister in Peking) to Jean Jadot (Chief Engineer, Peking–Hankow Railway, Hankow).
- **Parent directory**: Filed under `targets/joostens1900/addendum_2026-12-28_book_l/` because Book L shares the same sender, archival volume (`PAAA RZ 201/18497`), and underlying codebook (F.-J. Sittler, *Dictionnaire abréviatif chiffré*, 4th ed., 1879) as `targets/joostens1900/`. All original files in `targets/joostens1900/` remain untouched.
- **Link to George Lasry's work (not copied here)**: George Lasry (*The WWI Cipher Repository*, December 2026, `https://www.ww1ciphers.com/message/paaa-rz201-18497-img533`) published the transcription of `#12351` (free to copy under his site terms), identified Book L as Sittler 1879 with renumbered table numbers (`AA`) and unchanged line numbers (`BB`), and reconstructed 33 table mappings covering 167 of 293 four-digit units. Because his repository terms reserve his reconstructed tables and decryptions, **none** of his 33 tables, 113 values, or partial decryptions are copied into this folder; readers should consult his page directly for them.

## Ten newly recovered Book L tables

Cross-matching the observed Book L tables in `#12351` against 1,288 Sittler 1879 entries already recorded in five upstream repository TSVs (`research/belgium1900_sittler_reading/book_places.tsv`, `research/belgium1900_book_j_nine/book_places.tsv`, `targets/joostens1900/key.tsv`, `targets/knobel1900/book_places.tsv`, and `targets/figaro1893rmay/key.tsv`) yields **10 new Book L table mappings**:

- **With the 6 single-line `probable` tables (all 10 new tables)**: 10 tables, 15 distinct four-digit units, **23/293** occurrences in `#12351` (**7.8%**; 32/293 units fall inside these 10 tables when counting 9 unattested lines).
- **Without the 6 single-line `probable` tables (4 `verified` multi-line tables only)**: 4 tables (`14`, `34`, `54`, `78`), 9 distinct four-digit units, **10/293** occurrences in `#12351` (**3.4%**).

All six tables supported by only a single distinct line (`08`, `11`, `38`, `52`, `69`, and `97`, where `9783` occurs three times but is still a single line) are marked `probable`:

| Book L table | Sittler 1879 table | Status | Matched units in #12351 (repository TSV provenance) | Missing lines to check in printed Sittler 1879 |
| --- | --- | --- | --- | --- |
| `08` | `25` | `probable` | `0813` (*Départ*, x2; `joostens1900/key.tsv`) | `0849` (x2) |
| `11` | `21` | `probable` | `1130` (*Couper*, x1; `joostens1900/key.tsv`) | `1151` (x1) |
| `14` | `63` | `verified` | `1472` (*organiser*, x1), `1496` (*ou*, x1) (`belgium1900_sittler_reading/book_places.tsv`) | — |
| `34` | `90` | `verified` | `3423` (*successif*, x1), `3484` (*sur*, x1), `3492` (*surete*, x1) (`belgium1900_sittler_reading/book_places.tsv`) | — |
| `38` | `13` | `probable` | `3874` (*Ce, cet, cette.*, x1; `figaro1893rmay/key.tsv`) | `3873` (x1) |
| `52` | `41` | `probable` | `5250` (*gare*, x2; `belgium1900_sittler_reading/book_places.tsv`) | — |
| `54` | `64` | `verified` | `5412` (*ouverture*, x1; `belgium1900_sittler_reading/book_places.tsv`), `5468` (*Par*, x2; `joostens1900/key.tsv`) | `5407` (x1), `5421` (x2) |
| `69` | `52` | `probable` | `6983` (*les*, x4; `belgium1900_sittler_reading/book_places.tsv`) | `6996` (x2) |
| `78` | `94` | `verified` | `7861` (*traverse*, x1), `7879` (*tres*, x1) (`belgium1900_sittler_reading/book_places.tsv`) | — |
| `97` | `50` | `probable` | `9783` (*je*, x3; `belgium1900_sittler_reading/book_places.tsv`) | — |

## Control (`control.py`)

`control.py` tests **only our 10 new tables** (zero Lasry tables or values) against the 1,288 Sittler 1879 entries in the five upstream repository TSVs:

1. **Per-table comparison against all 90 other unassigned Sittler tables** (91 candidates per table, ranked by `(distinct_line_hits, occurrence_hits)`):
   - Multi-line `verified` tables: `14->63` rank 1 (0 better, 1 tied — unique #1 of 91); `34->90` rank 1 (0 better, 2 tied); `78->94` rank 1 (0 better, 3 tied); `54->64` rank 3 (2 better, 7 tied).
   - Single-line `probable` tables: `52->41` rank 1 (13 tied), `69->52` rank 1 (8 tied), `97->50` rank 1 (8 tied), `11->21` rank 2 (1 better, 22 tied), `38->13` rank 3 (2 better, 26 tied), `08->25` rank 5 (4 better, 12 tied). The high tie counts confirm why single-line tables must remain `probable` until a second line is verified.
2. **Combined 10,000-trial permutation test** (random assignments of distinct Sittler tables from `00..99`):
   - **All 10 new tables (4 verified + 6 probable)**: distinct line hits **15** vs null **2.404 ± 1.567** (max 11), **`z = 8.04`**, **`0/10,000`**; occurrence hits **23** vs null **3.582 ± 2.551** (max 20), **`z = 7.61`**, **`0/10,000`**.
   - **4 verified multi-line tables alone (without the 6 probable tables)**: distinct line hits **9** vs null **1.217 ± 1.183** (max 8), **`z = 6.58`**, **`0/10,000`**; occurrence hits **10** vs null **1.507 ± 1.501** (max 9), **`z = 5.66`**, **`0/10,000`**.

Because these 10 tables were selected against this partial Sittler inventory, this is a fitted-table control rather than a blind held-out test.

## Remaining gaps

- **270 of 293 four-digit units remain open (`[...]`)** in this standalone folder:
  - 9 units fall on unattested lines inside our 10 newly mapped tables: `0849` (x2), `1151` (x1), `3873` (x1), `5407` (x1), `5421` (x2), and `6996` (x2).
  - 261 units belong to the other 76 Book L tables observed in `#12351` (33 of which are reconstructed on George Lasry's page and linked rather than copied here, plus 43 unmapped tables).
- Original archival scans (`PAAA RZ 201/18497, images 533–537`) were not viewed directly, and no human has checked the reading.

## Escalation

- **Immediate test of the new tables**: Look up the six missing lines (`0849`, `1151`, `3873`, `5407`, `5421`, `6996`) in the printed 1879 Sittler dictionary (`Google Books lFZ9RQuvWCMC`, tables `25`, `21`, `13`, `64`, `52`). If those printed entries fit the surrounding French text of `#12351`, the corresponding `probable` tables (`08`, `11`, `38`, `69`) and `54` will be independently confirmed.
- **Full independent Book L key**: A complete transcription of the 100-page printed Sittler 1879 dictionary would allow recovering all Book L tables independently from the ciphertext transcription alone, without relying on any third-party reconstruction.
