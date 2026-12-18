# canseco1914 (Catalogue ID 1450) — CEHM-Carso Fondo CCCLXXX (1914 Oaxaca Telegrams)

- **Catalogue ID**: `1450` (vetted as `partly_read` in `research/vetting_2026-10/out_c03.json`)
- **Archive & Shelfmark**: Centro de Estudios de Historia de México (CEHM-Carso), Fondo `CCCLXXX` (`CCCLXXX.1.30`, `1.31`, `1.32`, `1.39`, `1.48`, `1.71`, `1.74`, `1.77`)
- **Method**: `key recovered based on adjacent plaintext` / `period decipherment` (all 7 ciphered telegrams carry contemporary interlinear pencil glosses; `1.39`, `1.48`, and `1.71` also preserve full contemporary clear transcriptions)
- **Coverage**: **894 / 894 cipher tokens decoded (100.00%)** across all 7 ciphered telegrams (`1.77` is plaintext)

## Cipher Systems Recovered

1. **Oaxaca Governor Syllabary (`1..973`)** — [`oaxaca_syllabary_key.tsv`](oaxaca_syllabary_key.tsv)
   - Used Oct 2–3, 1914 between Acting Governor Miguel Martínez / Tte. Cor. A. J. Machuca (Oaxaca) and Governor Lic. Francisco Canseco (Hotel El Bazar, Mexico City): `1.30`, `1.31`, `1.32`, `1.39`.
2. **Clave uno circular (`10..255`)** — [`clave_uno_circular_key.tsv`](clave_uno_circular_key.tsv)
   - Explicitly named *"Clave uno circular"* in `1.74`. Used Oct–Nov 1914 between regional *Jefes Políticos* / agents (`1.48` Cuicatlán, `1.74` Silacayoapam, `1.71` San Carlos) and the Governor in Oaxaca.

## Verification & Reproducibility

From the repository root, run this one-line command to mechanically replay and regenerate all `texts/*_decryption.txt` files directly from `texts/*_transcription.txt`, [`oaxaca_syllabary_key.tsv`](oaxaca_syllabary_key.tsv), and [`clave_uno_circular_key.tsv`](clave_uno_circular_key.tsv):

```bash
python targets/canseco1914/agp1p7_ccclxxx/scripts/verify_ccclxxx.py
```

## Evidence Basis per Document

- **Contemporary interlinear pencil glosses only** (4 telegrams): `CCCLXXX.1.30`, `CCCLXXX.1.31`, `CCCLXXX.1.32`, `CCCLXXX.1.74`.
- **Contemporary interlinear pencil glosses + full contemporary clear transcription** (3 telegrams): `CCCLXXX.1.39` (p. 2), `CCCLXXX.1.48` (p. 2), `CCCLXXX.1.71` (bottom of p. 1).
- **Plaintext** (1 telegram): `CCCLXXX.1.77`.

| Item | Date (1914) | System | Period Evidence Basis | Decoded / Total | Coverage |
|---|---|---|---|---:|---:|
| `CCCLXXX.1.30` | Oct 2 | Oaxaca Governor Syllabary | Interlinear pencil glosses | 354 / 354 | 100.00% |
| `CCCLXXX.1.31` | Oct 2 | Oaxaca Governor Syllabary | Interlinear pencil glosses | 249 / 249 | 100.00% |
| `CCCLXXX.1.32` | Oct 2 | Oaxaca Governor Syllabary | Interlinear pencil glosses | 123 / 123 | 100.00% |
| `CCCLXXX.1.39` | Oct 3 | Oaxaca Governor Syllabary | Pencil glosses + full clear copy (p. 2) | 44 / 44 | 100.00% |
| `CCCLXXX.1.48` | Oct 14 | Clave uno circular | Pencil glosses + full clear copy (p. 2) | 63 / 63 | 100.00% |
| `CCCLXXX.1.71` | Nov 25 | Clave uno circular | Pencil glosses + full clear copy (p. 1) | 37 / 37 | 100.00% |
| `CCCLXXX.1.74` | Oct 25 | Clave uno circular | Interlinear pencil glosses | 24 / 24 | 100.00% |
| `CCCLXXX.1.77` | Sep 19 | Plaintext (acknowledgment) | Plaintext | N/A | Plaintext |
| **Total** | | | **4 gloss-only; 3 gloss + clear copy; 1 plaintext** | **894 / 894** | **100.00%** |

## Period Typos & Cross-Document Notes

- **`1.30`**: `HA 280 247 260` (`ha u r se` for *hacerse*) is a period typo (`280 = u` instead of `49 = ce`); `973` in `233 973 65 258` (`pu [973] che s`) is boxed on the scan with gloss `re`.
- **`1.39`**: `160` is glossed `iq` before `credenciales` (omitted in the p. 2 clear copy); `138` (`h` in gloss) stands where `338` (`cion`) belongs in *Convención*.
- **`1.48`**: `Meixueiro` ends in `13-19` (`r-m`), a period transmission typo for `13-10` (`r-o`).
- **Regional *Clave uno circular* collisions**: `24 = i` in `1.48` & `1.74` vs. `24 = c` in `1.71` (where `1.48` uses `21 = c`); `15 = j` in `1.48` (*Jefes*) vs. `15 = i` in `1.74` (*traigo*); `33 = r` (*parque*) and `33 = e` (*por el*, likely typo for `31 = e`) in `1.74`.
