# BILAN BERLIN — table du code de Berlin (Bourdeaux → Van der Goes, 1799-1800) — mesure unique du 07/12/2026 (fil 🔓, agent Opus 5.5)

## Verdict : **VALIDÉ, de justesse** (nombre de mots exactement au seuil)
| | valeur | seuil |
|---|---|---|
| score (LCS / mots décodés) | **0,8750** (35/40) | ≥ 0,85 |
| meilleur des 200 témoins (graine 1800) | 0,3922 (moyenne 0,2575) | — |
| écart | **+0,4828** | ≥ +0,30 |
| mots décodés | **40** | ≥ 40 |
| groupes mesurés | 188 | — |
| mots du clair | 298 | copie ≥ 300 car. (≈ 1 900) |
Sortie brute : `RESULTAT-BERLIN.txt` (exécution unique 08:57:53 UTC). Lettre tenue à l'écart **B256-0325 = N° 26, Berlyn 4 Maart 1800**
(inv. 256, chiffre 0327R + 0328L, copie 0328R-0329L). Elle est brûlée, ainsi que toute la zone 0321-0334.

Lecture : une table construite sur 1799 (inv. 363, 255) et deux lettres de fin 1800 lit une lettre de mars 1800 jamais vue.
Le code de Berlin est donc le même en 1799 et en 1800 (inv. 255, 256, 363). La marge est mince : 40 mots pile, une seule lettre courte.

## Table
- `TABLE-BERLIN.tsv` (7a91ca2f…10b7) : **1 103 codes** — 436 HIGH, 530 MED, 137 LOW ; colonnes code, valeur, classe, n, N, lettres, conflits
  (326 codes ont au moins une valeur concurrente). Homophones : 54 valeurs portées par ≥ 2 codes HIGH (te ×11, de ×9, van ×9, het ×8,
  met ×7, ge- ×7, an ×7 ; 7 nuls HIGH). Marques des HIGH : = 96, : 83, ~ 82, sans 76, v 64, + 29, " 6.
- Mesurée : `TABLE-BERLIN-H.tsv` (436 codes HIGH, c6d91053…71d8). `TABLE-BERLIN-HM.tsv` gelée, non mesurée.
- Sources : 17 alignements d'inv. 363 + table validée R4 (T363) + 7 paires de développement alignées automatiquement
  (`scripts/aligne_auto.py`) : inv. 255 N° 1, 4, 28, 30, 41 ; inv. 256 N° 98 (18/11/1800), N° 60 (7/06/1800).
  24 codes ne sont attestés que par inv. 255/256.
- Validation croisée de développement (une lettre de côté, HIGH) : 0,84-0,92 sur les 7 paires.

## Comparaisons (descriptives, hors mesure)
- **R1944 (inv. 257, 1801)** : sur les 11 codes de notre alignement R1944 présents dans la table, 6 concordent, 2 sont compatibles
  (212v « veronderstelt » / -stelt ; 953= middel / middel-), 3 discordent (669=, 957~, 61~ ; nos valeurs R1944 de ces 3 étaient LOW/MED).
  La table HIGH appliquée au chiffre R1944 (transcription de Daniel, ^ lu v) : **0,769 sur 26 mots, témoins max 0,28, écart +0,49**
  (34/111 groupes couverts). Fort indice que R1944 est dans le même code, mais non préenregistré et sur une transcription non relue.
- **Code français 1808 (inv. 319, TABLE-FR-v1)** : 47 codes communs, aucune valeur commune (français contre néerlandais) : autre répertoire.
- Rappel : le test PREREG-L255 « table R1944 » était non concluant (21 codes) ; le contrôle de dev du 07/12 avait déjà montré que les
  tables d'inv. 363 lisent N° 41 d'inv. 255 (0,83 / 129 mots).

## Procédure et écarts déclarés
1. **Horodatage** : freetsa a refusé (PREREG et addendum, « Error during serial number generation », `freetsa-essais.log`, `*-REJETE.tsr`) ;
   DigiCert RFC 3161 : PREREG-BERLIN.md (ccb3d1ec…c5f2) **08:19:53 GMT**, addendum (a9c71cb3…f6b6) **08:41:40 GMT**.
2. **Addendum (seul changement)** : table mesurée = HIGH seul au lieu de HIGH+MED. Décidé sur la validation croisée de dev
   (HIGH+MED 0,69-0,82, sous le seuil), avant le gel de la table et avant toute ouverture de B256-0325. Règle plus stricte ; les seuils,
   la lettre, le script et la graine n'ont pas changé. C'est néanmoins un choix fait après avoir vu des résultats de développement.
3. **Découpage** : les 6 moitiés contenaient la fin d'une lettre antérieure (0325R-0327L, signée, intitulé hors zone, non appariable)
   puis N° 26 (0327R-0328L). Selon la règle, seule N° 26 a été gardée, d'où 188 groupes et 40 mots : la marge vient de là.
   La copie 0328R-0330L ne contient que N° 26 (0329R et 0330L blanches). Le chiffre de 0325R-0327L est transcrit mais n'a servi à rien.
4. Chiffre B256-0325 : passes A/B accord 616/629 sur les 6 moitiés, 13 désaccords tranchés par l'arbitre C ; le groupe `786=*`
   (marque composite) est ignoré par le script. Gel 08:55:30 UTC avant ouverture de la copie (GELS-BERLIN.sha256).
5. Copie : 2 passes, 11 écarts (casse, diacritiques, 1 coupure) ; un seul tranché sur l'image (« landen | des », 0328R).
6. Paires de développement : copies en clair en UNE passe (pas deux) ; chiffres en double passe + arbitre (25 désaccords). P4 (N° 30) :
   2 lignes de chiffre en 0132R non transcrites (0132L blanche).
7. Doublon possible avec inv. 363 (qui contient des lettres de 1800) non vérifié ; sans effet sur le verdict.
8. Rien de poussé, aucune publication. Images HD privées : SPOF_2 na-20108-255-hd (+8 vues), na-20108-256-hd (15 vues).

## Pour la suite (décision de Brice)
- La table permet maintenant d'attaquer les ~35 paires d'inv. 255 et celles d'inv. 256 pour l'étoffer, et de lire R1944 en partie.
- Une 2ᵉ lettre tenue à l'écart, plus longue, renforcerait une validation obtenue avec 40 mots pile.
