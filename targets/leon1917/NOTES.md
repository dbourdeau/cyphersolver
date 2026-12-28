# leon1917 (Catalogue #13007)

Status: read. 67 of 70 cipher words (95.7%) follow from the key and the transcription.

**Not a first break (`first_break: false`).** Daniel Bourdeau, 27 December 2026: recovered the key from the ciphertext and noted a draft reading. Source: `research/sweep_2026-12-27_ahsedena_4815/candidates.json`. The work in this folder was done without it.

**Compared with the scan** (review of PR #4663, an AI agent, 28 December 2026). All 324 numbers on PDF p. 257 were compared: no difference.

## Identification
- **Catalogue ID:** 13007
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/76, tomo V, PDF p. 257 (carbon copy in tomo IV, PDF p. 533).
- **Date:** 21 December 1917 (No. 1445)
- **Correspondents:** Col. Fernando de León G. (Chief of Staff, Chihuahua) → Lt. Col. Luis Castro (Irapuato, Guanajuato).

## Cipher System
Plain-order two-digit numeric alphabet (`01 = a` through `26 = z`) augmented with 13 homophones above `26`: `27 = i`, `30 = l`, `32 = n (ñ)`, `33 = o`, `34 = p`, `36 = r`, `37 = s`, `43 = t`, `45 = a`, `47 = c`, `49 = e`, `51 = g`, `74 = s`.

## Verification
- `docs/_replay.py leon1917 --check`: 315/316 units exact (99.7%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).
