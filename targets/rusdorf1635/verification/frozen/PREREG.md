# Protocole Clm 10424 (Rusdorf, 1635-1636), écrit le 2026-12-23 20:00:51 +0100
Écrit et haché avant l'ouverture des vues v0508 à v0518 par l'auteur de la clé. Score inconnu.

## État
- Clé tirée de la lecture directe des vues v0445-v0507 par un seul lecteur (transcription-travail.txt, non aveugle).
- cle-lettres.tsv : 78 nombres de 20 à 97, en blocs de nombres consécutifs, 1 à 19 = nuls ; « bloc » = valeur seulement déduite.
- cle-codes.tsv : valeurs proposées par le sens et l'ordre alphabétique. Ce n'est pas une clé d'époque.

## Passage tenu à l'écart
v0508-v0518, choisi sur les numéros de vue (HOLDOUT.md, haché). Copié par un agent qui ne reçoit ni la clé ni notre lecture.

## Test 1 : lettres
- Entrée : toutes les séries de nombres inférieurs à 100 de la copie aveugle. Clé gelée appliquée sans retouche.
- Score : log10 moyen par lettre, modèle à 4 lettres sans espaces, corpus français puis latin déjà utilisés pour rusdorf-clm10421 (tests.py) réunis.
- Témoins A : 5 000 permutations des valeurs entre nombres. Témoins B : 5 000 permutations des lettres entre blocs. Graine 20261223.
- Réussi si au plus 5 témoins sur 5 000 atteignent le score, dans A et dans B. Moins de 40 lettres : non concluant.

## Test 2 : codes
- Un autre agent reçoit le texte de la copie, lettres déchiffrées, chaque code remplacé par une étiquette sans rapport avec sa valeur. On ne lui dit ni les nombres, ni l'ordre alphabétique. Il propose un mot français par étiquette, avec une confiance (haute, moyenne, basse).
- 2a : corrélation de rang (Spearman) entre le nombre et l'ordre alphabétique du mot proposé, confiances haute et moyenne ; 5 000 permutations ; réussi si au plus 5 permutations l'atteignent.
- 2b : pour les codes déjà dans cle-codes.tsv, part de mots identiques (même lemme ou même personne), comparée à la moyenne quand on mélange les valeurs de la clé. Descriptif, sans seuil. La comparaison est jugée par l'auteur de la clé : non aveugle.

## Comptes
« Lu » n'est pas employé sans seconde lecture aveugle. Les codes « P » comptent comme trous.
