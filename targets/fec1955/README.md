# Free Europe Committee `NYC-128`, Coded Control Balances (`#7130`, 27 July 1955)

Submitted by **Viktor Kvant** (ORCID `0009-0005-3886-6007`, **Tydverk**).

## Target
- **Catalogue ID:** `#7130` (Class B, English with homophonic financial codeword ciphertext, 27 July 1955)
- **Witness:** Blinken Open Society Archives (OSA), HU OSA 298-1-2, Free Europe Committee President’s Office encrypted telex communication, `NYC-128` (Augustine → Koller), record `45952`, digital frame `92/92_0456_01`.
- **Proposed State:** **`read`** (**87 / 87 coded tokens = `100.0%` pure `W`**, **11 / 11 monetary figures decoded to the exact cent**, **0 holes**, pre-registered RFC 3161 `tools/holdout` **`VALIDATED`** at `1.0000`).

## Decoded Monetary Figures (`NYC-128`, 27 July 1955)

| Figure | Description | Coded Sequence | Decoded Amount |
|---|---|---|---:|
| `A` | Operating NY D/M 6-7 advised | `DAHL SLAVE CMA OSIER TUAN VARMA AND SLAVE WADE PEREZ` | **`$31,588.18`** |
| `B` | Reduced by *(confirmed clear in `MUN-196`)* | `SLAVE KIRBY MILNE AND TUAN EBAN PEREZ` | **`$145.83`** |
| `C` | Revised NY D/M 6-7 (`A − B = C`) | `DAHL SLAVE CMA KIRBY ZABRE ORYX AND HOLM PINTO PEREZ` | **`$31,442.35`** |
| `T1` | Total NY June D/Ms | `MILLS TUAN MOGUL CMA BURNS PIKE KIRBY AND SANCHO HOLM PEREZ` | **`$482,264.13`** |
| `T2` | Total NY June C/Ms | `PIKE ORYX MOGUL AND BURNS PINTO PEREZ` | **`$622.25`** |
| `T3` | Total Munich June D/Ms | `SANCHO DAHL WEBB CMA SINHA REIGN YARON AND BURNS EBAN PEREZ` | **`$139,719.23`** |
| `T4` | Total Munich June C/Ms | `DAHL CMA SMART WIUM HOLM AND EBAN VARMA PEREZ` | **`$3,793.38`** |
| `T5` | Housing loan transfer | `SLAVE ZUST CMA RAZA MOGUL HOLM AND WADE THYE PEREZ` | **`$10,023.87`** |
| `CF_NY` | Result in NY control figure | `OSIER CMA YARON MILLS ORYX CMA MOGUL SLAVE SINHA AND SANCHO MILNE PEREZ` | **`$5,942,217.15`** |
| `CF_MU` | Munich figure adjusted by NY (`MUN-146 − B`) | `MILNE CMA WIUM ZABRE BURNS CMA DAHL VARMA THYE AND EBAN SMART PEREZ` | **`$5,942,387.37`** |
| `DIFF` | Unaccounted office difference *(confirmed clear in `MUN-196`)* | `SLAVE SINHA PAUL AND MOGUL BURNS PEREZ` | **`$170.22`** |

## System & Verification
- **Cipher System:** 1955 FEC/RFE **3-homophone-per-digit financial codebook** (active through its scheduled replacement on Tuesday, 29 November 1955, attested in `NYC-182`, record `49220`):
  - `0`: `PAUL, RAZA, ZUST` · `1`: `REIGN, SANCHO, SLAVE` · `2`: `BURNS, MOGUL, ORYX` · `3`: `DAHL, EBAN, HOLM` · `4`: `KIRBY, MILLS, ZABRE` · `5`: `MILNE, OSIER, PINTO` · `6`: `PIKE` · `7`: `SINHA, SMART, THYE` · `8`: `TUAN, VARMA, WADE` · `9`: `WEBB, WIUM, YARON` · `cents`: `PEREZ` (+ unit words `LOBO = $`, `BECKER = hundred`, `LEON = thousand`, `ARZA = 00,000`, `HOWE = million`).
- **Direct Contemporary Corroboration:**
  - Koller's direct next-day uncoded reply **`MUN-196`** (28 July 1955, record `41425`) explicitly states both **`$145.83`** (`ONEFOURFIVE PD EIGHTTHREE`) and **`$170.22`** (`ONESEVENZERO PD TWOTWO`, arising from C/M 6-21 for `$85.11` misposted as a D/M: `2 × $85.11 = $170.22`), and clarifies that `DM 713` (`SEVENONETHREE`) is an unrelated footnote expense item.
  - Koller's earlier **`MUN-146`** (21 July 1955, record `41357`) reports Munich's unadjusted June 30 operating figure as **`$5,942,533.20`**, which minus `$145.83` yields **`$5,942,387.37`** (`CF_MU`) to the exact cent.
  - Nine contemporary 1955 pen-decoded telexes (`MUN-9`, `MUN-11`, `MUN-220`, `MUN-13`, `MUN-12`, `MUN-250`, `NYC-103`, `NYC-112`, plus `MUN-153` exact 5-term sum `$79,000`) establish all 34 entries of `key.tsv` strictly as `W` (0 context-inferred entries).
- **Independent Blind Two-Reader Transcription:** `blind_pass1_reader_a.txt` and `blind_pass1_reader_b.txt` agreed **100.0%** word-for-word across the entire header and body (**0 relabeled tokens**; see `relabel_checks.md`).
- **Pre-Registered RFC 3161 `tools/holdout` Validation (`verification/`):**
  - Prior to downloading or viewing untouched 1955 pen-decoded records **`MUN-10`** (2 May 1955, record `41629`, handwritten `$ 3500`) and **`MUN-5`** (2 November 1955, record `43237`, handwritten `60,000` & `1,800,000`), `key_holdout.tsv` (34 entries) was locked, frozen with `MANIFEST_v1.sha256`, and DigiCert RFC 3161-timestamped (`MANIFEST_v1.sha256.tsr`).
  - **`RESULT_v1.json` (`metric: group`, 11 held-out tokens across 10 distinct codewords including arithmetically derived `HOLM`, `PINTO`, `PIKE`):** score **`1.0000`** vs. 200 shuffled controls (`best = 0.5455`, `mean = 0.1477 ± 0.0968`, `0 / 200`, `p_empirical = 0.005`, **`z = 8.8`**; bar `0.85`) → **`VALIDATED`**.
  - Verified by `python3 tools/holdout/check.py fec1955` → **`1 result(s) checked. result: valid`**.
- **Standalone Verifier:** `python3 targets/fec1955/verify_replay.py` → 34 `W` entries, **87 / 87 (`100.0%`)** coded tokens across 11 monetary figures, all 4 exact arithmetic identities verified to the cent, **0 mismatches**.
- No archival scans are committed.
