# Files of the test, as they were frozen

- `travail/PROTOCOLE.md`, `travail/AVENANT-1.md`: protocol and one amendment (in French), with local SHA-256 hashes in `PROTOCOLE.sha256`; `GEL2.sha256` is the freeze of key, copies and scripts before the single run on letter 3. Nothing was registered outside the machine. The scripts and shape sheet named in `PROTOCOLE.sha256` cut the archive's images and are not included.
- `travail/cle_gelee.json`: the frozen key (c = t, corrected later in `key.tsv`).
- `travail/MESURE-B.txt`: the test, letter 3 (called B) against the Zeeland copy. `MESURE-C.txt`: letter 2 (called C) against its interlinear text. Letter 1 is A.
- `travail/clair_A_principal.tsv`, `clair_C_principal.tsv`: interlinear text of letters 1 and 2, main agent. `lecteurs/n1/`: second copy, and the Zeeland copy.
- `lecteurs/x1`, `x2`: two blind copies of the cipher; `r3`: differences settled; `r4`: last blind copies, the ones tested.

Run from `travail/`: `python outils/mesure_B.py` (a few minutes).
