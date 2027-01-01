# SWET-Latin Radiogram No. 594 — Stefan Brodowski (relaying KPD Zentrale) to Georgy Chicherin, for Wilhelm Koenen (2 July 1921, Catalogue #11256)

**Author:** João Costa (`joaocpst-code`, Independent Researcher)  
**AI Assistance Disclosure:** Antigravity (Gemini Neon)  
**License:** CC BY 4.0 (no archival scans are redistributed in this package)  
**Catalogue:** `#11256` (*SWET radiogram 594, Brodowski to Georgy Chicherin, 2 July 1921*, D=4 S=2)  

Status: no write-up (one of the Soviet SWET-Latin radiograms of 1921; see `targets/swet1921_latin`). Read in part: **20 of 24 German words stand whole verbatim (`83.33%`)** (`19/24 = 79.17%` if `rieck` is a slip for *Pieck*), with **`116 / 117` (`99.15%`) pairs mapped** under frozen 80-cell `targets/swet1921_latin/key.tsv` and **`117 / 117` (`100.0%`)** under frozen 90-cell `extended_key.tsv`.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Earlier work (corrected in the review, 28 December 2026).** David Oranchak published this message on 21 December 2026 with more than a summary: all 22 columns of order `088` are in his [list of new orders](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/new_orders.tsv), and the whole German text, letter for letter as here (`koenen.zentralegibt.hechert.und.hoerule…`), is in his [result file](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/results/summary.json). The statements below that he gave no columns and no literal text are therefore wrong. New here are the check of the 54 groups on the scan, the reading in words, the name Heckert, the translation and the controls.

**Contributor's result:** Recovery (reported by the contributor as made from the text alone) of 22-column SWET transposition **Order `088`** (`w = 22`, absent from `targets/swet1921/pool.tsv`, `catalogue.tsv`, and `targets/swet1921_latin/orders.tsv`), with full scan-verified transcription, literal German reading (resolving David Oranchak's tentative `Eckert(?)` to KPD leader **Fritz Heckert** via literal `hechert`), English translation, and zero-leakage controls against frozen `lang/cache/de-modern.o4.ns.npy` (`0/5,000` random keys `z = +6.57`; `0/5,000` shuffled CTs `z = +6.41`; `0/5,000` key redeals `z = +7.04`) plus blind Russian cross-check on companion `#6337` (`+0.5848`, `0/5,000`, `z = +19.24 / +19.66`).

**Prior solution (`first_break: false`):** David Oranchak listed `#11256` on his 21 December 2026 blog (`https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen`) as `read (Latin table, German)` under `new 088 (6337)` with an English summary on the page itself; the columns and the literal text are in his data files (see above).

[Transcription](transcription.txt) · [Recovered Order 088](order_088.txt) · [Unedited Decryption (80-cell)](decryption.txt) · [German Reading](reading.md) · [English Translation](translation.md) · [Replay Script](replay.py) · [Control Script](control.py) · [Control Results](control_results.json) · [SHA-256 Manifest](SHA256SUMS.txt)

---

## 1. Archival Provenance, Scan Verification & Indicators

- **Archival Witness (Catalogue `#11256`):** Central Military Archive (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660`, part 2, PDF pp. 89–90 (ff. 228–229; `https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=89`), pencil handwritten intercept by Polish Radio Station Grudziądz, 4 July 1921 at 19:30 (`ss nr 18. berlin w 65. 4. - / tschitscherin moskau = / funkspruch nr 594. vom 2. juli 1921. swet.`, signed `brodowsky ar`).
- **Direct Visual Scan Verification:** All 54 handwritten pencil groups were verified digit-for-digit against high-resolution zoomed crops of native CAW-WBH scans `I_301_8_660_2.pdf` pp. 89–90 (matching 54/54 groups with David Oranchak's `11256.txt`; trailing full stops after each group and the crossed-out marginal note at the right end of line 5 are omitted).
- **Opener (`71395` — All-Odd → `SWET-Latin`):** Every digit of `71395` is odd, signalling `SWET-Latin`. Counters `00025` and `00050` leave `51` non-counter body groups.
- **Four-Way Indicator Verification (strictly external `targets/swet1921/decimal.txt`):**
  - Early indicator (`3rd` digit of body groups 1–10): `92508 07044` → **`a = 088`**, **`c = 234`**
  - Late indicator (`body[-3]` and `body[-2]` before `64870`): `18104 78768` → **`e = 234`**, **`b = 088`**
  - Exact four-way match: **`a == b == 088`** and **`c == e == 234`** (`235` raw digits minus 1 trailing padding zero of `64870` = **`234` payload digits = `10 × 22 + 14`**, `117` dinomes).

---

## 2. Recovery of Order `088` (`w = 22`) & Prior Art

1. **Absence from Repository Tables:** Verified programmatically absent from `targets/swet1921/pool.tsv` and `targets/swet1921_latin/orders.tsv` (both asserted in `replay.py`), `targets/swet1921/catalogue.tsv`, all `targets/swet*` target directories, and all live open GitHub issues/PRs on 27 December 2026.
2. **Independent Ciphertext-Only Recovery:** Pair-aware Numba SA (`(2p, 2p+1)` pair swaps, insertions, block moves, and block-value swaps) recovered the full 22-column **Order `088`** ciphertext-only with `0 / 231` improving 2-opt swaps:
   - **Order `088` readout (0-based, block `k` → column `c`):**
     `[6, 12, 18, 3, 7, 8, 20, 5, 21, 9, 2, 16, 1, 4, 19, 11, 15, 17, 10, 0, 14, 13]`
   - **Order `088` readout (1-based):**
     `[7, 13, 19, 4, 8, 9, 21, 6, 22, 10, 3, 17, 2, 5, 20, 12, 16, 18, 11, 1, 15, 14]`
3. **Prior Art (`first_break: false`):** David Oranchak's 21 December 2026 blog page listed `#11256` and `#6337` with English summaries noting `new 088 (6337)`; the columns and the literal texts are in his data files. The literal German decode (`47=h 33=e 58=ch 54=er 06=t` = **`hechert`**) resolves Oranchak's tentative `Eckert(?)` to KPD Zentrale member **Fritz Heckert** (1884–1936).

---

## 3. Historical Content (Summary)

Sent from Berlin to Moscow on **2 July 1921** during the **Third Congress of the Comintern** (22 June – 12 July 1921), the KPD Zentrale notifies **Wilhelm Koenen** in Moscow that it grants **Fritz Heckert** (`hechert`) and **Edwin Hoernle** (`hoerule`) the mandate for the international cooperative conference (*Genossenschaftstagung*), and reports that **Walter Stoecker** is ill and unable to travel despite the Zentrale's urging; signed **Rieck** (likely a slip for KPD Zentrale secretary **Wilhelm Pieck**, or a Berlin cover name).

---

## 4. Zero-Leakage External Statistical Controls

Evaluated strictly on `transcription.txt` against frozen external `lang/cache/de-modern.o4.ns.npy` and frozen 80-cell `targets/swet1921_latin/key.tsv` (plus blind Russian cross-check on companion `#6337` against frozen `targets/swet1921/dvp.u32.gz`):

| Control Test | Model / Table | Observed | Null Mean | Null SD | Null Max | Nulls `>= Obs` | `z`-score |
|---|---|---:|---:|---:|---:|---:|---:|
| **1a. `#11256` vs 5,000 random `w=22` orders** | `de-modern.o4.ns` / 80-cell | `-2.3243` | `-4.5221` | `0.3347` | `-3.2508` | **`0 / 5,000`** | **`+6.57`** |
| **1b. `#11256` vs 5,000 shuffled CTs** | `de-modern.o4.ns` / 80-cell | `-2.3243` | `-4.5079` | `0.3406` | `-3.2531` | **`0 / 5,000`** | **`+6.41`** |
| **1c. `#11256` vs 5,000 key redeals** | `de-modern.o4.ns` / 80-cell | `-2.3243` | `-5.8112` | `0.4956` | `-4.1704` | **`0 / 5,000`** | **`+7.04`** |
| **2. `#11256` single-wire 20 SA refits (`48×25k`)** | `de-modern.o4.ns` / 80-cell | `-2.3243` | `-2.2825` | `0.0925` | `-2.0859` | `11 / 20` *(see note)* | `-0.45` |
| **Blind RU cross-check `#6337` (`L=536`)** | `dvp.u32.gz` + `contacts` | **`+0.5848`** | `-1.7519` | `0.1214` | `-1.3357` | **`0 / 5,000`** (1a & 1b) | **`+19.24` / `+19.66`** |

> **Honest note on Control 2 (single-wire 234-digit SA refit):** On a short 234-digit wire (`112` 4-gram windows, including five proper names *Koenen, Hechert, Hoerule, Stoecker, Rieck*), unconstrained 22-column SA on shuffled digits reaches `mean -2.2825` (`11/20` above `-2.3243`). Crucially, the **exact same 22-column Order `088`** was recovered independently on the 536-digit Russian companion wire **`#6337`** (`+0.5848`, `0/5,000`, `z = +19.24 / +19.66`; `0/20` SA refits in `targets/swet1921no690`) and applied blind (zero DOF fitted to `#11256`) where it clears `5,000/5,000` on Ctrl 1a (`z = +6.57`), Ctrl 1b (`z = +6.41`), and Ctrl 1c (`z = +7.04`).

---

## Transcription doubts

Direct visual inspection of zoomed crops of `I_301_8_660_2.pdf` pp. 89–90 verified all 54 handwritten pencil groups clearly (`0` illegible digits; 54/54 match Oranchak's `11256.txt`):

- **Four single-sign encoding/transmission slips (all underlying pencil digits are clearly written on pp. 89–90 and kept completely unedited):**
  - `hechert` (*Heckert*, pair 17: `58=ch` for `23=ck`);
  - `hoerule` (*Hoernle*, pair 26: `22=ru` for `r+n` — classic handwritten `n`/`u` confusion);
  - `genossenhaftstagung` (*Genossenschaftstagung*, pair 41: `47=h` for `77=sch` — single-digit `4`↔`7` slip);
  - `a?fgefordert` / `aoufgefordert` (*aufgefordert*, pair 77: `70=ou` for `78=u` — single-digit `0`↔`8` slip).
- **`rieck` (pairs 113–115):** Clearly written digits yielding `rieck`; possibly a 1-letter slip (`24=r` for `83=p`) for KPD Zentrale secretary Wilhelm *Pieck*, or a Berlin cover name.

## Remaining gaps

- 4 of 24 words (`hechert`, `hoerule`, `genossenhaftstagung`, `a?fgefordert`; 5 if `rieck` = *Pieck*) contain single-sign slips on clearly written digits — blocker: `illegible` (errors on the air or in the original pencilled intercept; sense is 100% clear).

## Escalation

- [x] siblings: companion Russian wire `#6337` (Nr. 690, 21 July 1921, `targets/swet1921no690`) verified blind under the exact same Order `088` (`+0.5848`, `z = +19.24`).
- [x] known keys: frozen `targets/swet1921_latin/{key.tsv, extended_key.tsv}` unchanged; Order `088` verified absent from `pool.tsv`, `catalogue.tsv`, and `orders.tsv`.
- [x] prior art: Oranchak's Dec 21 blog disclosed and credited (`first_break: false`); literal `hechert` resolves his `Eckert(?)`.
- [x] key rebuild: 22-column Order `088` recovered ciphertext-only without using any prior key.

## Review (28 December 2026)

The text was built again with another script and agrees letter for letter. The scan was not looked at in the review. The German model `lang/cache/de-modern.o4.ns.npy` is built on each computer from the public corpus. Our build gives slightly other scores, so `replay.py` stopped with "score drift" there, after the text itself had been checked. The review set the tolerance to 0.1. The controls, run again with our build, give the same result.

## 5. Reproduction

```bash
python replay.py /path/to/cyphersolver_repo
```
Verifies absence of Order `088` from `pool.tsv` and `orders.tsv`, all-odd `SWET-Latin` opener `71395`, four-way indicators (`a = b = 088`, `c = e = 234`), exact 234-digit payload, byte-for-byte `decryption.txt` match (`116/117` 80-cell, `117/117` 90-cell), and external `de-modern.o4.ns.npy` scores (`-2.324270` / `-2.487461`), exiting with status `0`.
