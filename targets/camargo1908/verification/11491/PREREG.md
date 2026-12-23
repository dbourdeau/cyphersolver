# PREREG catalogue 11491 (22/12/2026, Opus 5.6), avant toute attaque
Vu : images transcrites a l'oeil. Pour 11490, l'image p. 14 porte au crayon p-r-e-p au-dessus de 41-45-3-42 (indice d'epoque, vu ; non impose a la machine).
- Apprentissage : fichier train_*. A l'ecart : fichier holdout_*, non decode avant la mesure.
- Attaque : modele en tableau (scripts/tab.c, dizaine -> rangee, unite -> colonne), sinon recuit homophonique (scripts/solve.c), sinon a la main avec les mots clairs.
- Cle gelee (SHA-256 + RFC 3161), mesure UNIQUE scripts/measure.py, 200 cles permutees, graine 1491. Critere : >= 0,80 ET >= meilleur temoin + 0,30.
