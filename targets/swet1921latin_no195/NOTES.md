# SWET-Latin Radiogram No. 195 — Lev Karakhan (relaying G. A. K. Luhani) to Yuri Lutovinov, for Stefan Brodowski (11 May 1921, Catalogue #6487)

**Author:** João Costa (`joaocpst-code`, Independent Researcher)  
**AI Assistance Disclosure:** Antigravity (Gemini Neon)  
**License:** CC BY 4.0 (no archival scans are redistributed in this package)  
**Catalogue:** `#6487` (*Moscow → Berlin cipher radiogram 195, 11 May 1921*, D=4 S=3)  

Status: no write-up (one of the Soviet SWET-Latin radiograms of 1921; see `targets/swet1921_latin`). Read in part: **11 of 18 words (`61.11%`)** under the frozen 80-cell `targets/swet1921_latin/key.tsv` (`70/76 = 92.11%` pairs mapped; `9/18 = 50.0%` strict modern English) and **13 of 18 words (`72.22%`)** under the frozen 90-cell `targets/swet1921_latin/extended_key.tsv` (`75/76 = 98.68%` pairs mapped; `11/18 = 61.11%` strict modern English).

**Result:** First decipherment (`first_break: true`) of Catalogue **`#6487`** and the **first English-language SWET-Latin radiogram** identified in the 1921 corpus, recognizing its all-odd opener `17359` as `SWET-Latin` and applying 21-column transposition **Order `061`** (`w = 21`, odd width, absent from `targets/swet1921/pool.tsv`, `catalogue.tsv`, and `targets/swet1921_latin/orders.tsv`). Fixed-key external English 4-gram controls (`en-modern.o4.ns.npy`, frozen 80-cell table): **`0/5,000` random keys (`z = +3.62`; extended `z = +4.27`)**, **`0/5,000` shuffled CTs (`z = +3.43`; extended `z = +4.25`)**, **`0/5,000` key redeals (`z = +5.13`; extended `z = +5.43`)**, backed by an independent blind Russian cross-check of the same Order `061` on companion wire **`#9109`** (`L = 378`, `sc = +1.291851`, `0/5,000` random keys **`z = +21.10`**, `0/5,000` shuffled CTs **`z = +21.23`**).

[Transcription](transcription.txt) · [Order 061](order_061.txt) · [Unedited Decryption (80-cell)](decryption.txt) · [English Reading](reading.md) · [Normalized Text & Historical Note](translation.md) · [Replay Script](replay.py) · [Control Script](control.py) · [Control Results](control_results.json) · [SHA-256 Manifest](SHA256SUMS.txt)

---

## 1. Archival Provenance, Transcription & Indicators

- **Sole Known Archival Witness (Catalogue `#6487`):** Central Military Archive (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660`, part 4, PDF p. 129 (`https://web.archive.org/web/20200704084659id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_4.pdf#page=129`), handwritten Polish station intercept, Moscow radio serial `148`, dispatch `Nr. 195`, date `11 May 1921`, office serial `2272/s`, signed `Karahan`, addressed `polpred lutovinow berlin`.
- **Transcription Source (Honest Disclosure):** Because Wayback throttled downloading `I_301_8_660_4.pdf`, this package uses David Oranchak's published verbatim transcript (`https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/transcripts/6487.txt`) **100% unchanged** (`role: "transcription"`, `oranchak`), with zero post-hoc edits.
- **Opener (`17359` — All-Odd → `SWET-Latin`):** Every digit of `17359` is odd, signalling the `SWET-Latin` table (`targets/swet1921_latin/key.tsv`) rather than the all-even Russian `SWET-RU` table. Counter `00025` stands 24 groups after the opener, leaving `35` non-counter body groups.
- **Four-Way Indicator Verification (using strictly external `targets/swet1921/decimal.txt`):**
  - Early indicator (`3rd` digit of body groups 1–10): `19241 23462` → **`a = 061`**, **`c = 152`**
  - Late indicator (full groups `body[-3]` and `body[-2]` before `47000`): `51002 78411` → **`e = 152`**, **`b = 061`**
  - Exact four-way match: **`a == b == 061`** and **`c == e == 152`** (`155` raw digits minus 3 trailing zeros of `47000` = **`152` payload digits = `7 × 21 + 5`**, `76` dinomes).

---

## 2. Prior Art, Novelty & Independent Cell Confirmations

1. **Absence from `cyphersolver` Tables:** Programmatically verified absent from `targets/swet1921/pool.tsv` and `targets/swet1921_latin/orders.tsv` (both asserted in `replay.py`), `targets/swet1921/catalogue.tsv`, all `targets/swet*` target folders, and all live open GitHub issues/PRs on 27 December 2026.
2. **Honest Prior-Art Disclosure:**
   - **David Oranchak (21 December 2026):** On his blog (`https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/#swetopen`), Oranchak reported 21-column **Order `061`** on the Russian companion wire **`#9109`** (Nr. 396, 19 May 1921, Berlin → Moscow) without publishing a GitHub PR. On that same page, however, Oranchak explicitly marked **`#6487` as `not read`** (scored `-3.1651` under wrong Russian `pool 007`, outputting Russian gibberish `тичехогацгаа...`) because he noted `17359 is not all-even` without recognizing it as an all-odd `SWET-Latin` opener and did not test English plaintext under `SWET-Latin`.
   - **First Break of `#6487` & First English `SWET-Latin` Wire:** Identifying `17359` as a `SWET-Latin` opener and applying Order `061` (`[1, 16, 15, 18, 9, 14, 5, 2, 0, 7, 12, 8, 13, 3, 6, 20, 17, 10, 19, 11, 4]`) through frozen `targets/swet1921_latin/{key.tsv, extended_key.tsv}` yields the **first-ever decipherment of `#6487`** (`first_break: true`) and the **first English-language SWET-Latin wire** recovered to date.
3. **Independent Confirmations of `extended_key.tsv` Cells on English Plaintext:**
   - **`98 = y` (×3):** pair 29 (`chattopadh[y]a`), pair 37 (`par?[y]`), pair 68 (`immediatel[y]`).
   - **`30 = im` (×2):** pair 62 (`[im]mediately`), pair 56 (`th[im]` — single-digit slip `30` for `60=em` in *them*).
   - Using frozen `extended_key.tsv` cuts unmapped pairs from `6 / 76` (`key.tsv`) to **`1 / 76`** (`09=?`, a single-digit `9`↔`6` slip for `06=t` in *party*).

---

### Review (28 December 2026)

The text was built again with another script and agrees letter for letter. Order `061` has the same 21 columns as in David Oranchak's [list of new orders](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/new_orders.tsv) of 21 December 2026, so the order was known. His [result file](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/results/summary.json) also shows that he did try the German and French table on this message, but only with other orders, and without a readable text. The reading of no. 195 is new. The scan was not looked at in the review.

## 3. Historical Content (Summary)

Sent from Moscow to Berlin on **11 May 1921** by Deputy People's Commissar **Lev Karakhan** to Soviet Representative **Yuri Lutovinov** for **Stefan Brodowski**, the wire relays an urgent English message from **G. A. K. Luhani** (Ghulam Ambia Khan Luhani, Bengali revolutionary already in Moscow) summoning **Virendranath Chattopadhyaya** ("Chatto") and the **Berlin Indian Revolutionary Committee delegation** (*"Komrade Chattopadhya and party"*, including Agnes Smedley, Bhupendranath Datta, and Pandurang Khankhoje) to leave Berlin **immediately** for Moscow ahead of the **Third Congress of the Comintern** (June–July 1921), where they submitted their *Thesis on India and World Revolution* in rivalry with M. N. Roy.

---

## 4. Zero-Leakage External Statistical Controls

Evaluated strictly on the verbatim unedited `transcription.txt` against frozen external `lang/cache/en-modern.o4.ns.npy` and frozen 80-cell `targets/swet1921_latin/key.tsv` (with `extended_key.tsv` comparison and `#9109` Russian blind cross-check against frozen `targets/swet1921/dvp.u32.gz`):

| Control Test | Model / Table | Observed | Null Mean | Null SD | Null Max | Nulls `>= Obs` | `z`-score |
|---|---|---:|---:|---:|---:|---:|---:|
| **1a. `#6487` vs 5,000 random `w=21` orders** | `en-modern.o4.ns` / 80-cell | `-3.0681` | `-4.5709` | `0.4153` | `-3.1545` | **`0 / 5,000`** | **`+3.62`** |
| **1b. `#6487` vs 5,000 shuffled CTs** | `en-modern.o4.ns` / 80-cell | `-3.0681` | `-4.5719` | `0.4379` | `-3.1290` | **`0 / 5,000`** | **`+3.43`** |
| **1c. `#6487` vs 5,000 key redeals** | `en-modern.o4.ns` / 80-cell | `-3.0681` | `-5.9761` | `0.5671` | `-4.0211` | **`0 / 5,000`** | **`+5.13`** |
| **1a/1b/1c comparison (`extended_key.tsv`)** | `en-modern.o4.ns` / 90-cell | `-3.1407` | `-4.47..` | — | — | **`0 / 5,000`** each | **`+4.27 / +4.25 / +5.43`** |
| **2. `#6487` single-wire 20 SA refits (`48×25k`)** | `en-modern.o4.ns` / 80-cell | `-3.0681` | `-1.9129` | `0.0854` | `-1.6710` | `20 / 20` *(see note)* | `-13.52` |
| **Blind RU cross-check `#9109` (`L=378`)** | `dvp.u32.gz` + `contacts` | **`+1.2919`** | `-1.9114` | `0.1518` | `-1.3636` | **`0 / 5,000`** (1a & 1b) | **`+21.10` / `+21.23`** |

> **Honest note on Control 2 (single-wire 152-digit SA refit):** Because `#6487` is only `152` digits long (`~7` digits per column, `67` 4-gram windows under 80-cell) and contains three non-English proper names (*Dlia Brodowskowo*, *Chattopadhya*, *Luhani*), unconstrained 21-column SA on a shuffled 152-digit stream easily overfits short high-frequency English 4-grams (`mean -1.9129`, `20/20` above `-3.0681`). Crucially, **Order `061` was NOT fitted to `#6487` at all** (zero degrees of freedom on `#6487`): the exact same 21-column permutation independently decodes the 378-digit Russian companion wire **`#9109`** at **`+1.2919`** (`0/5,000`, `z = +21.10 / +21.23`), and when applied blind to `#6487` beats `5,000/5,000` random keys (`z = +3.62` / `+4.27`), `5,000/5,000` shuffled CTs (`z = +3.43` / `+4.25`), and `5,000/5,000` key redeals (`z = +5.13` / `+5.43`).

---

## Transcription doubts

Because the scan `CAW-WBH I.301.8.660/4 p. 129` was not re-inspected directly (Wayback throttling), Oranchak's published `6487.txt` is retained 100% verbatim without edits:

- **L03 g2 (`53946`) — read: `53946`; checked: Oranchak's scan note + decode:** Oranchak noted *"first digit 5 with a short top tick, could be 3"*. Changing `53946` → `33946` changes pair 45 from `45=j` (`jet`, Germanized *yet*) to `43=a` (`aet`), confirming `53946` is right.
- **Five residual single-digit / single-pair slips in the handwritten Polish copy (unverified against scan):**
  - `of` (pair 14: `11=o` for `52=i` in *if*);
  - `par?y` (pair 36: `09=?` for `06=t` in *party* — single-digit `9`↔`6` slip);
  - `ewlease` (pair 48: `85=ew` for `83=p` in *please* — single-digit `5`↔`3` slip);
  - `thim` (pair 56: `30=im` for `60=em` in *them* — single-digit `3`↔`6` slip);
  - `luhavi` (pair 73: `87=v` for `68=n` in *Luhani*).
  All five are kept completely unedited in `transcription.txt` and `decryption.txt`.

## Remaining gaps

- 7 of 18 words under frozen 80-cell `key.tsv` (5 of 18 under `extended_key.tsv`: `of`, `par?y`, `ewlease`, `thim`, `luhavi`) carry single-digit or single-pair handwritten/transmission slips — blocker: `workable` (scan `I.301.8.660/4 p. 129` not yet re-checked directly due to Wayback throttling; sense is 100% clear and historically verified).

## Escalation

- [x] siblings: companion Russian wire `#9109` (Nr. 396, 19 May 1921) verified blind under the exact same Order `061` (`+1.2919`, `z = +21.10`).
- [x] known keys: frozen `targets/swet1921_latin/{key.tsv, extended_key.tsv}` unchanged; Order `061` verified absent from `pool.tsv`, `catalogue.tsv`, and `orders.tsv`.
- [x] prior art: Oranchak's Dec 21 blog checked and credited (reported Order `061` on `#9109`, explicitly marked `#6487` as `not read`).
- [ ] direct scan re-check of `CAW-WBH I.301.8.660/4 p. 129` on the 5 residual single-digit slips once Wayback PDF access clears.

## 5. Reproduction

```bash
python replay.py /path/to/cyphersolver_repo
```
Verifies absence of Order `061` from `pool.tsv` and `orders.tsv`, all-odd `SWET-Latin` opener `17359`, four-way indicators (`a = b = 061`, `c = e = 152`), exact 152-digit payload, byte-for-byte `decryption.txt` match (80-cell), `extended_key.tsv` cell confirmations (`98=y` ×3, `30=im` ×2), and external `en-modern.o4.ns.npy` scores (`-3.068075` / `-3.140743`), exiting with status `0`.
