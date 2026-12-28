# martinez1917_no673 (Catalogue #13008)

## Identification
- **Catalogue ID:** 13008
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/76, tomo VI, PDF p. 13.
- **Date:** 29 December 1917 (No. 673)
- **Correspondents:** General Eugenio Martínez (Chihuahua) → General Pablo González (Peinado, via Santa Bárbara, Chihuahua).
- **Status:** read (119/121 cipher tokens exact = 98.3%, 0.0% unmarked; two single-digit slips for `q` marked in brackets).

## Cipher System
Two consecutive 26-letter shifted alphabets covering `01`–`52`:
- Band 1 (`01`–`26`): `01 = o`, `13 = a` (shift +14)
- Band 2 (`27`–`52`): `27 = k`, `43 = a` (shift +10)

## Typist Slips (marked in `[ ]`)
- `04` (`r`) in `par[q]ue`: off-by-one slip for `03` (`q`).
- `05` (`s`) in `cas[q]uillos`: slip for `03` (`q`).

## Verification
- `docs/_replay.py martinez1917_no673 --check`: 119/121 units exact (98.3%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).
