# murguia1917_gonzalez (Catalogue #13006)

Status: read. 40 of 43 cipher words (93.0%) follow from the key and the transcription (Telegram no. 516, PDF p. 255: 21 of 23; Telegram no. 517, PDF p. 253: 19 of 20).

**Not a first break (`first_break: false`).** Daniel Bourdeau, 27 December 2026: recovered the key from the ciphertext and noted a draft reading. Source: `research/sweep_2026-12-27_ahsedena_4815/candidates.json`. The work in this folder was done without it.

**Compared with the scan** (review of PR #4662, an AI agent, 28 December 2026). All 212 numbers on PDF pp. 253 and 255 were compared: no difference.

## Identification
- **Catalogue ID:** 13006
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/76, tomo V, PDF p. 253 (No. 517) and p. 255 (No. 516).
- **Date:** 21 December 1917 (Nos. 516 and 517)
- **Correspondents:** General Francisco Murguía (Chihuahua) → General Francisco González (Valle de Allende, Chihuahua).

## Cipher System
Four consecutive 26-letter shifted alphabets covering `01`–`99`:
- Band 1 (`01`–`26`): `01 = w`, `05 = a`
- Band 2 (`27`–`52`): `27 = p`, `38 = a`
- Band 3 (`53`–`78`): `53 = e`, `75 = a`
- Band 4 (`79`–`99`): `79 = l`, `94 = a`

## Verification
- `docs/_replay.py murguia1917_gonzalez --check`: 210/212 units exact (99.1%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).
