# Amendement 1, écrit le 23/12/2026 18:57:42 UTC, avant toute ouverture de v026 et v028, aucun score calculé sur elles
Constat sur la construction : (i) la glose est écrite par mot entier au-dessus d'une suite de nombres, pas lettre à lettre ; (ii) la clé publique juel1647 (cyphersolver e90beef2b, key_frozen.tsv, 1647-48) donne « indfal » pour 62.46.61.41.43.38.48 (v008) : même chiffre probable.
Remplace les points 4 et 5 :
- Unité = suite de nombres avec sa glose entière lisible. Suite écartée si la glose contient [...] ou si un nombre porte « ? » (nombre de suites écartées donné).
- Décodage : lettres de la clé, nuls supprimés, nombre inconnu = « # ». Normalisation du protocole (u=v=w, i=j=y, c=k, æ=ä=e, ø=ö=o, å=aa=a, doubles réduites, espaces et ponctuation ôtés).
- Taux = 1 - somme(distance d'édition) / somme(max(longueurs)), sur toutes les suites de lettres de v026+v028.
- Codes de mots (nombres > 64) à part : juste si même mot ; pas dans le taux.
- Témoins : 5000 permutations des valeurs de lettres entre les nombres 11-61 de la clé (nuls fixes), graine 1645.
- Minimum : 60 nombres-lettres, sinon non concluant. Seuils du point 6 inchangés.
Deux mesures annoncées, une fois chacune :
 M1 (principale) : clé juel1647 publique, SANS changement (11, 12, 13 inconnus).
 M2 : clé 1645 gelée, tirée des seules pages de construction.
La mesure porte sur la copie A. La copie B, si elle diffère, donne une mesure de sensibilité, dite comme telle.
