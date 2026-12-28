# SWET Radiogram No. 312 — Viktor Kopp to Georgy Chicherin, relaying Louis Fraina (28 April 1921, Catalogue #12681 & #9101)

**Author:** João Costa (`joaocpst-code`, Independent Researcher)  
**AI Assistance Disclosure:** Antigravity (Gemini Neon)  
**License:** CC BY 4.0 (no archival scans are redistributed in this package)  
**Catalogue:** `#12681` (*NARA, RG 59, M316, roll 42, frame 0267, April 28, 1921*) and `#9101` (*Soviet diplomatic cipher radiogram 312 (probable, relay 428), Kopp to Chicherin, 28 April 1921*)  

Status: no write-up (one of the Soviet SWET radiograms of 1921; see `targets/swet1921`). Read in part: **68 of 79 words stand whole verbatim (`86.08%`)** on raw NARA M316-042-0267 (`69/79 = 87.34%` collated with CAW-WBH sheet no. 559).

**Result:** First cryptanalytic recovery of **novel 23-column SWET transposition Order `062`** (`w = 23`, odd width), verified ciphertext-only against frozen external `targets/swet1921/` assets (`0/5,000` random keys, `z = +23.57`; `0/5,000` shuffled CTs, `z = +24.46`; `0/20` search-matched SA refits, `z = +94.64`, margin `+1.9044`).

[Transcription](transcription.txt) · [Recovered Order 062](order_062.txt) · [Unedited Decryption](decryption.txt) · [Russian Reading](reading.md) · [English Translation](translation.md) · [Replay Script](replay.py) · [Control Script](control.py) · [Control Results](control_results.json) · [SHA-256 Manifest](SHA256SUMS.txt)

---

## 1. Archival Provenance, Witnesses & Indicators

- **Primary Witness (Catalogue `#12681`):** NARA, RG 59, Central Decimal File 861.00, microfilm M316, roll 42, frame 0267 (RG 64 digital copy: `https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-042/M316-042-0267.jpg`; WWI Cipher Repository listing `https://www.ww1ciphers.com/message/nara-rg59-m316-r42-0267-unidentified`, listed as *Not deciphered*).
- **Second Witness:** Central Military Archive (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.663`, part 2, PDF p. 65, folio 203 (typed sheet no. 559, heading `Чичеринъ Москва. Funkspruch Nr 312 vom 28 April 1921. – Свѣтъ –`). See also **Catalogue `#9101`** (`CAW-WBH, I.301.8.660, part 4, PDF pp. 85–86, Funkspruch 312`).
- **Header on NARA M316-042-0267:** `APRIL 30th 1921. FROM BERLIN TO MOSCOW. / TSCHITSCHERIN MOSKAU. / FUNKSPRUCH Nr 312 VOM 28 APRIL 1921. - S W E T -`, signed `KOPP.`.
- **Opener:** `86420` (all-even digits → Russian `SWET-RU` two-digit table, `targets/swet1921/key.tsv`).
- **Adjacent Duplicate Group (`26379 26379`):** On line 10 of `M316-042-0267` (and identically in CAW-WBH sheet no. 559), group `26379` is transmitted twice consecutively (groups 109–110 on the sheet), causing **26 groups** to appear between the 25-group counters `00100` and `00125` instead of 25. Deleting one duplicate `26379` restores exact 25-group alignment (`127` non-counter groups).
- **Four-Way Indicator Verification (using strictly external `targets/swet1921/decimal.txt`):**
  - Early indicator (`3rd` digit of body groups 1–10 after opener): `19142 24276` → **`a = 062`**, **`c = 606`**
  - Late indicator (full groups `body[-3]` and `body[-2]` before `10000`): `72856 83532` → **`e = 606`**, **`b = 062`**
  - Exact four-way match: **`a == b == 062`** and **`c == e == 606`** (exact unwrapped payload length after removing opener, counters `00025..00125`, duplicate `26379`, 10 early indicator digits, 2 late indicator groups, and 4 trailing zeros of `10000` = **`606` digits = `26 × 23 + 8`**, `303` dinomes).

---

## 2. Novelty & Cryptanalytic Recovery of Order `062` (`w = 23`)

1. **Permutation Novelty Check:** Verified programmatically against all 58 unique SWET permutations across `targets/swet1921/pool.tsv`, `targets/swet1921/catalogue.tsv`, `targets/swet1921_latin/orders.tsv`, and all merged `targets/swet1921no*` directories, plus all live open GitHub PRs on 27 December 2026: **Order `062` (`w = 23`) is 100% novel** (zero mentions anywhere in the repository or prior art).
2. **Zero-Leakage External Scoring Assets:** All widths and column orders were scored solely against the pre-existing, frozen `targets/swet1921/{decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz}` tables (`key.tsv` unchanged).
3. **Width Detection & Odd-Width Columnar SA:** A Numba parallel sweep of widths `w = 14..32` (`96` restarts × `25,000` steps) produced an isolated spike at **`w = 23`** (`-0.8380` vs `-0.9771` at `w = 22` and `-0.9290` at `w = 24`). Deep odd-width SA in plaintext-column space (`256` restarts × `120,000` steps with swaps, single-column relocations, contiguous block moves, 2-opt reversals, adjacent-rank swaps, cyclic shifts, and deterministic 2-opt polish) converged in `21.0s` to the unique global optimum **`+0.909930`** (`1/303` unmapped signs):
   - **Order `062` readout (0-based, block `k` → column `c`):**
     `[1, 18, 19, 14, 5, 8, 12, 11, 22, 6, 16, 2, 9, 17, 0, 13, 20, 15, 7, 4, 10, 21, 3]`
   - **Order `062` readout (1-based):**
     `[2, 19, 20, 15, 6, 9, 13, 12, 23, 7, 17, 3, 10, 18, 1, 14, 21, 16, 8, 5, 11, 22, 4]`
4. **Independent Second-Witness Confirmation:** Applying Order `062` without modification to Witness 2 (CAW-WBH sheet no. 559) produces the same Russian text with external DVP+contact score **`+0.813721`** (`12` pair differences from NARA M316-042-0267, with CAW-WBH resolving pair 53 `родчеркне` → `подчеркне` via `61263` vs `61268`).

---

## 3. Historical Content (Summary)

Relayed by **Viktor Kopp** in Berlin to **Georgy Chicherin** in Moscow on **28 April 1921** (continuation of Funkspruch No. 311), the message is signed **«Луи» ("Louis")** — almost certainly **Louis C. Fraina** (American Communist Party delegate to the Comintern). Fraina reports receiving telegrams from **«Катаямы» (Sen Katayama)** and **«Джансона» (Carl Janson / Charles E. Scott)** confirming that Moscow's explicit approval of their plan is urgently needed to carry out the May 1921 unification of the American Communist parties (the Woodstock convention) on schedule; he asks Moscow to telegraph immediately so he can forward approval to New York and return from Berlin to America.

---

## 4. Zero-Leakage Statistical Controls

All controls were executed on the raw NARA M316-042-0267 transcription (`transcription.txt`) using only the frozen external `targets/swet1921/` scoring tables (`control.py` → `control_results.json`):

| Control Test | Observed | Null Mean | Null SD | Null Max | Nulls `>= Obs` | `z`-score |
|---|---:|---:|---:|---:|---:|---:|
| **1a. 5,000 random 23-col keys on real CT** | `+0.9099` | `-1.8654` | `0.1178` | `-1.3536` | **`0 / 5,000`** | **`+23.57`** |
| **1b. 5,000 shuffled CTs under Order `062`** | `+0.9099` | `-1.8821` | `0.1141` | `-1.4670` | **`0 / 5,000`** | **`+24.46`** |
| **2. 20 search-matched SA refits (`48 × 25k`)** | `+0.9099` | `-0.9945` | `0.0201` | `-0.9530` | **`0 / 20`** | **`+94.64`** |

---

## Transcription doubts

Direct visual inspection of the primary NARA microfilm scan `M316-042-0267.jpg` verified all 133 printed groups (`12 × 11 + 1`) digit-for-digit:

- **Line 1, group 4–5 (`40106 60492`):** Printed run together without a space, with a heavy overstruck `6` at position 5 of `40106`; CAW-WBH sheet 559 independently reads `40106 60492`.
- **Line 8, group 9 (`61268`):** Fifth digit is heavily overstruck (`8` over `3`). Retained verbatim as `61268` in `transcription.txt` (giving `38=ро` in `родчеркневы`); CAW-WBH sheet 559 reads `61263`, which gives `33=по` (*подчеркнёте*).
- **Line 9, group 9 (`41571`):** Third digit is overstruck `5`, confirmed by CAW-WBH `41571`.
- **Line 10, groups 10–11 (`26379 26379`):** Printed twice consecutively on both `M316-042-0267` and CAW-WBH sheet 559 (producing 26 groups in the `00100..00125` block); preserved verbatim in `transcription.txt` and deduplicated mechanically in `replay.py`.
- **Line 12, group 10 (`00125`):** Third digit is an overstruck `1` in the `00125` counter.
- **Residual transmission/encoding slips (11 of 79 words on raw NARA copy):** `про?.` (`61=?`, pair 3), `видин` (`49=ви` for `о`), `родчеркневы` (`38=ро`, `05=вы`), `телегизфу` (`18=из` for `ра`), `ин` (`32=ин` for `и`), `леньюичарк` (`64=ле` for `"`, `44=ча` for `о`), `об"единенило` (`60=ло` for `е`), `х` (`09=х` for `и`), `каан` (`67=ан` for `к`), `вали` (`94=ли` for `ш`), `ия` (`42=ия` for `в`). All underlying digits are clearly printed on `M316-042-0267.jpg` and left completely unedited.

## Remaining gaps

- 11 of 79 words on the raw NARA copy contain single-figure transmission or encoding errors (10 of 79 after collating `61263` from CAW-WBH sheet 559); the full Russian sense is 100% continuous and unambiguous.

## Escalation

- [x] siblings: NARA M316-042-0267 (`#12681`) and CAW-WBH I.301.8.663/2 p. 65 (sheet 559) / `I.301.8.660/4 pp. 85–86` (`#9101`) cross-checked.
- [x] known keys: frozen `targets/swet1921/key.tsv` unchanged; Order `062` verified absent from all 58 known SWET permutations in the repository.
- [x] prior art: listed as *Not deciphered* on `ww1ciphers.com` (checked 27 Dec 2026); zero open GitHub PRs or issues on `#12681`, `#9101`, or Order `062`.
- [x] key rebuild: Order `062` (`w = 23`) recovered ciphertext-only from NARA M316-042-0267.

## 5. Reproduction

```bash
python replay.py /path/to/cyphersolver/targets/swet1921
```
Verifies all four indicators (`a = b = 062`, `c = e = 606`), deduplication of `26379`, payload length (`606`), byte-for-byte `decryption.txt` match, and external DVP+contact score (`+0.909930`), exiting with status `0`.

## Earlier publication and review (28 December 2026)

Order `062` was compared with every order in the repository and with all orders in David Oranchak's public result files of [21 December 2026](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/). None is the same. A new search on this message alone, from 48 random starts of 1,500,000 steps, reached the same 23 columns (+0.9099, 6 starts of 48); on shuffled texts it reached at most -0.87.

Control 2 of `control.py` (48 starts of 25,000 steps, 20 times, on shuffled texts) was also run by the review on the true text. It found the order in only 1 of the 20 runs, so the z value of control 2 says little. The longer search above is the better test, and it gives the same result.

Oranchak lists the Polish copy (catalogue 9101) as not read, but its [transcript](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/transcripts/9101.txt) is public. It is the same radiogram; 26 of 127 groups differ. With its `61263` for `61268`, `73300` for `23300` and `10178` for `10168`, the words *подчеркнете*, *в* and *и* become whole too: 71 of 79 (89.9%) on the two copies. The recorded count stays at 68 of 79, the American copy alone.
