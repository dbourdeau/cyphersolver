# Protocole, fixé le 25/12/2026 avant tout calcul (catalogue 12209)

Question : la table des gloses d'époque de Nieupoort (Nationaal Archief 3.01.17, inv. 1663 vue 6 et inv. 1664 vues 5-32,
31 décembre 1655 - 3 mars 1656) est-elle celle des trois lettres de 1655 imprimées sans lecture (12209) ?

Ce que l'auteur avait déjà vu avant ce protocole (à dire dans toute publication) :
- les nombres de 12209 (messages.json du dépôt) ;
- à l'oeil, quatre valeurs (18=e, 54=n, 43=i, 42=n) placées sur la suite de la p. 134, qui suggèrent « Beverningk » ;
- en relisant les gloses, une application mentale partielle à la p. 141 (« credentiael », « minister », « Slezer »).
Le test n'est donc pas aveugle pour l'auteur. La clé, elle, est dérivée par programme de la copie A, figée (copies.sha256,
02:14) avant que cette copie serve à un calcul.

1. Clé : `derive.py` aligne chaque suite glosée de copy_A.tsv dont la glose a autant de lettres que la suite a de nombres
   (ij compté comme un signe, j = i). Un nombre marqué ? ne donne pas de valeur. Valeur majoritaire si désaccord.
2. Contrôle interne : chaque suite glosée est lue avec la clé tirée des AUTRES suites. Accord = lettres justes / lettres
   prévues ; couverture à part. Témoins : 1 000 clés aux valeurs mélangées.
3. Mesure principale, une seule fois : lettres d'octobre et de novembre 1655 (p. 134, 141-142). Score = moyenne des
   log-probabilités de trigrammes néerlandais (lang/lexicons/nl.json.gz du dépôt, mots pondérés par log(1+n), limites de
   mots exclues) sur toutes les fenêtres de 3 lettres connues. Témoins : 10 000 clés aux valeurs mélangées entre les
   nombres de la clé (graine 12209). Compatible si le score dépasse 99,9 % des témoins.
4. Mesure secondaire, séparée : lettre du 2 avril 1655 (p. 36), même calcul, même seuil. Elle peut suivre une autre table.
5. Le bloc imprimé 8913150 n'entre dans aucune mesure. Les nombres au-dessus de 100 non plus.
6. Lecteur aveugle : un second agent reçoit, pour chaque passage, le clair imprimé autour et le déchiffrement à trous de la
   clé dérivée, mêlé à trois déchiffrements de clés mélangées, dans un ordre tiré au sort ; il dit lequel est du
   néerlandais et complète les trous. Il ne voit ni clé, ni gloses, ni lecture de l'auteur.
Un échec est publié comme tel ; la clé est publiée dans tous les cas.
