# Protocole : grand code de Mörmann, BayHStA Gesandtschaft Wien 245, 246, 253 (écrit le 26/12/2026, avant toute copie et tout calcul)

## Déjà vu au moment d'écrire
- Vues 245/253 (glosée) et 245/105 (nue) regardées une fois à 2000 px, sans copie. Quelques accords de K6 avec les gloses de 245/253 sautent aux yeux (1061 que, 382 de, O140 V. Exc.) : ils sont donc connus avant le test, mais ne peuvent pas avoir changé K6.
- Vues nues 246/045, 246/057, 253/081 : non regardées.

## Clé K6
`K6.tsv`, copie sans changement du fichier du 03/12/2026 (SHA-256 b14516fa…71ac4), tirée de Wien 215, 226 et 227. Jamais confrontée à Wien 245, 246, 253.

## Copies
Deux copies indépendantes de chaque vue : A (ce fil) et B (un autre agent, sans clé, sans copie A, sans lecture). Les désaccords sont revus sur l'image et listés. Dans la vue glosée, on copie le nombre ET le mot écrit au-dessus.

## Épreuve 1 : K6 contre les gloses de 245/253 (une seule fois)
- Places : nombres glosés présents dans K6 avec une valeur lisible (cotes sûr, probable, restitué, hypothèse ; ni nulles ni irrésolus), hors segments /:* :/ (autre code).
- Accord : égalité stricte après normalisation (sans accents, i=j=y, u=v). Accord large, rapporté seulement : l'un est le début de l'autre (3 lettres au moins).
- Témoins : 5000 clés où les valeurs de K6 sont permutées dans chaque série de nombres.
- Réussite : accord strict >= 0,70 ET >= meilleur témoin + 0,30. Rapporté aussi : cotes sûr + probable seules ; places distinctes.

## Clé K7
K6 + gloses de 245/253 (cote « sûr » si la glose est nette dans les deux copies). En cas de conflit, la glose l'emporte et le conflit est listé. K7 est gelée (SHA-256) AVANT l'ouverture de 246/045, 246/057, 253/081 et avant la copie de 245/105.

## Épreuve 2 : K6 et K7 sur les vues nues réunies (une seule fois)
- Texte : clair + nombres décodés des vues 245/105, 246/045, 246/057, 253/081 ; un nombre sans valeur coupe le texte ; segments /:* :/ exclus. Une vue qui se révèle glosée ou d'un autre code est écartée et le fait est dit.
- Score : log-vraisemblance par caractère, modèle d'ordre 5, corpus français du XVIIIe siècle (`amerongen-berlin-1736/lm/fr_corpus.txt`), le même outil que le 14/11.
- Témoins : 2000 clés permutées dans chaque série.
- Réussite : rang 1 ET z >= 3.
- Une réussite dit que la clé vaut pour ces pièces, pas qu'elles sont lues.

## Lecture
Mots chiffrés comptés : sûr (toutes les valeurs sûres ou probables et le sens tient), probable, restitué, ouvert. État « read in part » si moins de 95 % sont lus par le sens ; « decoded, not read » si la suite ne se comprend pas. Les vues intermédiaires manquent : chaque vue est un fragment et est dite telle.
