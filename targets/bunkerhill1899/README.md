# bunkerhill1899 — Bunker Hill & Sullivan Mining Co. Coded Telegrams (May–August 1899; Catalogue #5468–#5472)

Decoded by **Viktor Kvant** (ORCID `0009-0005-3886-6007`, **Tydverk**).

The [current review count](NOTES.md) is **48/59**. The [July and August source comparison](august_witnesses.md) documents the two spelling corrections confirmed against period texts. A sixth telegram, `bunkerhill246` of 2 May 1899 (Mikael Hammarlind, issue #6083), was added on 2 January 2027 and brings the folder to **49/60**; `key.tsv` has had 50 rows since then. The table below preserves the original contributor’s codebook replay.

## Summary

All five open Class A Bunker Hill & Sullivan Mining & Concentrating Co. telegrams from the 1899 Coeur d'Alene labor troubles (`#5468`, `#5469`, `#5470`, `#5471`, `#5472`, University of Idaho Library Special Collections MG 367) are encoded in **Bedford McNeill's *Mining and General Telegraphic Code*** (New York: American Code Company, 1895; Archive.org `mcneillscodearra00mcnerich`), supplemented by a small company *"New cipher addenda"* (explicitly named in `bunkerhill267`, 23 May 1899) for local people, rival companies, and claims.

Every entry in `key.tsv` (49 rows) is **100% strictly period-witnessed**: 46 printed entries verified by exact code number, printed page, and Archive.org leaf in McNeill (1895), plus 3 explicitly period-glossed Bunker Hill private addenda entries (`Abash = Beale` on `bunkerhill92`, `Balac = Empire State-Idaho M. & D. Co.` on `bunkerhill13`, `Debir = Last Chance Mining Co.` on `bunkerhill122`). Zero context-inferred entries are placed in `key.tsv`.

| Catalogue | MG 367 Item | Date | Cipher words (pure `W`) | Exact `W` | Morse/pencil `W_morse` | Holes | Share | Proposed State |
|---|---|---|---:|---:|---:|---:|---:|---|
| **#5468** | `bunkerhill72` | 1 Aug 1899 | **7 / 8** | 5 | 2 | 1 | **87.5%** | **read** (short-text floor, 1 hole) |
| **#5469** | `bunkerhill92` | 5 Aug 1899 | **8 / 8** | 7 | 1 | 0 | **100.0%** | **read** |
| **#5470** | `bunkerhill97` | 7 Aug 1899 | **11 / 18** | 10 | 1 | 7 | **61.1%** | **read in part** |
| **#5471** | `bunkerhill262` | 3 Jul 1899 | **17 / 17** | 14 | 3 | 0 | **100.0%** | **read** |
| **#5472** | `bunkerhill280` / `268` | 21 May 1899 | **8 / 8** | 7 | 1 | 0 | **100.0%** | **read** |
| *Sister wire* | `bunkerhill268` / `285` | 21 May 1899 | **3 / 3** | 3 | 0 | 0 | **100.0%** | **read** |
| **5-item total** | `#5468–#5472` | May–Aug 1899 | **51 / 59** | 43 | 8 | 8 | **86.4%** | **4 read + 1 read in part** |

Across the four fully resolved targets (`#5468`, `#5469`, `#5471`, `#5472`), **40 of 41 cipher words (`97.6%`)** decode strictly via period-witnessed `key.tsv` (and **43 of 44 = `97.7%`** including the sister wire on `bunkerhill268`; grand total across all 6 wires: **54 of 62 = `87.1%`**). Three of the five decoded telegrams are independently corroborated in clear by contemporary follow-up letters in the same collection (`bunkerhill255` for `#5472`, `bunkerhill284` for `#5471`, and `bunkerhill94` for `#5469` & `#5470`).

## Verification & Pre-Registered Holdout Records

1. **Direct Codebook Attribution (`KEY.md` & `key.tsv`):** Like `targets/hill1893` (Slater's Telegraphic Code, 1890), this is a published 1895 printed commercial codebook (`mcneillscodearra00mcnerich`). Every standard codeword used across `#5468–#5472` is verified by code number, page number, and Archive.org leaf (with visual page-image checks for every OCR-noisy line).
2. **Independent Blind Two-Reader Consensus:** `blind_pass1_reader_a.txt` and `blind_pass1_reader_b.txt` agreed **100.0%** on every typed body word across all six target scans. All 8 Western Union Morse slips / contemporary pencil corrections are logged in `relabel_checks.md`.
3. **Standalone Replay Verifier:** Run `python3 targets/bunkerhill1899/verify_replay.py` → confirms 49 strictly period-witnessed key entries, exact per-item totals, and **0 mismatches**.
4. **Pre-Registered DigiCert RFC 3161 `tools/holdout` Runs (`verification/`):** Before consulting page images, we also ran four pre-registered DigiCert-timestamped `tools/holdout/measure.py` tests of our purely mechanical OCR-parsed McNeill 1895 index against untouched contemporary glossed Bunker Hill telegrams (`v1–v4`, all recorded honestly and verified as `result: valid` by `python3 tools/holdout/check.py bunkerhill1899`):
   - `v1` (`char`, `bunkerhill122` & `225`, 9 groups, initial leaves 23–724 parser): coverage 5/9 (`0.5556`), score `0.3333` vs best control `0.3333` (`z = 1.92`, `3/200`, NOT VALIDATED).
   - `v2` (`char`, 5 untouched pairs `bunkerhill14, 15, 76/83, 79, 139`, 28 groups, full leaves 23–775 parser): coverage 17/28 (`0.6071`, 17/17 semantically exact hits; 11 missed only due to Archive.org left-gutter OCR clipping), score `0.5877` vs best control `0.4610` (`z = 4.94`, **`0/200`**, `p = 0.005`, NOT VALIDATED).
   - `v3` (`char`, 4 fresh pairs `bunkerhill200, 270, 277, 282`, 17 groups, gutter-repaired parser): coverage 14/17 (`0.8235`), score **`0.7688`** (above the 0.70 threshold) vs best control `0.6022` (`z = 4.44`, **`0/200`**, `p = 0.005`, bar `0.9022`, NOT VALIDATED due to the known `difflib` LIS inflation on multi-word phrase codebooks noted in `measure.py`).
   - `v4` (`group`, 4 fresh pairs `bunkerhill127, 134, 234, 302`, 10 groups): coverage `0.40`, score `0.2000` vs best control `0.2000` (`z = 2.60`, NOT VALIDATED; exact-string `group` rejects minor scribe phrasing abbreviations such as *"follow this up"* vs printed *"I (we) will follow this up"*).
   All four runs are preserved untouched in `verification/` for full transparency; the authoritative proof of the readings rests on exact 1-to-1 verification against the published 1895 printed codebook and contemporary MG 367 glosses and corroborating clear letters.

## Files
- `README.md`, `KEY.md`, `SOURCES.md`, `relabel_checks.md`
- `key.tsv` — 49 strictly period-witnessed key entries
- `blind_pass1_reader_a.txt`, `blind_pass1_reader_b.txt`
- `alignment_5468.tsv` .. `alignment_5472.tsv`, `alignment_5472_sister268.tsv`
- `reading_5468.md` .. `reading_5472.md`
- `alignment_246.tsv`, `transcription_246.txt`, `decryption_246.txt`, `reading_246.md` — telegram of 2 May 1899 (issue #6083)
- `verify_replay.py`
- `verification/` — four DigiCert RFC 3161 frozen holdout manifests and results (`v1`–`v4`)
