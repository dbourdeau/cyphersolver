# noriega1920 (Catalogue #13012)

## Identification
- **Catalogue ID:** 13012
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/134, PDF pp. 43–44.
- **Date:** 14 April 1920 (No. 4 / 264)
- **Correspondents:** Col. Luis Noriega C. (Tlapa, Guerrero) → General Fortunato Maycotte (Ciudad Bravos, Guerrero).
- **Status:** read (148/149 cipher tokens exact = 99.3%, 0.0% unmarked; single slip `97` (`g`) for `91` (`a`) in `c[a]mpaña` marked in brackets).

## Cipher System
Two-digit homophonic substitution using 39 distinct codes for 20 Spanish letters (including `84 = ñ`, folded to `n`), built on systematic `+40` homophone pairings (`11/51/91=a`, `53/93=c`, `54/94=d`, `15/55=e`, `19/59/99=i`, `22/62=l`, `23/63=m`, `24/64=n`, `25/65=o`, `29/69=s`, `20/60=t`).

## Verification
- `docs/_replay.py noriega1920 --check`: 148/149 units exact (99.3%), 23/24 words exact (95.8%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).
