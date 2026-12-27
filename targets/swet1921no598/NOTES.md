# SWET Radiogram 598 — Viktor Kopp to Georgy Chicherin (4 July 1921, Catalogue #11237)

**Author:** João Costa (`joaocpst-code`, Independent Researcher, `drajoao1991@hotmail.com`)  
**AI Assistance Disclosure:** Antigravity (Gemini Neon)  
**License:** CC BY 4.0 (no archival scans are redistributed in this package)  
**Zenodo Archive:** https://zenodo.org/records/25673602 (DOI: `10.5281/zenodo.25673602`)  
**Catalogue:** `#11237` (*SWET radiogram 598, Viktor Kopp to Georgy Chicherin, 4 July 1921*)  
**Status:** **Solved (Novel Transposition Order `041`, width `w = 24`)** — first recovery of `SWET` transposition Order `041`, verified with zero-leakage controls (`0/5,000` fixed-order nulls, `z = +21.74` / `+22.21`; `0/20` search-matched full-pipeline SA refits, `z = +23.86`).

[Transcription](transcription.txt) · [Recovered Order 041](order_041.txt) · [Unedited Decryption](decryption.txt) · [Russian Reading](reading.md) · [English Translation](translation.md) · [Replay Script](replay.py) · [Control Results](control_results.json) · [SHA-256 Manifest](SHA256SUMS.txt)

---

## 1. Archival Provenance & Indicators

- **Archive:** Central Military Archive (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660`, part 1, PDF p. 115 (`f. 114 lower`), `Berlin 34 w 136`, `L. 295`.
- **Header:** `Berlin 34 w 136= Tschscterim moskau = funkspruch L. 295 / nzmmer 598 vom 4 juli 1921 swet=`
- **Opener:** `26844` (all-even digits → Russian `SWET-RU` straddling/2-digit table, `targets/swet1921/key.tsv`).
- **Four-Way Indicator Verification (using strictly external `targets/swet1921/decimal.txt`):**
  - Early indicator (`3rd` digit of groups 1–10 after opener): `15221 25116` → **`a = 041`**, **`c = 576`**
  - Late indicator (full groups `g[-3]` and `g[-2]` before `80000`): `56356 85441` → **`e = 576`**, **`b = 041`**
  - Exact match: **`a == b == 041`** (100% novel order absent from `targets/swet1921/pool.tsv` and `targets/swet1921_latin/orders.tsv`) and **`c == e == 576`** (exact unwrapped payload length after stripping opener, 25-group counters `00025/00050/00075/00100`, 10 early indicator digits, 2 late indicator groups, and 4 trailing zeros of `80000` = **`576` digits = `24 × 24` exact rectangle**).

---

## 2. Cryptanalytic Recovery of Novel Order `041` (`w = 24`)

1. **Zero-Leakage External Scoring Assets:** All widths, column pairings, and permutations were scored solely against the pre-existing, frozen `origin/main:targets/swet1921/{key.tsv, contacts.tsv, dvp.u32.gz}` tables, on the **raw unedited blind transcription** (`transcription.txt`, preserved verbatim without post-hoc corrections).
2. **Width Detection (`w = 12..36`):** A 24-core Numba Stage-1 unigram-PMI sweep across all widths `w = 12..36` produced a sharp global spike at **`w = 24`** (`+0.3045` vs `+0.1548` runner-up at non-multiple widths; `576 = 24 × 24` exact rectangle).
3. **Exact Maximum-Weight Perfect Matching + Two-Stage SA:** Because `w = 24` is even and `576 = 24 × 24`, the ciphertext partitions into 24 equal blocks of 24 digits whose adjacent pairs form Russian two-digit signs. Exact blossom maximum-weight perfect matching (`networkx.max_weight_matching`) recovered all 12 column pairs directly (`mean_PMI = +0.3045`, `z = +12.26` vs 20 matched nulls), and 192-restart 12-pair SA followed by 96-restart free 24-column polish converged to the unique global optimum **`+0.785672`**:

   - **Order `041` readout (0-based, block `k` → column `c`):**
     `[1, 10, 17, 20, 3, 6, 2, 11, 18, 8, 15, 23, 13, 19, 5, 21, 0, 9, 16, 4, 7, 12, 14, 22]`
   - **Order `041` readout (1-based):**
     `[2, 11, 18, 21, 4, 7, 3, 12, 19, 9, 16, 24, 14, 20, 6, 22, 1, 10, 17, 5, 8, 13, 15, 23]`

---

## 3. Historical Content (Summary)

Relayed by **Viktor Kopp** to **Georgy Chicherin** on **4 July 1921**, the dispatch bundles two encrypted messages from **Zarkh** (2 July 1921, Nos. 179 and 180) to **Boris Stomonyakov** (Soviet Trade Representative in Berlin) and **Andrei Lezhava** (Deputy Commissar of Foreign Trade):

- **No. 179 (2 July 1921):** Reports that **Deutsche Luft-Reederei** (*«Деиче Луфтредереи»*) declined equity participation (*«отказываясь участвовать капиталом»*) but agreed to equip the Soviet–German air line for a fee (*«согласна оборудовать линию за вознаграждение»*), and that DLR's submitted cost estimate confirms **Evgeny Gvaita's** project (*«подтверждает проект Гваитза»*) — a key milestone four months before the formal November 1921 founding of **Deruluft**.
- **No. 180 (2 July 1921):** Urgently requests Stomonyakov's instructions (referring to wire No. 176 of 29 June) on whether to insure cargoes arriving from Russia after unloading, and a final decision on cargo insurance.

---

## 4. Zero-Leakage Statistical Controls

All controls were evaluated on the **raw unedited blind transcription** (`transcription.txt`) using only the frozen external `targets/swet1921/` scoring tables:

| Control Test | Observed | Null Mean | Null SD | Null Max | Nulls `>= Obs` | `z`-score |
|---|---:|---:|---:|---:|---:|---:|
| **1a. 5,000 random 24-col keys on real CT** | `+0.7857` | `-1.9048` | `0.1237` | `-1.4013` | **`0 / 5,000`** | **`+21.74`** |
| **1b. 5,000 shuffled CTs under Order `041`** | `+0.7857` | `-1.8953` | `0.1207` | `-1.4837` | **`0 / 5,000`** | **`+22.21`** |
| **2a. 20 search-matched nulls (Stage-1 Blossom PMI)** | `+0.3045` | `+0.0129` | `0.0238` | `+0.0504` | **`0 / 20`** | **`+12.26`** |
| **2b. 20 search-matched nulls (Stage-2 Full SA)** | `+0.7857` | `-0.9813` | `0.0741` | `-0.8365` | **`0 / 20`** | **`+23.86`** |

---

## 5. Reproduction

```bash
python replay.py /path/to/cyphersolver/targets/swet1921
```
Verifies all four indicators (`a = b = 041`, `c = e = 576`), payload length (`576`), byte-for-byte `decryption.txt` reproduction, and external DVP+contact score (`+0.785672`), exiting with status `0`.
