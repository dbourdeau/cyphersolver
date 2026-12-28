# dieguez1919 (Catalogue #13011)

Status: read. 11 of 11 cipher words (100%) follow from the key and the transcription.

**Not a first break (`first_break: false`).** Daniel Bourdeau, 27 December 2026: recovered the key from the ciphertext and noted a draft reading. Source: `research/sweep_2026-12-27_ahsedena_4815/candidates.json`. The work in this folder was done without it.

**Compared with the scan** (review of PR #4652, an AI agent, 28 December 2026). All 56 letters on PDF p. 219 were compared: no difference.

## Identification
- **Catalogue ID:** 13011
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/78, PDF p. 219.
- **Date:** 16 August 1919 (No. 1350)
- **Correspondents:** General Manuel M. Diéguez (Chihuahua) → Jefe de Hacienda (Torreón, Coahuila).

## Cipher System
Reciprocal monoalphabetic letter substitution (involution / pair-swap) with word boundaries preserved. All 11 pairs attested in the 56 ciphertext letters are exact involutions:
`a↔g`, `c↔d`, `e↔y`, `f↔j`, `h↔o`, `i↔m`, `k↔u`, `l↔v`, `n↔s`, `p↔t`, `r↔x`.

## Verification
- `docs/_replay.py dieguez1919 --check`: 56/56 units exact (100.0%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).
