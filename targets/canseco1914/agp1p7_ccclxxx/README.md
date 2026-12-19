# canseco1914 (lead 1450) — CEHM-Carso Fondo CCCLXXX (1914 Oaxaca Telegrams)

- **Reference**: **lead `1450`** (`research/leads.json`; vetted as `partly_read` in `research/vetting_2026-10/out_c03.json`)
- **Archive & Shelfmark**: Centro de Estudios de Historia de México (CEHM-Carso), Fondo `CCCLXXX` (`CCCLXXX.1.30`, `1.31`, `1.32`, `1.39`, `1.48`, `1.71`, `1.74`, `1.77`)
- **Method**: **Reading from an existing (contemporary) decipherment**, with the two key tables rebuilt from the interlinear pencil glosses and period clear copies (`1.39` p. 2, `1.48` p. 2, `1.71` p. 1). Because the key tables are compiled from the glosses on these same telegrams, every glossed code has a value by construction; this is **not** a ciphertext-only key recovery (table lookup applies only where a gloss is faint or boxed).

## Two Separate Cipher Systems

The seven ciphered telegrams use **two distinct keys** and are reported separately below (`1.77` is plaintext):

### System 1: Oaxaca Governor Syllabary (`1..973`) — [`oaxaca_syllabary_key.tsv`](oaxaca_syllabary_key.tsv)
Used Oct 2–3, 1914 between Acting Governor Miguel Martínez / Tte. Cor. A. J. Machuca (Oaxaca) and Governor Lic. Francisco Canseco (Hotel El Bazar, Mexico City).

| Item | Date (1914) | Period Evidence Basis | Total | Glossed on Leaf | Faint/Boxed | Unambiguous in Table | Ambiguous (`/`) |
|---|---|---|---:|---:|---:|---:|---:|
| `CCCLXXX.1.30` | Oct 2 | Interlinear pencil glosses | 354 | 353 | 1 (`973`) | 354 | 0 |
| `CCCLXXX.1.31` | Oct 2 | Interlinear pencil glosses | 249 | 249 | 0 | 249 | 0 |
| `CCCLXXX.1.32` | Oct 2 | Interlinear pencil glosses | 123 | 123 | 0 | 123 | 0 |
| `CCCLXXX.1.39` | Oct 3 | Pencil glosses + clear copy (p. 2) | 44 | 44 | 0 | 44 | 0 |
| **Subtotal (System 1)** | | **4 telegrams (194 unique codes)** | **770** | **769** | **1** | **770** | **0** |

### System 2: Clave uno circular (`10..255`) — [`clave_uno_circular_key.tsv`](clave_uno_circular_key.tsv)
Explicitly named *"Clave uno circular"* in `1.74`. Used Oct–Nov 1914 between regional *Jefes Políticos* / agents (`1.48` Cuicatlán, `1.74` Silacayoapam, `1.71` San Carlos) and the Governor in Oaxaca.

| Item | Date (1914) | Period Evidence Basis | Total | Glossed on Leaf | Faint/Unclear | Unambiguous in Table | Ambiguous (`/`) |
|---|---|---|---:|---:|---:|---:|---:|
| `CCCLXXX.1.48` | Oct 14 | Pencil glosses + clear copy (p. 2) | 63 | 63 | 0 | 58 | 5 (`24`) |
| `CCCLXXX.1.71` | Nov 25 | Pencil glosses + clear copy (p. 1) | 37 | 37 | 0 | 36 | 1 (`24`) |
| `CCCLXXX.1.74` | Oct 25 | Interlinear pencil glosses | 24 | 23 | 1 (`24`) | 21 | 3 (`24`, `33`×2) |
| **Subtotal (System 2)** | | **3 telegrams (37 unique codes)** | **124** | **123** | **1** | **115** | **9** |

*(Plaintext item: `CCCLXXX.1.77`, 19 Sept 1914, acknowledgment in clear text.)*

## Verification & Reproducibility

From the repository root, run:

```bash
python targets/canseco1914/agp1p7_ccclxxx/scripts/verify_ccclxxx.py
```

The script mechanically replays both systems separately, regenerates `texts/*_decryption.txt`, and prints separate unambiguous vs. ambiguous (`/`) counts per telegram.

## Period Typos & Cross-Document Notes

- **`1.30`**: `HA 280 247 260` (`ha u r se` for *hacerse*) is a period typo (`280 = u` instead of `49 = ce`); `973` in `233 973 65 258` (`pu [973] che s`) is boxed on the scan with gloss `re`.
- **`1.39`**: `160` is glossed `iq` before `credenciales` (omitted in the p. 2 clear copy); `138` (`h` in gloss) stands where `338` (`cion`) belongs in *Convención*.
- **`1.48`**: `Meixueiro` ends in `13-19` (`r-m`), a period transmission typo for `13-10` (`r-o`).
- **`1.74` (*Clave uno circular* re-check)**:
  - On the scan (`CCCLXXX.1.74.0001.jpg`), the pencil gloss over `16-13-32-15-30` reads **`t-r-a-j-o`** (*"parque no trajo"*), not *"traigo"*. Thus `15 = j` matches `1.48` (*Jefes*) and the `15` collision is resolved.
  - The gloss over `24` in `14-24-50` is faint/unclear on the leaf (not clearly `i`); `24` remains marked ambiguous (`i/c`: `i` in `1.48`, `c` in `1.71` *encargado*).
  - The double value of `33` (`r` in *parque* and `e` in *por el*, likely a period slip for `31 = e`) stands and is marked ambiguous (`r/e`).
