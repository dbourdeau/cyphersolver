# martinez1917_no673 (Catalogue #13008)

Status: read. 15 of 16 cipher words (93.8%) follow from the key and the transcription.

**Not a first break (`first_break: false`).** Daniel Bourdeau, 27 December 2026: recovered the key from the ciphertext and noted a draft reading. Source: `research/sweep_2026-12-27_ahsedena_4815/candidates.json`. The work in this folder was done without it.

**Compared with the scan** (review of PR #4654, an AI agent, 28 December 2026). Compared with PDF p. 13 and with a second transcription made from the scan by an AI agent on 27 December 2026: 120 of 121 numbers equal; the sheet has 03, not 05, in *casquillos* (corrected here).

## Identification
- **Catalogue ID:** 13008
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/76, tomo VI, PDF p. 13.
- **Date:** 29 December 1917 (No. 673)
- **Correspondents:** General Eugenio Martínez (Chihuahua) → General Pablo González (Peinado, via Santa Bárbara, Chihuahua).

## Cipher System
Two consecutive 26-letter shifted alphabets covering `01`–`52`:
- Band 1 (`01`–`26`): `01 = o`, `13 = a` (shift +14)
- Band 2 (`27`–`52`): `27 = k`, `43 = a` (shift +10)

## Typist Slip (marked in `[ ]`)
- `04` (`r`) in `par[q]ue`: off-by-one slip for `03` (`q`).
- *casquillos*: the sheet has `03` (`q`); the first transcription had `05`. Corrected in the review of PR #4654.

## Verification
- `docs/_replay.py martinez1917_no673 --check`: 120/121 units exact (99.2%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).
