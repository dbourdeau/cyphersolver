# gomez1920 (Catalogue #13004)

## Identification
- **Catalogue ID:** 13004
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/58, PDF p. 64.
- **Date:** Undated [ca. 1920] ("Sin fecha" added in pencil).
- **Correspondents:** [Unsigned general] → General Abundio Gómez, 5th Brigade (Escalón, Chihuahua); copied to General Epifanio Rodríguez.
- **Status:** read (215/216 cipher tokens exact = 99.5%, 0.0% unmarked; single dropped `l` in `e[l] Ejército` where the typist repeated `e` (`59-55`)).

## Cipher System
Two-digit homophonic substitution using 38 distinct codes for 21 Spanish letters (including `74 = ñ`, folded to `n`). Standard historical spellings `Palaviccini`, `aprención`, `apreención` appear as enciphered.

## Historical Context
Relays a War Ministry order reporting that the journalists Félix Palavicini and Gonzalo de la Parra had gravely insulted the Army; Palavicini had been arrested while de la Parra remained at large, so border garrisons were ordered to inspect all trains to prevent his flight from the country.

## Verification
- `docs/_replay.py gomez1920 --check`: 215/216 units exact (99.5%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).
