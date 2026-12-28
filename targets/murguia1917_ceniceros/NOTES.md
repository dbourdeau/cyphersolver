# murguia1917_ceniceros (Catalogue #13005)

## Identification
- **Catalogue ID:** 13005
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/76, tomo V, PDF pp. 246 (No. 515), 248 (No. 491), 254 (No. 493).
- **Date:** 21 December 1917
- **Correspondents:** General Francisco Murguía (Chihuahua) → Col. Apolonio Cano, Col. Alejandro Ceniceros, and Gen. Pablo González (Rosario, Durango).
- **Cipher named on sheet:** `"Clave Corl. Ceniceros"`.
- **Status:** read (725/737 cipher tokens exact = 98.4%, 0.0% unmarked; minor typist slips and dittography in No. 491 `la llegada de la [co]llegada` marked in brackets).

## Cipher System
Two-digit homophonic substitution using 52 distinct codes for 22 Spanish letters, with systematic `+20` homophone pairings (`11/31=e`, `13/33=c`, `15/35=d`, `16/36=a`, `17/37=i`, `18/38=g`, `28/48/88=z`, `50/70=o`, `53/73=m`, `54/74=s`, `55/75=n`, `57/77=r`, `58/78=p`, `59/79=l`, `26/46/86=t`).

## Verification
- `docs/_replay.py murguia1917_ceniceros --check`: 725/737 units exact (98.4%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).
