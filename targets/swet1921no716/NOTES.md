# SWET Radiogram No. 716 — Viktor Kopp (relaying Ionov) to Georgy Chicherin, for Lev Kamenev (29 July 1921, Catalogue #11245)

**Author:** João Costa (`joaocpst-code`, Independent Researcher)  
**AI Assistance Disclosure:** Antigravity (Gemini Neon)  
**License:** CC BY 4.0 (no archival scans are redistributed in this package)  
**Catalogue:** `#11245` (*Berlin radiogram 716, Viktor Kopp to Georgy Chicherin, 29 July 1921*, D=4 S=2)  

Status: decoded, not read; no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). About 13 of 62 words stand whole (21.0%); 275 of 325 pairs of figures have a value (84.6%). Nine groups are lost, and the text gives names and phrases, not sentences.

**Result:** Ciphertext-only recovery (by the contributor's account) of the **30-column SWET transposition Order `004`** (`w = 30`, absent from `targets/swet1921/pool.tsv`, `catalogue.tsv`, and `targets/swet1921_latin/orders.tsv`), verified zero-leakage against frozen `targets/swet1921/` assets (`0/5,000` random `w=30` keys `z = +14.67`; `0/5,000` shuffled CTs `z = +15.57`; `0/20` search-matched SA refits `z = +18.50`, margin `+0.6757`), plus blind cross-check on intact companion **`#9073`** (`L = 650`, `+0.7580`, `0/5,000`, `z = +23.60 / +23.95`). Historically, this is the exact **Funkspruch Nr. 716** cited four days later by Ionov in our companion package **`swet1921no725` (`#12697`, 2 August 1921)**: *«"Каменеву". Прошу ответа на номера семь один шесть [716] и семь два один...»*.

**Prior solution (`first_break: false`):** David Oranchak listed `#11245` (and `#9073`) on his 21 December 2026 blog (`https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen`) as `read in part (bank order)` under `new 004 (9073)` with fragmentary English summaries, together with the complete order, the transcribed groups and the undivided literal output, but without a word-divided Russian reading or a PR.

## Earlier publication (review, 28 December 2026)

David Oranchak's page of [21 December 2026](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen) gives more than an English summary. [new_orders.tsv](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/new_orders.tsv) prints order `004` complete, and it is the same as the order here in all 30 columns. [11245.txt](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/transcripts/11245.txt) has the groups, and [summary.json](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/results/summary.json) has the literal Russian output, not divided into words. All 131 groups are the same as in his transcript; 93% of the output is the same (the nine lost groups are placed a little differently). The contributor's first text said that the order and the literal text had not been published; the review corrected this. The contributor reports finding the order again from the ciphertext. That cannot be checked from the files, and the page was known before the work, so the method is recorded as "read with known key". New here are the attempt to divide the words, the word count, the full translation and the control runs in `control_results.json`.

On this damaged text alone the search does not settle the order: another order scores a little higher (+0.169 against +0.153). The order rests on the four indicator figures and on no. 273 (catalogue 9073). Control 2 uses only 25,000 steps, and with that number the search does not find the order on the true text either, so its z value says little. Another placing of the nine lost groups inside the two short blocks scores higher (0.199 against 0.153), so their places are not certain either.

[Transcription](transcription.txt) · [Recovered Order 004](order_004.txt) · [Unedited Decryption](decryption.txt) · [Russian Reading](reading.md) · [English Translation](translation.md) · [Replay Script](replay.py) · [Control Script](control.py) · [Control Results](control_results.json) · [SHA-256 Manifest](SHA256SUMS.txt)

---

## 1. Archival Provenance, Scan Verification & Counter-Proven 8+1 Lost Groups

- **Archival Witness (Catalogue `#11245`):** Central Military Archive (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660`, part 1, PDF pp. 127–128 (ff. 126–127; `https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=127`), pencil intercept by Polish Sgt. Wierzcholski (`Nr 367 Berlin 150 30.7. / Tschitscherin Moskau funkspruch No 716 vom 29 juli 1921.`, closing `= Kopp +`).
- **Direct Visual Scan Verification:** All 131 handwritten pencil groups were checked on zoomed crops of native CAW-WBH scans `660_1_p127.jpg` and `660_1_p128.jpg`:
  - `L01 g1` literally has a handwritten `?` before `0628` (`?0628`, opener slot; `0628` are all-even → `SWET-RU`);
  - `L01 g3` clearly reads `54762` (correcting catalogue note `57762`);
  - `L16 g3` literally has a handwritten `?` in `1944?`;
  - **Counter spacing directly verified on the pencil sheet proves 8+1 = 9 lost groups:** `25` groups (incl. opener) before `00025` (`L04 g2`), only **`17`** groups between `00025` and `00050` (`L06 g4`, **8 lost**), `25` to `00075` (`L09 g6`), **`24`** between `00075` and `00100` (`L12 g7`, **1 lost**), `25` to `00125` (`L15 g6`), and `13` after `00125`. Inserting `8 × ?????` at body index `39` (between `21131` and `76031`) and `1 × ?????` at original body index `73` (between `43272` and `00379`) restores all `134` body groups (`650` exact payload digits).
- **Four-Way Indicator Verification (strictly external `targets/swet1921/decimal.txt`):**
  - Early indicator (`3rd` digit of body groups 1–10): `27834 84970` → **`a = 004`**, **`c = 650`**
  - Late indicator (`body[-3]` and `body[-2]` before `91120`): `41130 78924` → **`e = 650`**, **`b = 004`**
  - Exact four-way match: **`a == b == 004`** and **`c == e == 650`** (`21 × 30 + 20 = 650` digits, `325` dinomes, zero padding zeros).

---

## 2. Recovery of Order `004` (`w = 30`) & Prior Art

1. **Absence from Repository Tables:** Verified programmatically absent from `targets/swet1921/pool.tsv` and `targets/swet1921_latin/orders.tsv` (both asserted in `replay.py`), `targets/swet1921/catalogue.tsv`, all `targets/swet*` target directories, and all live open GitHub issues/PRs on 27 December 2026.
2. **Independent Ciphertext-Only Recovery:** Pair-aware Numba SA recovered the full 30-column **Order `004`** ciphertext-only (`0 / 435` improving 2-opt swaps on intact `#9073`):
   - **Order `004` readout (0-based, block `k` → column `c`):**
     `[11, 14, 16, 25, 29, 8, 19, 26, 17, 0, 23, 12, 3, 13, 28, 7, 10, 5, 24, 4, 6, 21, 20, 15, 9, 22, 1, 18, 27, 2]`
   - **Order `004` readout (1-based):**
     `[12, 15, 17, 26, 30, 9, 20, 27, 18, 1, 24, 13, 4, 14, 29, 8, 11, 6, 25, 5, 7, 22, 21, 16, 10, 23, 2, 19, 28, 3]`
3. **Prior Art (`first_break: false`):** David Oranchak's 21 December 2026 blog page listed `#11245` and `#9073` under `new 004 (9073)` with English summaries, together with the complete order, the transcribed groups and the undivided literal output, but without a word-divided Russian reading or a PR.

---

## 3. Historical Content (Summary)

Relayed from Berlin on **29 July 1921** by **Viktor Kopp** to **Georgy Chicherin** for **Lev Kamenev** (`[Ка]меневу`), eight days after VTsIK created the **All-Russian Famine Relief Committee (VK Pomgol)** under Kamenev (21 July 1921), this **Funkspruch Nr. 716** is signed by **Ionov** (`ионо[в]`) and proposes establishing a Berlin branch of the relief committee working under Kamenev's chairmanship and instructions, listing proposed members (*Feifets, Krichevsky, Tretler, Lindberg, Stankevich, Prof. ... Krylov*) and urgently requesting instructions. Four days later, Ionov's **Funkspruch Nr. 725** (`targets/swet1921no725`, Catalogue `#12697`, 2 August 1921) explicitly begged Kamenev for a reply to **"Nos. 716 and 721"** and urged the immediate arrival of Maxim Gorky.

---

## 4. Zero-Leakage External Statistical Controls & Blind Cross-Check

Evaluated strictly on `transcription.txt` (with counter-proven 8+1 gaps) against frozen external `targets/swet1921/` scoring tables (`control.py` → `control_results.json`):

| Test | Observed | Null Mean | Null SD | Null Max | Nulls `>= Obs` | `z`-score |
|---|---:|---:|---:|---:|---:|---:|
| **1a. `#11245` vs 5,000 random `w=30` orders** | `+0.1528` | `-1.3435` | `0.1020` | `-1.0128` | **`0 / 5,000`** | **`+14.67`** |
| **1b. `#11245` vs 5,000 shuffled CTs** | `+0.1528` | `-1.3648` | `0.0975` | `-0.9910` | **`0 / 5,000`** | **`+15.57`** |
| **2. `#11245` vs 20 SA refits (`48 × 25k`)** | `+0.1528` | `-0.5229` | `0.0365` | `-0.4367` | **`0 / 20`** | **`+18.50`** |
| **Blind `#9073` (Nr. 273, `L=650`)** | **`+0.7580`** | — | — | — | **`0 / 5,000`** (1a & 1b) | **`+23.60` / `+23.95`** |

---

## Transcription doubts

Direct visual inspection of zoomed crops of `I_301_8_660_1.pdf` pp. 127–128 confirmed all 131 handwritten pencil groups:

- **Operator's literal `?` marks:** `L01 g1` (`?0628`, opener) and `L16 g3` (`1944?`) carry `?` written directly in pencil by Sgt. Wierzcholski; preserved verbatim.
- **`L01 g3` (`54762`):** Clearly `4` under the `5`'s top bar (correcting catalogue note `57762`).
- **9 lost groups proven by counter spacing (no blank spaces drawn on the sheet):** `8` groups lost between `00025` and `00050` (only `17` written) and `1` group lost between `00075` and `00100` (`24` written). Exact insertion positions (`body[39]` between `21131` and `76031`; `body[73]` between `43272` and `00379`) are inferred by maximizing external DVP score across the two shortened blocks and transparently parameterized in `replay.py`.

## Remaining gaps

- 9 lost 5-digit groups (`45` missing digits) plus operator's `?` in `1944?` produce `50 / 325` `?` dinomes distributed across all 30 columns (leaving `13 / 62` whole verbatim words and `275 / 325 = 84.62%` mapped dinomes) — blocker: `illegible` (not received on the air; sole known Polish intercept).

## Escalation

- [x] siblings: intact companion wire `#9073` (Nr. 273, 20 April 1921, `L = 650`) independently verified blind under the exact same 30-column Order `004` (`+0.7580`, `z = +23.60 / +23.95`); directly linked historically to `targets/swet1921no725` (Nr. 725, 2 August 1921).
- [x] known keys: frozen `targets/swet1921/key.tsv` unchanged; Order `004` verified absent from `pool.tsv`, `catalogue.tsv`, and `orders.tsv`.
- [x] prior art: Oranchak's Dec 21 blog disclosed and credited (`first_break: false`).
- [x] key rebuild: 30-column Order `004` recovered ciphertext-only without using any prior key.

## 5. Reproduction

```bash
python replay.py /path/to/cyphersolver_repo
```
Verifies absence of Order `004` from `pool.tsv` and `orders.tsv`, all four indicators (`a = b = 004`, `c = e = 650`), counter-proven 8+1 lost-group alignment, byte-for-byte `decryption.txt` match (`275/325` mapped), and external DVP+contact score (`+0.152789`), exiting with status `0`.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Viktor Kopp to Georgy Chicherin, 29 July 1921](https://www.ww1ciphers.com/m/15072) (his count: deciphered). 31% of his words stand without brackets; our key on our transcription gives 24% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).
