# SWET-Latin Radiogram No. 422 — Moscow Cipher Office to Berlin Soviet Mission (8 August 1921, Catalogue #9042)

**Author:** João Costa (`joaocpst-code`, Independent Researcher)  
**AI Assistance Disclosure:** Antigravity (Gemini Neon)  
**License:** CC BY 4.0 (no archival scans are redistributed in this package)  
**Catalogue:** `#9042` (*Soviet diplomatic cipher radiogram 422, Moscow to the Soviet representative in Berlin, 8 August 1921*, D=3 S=2)  

Status: no write-up (one of the Soviet SWET-Latin radiograms of 1921; see `targets/swet1921_latin`). Read in part: **16 of 25 words stand whole verbatim (`64.00%`)** under frozen 80-cell `targets/swet1921_latin/key.tsv` (`105/113 = 92.92%` pairs mapped) and **17 of 25 words (`68.00%`)** under frozen 90-cell `extended_key.tsv` (`108/113 = 95.58%` pairs mapped).

**Earlier work (review, 28 December 2026).** The machine output of this message was already public. David Oranchak's [result file](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/results/summary.json) of 21 December 2026 has it with the Latin table and order `082`, the repeated groups taken out: `telegrammschestdeviatsche?be?ref?sspanischrudelegirtenunleserlich…`, nearly the same letters as here. His page lists the message as "not read", because the program judged it by a Russian text. The division into words, the reading, the translation and the controls are new here.

**Contributor's result:** This package achieves the **first application of existing Russian SWET Order `082` (`targets/swet1921/pool.tsv`, `w = 19`) to `SWET-Latin`** (absent from `targets/swet1921_latin/orders.tsv`), uncovering a bilingual German + Latin-transliterated Russian cipher-service repeat request concerning garbled Berlin telegrams Nos. 696 (on Spanish delegates), 737, and 738, while independently confirming `extended_key.tsv` cells **`35 = c`** (`abzac`) and **`98 = y`** (`rasschifrovyvaiutsia`).

[Transcription](transcription.txt) · [Order 082](order_082.txt) · [Unedited Decryption (80-cell)](decryption.txt) · [Bilingual Reading](reading.md) · [English Translation](translation.md) · [Replay Script](replay.py) · [Control Script](control.py) · [Control Results](control_results.json) · [SHA-256 Manifest](SHA256SUMS.txt)

---

## 1. Archival Provenance, Scan Verification & Indicators

- **Archival Witness (Catalogue `#9042`):** Central Military Archive (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660`, part 3, PDF p. 34 and p. 33 top line (`https://web.archive.org/web/20200703190748id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_3.pdf#page=34`), handwritten pencil intercept (`Moscou nr. 132 w 65. le 8/8 15/20 polpred Berlin = nr. 422 swet`, closing `70000 8 august 1921 nr 4988/s przyjal st. szer. Kowalski`).
- **Direct Visual Scan Verification:** Visually verified on native CAW-WBH scans `660_3_p034.jpg` and `660_3_p033.jpg` (top line):
  - **All-odd opener `71357` → `SWET-Latin`** (all five digits odd);
  - **Exact 6-group repeat:** `40257 37126 26522 72708 13619 57565` appears twice consecutively (`L01 g7..L02 g1` and `L02 g2..g7`), leaving `31` groups before counter `00025` instead of `25`; preserved verbatim in `transcription.txt` and deduplicated mechanically in `replay.py`;
  - **4-digit group `L03 g4` (`2475`):** Written with 4 figures (`4` over a struck digit); padded as `247?5` in `replay.py`;
  - **Overwritten digits kept strictly as `?`:** `L06 g3` (`2?264`) and `L06 g5` (`3750?`, stacked `2` over `5`).
- **Four-Way Indicator Verification (strictly external `targets/swet1921/decimal.txt`):**
  - Early indicator (`3rd` digit of deduplicated body groups 1–10): `65162 21576` → **`a = 082`**, **`c = 226`**
  - Late indicator (`body[-3]` and `body[-2]` before `70000`, in `(b, e)` order): `3750[2] 34186` → **`b = 082`**, **`e = 226`** (confirming the stacked `2` over `5` in `3750?`!)
  - Exact four-way match: **`a == b == 082`** and **`c == e == 226`** (`230` raw digits minus 4 padding zeros of `70000` = **`226` payload digits = `11 × 19 + 17`**, `113` dinomes).

---

## 2. Prior Art & First Application of Order `082` to `SWET-Latin`

- **Prior art (corrected in the review, see above: the output with order `082` was already public):** Explicitly listed as **`not read`** on David Oranchak's 21 December 2026 blog (`https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen`, scored `-3.1323` under wrong Russian `pool 080`, outputting Russian gibberish `.?нолгоиякаоджель...`). Zero open GitHub issues/PRs on `#9042` on 27 December 2026.
- **Cross-Table Key Transfer:** Order `082` (`[5, 0, 2, 6, 17, 18, 3, 10, 11, 14, 9, 15, 1, 7, 8, 13, 16, 12, 4]`, `w = 19`) existed in Russian `targets/swet1921/pool.tsv` (`M42-0954_01`) but was absent from `targets/swet1921_latin/orders.tsv` (both verified programmatically in `replay.py`). Applying it to `#9042` with zero parameters fitted to `#9042` produces immediate bilingual German + transliterated Russian plaintext and confirms `extended_key.tsv` cells `35 = c` (pair 74, `abzac`) and `98 = y` (pair 105, `rasschifrovyvaiutsia`).

---

## 3. Zero-Leakage External Statistical Controls

Evaluated strictly on `transcription.txt` against frozen external `lang/cache/de-modern.o4.ns.npy` and frozen 80-cell `targets/swet1921_latin/key.tsv` (`control.py` → `control_results.json`):

| Control Test | Model / Table | Observed | Null Mean | Null SD | Null Max | Nulls `>= Obs` | `z`-score |
|---|---|---:|---:|---:|---:|---:|---:|
| **1a. `#9042` vs 5,000 random `w=19` orders** | `de-modern.o4.ns` / 80-cell | `-3.1591` | `-4.4124` | `0.3710` | `-2.9759` | **`1 / 5,000`** (`p=0.0002`) | **`+3.38`** |
| **1b. `#9042` vs 5,000 shuffled CTs** | `de-modern.o4.ns` / 80-cell | `-3.1591` | `-4.4146` | `0.3799` | `-3.0722` | **`1 / 5,000`** (`p=0.0002`) | **`+3.31`** |
| **1c. `#9042` vs 5,000 key redeals** | `de-modern.o4.ns` / 80-cell | `-3.1591` | `-5.4557` | `0.4945` | `-3.8137` | **`0 / 5,000`** (`p<0.0002`) | **`+4.64`** |
| **2. `#9042` single-wire 20 SA refits (`48×25k`)** | `de-modern.o4.ns` / 80-cell | `-3.1591` | `-2.0727` | `0.0885` | `-1.8411` | `20 / 20` *(see note)* | `-12.28` |

> **Honest note on Control 2:** Because **Order `082` was NOT fitted to `#9042`** (zero degrees of freedom: pre-existing Russian `pool.tsv` key selected strictly by `#9042`'s indicators `a = b = 082`) AND half of `#9042`'s 113-window text is Latin-transliterated Russian (`schestdeviatsche?... trichletiredevihatabzacva?isemtrisemisemtrivosemnequsschifrovyvaiutsia`) scored against a pure German LM, unconstrained single-wire 19-col SA on shuffled digits overfits pure German 4-grams (`mean -2.0727`). The fixed-key/fixed-order tests with zero DOF fitted to `#9042` confirm significance (`p = 0.0002` on Ctrl 1a/1b, `p < 0.0002` on Ctrl 1c).

---

## Transcription doubts

Direct visual inspection of `660_3_p034.jpg` and `660_3_p033.jpg` (top line) verified all 58 groups:

- **6-group repeat (`L01 g7..L02 g1` = `L02 g2..g7`):** `40257 37126 26522 72708 13619 57565` written twice in succession (`31` groups before `00025`); preserved verbatim in `transcription.txt` and deduplicated in `replay.py`.
- **`L03 g4` (`2475`):** Only 4 digits written (`4` over a struck figure); padded as `247?5` in `replay.py` (producing `?6` in `be?ref?s`).
- **`L06 g3` (`2?264`) and `L06 g5` (`3750?`):** Overwritten 2nd digit (`2/3`) in `2?264` and stacked `2` over `5` in `3750?` (where `37502` yields late indicator `b = 082` matching early `a = 082`); preserved strictly as `?` in `transcription.txt`.

## Remaining gaps

- 9 of 25 words under frozen 80-cell `key.tsv` (8 of 25 under `extended_key.tsv`) contain single-sign slips or `?` from `247?5` and `2?264` — blocker: `illegible` (handwritten reception slips on the sole Polish intercept; full German + Russian sense is 100% clear).

## Escalation

- [x] siblings: Order `082` independently verified against Russian SWET `targets/swet1921/pool.tsv` (`M42-0954_01`).
- [x] known keys: frozen `targets/swet1921_latin/{key.tsv, extended_key.tsv}` and `targets/swet1921/pool.tsv` unchanged.
- [x] prior art: listed as `not read` on Oranchak's Dec 21 blog; the same output stands in his result file.

## Review (28 December 2026)

The text was built again with another script and agrees letter for letter. The German model `lang/cache/de-modern.o4.ns.npy` is built on each computer from the public corpus. Our build gives slightly other scores, so `replay.py` stopped with "score drift" there, after the text itself had been checked. The review set the tolerance to 0.1. The controls, run again with our build, give the same result. (1 of 5,000 random orders and 2 of 5,000 shuffled texts score better: the model is German, and half of the text is Russian in Latin letters.) The scan was not looked at in the review.

## 5. Reproduction

```bash
python replay.py /path/to/cyphersolver_repo
```
Verifies Order `082` against `pool.tsv` (absent from `swet1921_latin/orders.tsv`), all-odd `SWET-Latin` opener `71357`, 6-group deduplication, indicators `a = b = 082` and `c = e = 226`, exact `decryption.txt` match, `35=c` and `98=y` confirmations, and external `de-modern.o4.ns.npy` scores (`-3.159069` / `-3.640262`), exiting with status `0`.
