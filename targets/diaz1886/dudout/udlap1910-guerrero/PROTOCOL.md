# Avenant udlap-guerrero (31/12/2026), écrit et haché AVANT l'ouverture des scans et avant la lecture des notices

## Question
La table Guerrero de la PR #5680, tirée d'une seule feuille (folio 3887), s'applique-t-elle à d'autres télégrammes Díaz / Damián Flores ?
Table figée = lignes GRO de `values_1910.tsv` (commit 7659297ef86), 24 nombres, SHA-256 ae7ef41ceaf11da98bc45f18c2f206cac21524152769dfc64eb3beb67dfb9f5c. Les passes HD
(6d9b5303, 26885ab5) n'en changent aucun nombre. Les résultats de #5680 (T2 « non atteint », 16 paires sur 19 pour les paliers, exploratoires) restent ce qu'ils sont.

## Ce que je sais déjà
- La table, ses paliers, et la feuille 3887. Je n'ai ouvert aucun des scans ci-dessous.
- Par la consigne : le clair de 2086, trois de ses nombres (0866, 1919, 1941), les thèmes des autres pièces, des comptes de groupes pris sur vignettes, et la présence de gloses au crayon.
- Les notices de 4566, 4729, 4052 et 1880 sont arrivées ; je ne les ai pas lues.
- `measure.py` a été essayé sur 3887 seulement (S = 1, par construction ; meilleure permutation 0,48).

## Pièces, et appariement des feuillets avec la notice
Une notice = une pièce, même sur deux feuillets. 4566 + 4567 -> notice 4566 ; 4052 + 4053 -> notice 4052 ; 2086, 4729 et 1880 : un feuillet.
Les feuillets sont mis bout à bout dans l'ordre des numéros. Si le second feuillet se révèle être un autre télégramme (adresse, date, signature) ou un double, il est séparé et on le dit.
Si la notice ne couvre pas un feuillet, ses groupes restent dans le compte et on le dit.

## Copies
Pour chaque feuillet : deux copistes séparés, sans clé, sans notice, sans les nombres connus ; un arbitre aux mêmes conditions voit d'abord l'image, puis les écarts. Tout est haché avant la mesure.
Les gloses sont sur les feuilles : la copie n'est pas aveugle aux mots. Elles sont copiées dans un fichier à part. Aucun nombre corrigé d'après le sens. « ? » = douteux, compté. « . » = chiffre perdu, groupe sans valeur.

## Découpage du clair
Après le gel des copies et avant la mesure : la notice est coupée aux mots en clair de la feuille (jamais d'après les gloses ni la table). Formes admises, posées pour tous les mots de la notice, sans regarder la table :
verbe conjugué -> infinitif, pluriel -> singulier, féminin -> masculin, usted = ud, señor = sr ; « del » est écrit « de el ».

## Mesure, une seule fois
1. AVANT : nombre de groupes évaluables (nombre présent dans la table) par pièce et au total. Moins de 12 sur 4566 : pas de verdict, ni réussite ni échec.
2. AVANT aussi : les 200 permutations seules. Si leur meilleur score dépasse 0,70, le critère ne peut pas être atteint ; on le dit.
3. Score d'une pièce : on suit les groupes dans l'ordre le long du clair. Un groupe compte s'il retrouve sa valeur à une place compatible : entre deux groupes justes séparés par k groupes, le clair a de k-3 à 14k+3 lettres
   (3 au plus si k = 0). Un saut plus grand coûte un point. S = (justes - sauts) / évaluables. Les permutations ont la même liberté.
4. Témoins : 200 permutations de l'ordre des groupes de la pièce, graine 19101119.
5. PRINCIPALE : table des 24 nombres sur 4566. Atteint si S >= 0,85 et S >= meilleure permutation + 0,30.
6. Exploratoires, toujours donnés, sans pouvoir changer le verdict : la même table sur les autres pièces ; la table de 1886 (KEY_FROZEN, SHA-256 4a69f2f7...) décalée des trois paliers de #5680, dans leurs bornes telles que publiées
   (1856-2068 : 1706 ; 2151-2157 : 1716 ; 7272-7891 : 1835), sur toutes les pièces.

## Après
La table n'est pas retouchée. Les valeurs nouvelles (paires nombre / mot, d'après gloses et notice) vont dans une liste à part, dite exploratoire. Un désaccord entre glose, notice et table est signalé, jamais corrigé.
Un échec est publié tel quel. Lectures de modèles Claude, sans relecture humaine. Les clairs viennent d'UDLAP : ce sont des paires pour la clé, pas des lectures nouvelles.
