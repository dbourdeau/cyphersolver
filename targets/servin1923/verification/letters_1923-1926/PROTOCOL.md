# Protocole, table E de servin1923 sur les lettres DCXXI de 1923-1926 (CEHM)
Écrit le 2026-12-23 19:08:13 CET, avant toute copie complète et tout essai de la table par script.

## Déjà vu
Pages 1 des 31 lettres en vignettes ; la note de recherche donne quelques fragments déjà essayés à l'écran (9.915.1, 11.1080.1, 11.1062.1, 12.1182.1, 13.1278.2, 9.875.2, 12.1151.2). Les vignettes montrent une partie des clairs d'époque. Le test mesure la table, il n'est pas aveugle au sens strict.

## Clé
targets/servin1923/key.tsv, table E, telle quelle (cle_E_depot.tsv). Aucune valeur ajoutée avant le test. Pas de clé nouvelle : le résultat complète le dossier servin1923.

## Copies
Deux copies des groupes par des agents qui n'ont ni la clé ni les notes. Une copie des clairs d'époque par un troisième agent qui n'a pas la clé et ne copie pas les groupes. Copie A = copie de travail ; désaccords revus sur l'image.

## Test (21 lettres avec clair d'époque)
8.807.1 9.877.1 9.911.1 9.918.1 10.933.1 10.947.2 10.966.2 10.970.2 10.976.2 11.1069.2 11.1090.1 11.1102.2 11.1108.2 12.1172.1 12.1175.2 12.1182.2 12.1185.2 12.1187.2 12.1206.2 12.1212.2 13.1278.1
- Mesure : parmi les mots du clair d'époque de 5 lettres ou plus (sans accents, minuscules, mots illisibles exclus), part de ceux qui se trouvent, lettre pour lettre, dans la suite décodée de la même lettre (groupes mis bout à bout, sans les mots en clair).
- Témoins : 2 000 tables aux valeurs mélangées (graine 1923).
- Réussite : part globale >= 0,60 et >= meilleur témoin + 0,30. Une mesure. Le seuil est bas parce que les clairs reprennent aussi des mots écrits en clair ou les abrègent.

## Lettres sans clair
8.825.1 9.875.2 9.915.1 10.980.1 11.1062.1 11.1064.1 11.1080.1 12.1151.2 12.1182.1 13.1278.2 ; lues seulement si le test passe.
- Témoin par lettre : score moyen de trigrammes espagnols du décodé contre 1 000 tables mélangées ; la lettre doit les battre toutes.
- Compte en mots chiffrés : propre = le mot sort de la table sans rien suppléer. Trou = valeur absente, tirée du contexte ou lettre suppléée. « Lu » à 95 % et plus, avec deux copies ; entre les deux « lu en partie » ; témoin manqué = « décodé, non lu ».
- Une valeur nouvelle (98, 99, 52, 95, etc.) ne compte pas comme propre, sauf si un clair d'époque la donne ; elle est alors notée avec sa source.
