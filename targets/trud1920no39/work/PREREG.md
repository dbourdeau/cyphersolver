# 8969 : radiogramme 39 (8 NQ -> OVU, 1/7/1920) contre la table TRUD publiee (targets/trud1920). Gel 22/12/2026, claude-opus-5-6
Ecrit AVANT d'ouvrir l'image. Raison : 6957 (30/6/1920) va d'OVU vers 8 NQ avec TRUD.
1. Transcrire les pp. 105-106 en une passe ; geler. Suites C = chiffres apres « tretij » ; les paires repartent apres tout mot ou nombre en clair, et apres un bourrage de zeros.
2. Table : key.json « final » + key_667.json « added », inchangees. Lettre = table[(paire + k) mod 100], k de 0 a 99.
3. Statistique : score de trigrammes russes de replay.py (language_score), par suite somme, maximum sur les 100 decalages.
4. Temoins : 2000 tables aux valeurs permutees, meme maximum sur les 100 decalages. Critere : p <= 0,005 ET k gagnant dans le vrai cas dont le score depasse d'au moins 10 bits le 2e decalage.
5. Une seule mesure. Echec = pas TRUD, arret ; pas d'autre table essayee.
