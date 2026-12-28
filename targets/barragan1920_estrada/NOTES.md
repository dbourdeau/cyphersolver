# barragan1920_estrada (Catalogue #13017)

## Identification
- **Catalogue ID:** 13017
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/134, PDF p. 58.
- **Date:** 19 April 1920 (No. 16, received 20 April 1920 at Ciudad Bravos, Gro.)
- **Correspondents:** General Juan Barragán (Chief of the Presidential Staff, National Palace) → Major E. Estrada (Chief of Staff, Ciudad Bravos, Guerrero).
- **Cipher named on sheet:** `"Clave Sría. de Guerra"`.
- **Status:** read (102/107 cipher tokens exact = 95.3%, 0.0% unmarked; 5 single-letter telegraph/encipherer slips marked in brackets).

## Cipher System
Four consecutive 26-letter shifted alphabets covering `01`–`99`:
- Band 1 (`01`–`26`): `01 = o`, `13 = a` (shift +14)
- Band 2 (`27`–`52`): `27 = t`, `34 = a` (shift +19)
- Band 3 (`53`–`78`): `53 = z`, `54 = a` (shift +25)
- Band 4 (`79`–`99`): `79 = s`, `87 = a` (shift +18)

## Telegraph Slips (marked in `[ ]`)
- `92` (`f`) in `cap[i]tal`: slip for `95` (`i`).
- `17 39` (`ef`) in `segurida[de]s`: slip for `16 38` or `37 38` (`de`).
- `10` (`x`) in `inf[o]rmando`: digit transposition for `01` (`o`).
- `91` (`e`) in `informand[o]`: slip for `01`/`48`/`68` (`o`).

## Verification
- `docs/_replay.py barragan1920_estrada --check`: 102/107 units exact (95.3%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).
