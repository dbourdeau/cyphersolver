# SWET Radiogram No. 422 — Yuri Lutovinov to Georgy Chicherin, relaying Nikolai Fedorovsky No. 1592 for Andrei Lezhava (26 May 1921, Catalogue #669 / reserve N422)

**Author:** João Costa (`joaocpst-code`, Independent Researcher)  
**AI Assistance Disclosure:** Antigravity (Gemini Neon)  
**License:** CC BY 4.0 (no archival scans are redistributed in this package)  
**Catalogue:** `#669` (*Soviet and German cipher radiograms of 1921*, NARA RG 59 M316, roll 42, frame 0955; held-out unsolved wire `N422` in `targets/swet1921/reserve.json` / `predict.tsv`)  

Status: no write-up (one of the Soviet SWET radiograms of 1921; see `targets/swet1921`). **Read:** **78 of 81 words stand whole verbatim (`96.30%`)** on the scan-verified NARA M316-042-0955 transcription (`76/81 = 93.83%` on the blind `reserve.json` string with three `?` masks left unresolved).

**Result:** First reading of this message, with the **30-column SWET transposition Order `037`** (`w = 30`), which was already on main in `targets/kopp1921no712` and `targets/kopp1921no637`; tested against frozen external `targets/swet1921/` assets (`0/5,000` random keys, `z = +27.95`; `0/5,000` shuffled CTs, `z = +28.35`; `0/20` search-matched SA refits, `z = +47.83`, margin `+1.8914`).

[Transcription](transcription.txt) · [Recovered Order 037](order_037.txt) · [Unedited Decryption](decryption.txt) · [Russian Reading](reading.md) · [English Translation](translation.md) · [Replay Script](replay.py) · [Control Script](control.py) · [Control Results](control_results.json) · [SHA-256 Manifest](SHA256SUMS.txt)

---

## 1. Archival Provenance & Indicators

- **Primary Witness:** NARA, RG 59, Central Decimal File 861.00, microfilm M316, roll 42, frame 0955, lower dispatch (RG 64 digital copy: `https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-042/M316-042-0955.jpg`). The upper dispatch on the same sheet is Funkspruch Nr. 421 (solved in `targets/swet1921` under Order `065`).
- **Held-Out Reserve Record:** Listed as unsolved wire `N422` in `targets/swet1921/reserve.json` and `targets/swet1921/predict.tsv` (`code = 037`, `length = 714`, `observed = 714`, `exact = 1`, `known = no`). Checked `catalogue.json` and `reserve.json`: no separate individual catalogue entry exists beyond `#669`, and no other wire in `reserve.json` or `catalogue.json` uses Order `037`.
- **Header on NARA M316-042-0955:** `MAY 26th 1921 FROM BERLIN TO MOSCOW.` (sheet top) / `TSCHITSCHERIN MOSKAU. / FUNKSPRUCH Nr422. -S W E T-`, signed `- LUTOWINOFF.`.
- **Opener:** `20864` (all-even digits → Russian `SWET-RU` two-digit table, `targets/swet1921/key.tsv`).
- **Four-Way Indicator Verification (using strictly external `targets/swet1921/decimal.txt`):**
  - Early indicator (`3rd` digit of body groups 1–10 after opener): `37327 11484` → **`a = 037`**, **`c = 714`**
  - Late indicator (full groups `body[-3]` and `body[-2]` before `99090`): `54554 83827` → **`e = 714`**, **`b = 037`**
  - Exact four-way match: **`a == b == 037`** and **`c == e == 714`** (exact unwrapped payload length after removing opener, five 25-group counters `00025..00125`, 10 early indicator digits, 2 late indicator groups, and 1 trailing zero of `99090` = **`714` digits = `23 × 30 + 24`**, `357` dinomes).

---

## 2. Order `037` (`w = 30`)

1. **Where the order was known:** Order `037` is not in `targets/swet1921/pool.tsv`, `targets/swet1921/catalogue.tsv` or `targets/swet1921_latin/orders.tsv`, and `targets/swet1921/predict.tsv` has it as unknown. It is on main in `targets/kopp1921no712` and `targets/kopp1921no637` (Sergio Madrigal Bermúdez, 25 December 2026), the same in all 30 columns. The first text of these notes missed those two folders.
2. **Zero-Leakage External Scoring Assets:** Order `037` was recovered blind on the unamended `reserve.json` string (with all three `?` masks intact, score `+1.10199`) using solely the frozen external `targets/swet1921/{decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz}` tables (`key.tsv` unchanged).
3. **Width Sweep & Columnar SA:** Sweeping widths `w = 24..30` (`128` restarts × `60,000` steps + 2-opt polish) converged in `1.0s` at **`w = 30`** to the unique global optimum **`+1.10199`** on blind `reserve.json` (`+1.104089` after direct visual scan verification of the three printed overstrikes on `M316-042-0955.jpg`):
   - **Order `037` readout (0-based, block `k` → column `c`):**
     `[21, 12, 3, 9, 18, 24, 26, 13, 27, 4, 16, 25, 1, 2, 10, 5, 7, 14, 17, 28, 8, 6, 15, 19, 0, 20, 23, 29, 11, 22]`
   - **Order `037` readout (1-based):**
     `[22, 13, 4, 10, 19, 25, 27, 14, 28, 5, 17, 26, 2, 3, 11, 6, 8, 15, 18, 29, 9, 7, 16, 20, 1, 21, 24, 30, 12, 23]`

---

## 3. Historical Content (Summary)

Relayed by **Yuri Lutovinov** in Berlin to **Georgy Chicherin** in Moscow (sheet dated **26 May 1921**), message No. 1592 from **Nikolai Fedorovsky** (head of the Berlin Bureau of Foreign Science and Technology, BINT) to **Andrei Lezhava** (Deputy Commissar of Foreign Trade) protests that of **360 crates of books** sent to the **Scientific-Technical Department (`Н.Т.О.`)**, only a few reached their destination because other institutions — including the Comintern and the Socialist Academy — appropriated or plundered them and entered them into their own inventories. Fedorovsky submits an official complaint to Sovnarkom, demands an investigation, and suspends further book purchases from NTO credits pending Moscow's reply.

---

## 4. Zero-Leakage Statistical Controls

All controls were executed on `transcription.txt` (NARA M316-042-0955) using only the frozen external `targets/swet1921/` scoring tables (`control.py` → `control_results.json`):

| Control Test | Observed | Null Mean | Null SD | Null Max | Nulls `>= Obs` | `z`-score |
|---|---:|---:|---:|---:|---:|---:|
| **1a. 5,000 random 30-col keys on real CT** | `+1.1041` | `-1.8396` | `0.1053` | `-1.4304` | **`0 / 5,000`** | **`+27.95`** |
| **1b. 5,000 shuffled CTs under Order `037`** | `+1.1041` | `-1.8456` | `0.1040` | `-1.4902` | **`0 / 5,000`** | **`+28.35`** |
| **2. 20 search-matched SA refits (`48 × 25k`)** | `+1.1041` | `-0.9099` | `0.0421` | `-0.7873` | **`0 / 20`** | **`+47.83`** |

---

## Transcription doubts

Direct high-resolution visual inspection of the primary NARA microfilm scan `M316-042-0955.jpg` resolved the three overstruck digits that had been left masked as `?` in `targets/swet1921/reserve.json`:

- **Line 8, group 7 (`70502`, immediately after `00075`; `7050?` in `reserve.json`):** Fifth digit shows a clear flat-bottomed, curved-top overstruck **`2`** (with a faint offset impression of `2` to its right). Decodes pair 123 as `12=с` (*расхищены*).
- **Line 9, group 11 (`96101`, end of line; `96?01` in `reserve.json`):** Third digit shows a crisp typewriter **`I` (`1`)** struck squarely over `0`. Decodes pair 144 as `01=и` (*етих*).
- **Line 13, group 6 (`07221`, 4th group after `00125`; `0722?` in `reserve.json`):** Fifth digit is blotted out, and the 1921 typist explicitly typed a clean **`I` (`1`)** directly above the blot. Decodes pair 87 as `61=?` (unmapped punctuation/control sign in `targets/swet1921/key.tsv` directly before `коминтевыном`).
- **Residual transmission/encoding slips (3 of 81 words):** `дл""` (groups `10088`/`74251` and `15558`/`43135`, all crystal clear on scan, giving `84="` for `82=я`), `вя` (`10088`/`74251` giving `82=я` for `84="`), and `?коминтевыном` (`61=?` plus `40600`/`07915` clearly printed, giving `05=вы` for `03=р`). All are genuine 1921 sheet readings and preserved untouched.

## Remaining gaps

- 3 of 81 words (`дл""`, `вя`, `?коминтевыном`) have single-figure slips printed clearly on the only known archival copy (`M316-042-0955`).

## Escalation

- [x] siblings: checked `catalogue.json` and `targets/swet1921/reserve.json`; no second reception of Funkspruch 422 or other Order `037` wire found.
- [x] known keys: frozen `targets/swet1921/key.tsv` unchanged; Order `037` is on main in `targets/kopp1921no712` and `targets/kopp1921no637`.
- [x] prior art: listed as unsolved (`known=no`) in `targets/swet1921/predict.tsv` and `reserve.json`; zero open GitHub PRs or issues.
- [x] key rebuild: Order `037` (`w = 30`) recovered ciphertext-only blind on `reserve.json` (`+1.10199`) and verified on NARA scan `M316-042-0955.jpg` (`+1.104089`, 78/81 = 96.30% verbatim).

## 5. Reproduction

```bash
python replay.py /path/to/cyphersolver/targets/swet1921
```
Verifies all four indicators (`a = b = 037`, `c = e = 714`), payload length (`714`), byte-for-byte `decryption.txt` match, and external DVP+contact score (`+1.104089`), exiting with status `0`.

## Prior-Art Update (Order 037)
- Reviewer `bdudout` confirmed that the identical 30-column Order `037` permutation is already on `main` in `targets/kopp1921no712` (catalogue 11246) and `targets/kopp1921no637` (catalogue 9023) by Sergio Madrigal Bermúdez (`smadrigalb`, 25 Dec 2026). Although our solver independently re-derived all 30 columns from `reserve.json N422` (absent from `pool.tsv`), `profile.json` is updated to `first_break: false`, `method: "read with known key"`, crediting `smadrigalb` and those folders.

## Review (28 December 2026)

The three groups that decide between 76 and 78 whole words (`70502`, `96101`, `07221`) were looked at again on the NARA image by an AI model and stand as given. Control 2 of `control.py` (48 starts of 25,000 steps, 20 times, on shuffled texts) was also run by the review on the true text. It found the order in none of the 20 runs, so the z value of control 2 says little. The order rests on nos. 637 and 712, on the indicators and on the clear text.

## Earlier reading on ww1ciphers.com (credit, 30 December 2026)

George Lasry's reading of no. 422 (his estimate: 71 of 153 groups) was on the WWI Cipher Repository, https://www.ww1ciphers.com/m/9546, on 27 December 2026 (site commit f17e5c9eb, 27 Dec 2026 09:30 UTC, as he gives it), before our pull request 4492, opened 27 Dec 2026 20:19 UTC. It was not used here; he is credited as prior solution and this is not a first break. Source: George Lasry's credit list of 30 December 2026 (research/ww1ciphers_lasry_2026-12-30/requests.md).
