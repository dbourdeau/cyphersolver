# gonzalez1916_mariscal (Catalogue #13016)

Status: read. 20 of 20 cipher words (100%) follow from the key and the transcription.

**Not a first break (`first_break: false`).** Daniel Bourdeau, 27 December 2026: tried the published key of Bernardo Montalvo on this telegram and noted a draft reading. Source: `research/sweep_2026-12-27_ahsedena_4815/candidates.json`. The work in this folder was done without it.

**Key found earlier by Bernardo Montalvo.** Bernardo Montalvo (0xmontalvo) recovered the same key (starting letters I, S, Q, Y) from Mariscal's own telegram on PDF pp. 51-53 of the same volume (no. 169 of the index in https://doi.org/10.5281/zenodo.25595075). This telegram is not in that index. The key was recovered here again from this telegram alone.

**Compared with the scan** (review of PR #4650, an AI agent, 28 December 2026). All 90 numbers on PDF p. 50 were compared: no difference.

## Identification
- **Catalogue ID:** 13016
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/130, PDF p. 50.
- **Date:** 31 December 1916 (No. 946)
- **Correspondents:** General Pablo González (Tacubaya, D.F.) → General Silvestre G. Mariscal (Atoyac, Guerrero).
- **Cipher named on sheet:** `"Clave circular"`.

## Cipher System
Four consecutive 26-letter shifted alphabets covering two-digit numbers `01`–`99` (the standard Mexican Constitutionalist army disk):
- Band 1 (`01`–`26`): `01 = i`, `19 = a` (shift +8)
- Band 2 (`27`–`52`): `27 = s`, `35 = a` (shift +18)
- Band 3 (`53`–`78`): `53 = q`, `63 = a` (shift +16)
- Band 4 (`79`–`99`): `79 = y`, `81 = a` (shift +24)

## Historical Context
General Pablo González informs General Silvestre G. Mariscal in Guerrero that both General Joaquín Amaro's forces and the forces operating in Morelos are being redeployed to intensify the northern campaign against Villa, and will evacuate that zone for roughly forty days.

## Verification
- `docs/_replay.py gonzalez1916_mariscal --check`: 90/90 units exact (100.0%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).
