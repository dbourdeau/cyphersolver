# Holbeck → Browne, 10 mars 1550/51 (Hatfield CP 150/143) — protocole, écrit AVANT tout calcul (22/12/2026)
Modèle : claude-opus-5-6 (sous-agent). Source : cyphersolver origin/main, targets/holbeck1551 (copie dans source/).
Déjà vu avant ce protocole : NOTES.md (dont résumé de la p. 3 et ancien score 0,684), clé gelée, transcriptions brutes p. 1-2. PAS vu : transcriptions et décodage de la p. 3.
Portion tenue à l'écart : page 3 entière (passe 1 et passe 2). ATTENTION : elle est déjà dépensée pour l'ancienne clé et l'ancienne mesure ; toute mesure ici est donc une SECONDE mesure, à déclarer telle, qui n'efface pas l'échec de novembre.
1. Clé v2 : retouches décidées sur p. 1-2 seulement, puis gel SHA-256.
2. Lexique d'époque : textes anglais imprimés ou écrits v. 1500-1600 en graphie d'origine, choisis sans regarder la p. 3, plus /usr/share/dict/words, plus les formes de la lecture p. 1-2 ; gel SHA-256.
3. Mesure M (une seule) sur p3-TEST-passe1 : même programme que mesure.py (part des signes dans des mots reconnus), 200 clés mélangées (graines 0-199). Barre : ≥ 0,85 ET ≥ meilleur témoin + 0,30.
4. Lecture L (une seule) : deux lecteurs IA neufs et indépendants, l'un sur le décodage de la passe 1, l'autre sur celui de la passe 2, rendent la p. 3 mot à mot en anglais moderne (? si non lu). Accord = mots identiques après alignement / nombre de mots de la passe la plus longue. Barre : ≥ 0,85. Témoin : le même exercice sur un décodage par clé mélangée (graine 0), les deux textes donnés sans étiquette ; accord témoin ≤ accord − 0,30.
5. Une « lecture par le sens » n'est annoncée que si M et L passent toutes deux. Les échecs sont rapportés. Pas de confrontation à l'image (absente en local, usage privé Hatfield).
