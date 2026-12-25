# Georgy Chicherin (relaying Jan Berzin / EKKI and Informburo) to Maxim Litvinov, Moscow to Copenhagen, 5 March 1920: ROSSIA Radiogram No. 523 (Indicator 54826) Refusing Comintern Financing for Chaotic Western Strikes and Seeking Contact with the Underground Western European Bureau (CAW-WBH I.301.8.653/3 pp. 102–103, catalogue 9506)

Status: in progress (`64 / 128` exact words = `50.0%`, `663 / 824` exact scored cells = `80.5%`, `0.0%` unmarked differences; edits open).

[Reading](reading.md) · [English Translation](translation.md) · [Mechanical Decryption](decryption.txt) · [Transcription](transcription.txt) · [Column Order](key.json) · [Prior Art](PRIOR_ART.md)

## Archival Witness and Cipher Mechanism

- **Archive & Shelfmark**: Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), NDWP Division II, I.301.8.653 part 3, stamped fols. 360–361 (321–322), PDF pp. 102–103 ([Archive PDF](https://web.archive.org/web/20200703175031id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_3.pdf#page=102), Catalogue `#9506`).
- **Cipher System**: Soviet NKID **ROSSIA** single columnar transposition over Latin-transliterated Russian (`width = 24`, `length = 826` cells, `wire_block_for_each_plain_column_zero_based = [16, 8, 10, 4, 21, 23, 11, 22, 17, 0, 1, 15, 20, 13, 5, 9, 6, 2, 19, 3, 12, 7, 18, 14]`).
- **Indicator Structure**: Opening/closing indicator `54826` specifies key identifier `54` and exact transposition grid cell count `826`. 

## Historical Summary

Georgy Chicherin in Moscow to Maxim Litvinov in Copenhagen (5 March 1920, dispatch No. 523, indicator 54826, 24-column ragged transposition of 826 cells): first relays a ruling signed by EKKI Secretary Jan Berzin (in reply to Litvinov's No. 670, for forwarding to the Comintern's Amsterdam Bureau in Holland) that the Comintern Executive Committee lacks sufficient funds to subsidize all Western parties and deems it inexpedient to finance chaotic strikes; second, in reply to Litvinov's No. 635, relays Informburo excerpts from Petrograd for Stockholm evaluating an intermediary ('tov. xxx'), asking Litvinov to locate Comintern emissaries sent to Western Europe in August 1919, and warning that the underground centre's communications are severely disrupted.

## Verification and Statistical Controls

- **Official Replay (`docs/_replay.py chicherin1920no523 --check`)**: `64 / 128` exact words in scored transposition text (`64 / 128` whole-document words = `50.0%`), `61` marked emendations, `3` unread, **`0` unmarked differences (`0.0%`)** (`663 / 824` exact scored letter cells = `80.5%`; `result: reproduces`).
- **Disjoint 5,000-Trial Permutation Controls (`targets/chicherin1920no523/control.py`)**: Scored against a strictly disjoint historical Russian 3-gram corpus (`29844` Latin-transliterated characters excluding all ROSSIA, MIR, SALAMBO, VIOLET, and 1919–1920 Chicherin/Kopp/Karakhan/Lezhava/Eiduk targets):
  1. **Random 24-Column Order Permutation (`5,000` trials)**: real `-3.262394` vs. random mean `-4.172268` (`std = 0.068674`, `max = -3.879706`), **`z = 13.25`**, **`0 / 5,000` exceedances**.
  2. **Random Ciphertext Stream Shuffle (`5,000` trials)**: real `-3.262394` vs. random mean `-4.191641` (`std = 0.065823`, `max = -3.953076`), **`z = 14.12`**, **`0 / 5,000` exceedances**.

## Transcription doubts

- Primary-scan readings for all modified groups on CAW-WBH I.301.8.653/3 pp. 102–103 (keeping `826` total cells matching opening and closing indicator `54826`):
  - **Group 13 (`hko.e` → `hkoe`)**: Primary scan (p. 102, row 2, col 5) shows four closely spaced letters `hkoe` with a tiny stray ink/pen speck between `o` and `e` (not a typed period or missing-letter gap); reading `hkoe` (4 cells) balances the 6-letter group `xngray` at group 52 (`4 + 6 = 10`).
  - **Group 94 (`nups` → `niips`)**: Primary scan (p. 102, row 10, col 6) clearly shows five letters `niips` with two distinct dots over `ii` (earlier misread as `u` in `nups`).
  - **Group 100 (`muik` → `rnuik`)**: Primary scan (p. 103, row 1, col 3) clearly shows five letters `rnuik` (`r` + `n` closely spaced, earlier merged into `m` as `muik`).
  - **Group 46 (`ewgr.`) and Group 52 (`xngray`)**: `ewgr.` shows a trailing dot on p. 102 (`ewgr?`, 5 cells); `xngray` shows 6 typed letters on p. 102 (`xngray`, 6 cells). Checked: image, decode, indicator length.

## Remaining gaps

- The new scan readings of groups 13, 94 and 100 (hkoe, niips, rnuik) not yet checked by a second reader - blocker: workable; CAW-WBH I.301.8.653/3 pp. 102-103, public PDF.
- 64 bracketed or open words - blocker: illegible; single radio reception.

## Escalation

- [x] siblings — Cross-checked all 30 `I.301.8.653` targets in Batch 76 and all repository `ROSSIA` / `MIR` / `SALAMBO` targets by indicator prefix and grid geometry (`Catalogue #9500` and `Catalogue #10634` share 17-column ROSSIA Key 15).
- [x] clear-pages — Inspected all clear routing headers, Polish station dockets, spoken/written indicators, and closing signatures across rendered archival pages.
- [x] known-keys — Screened all 103 existing repository column permutations prior to multi-width simulated annealing.
- [x] print — Checked `CAW-WBH I.301.8.653/3`, `catalogue.json`, and repository targets/issues/PRs; companion Polish Cipher Bureau translation files (`I.301.8.655/1-3`, `I.301.8.632`) and `DVP SSSR` print volumes were not exhaustively searched offline (`first_break: false`, `prior_solution.exists: "unknown"`, see `PRIOR_ART.md`).
- [x] key-rebuild — Recovered and verified the 24-column permutation `[16, 8, 10, 4, 21, 23, 11, 22, 17, 0, 1, 15, 20, 13, 5, 9, 6, 2, 19, 3, 12, 7, 18, 14]` from ciphertext-only optimization and confirmed `0 / 5,000` exceedances on both column-order (`z = 13.25`) and stream-shuffle (`z = 14.12`) controls.
- [x] retry — Re-inspected 2.2x archival renders and witness crops to verify line-break hyphenations, duplicate strikes, and damaged groups, keeping all emendations bracketed in `reading.md`.
- [ ] physical — Outgoing NKID file copies in AVP RF (Moscow), Polish Cipher Bureau glosses (`I.301.8.655/1-3`, `I.301.8.632`), and British GC&CS HW 12 intercepts remain unconsulted offline.

## 2026-12-24 Scan Audit & Gap-Alignment Upgrade
- Primary-scan audit of CAW-WBH I.301.8.653/3 pp. 102–103 combined with an automated Russian 4-gram indel scan (`+149.0` nats gain) resolved a 1-row shift across 22 of 24 columns:
  1. **Group 13 (`hko.e` → `hkoe`)**: On the primary scan (p. 102, row 2, col 5), the mark between `o` and `e` is a stray pen speck rather than a typed missing-letter period, so the sheet actually reads 4-letter `hkoe`, pairing with 6-letter `xngray` at group 52 (`4 + 6 = 10`) and removing the spurious `?` that had shifted wire blocks 2–23 down by 1 full row.
  2. **Group 94 (`nups` → `niips`)**: On the primary scan (p. 102, row 10, col 6), the group clearly shows two dots over `ii` (`niips`, 5 letters), restoring `svedenii` (exact) and `kopen[g]agen[sk]i[h]` / `posta[r]ait[e]s`.
  3. **Group 100 (`muik` → `rnuik`)**: On the primary scan (p. 103, row 1, col 3), the group clearly reads 5-letter `rnuik` (`r-n-u-i-k`, closely kerned `rn` earlier misread as `m`), restoring `vyehali`, `dlia`, `zapadnoi`, and `o`.
- Official `docs/_replay.py chicherin1920no523 --check` rises from `47 / 127` (`37.0%`) to **`64 / 128` (`50.0%`)** exact words and from `72.3%` to **`80.5%`** exact scored cells (`0.0%` unmarked).
