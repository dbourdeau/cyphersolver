# Relecture à 5000 px : toulon1803, vanhaeften1798 (v0089 droite), vandermeer1710 (Turin, 24/05/1710)
Écrit le 24/12/2026 (Claude Opus 5.6), avant toute lecture de groupe sur les grandes images et avant toute mesure.

## Déjà vu
L'opérateur a lu les notes des trois dossiers, les anciennes copies (toulon A/B, v0089 à 1000 px, turin.txt), les résultats des premiers tests, et des aperçus réduits (1500 px, 1000 px) des 16 vues. Sur ces aperçus il a vu que les vues 402 droite et 405 gauche de l'inv. 11718 portent des passages chiffrés absents du dépôt, avec leur clair interligné. Il ne transcrit donc aucun chiffre lui-même. Rien ici n'est « à l'aveugle » pour l'opérateur ; seuls les lecteurs sont aveugles.

## Lecteurs
Pour chaque page, deux sous-agents (C et D) séparés, découpes de l'image à 5000 px. Ils ne reçoivent ni clé, ni clair, ni ancienne copie, ni but, ni la sortie de l'autre. Vander Meer : le clair écrit au-dessus des nombres est masqué ; s'il en reste une trace, le dire.
Écarts entre C et D (nombre ou marque) : un troisième lecteur (E), aveugle aussi, lit le groupe sur un agrandissement sans connaître les deux lectures. Deux lectures sur trois : retenu. Sinon : douteux (`?`), non compté. Toutes les lectures sont hachées avant l'emploi.

## A. toulon1803 : règle existante, inchangée
Scripts du dépôt (lib.py, align.py, align2.py, geler.py, geler_e2.py, test_code.py, test_n39.py, cible.py de targets/toulon1803/pairs_2026-12-23, commit 4e72a1d70aa), PROTOCOLE.md et ses deux addenda. Seules les transcriptions changent (A = C arbitré, B = D arbitré). Clairs inchangés.
1. Test de code par pièce : z >= 5 et p <= 0,001.
2. Valeurs sûres sur n21, n27, n35, avr04, sep04 ; gel ; test sur le n° 39, une fois : n >= 10, k/n >= 0,80, p <= 0,01. Ce n'est pas un test neuf : le n° 39 a déjà servi. Il dit seulement si la règle tient sur les lectures corrigées.
3. n39 ajouté (« étape 2 », non testé) ; puis application à R2034.
Compte donné : groupes où A et B anciens étaient d'accord et où C et D sont d'accord sur autre chose. Une valeur est donnée « sûre » seulement si 2 passe. Si 2 échoue, les valeurs restent « non contrôlées ». Une valeur de R2034 qui n'est plus produite par la règle est retirée du compte.

## B. vanhaeften1798
La copie de v0089 droite est remplacée ; `hae.py` et `etend.py` relancés sans changement -> table v4 bis. Mesure : même `testH.py`, mêmes seuils (couverture >= 0,55, plages >= 0,80, écart >= 0,40, 8 plages ; valeurs nouvelles >= 0,60). N° 228 a déjà servi : ce n'est pas un test neuf. La ligne du bas de la vue (394" 782- ...) est d'une autre feuille : non prise.

## C. vandermeer1710
1. Comparaison des 306 groupes de turin.txt à la lecture C/D. Un groupe change si C et D (ou deux sur trois) donnent la même autre lecture.
2. **Mesure principale** : clé publiée (key.tsv d'origin/main, telle quelle, première valeur avant « / ») sur les passages jamais transcrits qui ont leur propre clair : T0 (402 droite) et T9 (405 gauche, 17^ à 68^). Mesure de check_1706.py (lettres retrouvées dans l'ordre / lettres des valeurs couvertes) ; témoins : 200 clés aux valeurs permutées à longueur égale, graine 1710. Seuil : au-dessus des 200 et écart >= 0,15 avec le meilleur.
3. Mesure secondaire : seules les valeurs attestées en 1706 ou 1708 (colonne positions, M ou R) sur T1-T8 ; mêmes témoins, même seuil. Pas indépendante : ces valeurs ont été posées par un agent qui connaissait la clé de 1710.
4. Ensuite seulement : alignement à la main des nouveaux groupes sur le clair, dont la première ligne de 405 gauche, suite de T8 (« mainteneren »). Règle du dépôt : sûr = même valeur à deux endroits ou plus ; probable = une fois.
Le clair interligné est copié par l'opérateur après le gel des nombres.

Une seule passe pour chaque mesure ; aucun seuil changé ensuite. Tous ces textes étaient connus en clair à l'époque, sauf R2034 (décodé en partie, non lu).
