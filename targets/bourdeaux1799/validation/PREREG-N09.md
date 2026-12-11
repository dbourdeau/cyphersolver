# PREREG — mesure unique sur la lettre tenue à l'écart (inv. 363) — 04/12/2026, avant toute table

Lettre tenue à l'écart : **N° 9, Bourdeaux, Berlin 6 août 1799** (chiffre commençant scan 0097 page droite,
« N° 9 Confidentieel … Berlyn den 6 August 1799 » ; fin sur la page gauche d'une vue suivante, « Heil en respect »).
Sa copie d'époque en clair (attendue juste après le chiffre) n'a PAS été lue : elle ne sera ouverte (recadrage
lisible) qu'après le gel de la table d'entraînement et de la transcription du chiffre N° 9.

Ordre :
1. Transcription du chiffre N° 9 en double passe aveugle (REGLE-ARBITRAGE.md, sha256 bacfd766…), fusion gelée.
2. Table d'entraînement construite UNIQUEMENT à partir d'autres lettres du volume (chiffre ↔ copie d'époque),
   alignées groupe à groupe ; aucune donnée du N° 9. Table gelée (sha256) avant l'étape 3. La table Berlin 1801 de
   Daniel (R1944/R1946) n'entre pas dans la table mesurée.
3. Transcription de la copie en clair du N° 9 (une passe, gelée), puis UNE exécution :
   `/usr/bin/python3 -I scripts/outil.py mesure TABLE CHIFFRE_N09 CLAIR_N09 1799 200`
   Score = LCS(mots décodés normalisés, mots du clair normalisés) / nombre de groupes décodés (valeurs « <…> »
   exclues). Contrôles = 200 permutations des valeurs de la table entre ses codes (graine 1799), même score.
4. Seuil (les deux) : **score ≥ 0,85 ET score − max(contrôles) ≥ 0,30**, avec ≥ 40 groupes décodés (sinon « non
   concluant »). Résultat écrit tel quel ; jamais assoupli ni refait ; la table n'est pas corrigée d'après le N° 9
   avant d'écrire le résultat.
