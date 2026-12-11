# PREREG — application de la clé 0240 v2 à DECODE R1895 (une seule passe)

Rédigé le 01/12/2026, AVANT application des valeurs. Haché (PREREG-R1895.sha256) avant le script d'application.

## Entrées gelées
- Transcription : `R1895-chiffre.txt` (sha256 784aed6a…f345a, GEL-R1895.sha256) — 385 groupes lisibles + 2 rayés + 2 tirets, pages c/a/b.
- Clé : `cle-0240-v2.tsv` (sha256 1acd82d6…4265b) — 20 groupes à valeur + 432 sans valeur.

## Écart déjà connu (à déclarer)
Avant ce PREREG, un comptage des groupes communs (chiffres seuls, sans valeurs) a été fait : 5 occurrences seulement
(333×2, 555, 514, 605) + 432. Les valeurs n'ont pas été appliquées. Ce comptage rend l'échec du critère principal prévisible ;
il est déclaré ici et ne modifie pas le critère.

## Règles d'application (fixées)
- Deux modes, rapportés tous les deux :
  - **M1 strict** : correspondance chiffres + marque.
  - **M2 lâche** : chiffres seuls (marque ignorée).
- Aucune extension de la clé pendant la passe ; aucune correction de la transcription.
- Valeurs « douteux » comptées comme {probables}, « probable » comme {probable}, « sûr » comme sûr.

## Mesures
1. Couverture = groupes R1895 ayant une valeur / 385 (M1 et M2).
2. Suites : nombre de suites d'au moins 3 groupes consécutifs tous couverts, et si elles forment un mot ou fragment
   plausible en français ou en néerlandais.
3. Cohérence des marques : pour les groupes communs, la marque de R1895 est-elle celle de 0240 ?

## Critères (chiffrés)
- **Lu** (seuil de Daniel) : ≥ 95 % du texte lu par le sens sur ≥ 300 caractères. Hors d'atteinte si couverture < 50 %.
- **Succès partiel (clé confirmée même code)** : M1 ≥ 5 % de couverture ET au moins une suite ≥ 3 groupes donnant un fragment plausible.
- **Indice faible** : M2 seulement ≥ 1 % sans suite ≥ 3 → même famille de chiffres possible, non démontrée.
- **Échec** : sinon. Conclusion attendue alors : « clé 0240 insuffisante pour R1895 ; marques probablement signifiantes ou code différent ».

Une seule passe. Résultat dans RESULTAT-R1895.md.
