# Protocole — 11320 (DECODE R4943 = R4818), écrit le 22/12/2026 avant tout calcul

**Déjà vu / contamination déclarée.** La transcription entière (P3, 36 lignes et non ~40 ; P1, 7 lignes) a été faite avant ce protocole. En transcrivant, des mots mêlant lettres claires et chiffres (P3 l. 1-10) se sont lus d'eux-mêmes : 500 = a, 200 = e, 100 = i, 400 = o, 300 = u, 13 = n, 20 = t, etc. En partie réservée, un mot a été reconnu à l'œil : « periculum » (P3.31). L'essai réservé n'est donc pas entièrement aveugle. Rien n'a été calculé.

**Découpage.** 100-500 en centaines pleines ; X0Y (101, 102, 107, 201, 204, 206, 209, 302-304) = un nombre ; sinon 1-2 chiffres selon l'écart. Blancs larges = « / ». Lettres latines gardées telles quelles.
**Signes.** 1-29 = lettres ; 30-99 et X0Y = mots codés (structure de R4950 : 32-71 nomenclateur), traités comme coupures, jamais devinés dans la mesure. 6 22 = deux signes.
**Parts.** Apprentissage P3.01-25. Réservé : P3.26-36 + P1.01-07, décodé une seule fois avec la clé gelée.
**Modèle.** 4-grammes de lettres (sans accents, a-z), corpus hongrois Gutenberg, blancs supprimés dans les mots continus ; score = log-prob moyenne par lettre.
**Essai 1.** Clé R4950 telle quelle (≥ 100 = nulles) sur l'apprentissage, une fois ; témoins : 2000 permutations de ses valeurs. Réussite : au-dessus du meilleur témoin.
**Essai 2.** Recuit homophone, lettres claires fixes, deux hypothèses : (N) 100-500 nulles, comme R4950 ; (V) 100-500 = lettres. 8 départs chacune. Hypothèse retenue : le meilleur score moyen par lettre. La clé du recuit est ensuite corrigée au contexte sur l'apprentissage seulement, chaque correction étant listée, puis gelée.
**Mesure.** Réservé décodé une fois : score contre 2000 clés aux valeurs permutées, (a) librement, (b) voyelles entre voyelles et consonnes entre consonnes. Réussite : au-dessus du meilleur des 2000 en (a) et (b).
**Compte.** Par mot (mots codés compris) : sûr / probable (= trou) / irrésolu (= trou). Toute retouche après décodage est listée. Jamais « lu » : première lecture d'un modèle.
