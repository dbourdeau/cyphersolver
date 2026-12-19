# PROTOCOLE-B swet1921-ext2 (lot B : indicateur absent de la banque) — 18/12/2026, haché AVANT les témoins

Écrit après la recherche d'ordre sur l'observé (qui n'est pas la mesure) et avant tout témoin.
Cibles : cat. 11214 (Kopp nr 322, 3/05/1921, pp. 55-56, indicateur 081) et 11199 (nr 193, 5/04/1921, indicateur 071).

## Recherche d'ordre améliorée (méthode figée dans scripts/sa.c, sa2.c, two.sh)
- Étalonnage hors cibles : sur les messages publiés de swet1921 (dépêche 170, 326) et sur 11213/11202 après leur mesure, le recuit simple (sa.c, T 10 -> 0,5) retrouve l'ordre vrai avec une probabilité d'environ 3 à 25 % par redémarrage (la montée de colonnes plafonne à -0,5) ; le recuit en deux étapes retrouve l'ordre vrai de 11214 (0,9495) et de 11213 (0,8314) à chaque graine.
- Deux étapes (largeur paire) : (1) recuit sur l'objectif « statistique de paires seule » (décomposable, converge en quelques secondes) qui fixe l'appariement des colonnes ; (2) recuit sur l'ordre des paires (et leur orientation) avec l'objectif complet (swet1921.indicators.score_table).
- Recherche sur le message ENTIER (la portion réservée à 60 % ne laisse pas assez de lignes : à 60 % le recuit n'est pas fiable ; essayé sur 11202 et 11213, écart dit). Compensation : témoins à recherche complète (chaque témoin subit la même recherche).

## 11199 (071, longueur 486, fill 4)
Balayage largeurs 14-34 (recuit généraliste 12 x 4M), largeurs paires 12-40 (deux étapes), largeur 27 (60 redémarrages) : meilleurs scores -0,48 (w 34), -0,57 (w 27), -1,12 (w 18) ; aucun ordre ne se détache (le vrai ordre vaudrait environ +0,5 à +1). Pas de mesure : « non lu », pas de témoins lancés. La portion réservée n'a jamais été utilisée.

## 11214 (081, longueur 836, fill 4, 840 chiffres après suppression des trois doublons de copie)
- Balayage largeurs 14-44 (recuit généraliste 12 x 4M) : w 44 : 0,574 ; w 22 : 0,526 ; toutes les autres largeurs < -0,69 ; 44 = 2 x 22, d'où le deuxième résultat. Deux étapes à w = 22 (r = 0, 38 lignes) : 0,9495, ordre dans work/obs11214.txt (haché).
- Largeur retenue : 22 (la plus petite des deux largeurs qui ressortent ; 22 est une largeur de la banque).

## Mesure unique (11214)
- Témoins : 1999 flux permutés (mêmes classes de forme de groupe), mêmes suppressions de doublons, même fill, même largeur 22, même recherche (two.sh, graine 1), un seul passage (scripts/witB.py, verrou).
- RÉUSSITE si (a) 0/1999 témoins >= observé ET observé >= meilleur témoin + 0,30, ET (b) lecture par le sens. Largeur choisie sur l'observé parmi 31 : l'écart de l'observé aux autres largeurs (> 1,2 unité) et le maximum des témoins sont rapportés ; le test est conditionnel à w = 22 (dit).
- Fiche et seuil 95 % comme PROTOCOLE.md.
