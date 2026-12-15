# PREREG-347 — le code de Van Dedem 1799 (cible dedem1799) lit-il le N° 30 de 1803 (inv. 347) ? — 09/12/2026

Fil 🔓 Déchiffrement, Claude (Opus). Écrit et gelé AVANT toute application de la table au chiffre de l'inv. 347.

## Table (fixée d'avance, non modifiable)
- `table/key_constantinople_1799-origin-main-e3ce0322.tsv` = `targets/dedem1799/key_constantinople_1799.tsv` de dbourdeau/cyphersolver, origin/main e3ce0322 (8/12/2026), codebook reconstruit par tttzqw (#1265) ; copie octet pour octet.
- Table mesurée = lignes de confiance HIGH ou PROB (CTRL exclus), colonnes code + valeur, extraites mécaniquement :
  `awk -F'\t' '!/^#/ && ($6=="HIGH"||$6=="PROB"){print $1"\t"$4}' table/key_constantinople_1799-origin-main-e3ce0322.tsv > validation/TABLE-DEDEM1799-mesure.tsv`

## Chiffre (gelé 09/12 06:52:31 GMT, GEL-CHIFFRE-N30)
- `chiffre/CHIFFRE-N30.txt` : N° 30, Belgrade près Constantinople, 19 juillet 1803, v0036 d + v0037 g, 172 groupes, transcription à l'aveugle (agent Opus distinct, sans table ni clair).
- Seule conversion de notation, mécanique et justifiée par les NOTES de la cible (« upright/slanted + and tilted x are allographic variants of one series mark ») : `+` → `x`.
  `sed -e '/^L/ s/+/x/g' chiffre/CHIFFRE-N30.txt > validation/CHIFFRE-N30-x.txt`
  Le jeton `|` (tiret long) n'est pas un groupe (ignoré par le script).

## Juge : copie en clair d'époque (gelée 09/12 06:52:44 GMT, GEL-CLAIR-N30)
- `clair/CLAIR-N30.txt` : v0037 page droite, « Door echte direct uit Morea … veroorzaakt. », 572 lettres (≥ 300). Lue par la session (déclaré) ; la table étant fixée, cela ne peut pas l'ajuster.

## Mesure (une seule exécution)
`/usr/bin/python3 -I validation/mesure_plages.py validation/TABLE-DEDEM1799-mesure.tsv validation/CHIFFRE-N30-x.txt clair/CLAIR-N30.txt 1803 > validation/RESULTAT-347.txt`
- S = part des plages décodées (suites de groupes connus, ≥ 5 lettres) retrouvées dans le clair à ≤ ⌊n/5⌋ éditions ; 200 témoins (valeurs permutées, graine 1803).
- **PASS** (même code) si S ≥ 0,85 ET S ≥ max(témoins) + 0,30 ; **NON CONCLUANT** si moins de 8 plages ; sinon **ÉCHEC**.
- Résultat horodaté aussitôt ; aucune seconde mesure.

## Suite selon le verdict
- PASS : le code de 1799 est encore en usage en 1803. Décodage des autres dépêches chiffrées de l'inv. 347 (N° 14, 29, 31, …) sous un PREREG de lecture ; celles qui ont une copie en clair d'époque sont « déjà résolues dans l'archive » ; seules les pièces sans clair peuvent devenir « lu ».
- ÉCHEC / NON CONCLUANT : autre code (ou code révisé) ; table par clair connu sur les paires de l'inv. 347.
