# gonzalez1916_mariscal (Catalogue #13016)

Status: read. 20 of 20 cipher words (100%) follow from the key and the transcription. Not a first break (`first_break: false`).

**Compared with the scan** (review of PR #4650, an AI agent, 28 December 2026). All 90 numbers on PDF p. 50 were compared: no difference.

## Identification
- **Catalogue ID:** 13016
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/130, PDF p. 50.
- **Date:** 31 December 1916 (No. 946)
- **Correspondents:** General Pablo González (Tacubaya, D.F.) → General Silvestre G. Mariscal (Atoyac, Guerrero).
- **Cipher named on sheet:** `"Clave circular"`.
- **Status:** read (`90/90` cipher tokens exact = `100.0%`, `20/20` cipher words exact = `100.0%`, `0.0%` unmarked).

## Prior Work & Credits
- **Bernardo Montalvo (`0xmontalvo`):** Published the four-row `"Clave circular"` key (rows **I, S, Q, Y**, Zenodo `10.5281/zenodo.25595075`, CC BY 4.0), which deciphers this telegram completely. Montalvo recovered the key from another telegram of the same volume (PDF pp. 51-53, no. 169 of the index); this telegram is not in the index.
- **Daniel Bourdeau (`dbourdeau`):** Logged catalogue `#13016` (`vetting.key_held`) and opened this telegram on 27 December 2026 using Montalvo's published rows, recording a draft reading (`"cubre el Gral. Amaro … cuarenta días …"`) and a 90-number transcription in `research/sweep_2026-12-27_ahsedena_4815/transcriptions.txt` (matching all 90 cipher numbers here).
- **This folder (`agp1p7`):** Supplies the full standalone target folder with verified transcription, key replay, statistical null control, Spanish reading, and English translation.

## Cipher System
Four consecutive 26-letter shifted alphabets covering two-digit numbers `01`–`99` (Montalvo's published rows **I, S, Q, Y** of the Mexican Constitutionalist army disk):
- Band 1 (`01`–`26`): `01 = i`, `19 = a` (shift +8, row **I**)
- Band 2 (`27`–`52`): `27 = s`, `35 = a` (shift +18, row **S**)
- Band 3 (`53`–`78`): `53 = q`, `63 = a` (shift +16, row **Q**)
- Band 4 (`79`–`99`): `79 = y`, `81 = a` (shift +24, row **Y**)

## Historical Context
General Pablo González informs General Silvestre G. Mariscal in Guerrero that both General Joaquín Amaro's forces and the forces operating in Morelos are being redeployed to intensify the northern campaign against Villa, and will evacuate that zone for roughly forty days.

## Verification
- `docs/_replay.py gonzalez1916_mariscal --check`: `90/90` units exact (`100.0%`), `20/20` cipher words exact (`100.0%`), `0.0%` unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).

## Transcription doubts

- none: all 90 numbers on PDF p. 50 were compared with the scan by an AI agent (review of PR #4650); no difference.
