# barragan1918 (Catalogue #13046)

Status: read. 91 of 95 cipher words (95.8%) follow from the key and the transcription.

**Not a first break (`first_break: false`).** Daniel Bourdeau, 23 December 2026: recovered the key from the ciphertext and noted a draft reading. Source: `research/hunt_2026-12-23/mexico4/held.json`. The work in this folder was done without it.

**Compared with the scan** (review of PR #4672, an AI agent, 28 December 2026). All numbers on PDF pp. 16 and 18 and the doubtful places on p. 20 were compared. In *complicidad* and *mostrado* the typist corrected a digit by typing over it; read as 73 and 76, they give the words. No other difference.

## Identification
- **Catalogue ID:** 13046
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/256, PDF pp. 16, 18, 20.
- **Date:** 26 February 1918 (No. 86)
- **Correspondents:** General Juan Barragán (Governor of San Luis Potosí) → President Venustiano Carranza (Palacio Nacional).
- **Cipher named on sheet:** `"clave antigua"`.

## Cipher System
Four consecutive 26-letter shifted alphabets covering `01`–`99` plus `00`:
- Band 1 (`01`–`26`): `01 = f`, `22 = a`
- Band 2 (`27`–`52`): `27 = t`, `34 = a`
- Band 3 (`53`–`78`): `53 = v`, `58 = a`
- Band 4 (`79`–`99`, `00`): `79 = j`, `96 = a`, `00 = e`

## Typed-over digits
In *complicidad* (73) and *mostrado* (76) one digit is typed over another on the sheet. The first transcription had 72 and 56. Corrected in the review of PR #4672.

## Verification
- `docs/_replay.py barragan1918 --check`: 502/505 units exact (99.4%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).
