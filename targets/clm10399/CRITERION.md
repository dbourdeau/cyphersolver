# CRITERION (A), Clm 10399 vue 23. Écrit et haché AVANT tout calcul, 28/12/2026
- Constat : 15 suites, 87 groupes, TOUTES glosées. Il n'existe aucune suite sans glose : le critère d'origine n'est pas mesurable. Remplacé par un retrait à tour de rôle (chaque suite tenue à l'écart une fois, clé apprise sur les 14 autres).
- LIMITES dites d'avance : non aveugle (le lecteur a vu les gloses, a déjà aligné chiffres et lettres à l'œil et a repéré l'écart de 24 entre homophones avant d'écrire ce critère) ; transcription d'un seul lecteur (un modèle) ; la mesure teste la cohérence interne de la clé avec les gloses, pas une lecture nouvelle.
- Données : transcription-clm10399-v23.tsv, script mesure.py, hachés avec ce fichier. Groupes marqués « ? » exclus de l'apprentissage mais comptés dans la mesure tels que lus ; groupe illisible compté faux ; positions « . » (3) hors mesure (alignement ouvert).
- PRIMAIRE : table directe nombre -> lettre. Mesure = groupes rendus avec la lettre de la glose / tous les groupes alignés ; un nombre absent de la table compte faux.
- SECONDAIRE (structure vue avant, donc plus faible) : même chose avec nombre modulo 24.
- Témoins : 200 tables aux lettres permutées, graine 20261228. Seuil pour chacun : >= 0,85 ET meilleur témoin + 0,30.
- Lexique, à titre indicatif seulement : lang/lexicons/la.json.gz de cyphersolver origin/main (SHA-256 60c1b57a…), mots entiers des suites tenues à l'écart.
- Une seule exécution. La lecture se juge au sens (pièce courte).
