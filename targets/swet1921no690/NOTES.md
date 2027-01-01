# SWET Radiogram No. 690 — Viktor Kopp (relaying Zarkh) to Georgy Chicherin, for Andrei Lezhava (21 July 1921, Catalogue #6337)

**Author:** João Costa (`joaocpst-code`, Independent Researcher)  
**AI Assistance Disclosure:** Antigravity (Gemini Neon)  
**License:** CC BY 4.0 (no archival scans are redistributed in this package)  
**Catalogue:** `#6337` (*Soviet diplomatic cipher radiogram no. 690, Berlin to Moscow, 21 July 1921*, D=4 S=2)  

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). Read in part: **53 of 68 Russian words stand whole verbatim (`77.94%`)** under the strictest count (`55/68 = 80.88%` separating two standalone punctuation `?` signs after `порт` and `а`), with **`257 / 268` (`95.90%`) dinomes mapped**.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Result:** Ciphertext-only recovery (by the contributor's account) of the 22-column SWET transposition **Order `088`** (`w = 22`, absent from `targets/swet1921/pool.tsv`, `catalogue.tsv`, and `targets/swet1921_latin/orders.tsv`), verified zero-leakage against frozen `targets/swet1921/` assets (`0/5,000` random keys `z = +19.41`; `0/5,000` shuffled CTs `z = +19.50`; `0/20` search-matched SA refits `z = +35.27`, margin `+1.4266`) plus blind German `SWET-Latin` cross-check on companion `#11256` (`targets/swet1921latin_no594`, `de-modern.o4.ns = -2.3243`, `0/5,000`, `z = +6.53 / +6.47`).

**Prior solution (`first_break: false`):** David Oranchak listed `#6337` on his 21 December 2026 blog (`https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen`) as `read (bank order)` under `new 088 (6337)` with an English summary, together with the complete order, the transcribed groups and the undivided literal output, but without a word-divided Russian reading or a PR.

## Earlier publication (review, 28 December 2026)

David Oranchak's page of [21 December 2026](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen) gives more than an English summary. [new_orders.tsv](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/new_orders.tsv) prints order `088` complete, and it is the same as the order here in all 22 columns. [6337.txt](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/transcripts/6337.txt) has the groups, and [summary.json](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/results/summary.json) has the literal Russian output, not divided into words. The output in `decryption.txt` is the same as his, letter for letter, and all 116 groups of the transcription are the same, the four figures marked `?` included. The contributor's first text said that the order and the literal text had not been published; the review corrected this. The contributor reports finding the order again from the ciphertext. That cannot be checked from the files, and the page was known before the work, so the method is recorded as "read with known key". New here are the divided Russian reading, the word count, the full translation and the control runs in `control_results.json`.

With 96 random starts of 2,000,000 steps our own search finds this order from the text alone (+0.585; a shuffled copy reaches -0.72). Control 2 uses only 25,000 steps, and with that number the search does not find the order on the true text either, so its z value says little.

[Transcription](transcription.txt) · [Recovered Order 088](order_088.txt) · [Unedited Decryption](decryption.txt) · [Russian Reading](reading.md) · [English Translation](translation.md) · [Replay Script](replay.py) · [Control Script](control.py) · [Control Results](control_results.json) · [SHA-256 Manifest](SHA256SUMS.txt)

---

## 1. Archival Provenance, Scan Verification & Indicators

- **Archival Witness (Catalogue `#6337`):** Central Military Archive (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660`, part 2, PDF p. 13 (`https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=13`), lowest of three typed messages on the sheet (`poz do msp dn 24.7. godz 0900.- / nr 252 berlin w 128 22/7 tschitscherin moscau funkspruch no 690 vom 21 juli 1921 swet`, signed `kopp. -`).
- **Direct Visual Scan Verification:** Visually checked against a zoomed high-resolution crop of native CAW-WBH scan `I_301_8_660_2.pdf` p. 13: `116` typed groups (`60002` all-even opener → `SWET-RU`, 4 counters `00025..00100`, `111` non-counter body groups); 4 heavily overstruck digits kept strictly as `?` (`2302?`, `53?57`, `41?14`, `?1863`); `L01 g4` clearly reads `91735` (correcting catalogue note `91738`); struck-through `023` after `14287` on `L02` and cancelled line-wrap starts in the right margins of `L05` (`8`) and `L08` (`5`) are omitted.
- **Four-Way Indicator Verification (strictly external `targets/swet1921/decimal.txt`):**
  - Early indicator (`3rd` digit of body groups 1–10): `92768 13406` → **`a = 088`**, **`c = 536`**
  - Late indicator (`body[-3]` and `body[-2]` before `70000`): `56826 65878` → **`e = 536`**, **`b = 088`**
  - Exact four-way match: **`a == b == 088`** and **`c == e == 536`** (`24 × 22 + 8 = 536` payload digits, `268` dinomes).
- **One Lost Group in Final Block (`00100..`):** Only `12` groups follow `00100` where length `536` requires `13`. Inserting `?????` at body index `108` (immediately after `88145` and before the late indicators `56826 65878`) restores exact 536-digit alignment and unlocks the entire closing Russian text (`дробь четыре два семь шесть ... номер двести семь а. за[р]х`).

---

## 2. Recovery of Order `088` (`w = 22`) & Prior Art

1. **Absence from Repository Tables:** Verified programmatically absent from `targets/swet1921/pool.tsv` and `targets/swet1921_latin/orders.tsv` (both asserted in `replay.py`), `targets/swet1921/catalogue.tsv`, all `targets/swet*` target directories, and all live open GitHub issues/PRs on 27 December 2026.
2. **Independent Ciphertext-Only Recovery:** Pair-aware Numba SA recovered the full 22-column **Order `088`** ciphertext-only (`0 / 231` improving 2-opt swaps):
   - **Order `088` readout (0-based, block `k` → column `c`):**
     `[6, 12, 18, 3, 7, 8, 20, 5, 21, 9, 2, 16, 1, 4, 19, 11, 15, 17, 10, 0, 14, 13]`
   - **Order `088` readout (1-based):**
     `[7, 13, 19, 4, 8, 9, 21, 6, 22, 10, 3, 17, 2, 5, 20, 12, 16, 18, 11, 1, 15, 14]`
3. **Prior Art (`first_break: false`):** David Oranchak's 21 December 2026 blog page listed `#6337` and `#11256` with English summaries noting `new 088 (6337)`, together with the complete order, the transcribed groups and the undivided literal output, but without a word-divided Russian reading or a PR.

---

## 3. Historical Content (Summary)

Continuation of Funkspruch No. 689 (typed directly above on `CAW-WBH I.301.8.660/2 p. 13`, 21 July 1921), relayed by **Viktor Kopp** in Berlin to **Georgy Chicherin** in Moscow. The first item quotes the British price of medium-quality coal ex British port (*локо английский порт*) at **32 shillings per ton = 448 German marks** (implying `280 Marks/£`, matching the mid-July 1921 Berlin exchange rate). The second paragraph (*абзац*), addressed to Deputy Commissar of Foreign Trade **Andrei Lezhava** and signed **Zarkh** (`номер 207а`), replies to wire `332/4276` of 13 July by repeating Zarkh's No. `203a` of 12 July that immediate execution is impossible for lack of available cash.

---

## 4. Zero-Leakage External Statistical Controls

Evaluated strictly on `transcription.txt` (with `?????` at body index `108`) against frozen external `targets/swet1921/` scoring tables (`control.py` → `control_results.json`), plus blind German `SWET-Latin` cross-check on companion `#11256` (`lang/cache/de-modern.o4.ns.npy`, frozen 80-cell `key.tsv`):

| Control Test | Model / Table | Observed | Null Mean | Null SD | Null Max | Nulls `>= Obs` | `z`-score |
|---|---|---:|---:|---:|---:|---:|---:|
| **1a. `#6337` vs 5,000 random `w=22` orders** | `dvp.u32.gz` + `contacts` | `+0.5848` | `-1.7496` | `0.1203` | `-1.3097` | **`0 / 5,000`** | **`+19.41`** |
| **1b. `#6337` vs 5,000 shuffled CTs** | `dvp.u32.gz` + `contacts` | `+0.5848` | `-1.7528` | `0.1199` | `-1.3223` | **`0 / 5,000`** | **`+19.50`** |
| **2. `#6337` vs 20 SA refits (`48 × 25k`)** | `dvp.u32.gz` + `contacts` | `+0.5848` | `-0.8418` | `0.0404` | `-0.7639` | **`0 / 20`** | **`+35.27`** |
| **Blind DE cross-check `#11256` (`L=234`)** | `de-modern.o4.ns` / 80-cell | **`-2.3243`** | `-4.5236` | `0.3369` | `-3.2858` | **`0 / 5,000`** (1a & 1b) | **`+6.53` / `+6.47`** |

---

## Transcription doubts

Direct visual inspection of the zoomed crop of `I_301_8_660_2.pdf` p. 13 confirmed the typed groups and preserved all ambiguities without back-filling:

- **Four heavily overstruck digits kept strictly as `?`:** `L02 g1` (`2302?`, 8/6 overstrike), `L03 g1` (`53?57`, 3/8 overstrike), `L08 g1` (`41?14`, 8/6 overstrike), and `L09 g2` (`?1863`, 5/1 overstrike).
- **`L01 g4` (`91735`):** Clearly typed `91735` on p. 13 (correcting the catalogue note `91738`).
- **Cancelled/struck typing artefacts omitted:** `L02` struck-through `023` after `14287` (`00025` counter confirms 25 groups without it); struck-through right-margin line-wrap starts after `L05` (`8`) and `L08` (`5`).
- **Lost 5-digit group in final block (`00100..`):** Only 12 groups survive after `00100` where `c = e = 536` requires 13; `replay.py` inserts `?????` at body index `108` (after `88145`, before `56826 65878`), accounting for 5 of the 11 `?` dinomes in `decryption.txt`.

## Remaining gaps

- 15 of 68 words (`53/68 = 77.94%` strict; `55/68 = 80.88%` separating two punctuation `?` signs) contain `?` from the 4 overstruck digits and 1 lost 5-digit group or minor typing slips (`восеноь`, `сооббщсою`, `афзац`, `ваша`) — blocker: `illegible` (sole typed witness; sense is 100% continuous and verified by the 32s = 448M coal exchange-rate check).

## Escalation

- [x] siblings: companion German `SWET-Latin` wire `#11256` (`targets/swet1921latin_no594`) verified blind under the exact same Order `088` (`-2.3243`, `z = +6.53 / +6.47`).
- [x] known keys: frozen `targets/swet1921/key.tsv` unchanged; Order `088` verified absent from `pool.tsv`, `catalogue.tsv`, and `orders.tsv`.
- [x] prior art: Oranchak's Dec 21 blog disclosed and credited (`first_break: false`).
- [x] key rebuild: 22-column Order `088` recovered ciphertext-only without using any prior key.

## 5. Reproduction

```bash
python replay.py /path/to/cyphersolver_repo
```
Verifies absence of Order `088` from `pool.tsv` and `orders.tsv`, all four indicators (`a = b = 088`, `c = e = 536`), lost-group alignment at body index `108`, byte-for-byte `decryption.txt` match (`257/268` mapped), and external DVP+contact score (`+0.584757`), exiting with status `0`.
