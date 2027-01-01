# Avenant HD au protocole udlap-slp (31/12/2026), écrit et haché AVANT l'ouverture des scans HD

Le protocole, le critère et les résultats de la PR #5680 ne changent pas : T2 reste « non atteint », quoi que donnent ces scans.
Scans HD fournis : 2790 et 3887. Je ne les ai pas ouverts. 5085 et 3944 ne servent pas ici et ne sont pas ouverts.

## Ce que ces images peuvent trancher
| point | lecture de #5680 | autre lecture | ce que la table de 1886 décalée ferait attendre (connu d'avance, donc biais possible de ma part) |
|---|---|---|---|
| 2790, ligne « y ... 25 cs » | 4559? | 4659 | 4559 = luego |
| 2790, fin de « no solo en » | 115. | 113. | 1158 = do (esta-do) ; 1156 = de |
| 3887, fin de la ligne 3 des nombres | 2157? | 2137 | 2157 = z |
| 3887, marque après 7578 | 49$ | - | 49 = conditionnel (tendría) ; le scan dit seulement si le nombre et la glose (tendrá, tendré, tendría) sont bien ceux-là |
| 2790, gloses sous 1373, 1375, 3428 | v ; ve ou va ; esta | - | v, ve, esta |
| 2790, bas de la feuille | coupé | - | suite du texte ou signature |
La notice de 4976 (« creer », « conmueve ») NE PEUT PAS être tranchée : pas de scan HD de 4976, et la feuille n'a pas de glose. L'hypothèse reste une hypothèse.

## Copies
Deux copistes neufs, sans les copies de #5680, sans clé, sans notice, sans savoir quels passages sont douteux. Ils copient les deux feuilles en entier, nombres et gloses.
Un arbitre neuf ne voit que les écarts entre eux et les passages du tableau, posés comme questions ouvertes, sans les lectures attendues. Il regarde l'image avant les copies.
Un doute gardé par l'arbitre reste un doute. Un nombre où A et B s'accordent contre #5680 est aussi soumis à l'arbitre. Copies et arbitrage hachés avant la mesure.

## Mesure, une seule fois
1. `mesure.py` de #5680, inchangé, avec 2790 et 3887 relus en HD, et 4976 et 5087 tels que gelés. Un groupe à chiffre illisible reste hors de l'entrée.
   Les groupes tenus à l'écart de T2 (4976, 5087) ne changent pas : seuls peuvent bouger la constante trouvée sur 2790 et les chiffres de 3887.
2. `steps.py` de #5680, inchangé, avec `pairs_hd.tsv` = paires gelées où l'on remplace les nombres relus. Un mot ne change que si les deux copistes lisent la même glose et qu'elle
   s'accorde avec le texte de la notice, lettre pour lettre. Le groupe 115. entre si son dernier chiffre est lu, avec sa glose comme mot.
Résultats donnés à côté de ceux de #5680, même s'ils baissent. Rien n'est ajouté au critère. Lectures de modèles Claude, sans relecture humaine.
