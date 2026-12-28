# barragan1918 (Catalogue #13046)

## Identification
- **Catalogue ID:** 13046
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/256, PDF pp. 16, 18, 20.
- **Date:** 26 February 1918 (No. 86)
- **Correspondents:** General Juan Barragán (Governor of San Luis Potosí) → President Venustiano Carranza (Palacio Nacional).
- **Cipher named on sheet:** `"clave antigua"`.
- **Status:** read (499/505 cipher tokens exact = 98.8%, 0.0% unmarked; 6 minor telegraph/typist slips marked in brackets).

## Cipher System
Four consecutive 26-letter shifted alphabets covering `01`–`99` plus `00`:
- Band 1 (`01`–`26`): `01 = f`, `22 = a`
- Band 2 (`27`–`52`): `27 = t`, `34 = a`
- Band 3 (`53`–`78`): `53 = v`, `58 = a`
- Band 4 (`79`–`99`, `00`): `79 = j`, `96 = a`, `00 = e`

## Verification
- `docs/_replay.py barragan1918 --check`: 499/505 units exact (98.8%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).
