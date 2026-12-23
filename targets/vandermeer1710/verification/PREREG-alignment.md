# Protocole (écrit et haché avant tout calcul) — 22/12/2026, Claude Opus 5.6
## A. Turin 1710 (NA 1.01.02 inv. 11718 sc. 403-404)
Données : segments.txt (gelé). L'interligne court devant les groupes : l'alignement groupe à groupe n'est PAS donné, il faut l'inférer.
Méthode : alignement monotone (chaque groupe = morceau contigu de 0 à 14 lettres), valeurs constantes par groupe (barré = groupe distinct), échantillonnage de Gibbs recuit, C++, 8 départs, meilleur score conjoint.
Témoins : 200 textes chiffrés où les groupes sont permutés dans chaque segment ; même recherche.
Critère : la clé n'est tenue pour reconstructible que si (1) score réel > les 200 témoins, ET (2) au moins 20 groupes répétés gardent la même valeur non vide dans au moins 6 des 8 départs. Sinon : pas de clé, pas de PR. Une seule mesure.
## B. Labadie 1702 (inv. 11702 sc. 411)
Données : transcription.txt (gelé). Tables : fichiers key*.tsv/key*.csv de cyphersolver origin/main (targets/) à codes numériques couvrant >= 60 % des groupes, plus la clé de A si A passe.
Score : log-probabilité moyenne par caractère, trigrammes français (textes français du dépôt), sur le texte clair + valeurs insérées. Témoins : 200 permutations des valeurs de la même table entre ses codes.
Critère : z >= 4 ET réel > 200 témoins ; puis lecture par le sens. Même si réussite : « decoded, not read » sans relecture humaine. Une seule passe.
