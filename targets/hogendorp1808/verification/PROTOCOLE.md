# Protocole : code de la légation de Hollande à Munich, 1807-1809 (NA 2.01.08 inv. 271)
Écrit le 25/12/2026 avant toute copie des nombres par programme ou par agent, avant tout alignement et tout décodage.

## Déjà connu du coordinateur
- Il a regardé toutes les images (chiffres et clairs des huit sœurs, cibles n° 5 et n° 38) à taille réduite. Il n'a aligné aucun nombre avec aucun mot. L'issue #3636 de Team CIARA donne deux valeurs (59 = votre, 59' = Munich), vues avant ce texte.
- Vues 216-218 : la « Traduction » rend la lettre n° 39 du 1er septembre 1808 (écrite en clair). Ce n'est pas le n° 38.
- Les huit déchiffrements du ministère sont en français, ceux de 1809 compris.

## Pièces
- Construction : P.S. du 29/10/1807, n° 64, 67, 70, 71, 73, 75 (1809).
- Tenue à l'écart : n° 9 du 6 mars 1808. Raison : seule pièce de 1808, la plus proche du n° 38, écrite par la même main de chancellerie, et assez longue. Son chiffre et son clair ne servent ni à construire ni à corriger la table mesurée.
- Cibles : n° 5 et n° 38. Pendant la construction, on ne les consulte pas ; elles sont ouvertes après la mesure.

## Copies
- Chiffre : deux copistes (A, B) qui ne voient ni les clairs, ni l'autre copie. Clairs : deux autres copistes (C, D) qui ne voient pas les nombres. Désaccords tranchés sur l'image par le coordinateur, notés dans arbitrages ; ceux du n° 9 sont tranchés AVANT la construction de la table. Tout est haché avant la mesure.

## Table
- Alignement monotone nombre -> suite de lettres du clair, pièce par pièce. Un nombre avec trait et le même sans trait sont deux entrées. Grades : A = même valeur dans au moins deux endroits indépendants ; B = une seule fois, bornes fixées par des voisins A ou par l'ordre du code ; C = proposition.
- La table mesurée contient A et B seulement. Elle est figée par empreinte et horodatée (RFC 3161, seule l'empreinte sort) avant la mesure.

## Mesure (une seule fois, sur le n° 9)
- Le clair du n° 9 est réduit aux lettres a-z (sans accents, j=i, v=u). La suite des nombres du n° 9 (arbitrée, passage barré exclu) est posée dessus par programmation dynamique : un nombre connu consomme exactement sa valeur (gain = nombre de lettres) ou est déclaré faux (gain 0, consomme 0 à 14 lettres) ; un nombre inconnu consomme 0 à 14 lettres, gain 0. Tout le clair doit être couvert ; les nombres du début et de la fin peuvent être vides sans limite.
- Accord = lettres gagnées / lettres de toutes les valeurs connues présentes (les valeurs « nul » et « ponctuation » ne comptent pas).
- Témoins : 1 000 tables où les valeurs sont redistribuées au hasard entre les entrées (graine 20261225) ; second jeu de 1 000 où l'échange ne se fait qu'entre valeurs de même longueur.
- Réussite : accord >= 0,85 ET accord >= meilleur témoin des deux jeux + 0,30, avec au moins 40 nombres connus dans la pièce. Sinon échec, dit en tête.
- Dits sans critère : part des nombres et des lettres du n° 9 couverts par la table.

## Après la mesure
- La table de lecture = table mesurée + valeurs tirées du n° 9 (marquées N09, non mesurées). Elle est figée, puis appliquée aux deux cibles.
- Valeurs proposées par l'ordre alphabétique des blocs et le sens : fichier à part, grade D, jamais mêlées à la table mesurée.
- Lecture des cibles : mot sûr = tous ses nombres ont une valeur A/B/N09 et le sens convient ; probable = une valeur D ou une correction d'un chiffre ; ouvert = le reste. Un taux inférieur à 95 % est annoncé « lecture partielle ».
- Second essai sur une pièce déjà mesurée : interdit.

## Limites
Copistes et coordinateur sont des agents Claude ; aucune personne n'a vérifié.
