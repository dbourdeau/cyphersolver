# 11374 : la table « Matignon's Cipher-1 » de Tomokiyo ouvre-t-elle les 3 lignes ? (22/12/2026, claude-opus-5-6)
Non aveugle : la note marginale a ete lue et des valeurs entrevues (key.tsv de matignon1584c1) avant ce gel. Une seule passe de transcription.
1. transcription.txt et reference_marge.txt geles (SHA-256) avant d'ouvrir l'image de la table (henryiii_Matignon1.png).
2. Chaque forme recoit la valeur de la forme la plus proche dans la table publiee, sans la note marginale ; forme absente = « ? ».
3. Mesure unique : 1 - Levenshtein/len(reference) sur les lettres (u=v, i=j=y). Temoins : 5000 permutations des valeurs entre formes.
4. Critere : >= 0,85 et >= meilleur temoin + 0,30. Sinon, non valide. La cle tiree de la paire est donnee a part, dite « tiree de la paire ».
