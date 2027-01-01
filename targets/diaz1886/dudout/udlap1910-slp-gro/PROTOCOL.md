# Protocole udlap-slp (écrit et haché le 31/12/2026, AVANT les copies, les gels et toute mesure)

## Ce que je sais déjà (à dire dans le livrable)
- J'ai ouvert les quatre feuilles et lu les quatre notices UDLAP, qui donnent le clair complet. 2790 va du gouverneur à Díaz ; 4976, 5087 et 3887 partent de Díaz.
- J'ai vu les lectures d'une passe de l'autre fil et les gloses au crayon de 2790 et 3887.
- Un grep a affiché les 12 premières lignes de targets/diaz1886/KEY_FROZEN.tsv (main) et deux autres lignes (5190 respecto, 5545 solemnidad). J'y ai vu el = 211,
  de = 195, se = 372, me = 307, a = 150, et j'en ai tiré l'hypothèse H : nombre = numéro de la table de 1886 + une constante, 961 pour San Luis Potosí, 1706 pour
  Guerrero. H est donc née des feuilles elles-mêmes. Les autres lignes de la table n'ont pas été regardées, sauf la colonne « plain » sans ses nombres.
- Nombres de San Luis déjà rapprochés à la main : 1156, 1172, 1268, 1333, 1395. Nombres de Guerrero : 1856, 1901, 1917. Ils sont « déjà vus ».

## Copies
Deux copistes séparés, sans clé, sans notice, sans les nombres déjà lus ; un arbitre aux mêmes conditions tranche sur l'image. Copies et arbitrage hachés avant la mesure.
Les gloses de 2790 et 3887 sont sur les feuilles : la copie n'est pas aveugle aux mots. Aucun nombre corrigé d'après le sens. « ? » = douteux, compté.
Les nombres d'un ou deux chiffres suivis de $ ou de c (pesos, centavos) sont des « marques » : copiés, jamais comptés comme groupes.

## Rôle des feuilles
- 2790 : amorce de San Luis. 4976 et 5087 : tenus à l'écart (T2) ; pour T1 seule leur 2e moitié est réservée (moitié des groupes, arrondi supérieur à l'amorce).
- 3887 : autre gouvernorat. Jamais mêlé à la table de San Luis. Contrôle : même nombre brut dans les deux gouvernorats, même mot ou non. Pour T2 : 12 premiers groupes
  = amorce de Guerrero, le reste tenu à l'écart.

## T1 (test demandé)
Table nombre -> mot tirée des paires hors réserve (2790 + premières moitiés de 4976 et 5087), appliquée à la réserve. S = groupes justes / groupes évaluables (nombre présent dans
la table). Atteint si S >= 0,85 et S >= meilleur de 200 tables mélangées + 0,30. Strict = justes / tous les groupes de la réserve.
Sans pouvoir si moins de 10 groupes évaluables : on le dit, et on ne conclut rien, ni réussite ni échec. C'est le résultat attendu.

## T2 (table extérieure, décalée)
Table : KEY_FROZEN.tsv de main, telle quelle, lignes syl, word, plural, state_special. Aucune valeur ajoutée.
1. Décalage de San Luis = l'entier de 0 à 9999 qui donne le plus de groupes justes sur 2790 seul (égalité : le plus petit). Idem pour Guerrero sur ses 12 premiers groupes.
2. Score d'une suite de groupes entre deux passages en clair : plus grand nombre de groupes dont la valeur se retrouve, dans l'ordre et sans chevauchement, dans les lettres du
   clair (clear_runs.txt, sans accents ni espaces ; formes admises fixées dans ce fichier). Même liberté pour les témoins.
3. S = justes / groupes évaluables (nombre - décalage présent dans la table). DÉCISIF : 4976 + 5087. Atteint si S >= 0,85 et S >= meilleur témoin + 0,30.
   200 témoins (graine 19101124) : valeurs mélangées à l'intérieur de chaque sorte (syl, word...), et chaque témoin cherche son propre meilleur décalage sur 2790.
   Sans pouvoir si moins de 10 groupes évaluables.
4. À côté, toujours donnés : strict (tous les groupes) ; S sans les nombres « déjà vus » ; reste de 3887, mêmes règles ; décalage trouvé contre celui de H.
5. Marques : numéro de la marque cherché SANS décalage dans les lignes conj. Attendus fixés : 25c = 1sg_fut_ind ; 43$ = 3sg_pres_subj ; 3$ = 3sg_pres_ind ; 49$ = 3sg_fut_ind.
   Observation, pas un test. Les autres marques sont rapportées sans attente.

Une seule mesure. Un échec est publié tel quel. Après la mesure : table des paires (nombre -> mot, occurrences, folio), conflits signalés jamais corrigés, aucun trou rempli par
formule : une valeur venue de la table de 1886 décalée est toujours dite telle, à part. Lectures de modèles Claude, sans relecture humaine. Clairs donnés : pas des lectures.
