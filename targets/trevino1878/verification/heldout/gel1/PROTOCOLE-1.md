# Protocole 1 : clé Treviño 1878 (9922), écrit avant d'ouvrir le contrôle et la cible
1. Clé : gel1/key_frozen.tsv = table publiée (trevino1878, issue #3246) + valeurs tirées des f. 1-2, 14-15, 19-20, 21-22. Aucun changement après ce gel.
2. Contrôle tenu à l'écart : f. 29 (p. 42 et suite) et f. 34 (p. 48 et suite). Le chiffre est transcrit d'après l'image et haché AVANT d'ouvrir le clair (f. 28, p. 40-41 ; f. 33, p. 47).
3. Mesure (outils/measure_pair.py) : part des lettres alignées sur les seuls passages du clair qui répondent aux nombres ; 200 clés permutées, graine 1878. Critère : score >= 0,85 ET >= meilleur témoin + 0,25, sur les deux pièces réunies. Une pièce qui utiliserait une autre table est dite « autre table » et sortie du calcul, avec son score.
4. Cible p. 21 (et suite éventuelle p. 22) : ouverte après la mesure ; transcription hachée avant décodage ; même clé.
5. Compte de la cible, mots en chiffre : sûr = la clé donne le mot sans faute ; probable = une faute de nombre ou une valeur manquante, contexte clair ; ouvert = le reste. « Lu » seulement si sûrs >= 95 % ET contrôle réussi ET seconde lecture aveugle ; sinon « lu en partie ». Les restitutions sont marquées.
6. Mesure descriptive sur la cible : couverture lexicale (outils/measure_lex.py, lexique lexicon_es_v1), 200 témoins, graine 1878.
