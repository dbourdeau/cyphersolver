# 4e avenant au protocole udlap-slp (31/12/2026), écrit et haché AVANT l'ouverture du scan 1966

Rien ne change dans #5680 (T2 « non atteint ») ni dans #5705 (2877 : critère atteint). Pièce : UDLAP 1966, 20/06/1910, gouverneur de San Luis Potosí (Espinosa y Cuevas) vers Chousal.

## Ce que je sais avant d'ouvrir
- La table, les README et résultats de #5680 et #5705.
- De 1966 : « environ 14 groupes », gloses non vérifiées (relevé d'un autre fil), et un EXTRAIT de la notice, transmis par un autre fil : « Recibo listas... mi carta fecha 17 ».
  Les points de suspension cachent un passage de longueur inconnue. La notice entière n'est pas sur le disque et le réseau n'est pas permis ici. Aucun nombre de la feuille ne m'est connu.

## 2790 n'est pas pris comme second test
La constante 961 a été choisie sur 2790 (#5680) et les marches +960 et +951 trouvées après coup sur 2790, 4976 et 5087. La table contient donc 2790 : l'y mesurer serait circulaire. La feuille n'est pas ouverte.

## Table figée
`table_slp.tsv`, 777 lignes, SHA c329d34d..., sans aucune retouche, ni avant ni après.

## Mesure, une seule exécution
Ordre : copies hachées ; `recouvrement` ; `pouvoir` (témoins seuls) ; `mesure`, une fois. 200 tables aux valeurs mélangées à l'intérieur de chaque sorte, graine 19100620.
Critère habituel : S >= 0,85 ET S >= meilleur témoin + 0,30, sur au moins 12 groupes ayant une valeur.
**Le verdict est exclu d'avance : « pas de verdict », quel que soit le nombre**, car le clair est un extrait à trou : un groupe juste tombé dans le trou serait compté faux, et le retirer cacherait une erreur.
Sont donnés : groupes ayant une valeur ; groupes retrouvés dans l'extrait, dans l'ordre et sans chevauchement ; même compte pour les témoins. Clair fixé et haché ici (`clear_runs.txt`).
Formes admises : celles de l'avenant 3 (infinitif, singulier). Les mots de l'extrait que la feuille donne en clair sont retirés par le script.

## À côté, sans verdict
- Lecture par la table du passage caché : donnée comme lecture de la table, non vérifiée par la notice.
- Gloses, s'il y en a : comparées groupe par groupe à la table (même mot, autre forme, autre mot). Description.
- Les 17 valeurs exploratoires de #5705 (`new_values_5705.tsv`) : appliquées à part, jamais versées dans la table.
- Valeurs nouvelles (nombre sans valeur, mot donné par la glose ou l'extrait) : liste à part, exploratoire.

## Copies
Deux copistes séparés, sans clé, table, notice ni mots attendus, sur la feuille entière : nombres, mots en clair, gloses. Un arbitre neuf regarde l'image aux endroits où ils diffèrent ou doutent,
sans voir les copies. S'il y a des gloses, elles sont visibles : la copie n'est alors pas aveugle aux mots. Aucun nombre corrigé par le sens.
« ? » = douteux mais compté ; chiffre illisible = « x », jamais compté comme ayant une valeur ; nombres d'un ou deux chiffres = marques, copiées, jamais comptées.

Résultat donné tel quel, même s'il est mauvais. Lectures de modèles Claude, sans relecture humaine.
