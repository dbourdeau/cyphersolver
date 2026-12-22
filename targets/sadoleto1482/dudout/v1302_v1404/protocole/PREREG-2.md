# Second test, déclaré après l'ÉCHEC du premier (0,6107 < 0,70 ; GEL-2)
Données neuves : V1390 (chiffré, 11/05/1483) contre V1391 (clair d'époque). V1391 n'a pas été ouvert par moi ; V1390 vu en vue d'ensemble seulement, non transcrit.
- Clé : cle.py INCHANGÉE (même SHA-256).
- Signes : lecteur aveugle C (Opus), sans clé ni clair. Clair : lecteur aveugle D (Opus), sans le chiffré.
- Mesure UNIQUE (mesure2.py) : alignement global (distance d'édition) du texte complet (lettres décodées + mots en clair du chiffré) sur V1391 ; score = part des lettres issues du CHIFFRE qui tombent sur la même lettre. u=v, j=i, y=i.
- Témoins : 200 clés permutées, mêmes mots clairs. Seuils : score >= 0,80 ET écart >= 0,30.
- Le résultat du premier test reste publié à côté, quel que soit celui-ci.
