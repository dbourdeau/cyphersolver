# rubio1920 (Catalogue #13013)

## Identification
- **Catalogue ID:** 13013
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/134, PDF pp. 53–55.
- **Date:** 18 April 1920 (No. 4)
- **Correspondents:** Major M. Rubio (Chilapa, Guerrero) → General Fortunato Maycotte (Ciudad Bravos, Guerrero).
- **Cipher named on sheet:** `"Clave Gral. Maycotte con Mayor Estrada"`.
- **Status:** read (389/403 cipher tokens exact = 96.5%, 0.0% unmarked; minor handwriting/telegraph slips marked in brackets).

## Cipher System
A **3×10 homophonic Polybius grid** with three interchangeable tens-digit row labels per row (row `5_` unused):
- **Row 0 (`0/6/9`):** `0=u`, `1=y`, `3=x`, `4=v`, `5=s`, `7=t`, `8=z`
- **Row 1 (`1/3/7`):** `0=c`, `1=e`, `2=i`, `3=d`, `4=v`, `5=a`, `6=g`, `7=b`, `8=f`, `9=h`
- **Row 2 (`2/4/8`):** `0=l`, `2=r`, `3=n`, `4=m`, `5=j`, `6=p`, `8=o`, `9=q`

Collapsing the 69 two-digit codes via the three row triples reduces the ciphertext to 25 cells with monoalphabetic Spanish IC = `0.06865`.

## Historical Context
Major Rubio at Chilapa reports directly to General Maycotte on the exact same circular from Governor Francisco Figueroa decoded in `perez1920` (`#13015`), confirming that he urged the local volunteer chief to hold back publishing Figueroa's message to avoid public unrest while awaiting Maycotte's orders.

## Verification
- `docs/_replay.py rubio1920 --check`: 389/403 units exact (96.5%), 0.0% unmarked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).
