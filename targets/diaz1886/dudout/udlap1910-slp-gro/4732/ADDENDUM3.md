# 3e avenant au protocole udlap-slp (31/12/2026), écrit et haché AVANT l'ouverture des scans 4732, 4968, 2877, 2878 et 2044, et avant la lecture des notices de 2877 et 2044

Rien ne change dans #5680 : son test T2 reste « non atteint ». Ceci est un test nouveau, sur des feuilles neuves, d'une table qui n'est plus modifiée.

## Ce que je sais avant d'ouvrir (à dire dans le livrable)
- La table, les README de #5680 et des deux passes suivantes. Les marches (+961, +960, +951) ont été trouvées après coup sur 2790, 4976 et 5087.
- 4732 (21/11/1910, gouverneur vers Díaz) : environ 19 groupes et des gloses. Clair du catalogue, transmis par un autre fil : « Juzgo urgente mandar fuerza Huaxteca
  pues ya se inicia movimiento aquellos rumbos. »
- 4968 (24/11/1910, en clair, « Respuesta » = texte de 4976). Un autre fil y lit « como se pueda, creo que lo conoce Ud. mejor que yo ». La notice aurait « proceda ».
- 2877 (09/08/1910, Díaz vers le gouverneur, 131 mots, environ cent groupes glosés, 2e feuillet = scan 2878) et 2044 (23/06/1910, une dizaine de groupes glosés).
  Leurs notices sont sur le disque, je ne les ai pas lues. Aucun nombre de ces feuilles ne m'est connu.

## Table figée
`table_slp.tsv` (777 lignes, faite par `table.py`) : numéros de la table de 1886 (KEY_FROZEN.tsv, puis valeurs ultérieures pour les numéros absents) + 961 jusqu'à 1334,
+ 960 de 1341 à 4722, + 951 à partir de 5407, comme dans le README de #5680. S'y ajoutent les 3 paires de 1910 sans numéro en 1886 (2365, 5190, 7065).
Entre ces bandes, aucune autre valeur. Au-delà de 7106 et au-dessous de 1156, les constantes sont prolongées : c'est une extrapolation, fixée ici.
La relecture HD de 2790 et 3887 (commit 6d9b5303d8b) n'a changé aucun nombre : la table est la même avant et après. Aucune retouche après la mesure.

## Mesure unique, décisive sur 2877 seul (ses deux feuillets ensemble)
S = groupes justes / groupes évaluables (nombre présent dans la table). Juste = la valeur se retrouve dans le clair de la notice, dans l'ordre et sans chevauchement (algorithme de #5680).
Témoins : 200 tables aux valeurs mélangées à l'intérieur de chaque sorte, graine 19101121, même algorithme.
Atteint si S >= 0,85 ET S >= meilleur témoin + 0,30. Sinon non atteint. Pas de verdict si moins de 12 groupes évaluables, ou si meilleur témoin + 0,30 > 1.
Ordre obligé : copies hachées ; `recouvrement` (nombre de groupes évaluables de chaque pièce) ; `pouvoir` (témoins seuls) ; seulement ensuite `mesure`, une fois.
4732 et 2044 passent dans la même exécution comme contrôles, sans verdict, quel que soit leur nombre. À côté : strict ; score des nombres déjà vus dans les paires de 1910 et
des nombres jamais vus en 1910 (ce second score est celui qui éprouve vraiment les marches).

## Appariement des feuilles et de la notice (clear_runs.txt)
Les passages que la feuille donne EN CLAIR servent de repères : entre deux repères successifs, une suite de groupes répond à la suite de mots de la notice comprise entre les mêmes
repères. Le 2e feuillet continue le premier ; une suite coupée par le changement de feuillet est une seule suite. Les gloses ne servent pas à placer, sauf si un repère manque dans la
notice : c'est alors dit. Un groupe sans passage correspondant dans la notice reste compté (faux s'il a une valeur) ; il n'est pas retiré. Un passage de la notice absent des feuilles est écarté.
Clair pris dans la notice seule, préparé et haché avant `pouvoir`, sans regarder la table. Formes admises, pour TOUS les mots du texte chiffré et non pour ceux qui aident :
infinitif d'un verbe conjugué (avec pronom enclitique : aussi le verbe seul), singulier d'un pluriel, masculin singulier d'un adjectif, usted|ud, señor|sr, huaxteca|huasteca,
abréviations développées. La même liberté vaut pour les témoins.

## Copies
Deux copistes séparés, sans clé, sans notice, sans table, sans savoir ce qui est attendu : feuilles entières, nombres, mots en clair, gloses groupe par groupe. Un arbitre neuf regarde
l'image aux endroits où ils diffèrent ou doutent, avant de voir les copies. Les gloses sont sur les feuilles : la copie n'est pas aveugle aux mots. Aucun nombre corrigé par le sens.
« ? » = douteux mais compté ; chiffre illisible = « x », compté dans strict seulement ; nombres d'un ou deux chiffres = marques, copiées, jamais comptées.
Deuxième source : les gloses, comparées à la notice et à la table ; toute différence est notée. Description, pas un test.
Valeurs nouvelles (groupes glosés sans valeur dans la table) : liste à part, dite exploratoire, jamais versée dans la table.

## 4968
Copie du texte par un copiste et l'arbitre, sans leur dire les mots en cause. « creo » et « conoce » lus par les deux : la correction de #5680 est confirmée par une minute du temps.
Un seul des deux, ou un doute : appuyée, pas confirmée. « creer » ou « conmueve » lus : contredite.

Résultat donné tel quel, même s'il est mauvais. Lectures de modèles Claude, sans relecture humaine.
