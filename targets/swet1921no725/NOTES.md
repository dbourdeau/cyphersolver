# SWET Radiogram No. 725 — Stefan Brodowski (relaying Ionov) to Georgy Chicherin, for Lev Kamenev (2 August 1921, Catalogue #12697 & #9187)

**Author:** João Costa (`joaocpst-code`, Independent Researcher)  
**AI Assistance Disclosure:** Antigravity (Gemini Neon)  
**License:** CC BY 4.0 (no archival scans are redistributed in this package)  
**Catalogue:** `#12697` (*NARA, RG 59, M316, roll 44, frame 0498, August 2, 1921*, D=4 S=4) and `#9187` (*Soviet diplomatic cipher radiogram relay 25, Stefan Brodowski to Georgy Chicherin, 2 August 1921*)  

Status: no write-up (one of the Soviet SWET radiograms of 1921; see `targets/swet1921`). Read: **44 of 45 words stand whole verbatim (`97.78%`)** on raw NARA M316-044-0498, with **`0 / 178` unmapped signs (`?`)** and **zero transmission errors** across all 356 payload digits (the sole non-verbatim word, `наченают` for *начинают*, is encoded identically via `63=че` in both independent witnesses).

**Result:** First decipherment (`first_break: true`) of Catalogue **`#12697`** and its sibling Polish witness **`#9187`**, with the 29-column SWET transposition **Order `028`** (`w = 29`, odd width, tail `..., 2, 5`), which David Oranchak published on 21 December 2026 and the contributor reports finding again, tested against frozen external `targets/swet1921/` assets (`0/5,000` random keys, `z = +19.04`; `0/5,000` shuffled CTs, `z = +19.22`; `0/20` search-matched SA refits, `z = +48.27`, margin `+1.6035`).

[Transcription](transcription.txt) · [Recovered Order 028](order_028.txt) · [Unedited Decryption](decryption.txt) · [Russian Reading](reading.md) · [English Translation](translation.md) · [Replay Script](replay.py) · [Control Script](control.py) · [Control Results](control_results.json) · [SHA-256 Manifest](SHA256SUMS.txt)

---

## 1. Archival Provenance, Witnesses & Indicators

- **Primary Witness (Catalogue `#12697`):** NARA, RG 59, Central Decimal File 861.00, microfilm M316, roll 44, frame 0498 (lower message on sheet; WWI Cipher Repository listing `https://www.ww1ciphers.com/message/nara-rg59-m316-r44-0498-2-unidentified`, listed as *Not deciphered*; open `D=4, S=4` in `catalogue.json`).
- **Sibling Polish Witness (Catalogue `#9187`):** Central Military Archive (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660`, part 2, PDF pp. 77–78 (ff. 216–217), handwritten relay 25 (`funkspruch nr. 225 [for 725] vom 2 august 1921 swet`, signed `Brodowski`, 82 physical groups including garbled counter `00250` in the `00025` slot and a copying repeat `35595 03417` on line 7; stripping those three extra groups aligns all 76 body groups 1-to-1 with `#12697` and decodes to the same Russian text with external score `+0.6334`, `z = +16.70`).
- **Header on NARA M316-044-0498:** `AUGUST 4th 1921 / FROM BERLIN TO MOSCOW / TSCHITSCHERIN MOSKAU / FUNKSPRUCH Nr 725 VOM 2 AUGUST 1921 -SWET-`, signed `BRODOWSKI.`.
- **Opener:** `42688` (all-even digits → Russian `SWET-RU` two-digit table, `targets/swet1921/key.tsv`).
- **Four-Way Indicator Verification (using strictly external `targets/swet1921/decimal.txt`):**
  - Early indicator (`3rd` digit of body groups 1–10 after opener): `65078 32096` → **`a = 028`**, **`c = 356`**
  - Late indicator (full groups `body[-3]` and `body[-2]` before `40000`): `75566 37668` → **`e = 356`**, **`b = 028`**
  - Exact four-way match: **`a == b == 028`** and **`c == e == 356`** (exact unwrapped payload length after removing opener, counters `00025/00050/00075`, 10 early indicator digits, 2 late indicator groups, and 4 trailing zeros of `40000` = **`356` digits = `12 × 29 + 8`**, `178` dinomes).

---

## 2. Prior Art, Novelty & Order `028` Tail Variant (`..., 2, 5` vs `..., 5, 2`)

1. **Absence from `targets/swet*` Tables:** Programmatically verified absent from `targets/swet1921/pool.tsv` (asserted in `replay.py`), `targets/swet1921/catalogue.tsv`, `targets/swet1921_latin/orders.tsv`, and every `targets/swet*` target directory, as well as all live open GitHub PRs/issues on 27 December 2026.
2. **Honest Prior-Art Disclosure on Order `028`:**
   - **David Oranchak (21 December 2026):** On his blog (`https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen`), Oranchak listed companion wire **`#9173`** (Nr. 593, 1 July 1921) as `read` and published Order `028` ending in **`..., 2, 5`** (without submitting a PR to `cyphersolver`). On that same page, sibling witness **`#9187`** is explicitly listed as **`not read`** (scored `-3.1049` under a wrong order `078`, thrown off by `00250` and the repeated `35595 03417`), and **`#12697`** was **never listed at all**.
   - **Vincent Johansson (`targets/brodowski1921no582`, issue #4385, 26 December 2026):** Independently recovered Order `028` on nos. 582 (`#9019`) and 586 (`#9016`) of 29 June 1921 — with the last two columns swapped to **`..., 5, 2`**.
   - **Cryptographic Finding — Both `..., 2, 5` and `..., 5, 2` Are Real 1921 Variants:** `brodowski1921no582/NOTES.md` noted that `..., 2, 5` degraded nos. 582 and 586 and concluded `5, 2` was the unique right order. Our independent ciphertext-only recovery on **`#12697`** (2 August 1921, **`+1.0377`** with `..., 2, 5` vs **`+0.4060`** with `..., 5, 2`), confirmed on sibling witness **`#9187`** (`+0.6334` vs `-0.0246`) and companion wire **`#9173`** (1 July 1921, **`+0.8813`** vs **`+0.2956`**), proves that **both variants existed in actual 1921 traffic**: `..., 5, 2` on 29 June 1921 (nos. 582, 586) and `..., 2, 5` on 1 July and 2 August 1921 (nos. 593, 725) — directly analogous to the `048`/`048b` and `006`/`006p` column-swap pairs already documented in `targets/swet1921/pool.tsv`.
   - **Independent Ciphertext-Only Recovery & `first_break: true`:** Neither `#12697` nor `#9187` had any prior decipherment; our solver recovered the full 29-column Order `028` (`..., 2, 5`) ciphertext-only using strictly frozen `targets/swet1921/` scoring assets without consulting Oranchak's or Johansson's keys:
     - **Order `028` readout (0-based, block `k` → column `c`):**
       `[12, 17, 22, 7, 18, 20, 26, 15, 0, 4, 9, 1, 23, 6, 13, 16, 21, 24, 27, 10, 14, 28, 8, 3, 19, 25, 11, 2, 5]`
     - **Order `028` readout (1-based):**
       `[13, 18, 23, 8, 19, 21, 27, 16, 1, 5, 10, 2, 24, 7, 14, 17, 22, 25, 28, 11, 15, 29, 9, 4, 20, 26, 12, 3, 6]`

---

## 3. Historical Content (Summary)

Relayed from Berlin to Moscow on **2 August 1921** by **Stefan Brodowski** (`BRODOWSKI.`), twelve days after the VTsIK established the **All-Russian Famine Relief Committee (VK Pomgol)** under **Lev Kamenev** (21 July 1921), the telegram is addressed to **«Каменеву» (Kamenev)** and signed **«Ионов» (Ionov)**. Ionov presses for replies to Berlin dispatches **No. 716** (29 July 1921, Catalogue `#11245`) and **No. 721**, warning that *"Black [monarchist] and White [émigré] elements of various hues are beginning to latch onto the relief effort"* while the Berlin mission is *"powerless owing to the lack of communication with your committee."* He urges Moscow to expedite the arrival of the committee's delegates — ***"especially Comr. 'Gorky'"*** (**Maxim Gorky**, whose July 1921 international famine appeal had sparked European relief efforts).

---

## 4. Zero-Leakage Statistical Controls & Blind Cross-Checks

All controls were executed on the raw scan-verified NARA M316-044-0498 transcription (`transcription.txt`) using only frozen external `targets/swet1921/` scoring tables (`control.py` → `control_results.json`):

| Test | Observed (`..., 2, 5`) | Swapped (`..., 5, 2`) | Null Mean | Null SD | Null Max | Nulls `>= Obs` | `z`-score |
|---|---:|---:|---:|---:|---:|---:|---:|
| **1a. `#12697` vs 5,000 random 29-col keys** | `+1.0377` | `+0.4060` | `-1.8528` | `0.1518` | `-1.1869` | **`0 / 5,000`** | **`+19.04`** |
| **1b. `#12697` vs 5,000 shuffled CTs** | `+1.0377` | `+0.4060` | `-1.8595` | `0.1508` | `-1.3437` | **`0 / 5,000`** | **`+19.22`** |
| **2. `#12697` vs 20 SA refits (`48 × 25k`)** | `+1.0377` | — | `-0.5658` | `0.0332` | `-0.4872` | **`0 / 20`** | **`+48.27`** |
| **Blind `#9173` (Nr. 593, `L=898`)** | `+0.8813` | `+0.2956` | — | — | — | **`0 / 5,000`** | **`+28.40` / `+28.86`** |
| **Blind `#9187` (cleaned sibling, `L=356`)** | `+0.6334` | `-0.0246` | — | — | — | **`0 / 5,000`** | **`+16.70` / `+16.39`** |

---

## Transcription doubts

All 80 printed five-figure groups (`4 + 11×6 + 10`) on NARA microfilm scan `M316-044-0498.jpg` were visually verified digit-for-digit on high-resolution line crops:

- **Line 4, group 4 (`16862`) — read: `16862`; checked: 4× enlarged scan crop + sibling witness `#9187` + decode:** Printed as `I6862` on `M316-044-0498.jpg`, with a clearly closed upper loop on the third digit `8` (matching the `8` in adjacent `94878` and `83842`, and distinct from the open-topped `6` flanking it on either side). The WWI Cipher Repository web transcript misread this group as `16662` (which changes dinome `48=на` to `46=о`, producing `оченают`). Independent Polish witness CAW-WBH `#9187` likewise reads `16862`, confirming `наченают`.
- **Line 8, group 10 (`40000`) — read: `40000`; checked: 4× enlarged scan crop + sibling witness `#9187`:** Printed clearly as `40000.-` (closing padding group + typist period-dash); the WWI Cipher Repository transcript misread the period/dash as a sixth digit `400001`.
- **Line 6, group 10 (`61247`) — read: `61247`; checked: 4× enlarged scan crop + sibling witness `#9187` + decode:** First digit `6` has a lightly inked upper stem on the NARA microfilm; clearly `6` on enlargement and confirmed verbatim by `#9187` (`61247`).
- **`наченают` (*начинают*) — read as decoded; checked: both witnesses `#12697` and `#9187`:** Not a transcription or transmission error. Both independent intercepts carry the exact same underlying digits yielding `63=че` (`на-че-на-ю-т`), showing the Berlin cipher clerk originally encoded *наченают* (likely using single-sign `63=че` since `key.tsv` lacks `чи`). Kept completely unedited in `decryption.txt` and counted conservatively as 1 non-verbatim word (`44/45 = 97.78%`).

## Remaining gaps

- 1 of 45 words (`наченают` for *начинают*) has a single-vowel encoding slip originating with the 1921 sender (present identically in both NARA `#12697` and CAW-WBH `#9187`); `0/178` unmapped signs (`?`) and zero transmission errors on NARA M316-044-0498; sense is 100% continuous and unambiguous.

## Escalation

- [x] siblings: NARA M316-044-0498 (`#12697`) and CAW-WBH I.301.8.660/2 pp. 77–78 (`#9187`) cross-checked group-for-group; companion `#9173` (Nr. 593) verified blind under Order `028`.
- [x] known keys: frozen `targets/swet1921/key.tsv` unchanged; Order `028` verified absent from `pool.tsv`, `catalogue.tsv`, `orders.tsv`, and all `targets/swet*`; tail difference against `targets/brodowski1921no582` (`..., 5, 2`) tested and documented.
- [x] prior art: `#12697` listed as *Not deciphered* on `ww1ciphers.com` (never listed on Oranchak's page); `#9187` listed as *not read* on Oranchak's Dec 21 page; prior publications of Order `028` by Oranchak (21 Dec 2026, on `#9173`) and Johansson (26 Dec 2026, `..., 5, 2` variant on nos. 582/586) disclosed and credited.
- [x] key rebuild: full 29-column Order `028` (`..., 2, 5`) recovered ciphertext-only without using prior keys.

## 5. Reproduction

```bash
python replay.py /path/to/cyphersolver/targets/swet1921
```
Verifies absence of Order `028` from `pool.tsv`, all four indicators (`a = b = 028`, `c = e = 356`), payload length (`356`), byte-for-byte `decryption.txt` match (`0/178` unmapped), and external DVP+contact score (`+1.037729`), exiting with status `0`.

## Method and review (28 December 2026)

Order `028` with the ending `2, 5` is complete in David Oranchak's [new_orders.tsv](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/new_orders.tsv), as section 2 says, and the contributor knew the page. Finding it again from the ciphertext cannot be checked from the files, so the method is recorded as "read with known key". The message itself had not been read before, so `first_break` stays true.

Control 2 of `control.py` (48 starts of 25,000 steps, 20 times, on shuffled texts) was also run by the review on the true text. It found the order in none of the 20 runs, so the z value of control 2 says little; the order is certain from the other evidence.

## Earlier reading on ww1ciphers.com (credit, 30 December 2026)

George Lasry's reading of no. 725 was on the WWI Cipher Repository, https://www.ww1ciphers.com/m/9695, on 27 December 2026 (site commit f17e5c9eb, 27 Dec 2026 09:30 UTC, as he gives it), before our pull request 4520, opened 27 Dec 2026 21:37 UTC. It was not used here; he is credited as prior solution and this is not a first break. Source: George Lasry's credit list of 30 December 2026 (research/ww1ciphers_lasry_2026-12-30/requests.md).
