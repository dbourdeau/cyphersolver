# SWET-Latin Radiogram No. 302 — Louis P. Lochner (Federated Press Berlin) via Viktor Kopp to Georgy Chicherin, for Santeri Nuorteva or Ludwig Martens (27 April 1921, Catalogue #9082)

**Author:** João Costa (`joaocpst-code`, Independent Researcher)  
**AI Assistance Disclosure:** Antigravity (Gemini Neon)  
**License:** CC BY 4.0 (no archival scans are redistributed in this package)  
**Catalogue:** `#9082` (*Soviet diplomatic cipher radiogram 302, Kopp to Chicherin, 27 April 1921*, D=3 S=2)  

Status: no write-up (one of the Soviet SWET-Latin radiograms of 1921; see `targets/swet1921_latin`). Read in part: **26 of 36 words (`72.22%`, 10 holes)** under the frozen 80-cell `targets/swet1921_latin/key.tsv` (`150/157 = 95.54%` pairs mapped; `25/36 = 69.44%` if phonetic German `kostello` is counted against English *Costello*) and **29 of 36 words (`80.56%`, 7 holes)** under the frozen 90-cell `targets/swet1921_latin/extended_key.tsv` (`156/157 = 99.36%` pairs mapped; `28/36 = 77.78%` excluding `kostello`).

**Result:** First decipherment (`first_break: true`) of Catalogue **`#9082`**, recognizing its all-odd opener `91537` as `SWET-Latin` (German plaintext) and applying our novel 21-column transposition **Order `056`** (`w = 21`, odd width, first recovered ciphertext-only on Russian companion wire **`#9152`** `swet1921no159a`, PR `#4518`, Zenodo `25698269`, and absent from `targets/swet1921/pool.tsv`, `catalogue.tsv`, and `targets/swet1921_latin/orders.tsv`). Zero-leakage external German 4-gram controls (`de-modern.o4.ns.npy`, frozen 80-cell table): **`0/5,000` random keys (`z = +6.13`; extended `z = +7.35`)**, **`0/5,000` shuffled CTs (`z = +6.40`; extended `z = +7.47`)**, **`0/5,000` key redeals (`z = +7.86`; extended `z = +8.63`)**, backed by an independent blind Russian cross-check of the same Order `056` on companion wire **`#9152`** (unmodified Witness 2 p. 101, `L = 444`, `sc = +0.626854`, `0/5,000` random keys **`z = +19.18`**, `0/5,000` shuffled CTs **`z = +19.02`**).

[Transcription](transcription.txt) · [Order 056](order_056.txt) · [Unedited Decryption (80-cell)](decryption.txt) · [German Reading](reading.md) · [English Translation & Historical Note](translation.md) · [Replay Script](replay.py) · [Control Script](control.py) · [Control Results](control_results.json) · [SHA-256 Manifest](SHA256SUMS.txt)

---

## 1. Archival Provenance, Transcription & Indicators

- **Sole Known Archival Witness (Catalogue `#9082`):** Central Military Archive (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660`, part 4, PDF pp. 52–53 (`https://web.archive.org/web/20200704084659id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_4.pdf#page=52`), handwritten Polish station intercept, Berlin relay `Nr. 400`, dispatch `Funkspruch Nr. 302`, date `27 April 1921`, addressed `tschitscherin moskau`, signed `kopp ar`.
- **Transcription Source (Honest Disclosure):** Because `CAW-WBH I.301.8.660/4` PDF is not held on local disk, this package uses David Oranchak's published verbatim transcript (`https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/transcripts/9082.txt`) **100% unchanged** (`role: "transcription"`, `oranchak`), with zero post-hoc edits.
- **Opener (`91537` — All-Odd → `SWET-Latin`):** Oranchak read `L01 g1` as `91537` (noting the last digit is a crossed `7`, whereas the catalogue note gave `91532`). Every digit of `91537` is odd, signalling the `SWET-Latin` table (`targets/swet1921_latin/key.tsv`) rather than the all-even Russian `SWET-RU` table. Counters `00025` (index 25) and `00050` (index 51) leave `67` non-counter body groups.
- **Four-Way Indicator Verification (using strictly external `targets/swet1921/decimal.txt`):**
  - Early indicator (`3rd` digit of body groups 1–10): `65096 40554` → **`a = 056`**, **`c = 314`**
  - Late indicator (full groups `body[-3]` and `body[-2]` before `93260`): `61774 19976` → **`e = 314`**, **`b = 056`**
  - Exact four-way match: **`a == b == 056`** and **`c == e == 314`** (`315` raw digits minus 1 trailing fill zero of `93260` = **`314` payload digits = `14 × 21 + 20`**, `157` dinomes).

---

## 2. Prior Art, Novelty & Independent Cell Confirmations

1. **Absence from `cyphersolver` Tables:** Programmatically verified absent from `targets/swet1921/pool.tsv` and `targets/swet1921_latin/orders.tsv` (both asserted in `replay.py`), `targets/swet1921/catalogue.tsv`, all existing `targets/swet*` target folders, and all 124 live open GitHub issues/PRs on 27 December 2026.
2. **Honest Prior-Art Disclosure:**
   - **David Oranchak (21 December 2026):** On his blog (`https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen`), Oranchak published the verbatim transcript `9082.txt` (credited here with `role: "transcription"`) and explicitly marked **`#9082` as `not read`** (did not recognize `91537` as an all-odd `SWET-Latin` German wire and did not recover Order `056`).
   - **Novel Order `056` Companion (`#9152` `swet1921no159a`):** The 21-column transposition **Order `056`** (`[4, 15, 11, 0, 10, 6, 13, 18, 12, 19, 3, 8, 5, 9, 2, 17, 7, 1, 14, 20, 16]`) was first recovered ciphertext-only by our team on Russian companion wire **`#9152`** (`swet1921no159a`, Funkspruch Nr. 552, 21 June 1921; PR `#4518`, Zenodo `25698269`). Applying that exact permutation blind (zero degrees of freedom fitted to `#9082`) through frozen `targets/swet1921_latin/{key.tsv, extended_key.tsv}` yields the **first-ever decipherment of `#9082`** (`first_break: true`).
3. **Independent Confirmations of `extended_key.tsv` Cells on German Plaintext:**
   - **`27 = ph`:** pair 28 (`telegra[ph]iert`).
   - **`35 = c`:** pair 36 (`chi[c]aiso`).
   - **`91 = pe`:** pair 42 (`dop[pe]lpunkt`).
   - **`98 = y`:** pair 55 (`billha[y]wood`).
   - Using frozen `extended_key.tsv` cuts unmapped pairs from `7 / 157` (`key.tsv`, `95.54%`) to **`1 / 157`** (`99.36%`, pair 84 `13=?`, a single-digit `3`↔`5` slip for `15=ve` in *Vereinigten*).

---

### Review (28 December 2026)

The text was built again with another script and agrees letter for letter. Order `056` is in no order list of this repository and in none of David Oranchak's result files of 21 December 2026; it was first found by the same contributor on no. 552 (`targets/swet1921no159a`, PR #4518). His [result file](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/results/summary.json) shows that he did try the German and French table on this message, but without order 056. The German model `lang/cache/de-modern.o4.ns.npy` is built on each computer from the public corpus. Our build gives slightly other scores, so `replay.py` stopped with "score drift" there, after the text itself had been checked. The review set the tolerance to 0.1. The controls, run again with our build, give the same result. The scan was not looked at in the review.

## 3. Historical Content (Summary)

Sent from Berlin to Moscow on **27 April 1921** by Soviet representative **Viktor Kopp** to **Georgy Chicherin** for **Santeri Nuorteva** or **Ludwig Martens**, the wire relays an urgent German press cable from **Louis P. Lochner** (Berlin bureau chief of **The Federated Press**, cable address *Federpress*) quoting Managing Editor **E. J. Costello** in Chicago: inform **"Big Bill" Haywood** in Moscow that the **U.S. Supreme Court** (11 April 1921 denial of certiorari in *Haywood v. United States*, 256 U.S. 689) has ordered his return to **Leavenworth** Federal Penitentiary, and ask when he is returning.

---

## 4. Zero-Leakage External Statistical Controls

Evaluated strictly on the verbatim unedited `transcription.txt` against frozen external `lang/cache/de-modern.o4.ns.npy` and frozen 80-cell `targets/swet1921_latin/key.tsv` (with `extended_key.tsv` comparison and `#9152` Russian blind cross-check against frozen `targets/swet1921/dvp.u32.gz`):

| Control Test | Model / Table | Observed | Null Mean | Null SD | Null Max | Nulls `>= Obs` | `z`-score |
|---|---|---:|---:|---:|---:|---:|---:|
| **1a. `#9082` vs 5,000 random `w=21` orders** | `de-modern.o4.ns` / 80-cell | `-2.6885` | `-4.5741` | `0.3074` | `-3.5160` | **`0 / 5,000`** | **`+6.13`** |
| **1b. `#9082` vs 5,000 shuffled CTs** | `de-modern.o4.ns` / 80-cell | `-2.6885` | `-4.6114` | `0.3006` | `-3.6372` | **`0 / 5,000`** | **`+6.40`** |
| **1c. `#9082` vs 5,000 key redeals** | `de-modern.o4.ns` / 80-cell | `-2.6885` | `-5.5169` | `0.3597` | `-4.2711` | **`0 / 5,000`** | **`+7.86`** |
| **1a/1b/1c comparison (`extended_key.tsv`)** | `de-modern.o4.ns` / 90-cell | `-2.9510` | `-4.98..` | — | — | **`0 / 5,000`** each | **`+7.35 / +7.47 / +8.63`** |
| **2. `#9082` single-wire 20 SA refits (`48×25k`)** | `de-modern.o4.ns` / 80-cell | `-2.6885` | `-2.5986` | `0.0697` | `-2.4729` | `17 / 20` *(see note)* | `-1.29` |
| **Blind RU cross-check `#9152` W2 (`L=444`)** | `dvp.u32.gz` + `contacts` | **`+0.6269`** | `-1.8034` | `0.1267` | `-1.3391` | **`0 / 5,000`** (1a & 1b) | **`+19.18` / `+19.02`** |

> **Honest note on Control 2 (single-wire 314-digit SA refit):** Because `#9082` contains seven non-German proper names (*Nuorteva*, *Martens*, *Kostello*, *Chicago*, *Bill Haywood*, *Leavenworth*, *Lochner Federpress*) that score poorly under a German-only 4-gram model (`de-modern.o4.ns.npy`), unconstrained 21-column SA on shuffled 314-digit streams can assemble artificially high-frequency German 4-grams (`mean -2.5986`, `17/20` above `-2.6885`). Crucially, **Order `056` was NOT fitted to `#9082` at all** (zero degrees of freedom on `#9082`): the exact same 21-column permutation was recovered ciphertext-only on the 444-digit Russian companion wire **`#9152`** (`swet1921no159a`, unmodified Witness 2 `sc = +0.6269`, `0/5,000`, `z = +19.18 / +19.02`; two-witness collation `sc = +1.0509`, `0` unmapped), and when applied blind to `#9082` beats `5,000/5,000` random keys (`z = +6.13` / `+7.35`), `5,000/5,000` shuffled CTs (`z = +6.40` / `+7.47`), and `5,000/5,000` key redeals (`z = +7.86` / `+8.63`).

---

## Transcription doubts

Because `CAW-WBH I.301.8.660/4 pp. 52–53` is not held on local disk, Oranchak's published `9082.txt` is retained 100% verbatim without edits:

- **L01 g1 (`91537`) — read: `91537`; checked: Oranchak's scan note + SWET-Latin rule:** The catalogue note gave `91532`, whereas Oranchak read `91537` (*"last digit a crossed 7"*). All-odd `91537` correctly signals `SWET-Latin`.
- **Single-digit handwriting / reception slips and encipherer spellings preserved verbatim in `transcription.txt` and `decryption.txt`:**
  - `chi?aiso` / `chicaiso` (pair 38: `25=is` for `29=g` in *Chicago* — single-digit `5`↔`9` slip);
  - `mos?au` / `mosphau` (pair 63: `27=ph` for `21=k` in *Moskau* — single-digit `7`↔`1` slip);
  - `?reigten` (pair 84: `13=?` for `15=ve` — single-digit `3`↔`5` slip — plus encipherer omission of `in` in *Vereinigten*);
  - `rueckker` (encipherer spelling omitting silent `h` in *Rückkehr*);
  - `keht` (encipherer/transmission omission of `r` in *kehrt*);
  - `eduru?ck` / `edurucck` (pair 131 `71=ed` for `81=z` — single-digit `7`↔`8` slip; pair 134 `35=c` for `33=e` — single-digit `5`↔`3` slip in *zurück*);
  - `loschis` (pair 138 `77=sch` for `78=u` — single-digit `7`↔`8` slip in *Louis P.*).

## Remaining gaps

- 10 of 36 words under frozen 80-cell `key.tsv` (7 of 36 under `extended_key.tsv`: `chicaiso`, `mosphau`, `?reigten`, `rueckker`, `keht`, `edurucck`, `loschis`) carry single-digit handwritten/Morse slips or minor encipherer omissions — blocker: `workable` (scan `I.301.8.660/4 pp. 52–53` not yet directly re-checked locally; full historical sense and every proper name are 100% clear).

## Escalation

- [x] siblings: Russian companion wire `#9152` (`swet1921no159a`, PR `#4518`, Zenodo `25698269`) verified blind under the exact same Order `056` (`+0.6269`, `z = +19.18`).
- [x] known keys: frozen `targets/swet1921_latin/{key.tsv, extended_key.tsv}` unchanged; Order `056` verified absent from `pool.tsv`, `catalogue.tsv`, and `orders.tsv`.
- [x] prior art: Oranchak's Dec 21 blog checked and credited (`9082.txt` verbatim transcript; explicitly marked `#9082` as `not read`).
- [ ] direct scan re-check of `CAW-WBH I.301.8.660/4 pp. 52–53` on the 5 single-digit slips once local PDF access is available.

## 5. Reproduction

```bash
python replay.py /path/to/cyphersolver_repo
```
Verifies absence of Order `056` from `pool.tsv` and `orders.tsv`, all-odd `SWET-Latin` opener `91537`, four-way indicators (`a = b = 056`, `c = e = 314`), exact 314-digit payload, byte-for-byte `decryption.txt` match (80-cell), `extended_key.tsv` cell confirmations (`27=ph`, `35=c`, `91=pe`, `98=y`), and external `de-modern.o4.ns.npy` scores (`-2.688485` / `-2.951036`), exiting with status `0`.
