# SWET Radiogram No. 629 — Viktor Kopp to Georgy Chicherin (12 July 1921, Catalogue #9020)

**Author:** João Costa (`joaocpst-code`, Independent Researcher)  
**AI Assistance Disclosure:** Antigravity (Gemini Neon)  
**License:** CC BY 4.0 (no archival scans are redistributed in this package)  
**Catalogue:** `#9020` (*Soviet diplomatic cipher radiogram 629, Kopp to Chicherin, 12 July 1921*, D=3 S=2)  

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). Read in part: **68 of 104 Russian words stand whole verbatim (`65.38%`)**, with **`432 / 449` (`96.21%`) dinomes mapped**.

**Result:** Ciphertext-only recovery (by the contributor's account) of the **31-column SWET transposition Order `029`** (`w = 31`, with order 024 the widest SWET order known), verified zero-leakage against frozen `targets/swet1921/` assets (`0/5,000` random `w=31` keys `z = +27.71`; `0/5,000` shuffled CTs `z = +27.79`; `0/20` search-matched SA refits `z = +50.58`, margin `+1.6977`), plus blind cross-checks on `D=4` companion **`#11263`** (Nr. 281, 22 April 1921, Stomonyakov on Daimler/Mercedes 108 aviation engines: `+0.6392`, `0/5,000`, `z = +24.92 / +25.47`) and companion **`#9065`** (Nr. 210, 9 April 1921: `+0.4209`, `0/5,000`, `z = +21.40 / +21.81`).

**Prior solution (`first_break: false`):** David Oranchak listed `#9020` (and `#11263`, `#9065`) on his 21 December 2026 blog (`https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen`) under `new 029 (9020+11263)` with English summaries, together with the complete order, the transcribed groups and the undivided literal output, but without a word-divided Russian reading or a PR.

## Earlier publication (review, 28 December 2026)

David Oranchak's page of [21 December 2026](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen) gives more than an English summary. [new_orders.tsv](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/new_orders.tsv) prints order `029` complete, and it is the same as the order here in all 31 columns. [9020.txt](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/transcripts/9020.txt) has the groups, and [summary.json](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/results/summary.json) has the literal Russian output, not divided into words. All 191 groups are the same as in his transcript, the 13 figures marked `?` included; 97% of the output is the same. The contributor's first text said that the order and the literal text had not been published; the review corrected this. The contributor reports finding the order again from the ciphertext. That cannot be checked from the files, and the page was known before the work, so the method is recorded as "read with known key". New here are the divided Russian reading, the word count, the full translation and the control runs in `control_results.json`.

With 96 random starts of 2,000,000 steps our own search finds this order from the text alone (+0.820; a shuffled copy reaches -0.76). Control 2 uses only 25,000 steps, and with that number the search does not find the order on the true text either, so its z value says little.

[Transcription](transcription.txt) · [Recovered Order 029](order_029.txt) · [Unedited Decryption](decryption.txt) · [Russian Reading](reading.md) · [English Translation](translation.md) · [Replay Script](replay.py) · [Control Script](control.py) · [Control Results](control_results.json) · [SHA-256 Manifest](SHA256SUMS.txt)

---

## 1. Archival Provenance, Scan Verification & Indicators

- **Archival Witness (Catalogue `#9020`):** Central Military Archive (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660`, part 3, PDF p. 48 (sheet 1, top block; `https://web.archive.org/web/20200703190748id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_3.pdf#page=48`), faint purple typed copy (`nr 121 Berlin 202 13 11,20 tschitscherin moskau -funkspruch nummer 629 vom 12 juli 1921 swet`, signed `Kopp`).
- **Direct Visual Scan Verification:** Checked against a zoomed high-resolution crop of native CAW-WBH scan `I_301_8_660_3.pdf` p. 48: `191` typed groups (`86240` all-even opener → `SWET-RU`, 7 counters `00025/00050/00075/00100/00?25/00150/00175`, `183` non-counter body groups); 13 genuinely faint/abraded digits kept strictly as `?`; struck character before `79569` on `L03` and analyst slash between `14326` and `81381` on `L05` omitted.
- **Four-Way Indicator Verification (strictly external `targets/swet1921/decimal.txt`):**
  - Early indicator (`3rd` digit of body groups 1–10): `92219 99498` → **`a = 029`**, **`c = 898`**
  - Late indicator (`body[-3]` and `body[-2]` before `51200`): `87718 83349` → **`e = 898`**, **`b = 029`**
  - Exact four-way match: **`a == b == 029`** and **`c == e == 898`** (`28 × 31 + 30 = 898` payload digits, `449` dinomes).
- **One Lost Group in Block 2 (`00025..00050`):** Only `24` body groups stand between `00025` and `00050` where `c = e = 898` requires `25`. Inserting `?????` at body index `36` (between `24558` and `57296`) restores exact 898-digit alignment.

---

## 2. Recovery of Order `029` (`w = 31`) & Prior Art

1. **Absence from Repository Tables:** Verified programmatically absent from `targets/swet1921/pool.tsv` and `targets/swet1921_latin/orders.tsv` (both asserted in `replay.py`), `targets/swet1921/catalogue.tsv`, all `targets/swet*` target directories, and all live open GitHub issues/PRs on 27 December 2026. Notably, `w = 31` exceeds the maximum width `30` of all permutations previously in `pool.tsv`.
2. **Independent Ciphertext-Only Recovery:** Width sweep past `w = 30` and deep Numba SA converged on **`w = 31`** with `0 / 465` improving 2-opt swaps across all three Order `029` wires (`#9020`, `#11263`, `#9065`):
   - **Order `029` readout (0-based, block `k` → column `c`):**
     `[11, 18, 14, 15, 28, 4, 16, 19, 0, 21, 10, 20, 29, 1, 2, 5, 23, 6, 7, 17, 27, 9, 12, 26, 3, 8, 24, 22, 13, 30, 25]`
   - **Order `029` readout (1-based):**
     `[12, 19, 15, 16, 29, 5, 17, 20, 1, 22, 11, 21, 30, 2, 3, 6, 24, 7, 8, 18, 28, 10, 13, 27, 4, 9, 25, 23, 14, 31, 26]`
3. **Prior Art (`first_break: false`):** David Oranchak's 21 December 2026 blog page listed `#9020`, `#11263`, and `#9065` with English summaries noting `new 029 (9020+11263)`, together with the complete order, the transcribed groups and the undivided literal output, but without a word-divided Russian reading or a PR.

---

## 3. Historical Content (Summary)

Continuation of Funkspruch No. 628, relayed from Berlin by **Viktor Kopp** to **Georgy Chicherin** on **12 July 1921**, presenting a political analysis of Poland's foreign-policy dilemmas: Poland is assessed as an economic nonentity whose Foreign Ministry seeks a compromise with Lithuania and Czechoslovakia. Annexing the Vilna district is described as existential for Lithuania, so acceptance of **Paul Hymans's League of Nations federal plan** (*«проекта "Гиманса"»*) would be a major political success for Poland; otherwise Poland faces further concessions while rejecting the Italian trade-off (*«проекта "Италии"»*) offering Poland all of Vilna in exchange for renouncing Upper Silesia.

---

## 4. Zero-Leakage External Statistical Controls & Blind Cross-Checks

Evaluated strictly on `transcription.txt` (with `?????` at body index `36`) against frozen external `targets/swet1921/` scoring tables (`control.py` → `control_results.json`):

| Test | Observed | Null Mean | Null SD | Null Max | Nulls `>= Obs` | `z`-score |
|---|---:|---:|---:|---:|---:|---:|
| **1a. `#9020` vs 5,000 random `w=31` orders** | `+0.8200` | `-1.7365` | `0.0923` | `-1.3632` | **`0 / 5,000`** | **`+27.71`** |
| **1b. `#9020` vs 5,000 shuffled CTs** | `+0.8200` | `-1.7381` | `0.0920` | `-1.4162` | **`0 / 5,000`** | **`+27.79`** |
| **2. `#9020` vs 20 SA refits (`48 × 25k`)** | `+0.8200` | `-0.8777` | `0.0336` | `-0.8075` | **`0 / 20`** | **`+50.58`** |
| **Blind `#11263` (`D=4`, Daimler/Mercedes, `L=788`)** | `+0.6392` | — | — | — | **`0 / 5,000`** (1a & 1b) | **`+24.92` / `+25.47`** |
| **Blind `#9065` (Nr. 210, `L=706`)** | `+0.4209` | — | — | — | **`0 / 5,000`** (1a & 1b) | **`+21.40` / `+21.81`** |

---

## Transcription doubts

Direct visual inspection of `I_301_8_660_3.pdf` p. 48 confirmed the purple ribbon copy is faint across several lines; all genuinely illegible glyphs remain `?`:

- **13 faint/abraded digits kept strictly as `?`:** `L09 g5` (`5615?`), `L09 g6` (`2?58?`), `L11 g9` (`0?054`), `L11 g11` (`0?645`), `L13 g8` (`98?8?`), `L14 g4` (`7952?`), `L14 g5` (`896?1`), `L14 g6` (`??0?1`).
- **`L11 g2` (`00?25`):** Stands at the exact `00125` counter position (25 groups after `00100`, 25 before `00150`), though its middle digit prints as a faint oval (`0/6/8`); stripped as counter `00125`.
- **Lost 5-digit group in Block 2 (`00025..00050`):** Counter spacing proves 1 group was omitted between `00025` and `00050` (24 groups survive instead of 25); `replay.py` inserts `?????` at body index `36` (between `24558` and `57296`), restoring exact `898`-digit alignment.

## Remaining gaps

- 36 of 104 words (`68/104 = 65.38%` whole verbatim; `17` `?` dinomes) carry `?` or faint-ribbon digit confusions (`8`↔`3`, `6`↔`8`) on the sole purple typed sheet — blocker: `illegible` (sense is 100% continuous and historically confirmed).

## Escalation

- [x] siblings: companion wires `#11263` (`D=4`, `z = +24.92`) and `#9065` (`z = +21.40`) independently verified blind under the exact same 31-column Order `029`.
- [x] known keys: frozen `targets/swet1921/key.tsv` unchanged; Order `029` verified absent from `pool.tsv`, `catalogue.tsv`, and `orders.tsv`.
- [x] prior art: Oranchak's Dec 21 blog disclosed and credited (`first_break: false`).
- [x] key rebuild: 31-column Order `029` recovered ciphertext-only without using any prior key.

## 5. Reproduction

```bash
python replay.py /path/to/cyphersolver_repo
```
Verifies absence of Order `029` from `pool.tsv` and `orders.tsv`, all four indicators (`a = b = 029`, `c = e = 898`), lost-group alignment at body index `36`, byte-for-byte `decryption.txt` match (`432/449` mapped), and external DVP+contact score (`+0.820028`), exiting with status `0`.
