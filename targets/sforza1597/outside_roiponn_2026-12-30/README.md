# Catalogue #2400 (ASMi Carteggio Sforzesco, cart. 1597 — Sign Family B): Ciphertext-Only Decipherments of R5450, R5455, and R5458

- **Contributor**: Kosuke Hatai (`@roiponn`)
- **Date**: 2026-12-30
- **Scope**: Two independent homophonic Sforza keys recovered strictly ciphertext-only (`×3.0 Codebreaker` eligible, zero contextual splits):
  1. **`r5450/` (`R5450`, ASMi cart. 1597 no. 150, DECODE `I30484`, *"Idem Jo: andreas"*)**
     - **104 / 110 cipher words SURE (94.5%)** — strictest count excluding scribal `sriue` = **103 / 110 (93.6%)**; excluding period-delimited abbreviation `{fr.}` (*Fioren[tini]*) = **104 / 109 (95.4%)**.
     - 5x blind shuffle control (`V=35, N=500`): `REAL = -1012.49` vs `SHUF mean = -1682.56 (sd = 9.43)` → **`z = +71.03`** (`DIFF = +670.07`).
     - Complete Italian reading, English translation (matching `[...]` holes), deterministic replay, transcription doubts, and remaining gaps in [`r5450/READING.md`](r5450/READING.md).
  2. **`cluster1_r5455_r5458/` (`R5455` + `R5458`, ASMi cart. 1597 nos. 155 & 158, DECODE `I30491` & `I30496`)**
     - Single shared key of 70 active homophonic glyph classes + 6 visually verified nulls (`pi`, `nc`, `g`, `ma`, `hb`, `9`).
     - **Blind Held-Out Cross-Validation**: key recovered strictly on `R5455` transfers directly to unseen `R5458` (`16/63 = 25.4%` exact 15th-century Italian dictionary word hits).
     - 5x blind shuffle control (`V=70 + 6 nulls, N=970`): `REAL = -2504.11` vs `SHUF mean = -3233.68 (sd = 12.60)` → **`z = +57.90`** (`DIFF = +729.57`).
     - Strict official cipher-word counts (every 1+ letter misdecode, polyphonic `c=n/c` slot, and unresolved nomenclator strictly marked `HOLE`):
       - **`R5455`**: **131 / 149 (87.9%)** (strictest: 130 / 149 = 87.2%) — *read in part*.
       - **`R5458`**: **49 / 70 (70.0%)** (strictest: 45 / 70 = 64.3%) — *read in part*.
       - **Combined Cluster 1**: **180 / 219 (82.2%)**.
     - Complete Italian readings, English translations (matching `[...]` holes), deterministic replay, transcription doubts, and remaining gaps in [`cluster1_r5455_r5458/READING.md`](cluster1_r5455_r5458/READING.md).

## Deterministic Replay & Verification
All scripts use standard-library Python 3 with relative paths only:

```bash
python3 r5450/decode.py
python3 cluster1_r5455_r5458/decode.py
python3 audit_counts.py
```

`audit_counts.py` asserts:
1. Line-by-line identity between fresh `transcription × key.tsv` replay and every saved `decryption.txt` file.
2. 100% token-by-token identity between the replayed word stream and the `RAW_DECODE` column of every `segmentation.txt` file.

## Tools & Image Conditions
- **Tools used**: Python 3 deterministic replay/verification scripts, custom C simulated-annealing homophonic solver (15th-century Italian chancery 4-gram model), and AI assistance (Antigravity / Gemini) for blind glyph transcription and historical/linguistic checks; all doubtful signs were visually verified against enlarged DECODE scans with no overlay.
- **Image terms**: Worked from authorized DECODE high-resolution PDF scans (`IMG_R5450_I30484_P.pdf`, `IMG_R5455_I30491_P.pdf`, `IMG_R5458_I30496_P.pdf`). In compliance with DECODE terms of use, **zero images, renders, or crops are included in this submission**.
