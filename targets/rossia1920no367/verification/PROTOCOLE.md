# Protocole 12227 (dépêche 367 à Litvinov, 20/02/1920), figé avant tout calcul sur le chiffre

Date : 24/12/2026. Rédigé après les seuls réglages sur 6608 et 9497 (ordres publiés) et sur le texte artificiel synA26. Aucun calcul n'a encore été fait sur 367.

## Données (SHA-256)
- Chiffre : transcription wbh_x1 (cyphersolver origin/main 564616ffe56e09749f6bd641af9b6fca0e30b4ce, research/hunt_2026-12-23/wbh_x1/transcriptions.py, clé '367'). Nettoyage : la 6e lettre des six groupes de 6 lettres est retirée ; les '.' restent des jokers. Résultat : 910 lettres, ce que l'indicateur 22910 annonce (clé 22 et 910 cases, lecture de 43975 et 9986 dans #3351). ct367.txt 863e14c090db748e537a5db89aa9f392c00535596ad9fda5a9ea98e3396265d3
- Modèle de langue : russe en lettres latines selon la translittération ROSSIA (ь = g, ч = c, ш = sh, я = ia, x pour la ponctuation). Corpus locaux translittérés : Iskra, Soloviev, corpus télégraphique de Lwów 1922, sans aucune dépêche ROSSIA ni Chicherin. 20 000 lettres de Lwów sont tenues à l'écart pour les textes artificiels. rulat.bin f6ec0c317ee673d426f3484954b7eb73d1ba5a3105a89fcba1b56ca7a50d351f
- Programme : tr.c 5b3cbcdb894ad1b2660c68a54c87aefa81befaec8aebf6d246406a991b70a109 (recuit, 4-grammes, grille irrégulière, joker, départ glouton par affinité de colonnes si la grille est complète, rotation des colonnes)

## Recherche (identique pour les contrôles, la cible et les témoins)
Largeurs 21 à 29. Pour chaque largeur, 4 processus (graines 1 à 4), chacun 25 départs × 2 000 000 pas, T0 = 0,02. Au plus 4 cœurs. Score : moyenne des log-probabilités des 4-grammes valides.

## Contrôles positifs (AVANT la cible ; arrêt net si un seul échoue)
6608 (W = 25, 600 l.), 9497 (W = 29, 667 l.), synA26 (W = 26, 910 l.), synB24 (W = 24, grille irrégulière, 910 l.). Les deux textes artificiels sont abîmés comme 367 (6 lettres insérées, 8 perdues, 4 % de lettres fausses), puis nettoyés de la même façon. Réussite : la meilleure largeur est la vraie, et au moins 90 % des lettres du clair restitué sont identiques au clair attendu (ordre publié pour 6608 et 9497, clair source pour les textes artificiels).

## Témoins
Lettres de 367 mélangées (graines 1000 à 1007). Mélanges 0 à 3 à chaque largeur de 21 à 29 ; mélanges 4 à 7 en plus à W = 26. Même budget que la cible.

## Décision
« Lu » (ordre retrouvé) si les trois conditions tiennent :
1. Le meilleur score de 367 dépasse de plus de 0,30 le maximum de tous les témoins.
2. Le clair montre des mots russes sur au moins trois lignes de suite.
3. Mesure sur portion tenue à l'écart : l'ordre est recherché sur les lignes 1 à 25 seules (25 premières lettres de chaque bloc, à la largeur retenue), puis il est appliqué aux lignes 26 à 35. Sur ces lignes, il doit battre les 200 ordres tirés au hasard (graine 7) et les 200 chiffres mélangés sous le même ordre (graine 8).

Sinon : « non lu ». La conclusion est rapportée telle quelle, sans ajustement après coup.
