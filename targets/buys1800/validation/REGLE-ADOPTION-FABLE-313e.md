# Règle d'adoption des propositions de Fable (run fable-313e) — fixée PENDANT le run, AVANT d'en lire la sortie — 09/12/2026
1. Seuls les changements de `CHANGEMENTS.tsv` appuyés par ≥ 2 dépêches distinctes sont appliqués à la table mesurée v4 (sûr),
   par `table/scripts-v4/apply.py` (retirer / corriger / promouvoir). Rien d'autre de la sortie de Fable n'entre dans la table.
2. Validation croisée v5 : pour chaque dépêche X, table LOO de v4 (`mes_X_sur.tsv`) + changements appuyés par ≥ 2 dépêches autres que X.
3. Table mesurée finale = v5 si la médiane de S_mono en CV v5 ≥ médiane v4 (0,9228) ET nombre de PASS v5 ≥ 14 ; sinon v4 (sûr) inchangée.
4. Si la sortie de Fable est inutilisable (format, absence d'attestations), table v4 (sûr) inchangée.
