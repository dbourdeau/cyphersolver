# Critère, écrit avant tout calcul (28/12/2026)
Déclaration : les images, le clair et le chiffré ont été lus et l'alignement entrevu à l'œil avant ce texte ; aucun score n'a été calculé, aucune clé existante appliquée.
Matériel : lignes 01 à 20 (jusqu'à =987) appariées au clair ; lignes 20 (fin) à 26 sans clair en regard, hors mesure.
1. Alignement mot à mot dans pairs.tsv (segments : groupes consécutifs = un mot ou un membre de phrase), figé par SHA-256 avant la mesure.
2. Moitié des segments tirée au hasard (graine 4430) = portion tenue à l'écart ; la clé vient seulement de l'autre moitié.
3. Mesure A (PRINCIPALE) : portion tenue à l'écart entière, un groupe sans valeur compte zéro. Accord par caractères = 1 - distance d'édition / longueur du clair (minuscules, lettres seules, y=ij, z=s), borné à 0.
   Réussite : A >= 0,85 ET A >= meilleur de 200 témoins (valeurs de la clé permutées entre groupes, graine 4430) + 0,30.
4. Mesure B (secondaire, ne remplace pas A) : même calcul sur les seuls segments tenus à l'écart dont tous les groupes ont une valeur dans la clé ; donner l'effectif.
5. Mesure C (structure, secondaire) : dans chaque série de mots, part des paires de nombres rangées dans l'ordre alphabétique des valeurs ; 200 témoins permutés.
6. Clés existantes : même accord A, sur les segments, en essayant les correspondances de marques permises ; même seuil.
Ce fichier ne change plus.
