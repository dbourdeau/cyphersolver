# noriega1920 (Catalogue #13012)

Status: read. 25 of 26 cipher words come straight from the key. In *c[a]mpaña* a pen stroke hides whether the number is 97 or 91.

## Identification
- **Catalogue ID:** 13012
- **Archive & shelfmark:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/134, PDF pp. 43–44.
- **Date:** 14 April 1920 (No. 4 / 264)
- **Correspondents:** Col. Luis Noriega C. (Tlapa, Guerrero) → General Fortunato Maycotte (Ciudad Bravos, Guerrero).

## Cipher System
The alphabet in order, in three rows. The second figure is the column; each row has more than one first figure. A dot is a cell this telegram does not use.

```
          1 2 3 4 5 6 7 8 9 0
1 5 9     a b c d e . g . i j
2 6 8     . l m n o p q r s t
4 7       u v . . z
```

*ñ* is written *n*. The table is that of Tarruck Wheeler (issue #4729). The first copy in PR #4727 had six numbers wrong (52 for 22, 71 for 41, 98 for 28, 65 for 85 twice, 85 for 89); they were corrected on the scan.

## Verification
- `docs/_replay.py noriega1920 --check`: 25 of 26 words exact, every difference marked.
- `control.py`: 2,000 shuffled-key null trials; strong positive separation (`p <= 0.0005`).
