# PREREG — exercices 3, 4, 5, 8 (écrit le 2026-11-29 avant tout décodage de EX3, EX4, EX5 ; EX8 déjà décodé en partie le 28/11)

## Conventions communes (lues pp. 19-26, 37-40)
- Alphabet à deux chiffres (bifide) : 25 lettres A…Z sans W, ordre A B C … V X Y Z ; nombres 11…55 (chiffres 1-5) dans l'ordre 11,12,…,15,21,…
- Alphabet à trois chiffres (trifide) : 27 signes + A … Z W ; nombres 111…333.
- Décimation des LETTRES : on compte 1 sur la lettre de départ ; la lettre retirée reçoit le nombre suivant (11, 12, … ou 111, 112, …).
- Décimation des NOMBRES : on compte 1 sur le nombre de départ ; le nombre retiré va à la lettre suivante dans l'ordre naturel (A, B, … pour le bifide ; +, A, B, … pour le trifide).
- Déchiffrement d'un tour : chiffres des m lettres du bloc écrits à la suite, coupés en k tranches de m (k = 2 ou 3), lus en colonnes. Deux tours : on défait d'abord le second.

## EX3, EX4, EX5 : déchiffrement à clé donnée
- EX3 : décimation alternée par 2 puis 5 (2, 5, 2, 5, …) des lettres, départ Q compté 1 ; blocs 5, 4 alternés.
- EX4 : décimation des nombres par 3, départ 31 ; blocs de 11.
- EX5 : alphabet de EX4 ; tours 5 puis 5.
Une seule exécution. Critère : français lisible, ≥ 95 % des mots lus. Si EX4/EX5 échouent, variante unique déclarée d'avance : décimation des nombres avec attribution inverse (la lettre de rang r reçoit le r-ième nombre RESTANT… non) → variante retenue : « le nombre retiré au rang r reçoit la r-ième lettre » est déjà la règle ; seule variante : départ compté 0 (on commence à compter sur le nombre qui SUIT 31).

## EX8 : clé donnée mais lecture partielle (« Ce que nous réserve » puis illisible)
Hypothèses testées dans cet ordre, chacune une fois :
H1. La convention de décimation des nombres validée sur EX4/EX5 (si elle diffère de celle du 28/11), appliquée à EX8.
H2. Ordre des tours inversé (défaire 8 puis 10).
H3. Départ compté 0 (variante ci-dessus).
H4. Une coquille d'impression unique (substitution d'un signe ou inversion de deux voisins) dans EX8, avec la clé imprimée.
H5. Coquille dans la clé imprimée : base de décimation 2-9 ou départ quelconque, groupements 1-20 (recherche) ; retenu seulement si le texte entier se lit.
Critère : texte entier lisible en français, ≥ 95 % des mots par le sens ; toute correction (H4/H5) déclarée et comptée. Si plusieurs solutions lisibles : la plus simple (H1 > H2 > H3 > H4 > H5).
