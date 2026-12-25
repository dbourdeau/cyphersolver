# Protocole, Limantour 1900 (CEHM CDLIV.2a)
Écrit le 23/12/2026 09:55:53 CET.

## Déjà vu avant ce protocole (à dire dans tout rapport)
- Images 15112, 15984 et 17420 (tamis v10), et toutes les fiches CEHM avec leurs « posible significado ».
- L'appariement 17420 = clair de la réponse citée par la fiche 15709 a été remarqué et vérifié de tête sur les 24 premiers groupes. 17420 n'est donc pas un test.
- Aucune image de 15709, 15989, 15993, 15106, 15125, 15119, 15123 n'a été ouverte par l'auteur du protocole.

## Lots
- G : clé tirée de 17420 (clair de la fiche ou de la pièce 15709). Test unique : le chiffre de 15709, dont le clair est connu par la fiche.
- P (« clave Pineda ») : clé tirée des pièces à clair (15984-15988, 15991, 15992, 15995). Tenues à l'écart : 15989 et 15993. 1910.23.306 (à Pineda) : essai supplémentaire, rapporté à part.
- Z (Zúñiga) : clé tirée des pièces à clair ou à gloses. Tenues à l'écart : les pièces sans clair, prévues 15106 et 15125, plus les passages sans glose de 15119 et 15123.
- P et Z : on teste d'abord si les deux clés sont une seule table (valeurs communes concordantes), sans fusionner avant.

## Copies
- Deux copies indépendantes du chiffre et du clair (la seconde par un agent qui ne voit ni la première, ni la clé, ni une lecture). Désaccords revus sur l'image. Passage non lu : [...].
- Transcriptions et clé gelées (SHA-256) avant l'application aux pièces tenues à l'écart.

## Mesures
1. Pièce à clair connu (15709) : part des groupes couverts qui donnent la lettre attendue, alignement global ; réussite si >= 0,85 et >= meilleur témoin + 0,30, contre 2 000 clés aux valeurs mélangées.
2. Lots P et Z, pièces à clair : une pièce retirée à la fois, clé refaite sans elle ; part des groupes couverts dont la valeur concorde ; mêmes témoins (2 000 mélanges).
3. Pièces tenues à l'écart sans clair : score trigramme espagnol moyen de la suite décodée (groupes hors clé = coupure), contre 2 000 clés aux valeurs mélangées ; réussite si au-dessus de tous les témoins. Une seule application.
4. Compte strict en mots : sûr = tous les groupes dans la clé gelée ; probable = trou ; « lu » seulement à >= 95 % de mots sûrs ET seconde lecture aveugle concordante. Sinon « lu en partie » ou « décodé, non lu ».
Échec ou texte trop court : le dire, sans nouvel essai sur la même portion.
