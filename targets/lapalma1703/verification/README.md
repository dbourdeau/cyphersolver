# Files of the test, as they were frozen

- `travail/PROTOCOLE.md`, `travail/AVENANT-1.md`: protocol and one amendment (in French), with local SHA-256 hashes in `PROTOCOLE.sha256`; `GEL2.sha256` is the freeze of key, copies and scripts before the single run on letter 3. Nothing was registered outside the machine. The scripts and shape sheet named in `PROTOCOLE.sha256` cut the archive's images and are not included.
- `travail/cle_gelee.json`: the frozen key (c = t, corrected later in `key.tsv`).
- `travail/MESURE-B.txt`: the test, letter 3 (called B) against the Zeeland copy. `MESURE-C.txt`: letter 2 (called C) against its interlinear text. Letter 1 is A.
- `travail/clair_A_principal.tsv`, `clair_C_principal.tsv`: interlinear text of letters 1 and 2, main agent. `lecteurs/n1/`: second copy, and the Zeeland copy.
- `lecteurs/x1`, `x2`: two blind copies of the cipher; `r3`: differences settled; `r4`: last blind copies, the ones tested.

Run from `travail/`: `python outils/mesure_B.py` (a few minutes).

# `passe2/`: second pass, from the full-size scans

The first pass above stands as it was reported. The second uses new copies and does not replace it.

- `PROTOCOLE-2.md` (in French) and `PROTOCOLE-2.sha256`: protocol, copyists' sheet, scripts and strips, hashed locally before any new copy. The strips and the script that cuts them come from the archive's images and are not included.
- `CONSIGNE-COPIE.md`, `lecteurs/y3/CONSIGNE-ARBITRE.md`: instructions to the copyists. `lecteurs/y1`, `y2`: the two blind copies; `y3`: the third, the one tested. `GEL-2.sha256`: their freeze.
- `MESURE-2.txt`: the single test, 0.8466. `ANNEXES-2.txt`: figures reported without a criterion. `COMPARE.txt`: agreement of the two copies.
- `POSTHOC-2.txt`, `outils/final2.py`, `corrections.tsv`: work done after the test.

Run from `passe2/`: `python outils/mesure2.py lecteurs/y3/copie_y3.tsv` (a few minutes).
