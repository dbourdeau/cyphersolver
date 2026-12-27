# RAION Radiogram 410 — Pyotr Voikov to Boris Stomonyakov / Viktor Kopp (28 April 1921, Catalogue #12111)

**Author:** João Costa (`joaocpst-code`, Independent Researcher, `drajoao1991@hotmail.com`)  
**AI Assistance Disclosure:** Antigravity (Gemini Neon)  
**License:** CC BY 4.0 (no archival scans are redistributed in this package)  
**Catalogue:** `#12111` (*RAION radiogram 410 w47, 00434-50937, Voikov 1963/s, 28 April 1921*)  
**Status:** **Solved (`100.0%` complete — all `14/14` columns, `93/93` letters)** — first 100% complete verified ciphertext-only decryption of a Soviet 1921 `RAION` columnar transposition dispatch, verified with zero-leakage controls against frozen external `targets/swet1921/dvp.u32.gz` (`0/5,000` random keys, `0/5,000` shuffled CTs, `0/20` search-matched SA refits on both raw blind and scan-verified transcripts).

[Transcription](transcription.txt) · [Recovered Key (w=14)](key_w14.txt) · [Unedited Decryption](decryption.txt) · [Russian Reading](reading.md) · [English Translation](translation.md) · [Replay Script](replay.py) · [Control Results](control_results.json) · [SHA-256 Manifest](SHA256SUMS.txt)

---

## 1. Archival Provenance & Exact Integrity

- **Archive:** Central Military Archive (CAW-WBH, Warsaw), NDWP Division II, `I.301.8.660`, part 4, PDF p. 33 (`f. 452` lower), `de moscou nr. 410 w 47 le 29/4 18 r. 5.`, `00434 50937`, `28 aprelia 1921 nr 1465 voikov nr. 1963/s ar`.
- **Word Count Integrity:** `47 / 47` words exact (`19` five-letter/final groups = `93` letters, zero dropped groups).
- **Orthography:** German-style Latin transliteration of Russian (`sch = ш`, `tsch = ч`, `q = ь`, `ia = я`), matching the spelling of the clear indicator words (`nolq`, `chetyre`, `piatq`, `deviatq`, `semq`).

---

## 2. Cryptanalytic Recovery (`w = 14`, Ciphertext-Only)

1. **Zero-Leakage External Scoring Model:** All candidate widths `w = 5..20` and permutations were scored solely against the frozen external Russian 4-gram language model (`origin/main:targets/swet1921/dvp.u32.gz`) mapped deterministically from Latin transliteration (`tsch→ч`, `sch→ш`, `ch→ч`, `sh→ш`, `ts→ц`, `ia/ya→я`, `iu/yu→ю`, `q→ь`).
2. **Width Sweep & Polish:** A 24-core Numba simulated annealing sweep across `w = 5..20` on the **raw unedited blind transcription** immediately revealed the full connected Russian sentence at **`w = 14`** (`93 = 9 × 7 + 5 × 6`), and 512-restart polish locked the exact `14/14` column readout permutation:
   - **0-based readout (`block k → grid column c`):** `[7, 5, 8, 6, 0, 10, 13, 1, 12, 9, 4, 2, 3, 11]`
   - **1-based readout:** `[8, 6, 9, 7, 1, 11, 14, 2, 13, 10, 5, 3, 4, 12]`

---

## 3. Decrypted Plaintext & Historical Content

> **Russian:** *Наше поручение пятого марта номер восемь пять шесть [№ 856] аннулируется. Стоп. Получение подтвердите.*  
> **English:** *Our instruction / payment order of 5 March, No. 856, is cancelled. STOP. Confirm receipt.*

Sent by **Pyotr Voikov** from Moscow to **Boris Stomonyakov** (routed via **Viktor Kopp** at *Lützowufer 1, Berlin*) on 28 April 1921, immediately preceding sister `RAION` wire `#12110` on the same archival sheet (29 April 1921, ordering a 2,000,000 German mark payment to Kopp on the VChK Foreign Department's account).

---

## 4. Zero-Leakage Statistical Controls

Evaluated strictly against frozen external `origin/main:targets/swet1921/dvp.u32.gz` on **both** the raw unedited blind transcript (`epark/teine/loeqs/alote`) and the scan-verified cursive transcript (`eparh/tcine/toeqs/alotc`):

| Transcript & Control Test | Observed | Null Mean | Null SD | Null Max | Nulls `>= Obs` | `z`-score |
|---|---:|---:|---:|---:|---:|---:|
| **Raw Blind — 1a. 5,000 random 14-col keys** | `-3.0258` | `-4.9701` | `0.2665` | `-4.0935` | **`0 / 5,000`** | **`+7.30`** |
| **Raw Blind — 1b. 5,000 shuffled CTs** | `-3.0258` | `-4.9838` | `0.2535` | `-4.1301` | **`0 / 5,000`** | **`+7.72`** |
| **Raw Blind — 2. 20 search-matched SA refits** | `-3.0258` | `-3.3583` | `0.0719` | `-3.2261` | **`0 / 20`** | **`+4.62`** |
| **Scan-Verified — 1a. 5,000 random 14-col keys** | `-2.4059` | `-5.0986` | `0.2700` | `-4.1920` | **`0 / 5,000`** | **`+9.97`** |
| **Scan-Verified — 1b. 5,000 shuffled CTs** | `-2.4059` | `-5.1253` | `0.2548` | `-4.1030` | **`0 / 5,000`** | **`+10.67`** |
| **Scan-Verified — 2. 20 search-matched SA refits** | `-2.4059` | `-3.4609` | `0.0685` | `-3.3681` | **`0 / 20`** | **`+15.41`** |

---

## 5. Reproduction

```bash
python replay.py /path/to/cyphersolver/targets/swet1921
```
Verifies exact 93-letter unwrapping, `w = 14` columnar inverse, byte-for-byte `decryption.txt` reproduction, and external Russian DVP 4-gram scores on both raw blind (`-3.02583`) and scan-verified (`-2.40589`) transcripts, exiting with status `0`.
