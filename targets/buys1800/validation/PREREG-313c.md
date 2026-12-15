# PREREG-313c — table de Buys (Stockholm 1800) par clair connu, éprouvée sur une dépêche tenue à l'écart — 09/12/2026

Fil 🔓 Déchiffrement, Claude (Opus). Écrit et gelé AVANT la construction de la table.

## Apprentissage (seule matière autorisée pour la table)
- N° 18 (21 février 1800) : `chiffre-hd/CHIFFRE-B.txt` (1 207 groupes, gelé 08/12, GEL-CHIFFRE-HD) et `clairs-hd/CLAIR-B-complet.txt` (copie en clair d'époque, ~4 100 lettres, gelée 08/12, GEL-CLAIRS-HD-1/2).
- L'agent de table peut relire les vues HD v0476-v0481 pour lever un doute de lecture du chiffre de B (déclaré, fichier corrigé à part ; l'original gelé reste intact).

## Tenue à l'écart (une seule unité)
- N° 110 (25 novembre 1800) : `chiffre-hd/CHIFFRE-A.txt` (260 groupes) et `clairs-hd/CLAIR-A.txt` (copie en clair d'époque, ~1 200 lettres ≥ 300), gelés 08/12/2026 (GEL-CHIFFRE-HD, GEL-CLAIRS-HD-1).
- Ni l'agent de table ni la session n'ouvrent ces deux fichiers ni les vues v0028-v0029 avant la mesure (la session a vu les 12 premières lignes de CHIFFRE-A.txt — en-tête et L01-L03 — en listant le dossier ; aucune valeur ne lui est connue).

## Table
- Fichier livré : `table/TABLE-BUYS-v1.tsv` (colonnes `code` `valeur` `statut` [sûr|probable|douteux] `occurrences` `justification`), code = chiffres + marque telle que dans CHIFFRE-B.txt (`-` `°` `'` ou rien).
- Table mesurée = lignes au statut `sûr` ou `probable`, extraites mécaniquement :
  `awk -F'\t' '$3=="sûr"||$3=="probable"{print $1"\t"$2}' table/TABLE-BUYS-v1.tsv > validation/TABLE-BUYS-v1-mesure.tsv`
- Table + extrait gelés (sha256 + DigiCert) avant la mesure.

## Mesure (une seule exécution)
`/usr/bin/python3 -I validation/mesure_plages.py validation/TABLE-BUYS-v1-mesure.tsv chiffre-hd/CHIFFRE-A.txt clairs-hd/CLAIR-A.txt 1800 > validation/RESULTAT-313c.txt`
- S = part des plages décodées (suites de groupes connus de la table, ≥ 5 lettres) retrouvées dans le clair de A à ≤ ⌊n/5⌋ éditions ; 200 témoins = mêmes codes, valeurs permutées (graine 1800).
- **PASS** si S ≥ 0,85 ET S ≥ max(200 témoins) + 0,30. **NON CONCLUANT** si moins de 8 plages. Sinon **ÉCHEC**.
- Résultat horodaté (DigiCert) aussitôt. Aucune seconde mesure sous ce pré-enregistrement, quel que soit le résultat.

## Suite selon le verdict
- PASS : table validée pour le système de Buys 1800 ; candidates au décodage (nouveau PREREG) : N° 26 (v0450 droite, sans clair), pages v0252, v0524 ; clé publiable (pas les images).
- ÉCHEC / NON CONCLUANT : bilan, arrêt ; rien de lu. La lecture du N° 18 et du N° 110 vient de toute façon de leurs copies en clair d'époque (statut « new cipher », pas « with solution »).
