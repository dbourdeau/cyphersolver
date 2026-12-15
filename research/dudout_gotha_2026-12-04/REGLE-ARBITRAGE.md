# Règle d'arbitrage des transcriptions (écrite le 2026-12-04 AVANT les passes aveugles et avant toute mesure)

S'applique aux pièces B (Chart. A 142 f. 219) et C (Chart. A 407 f. 351).

1. Deux passes aveugles indépendantes (agents « A » et « B ») transcrivent les signes chiffrés à partir des images,
   sans connaître ni la langue supposée ni la clé ; aucune consigne de déchiffrer. Sorties : `aveugle/passe-A.txt`, `aveugle/passe-B.txt`.
2. Alignement mot à mot par ligne. Mot identique dans les deux passes → gardé tel quel.
3. Mot divergent → l'arbitre regarde le recadrage et choisit, signe par signe, **la forme vue**, entre les deux lectures
   proposées ; une troisième lecture seulement si les deux sont visiblement fausses, et alors notée « T » dans RECONCILE.tsv.
4. Dans la **portion de contrôle**, l'arbitrage se fait sur la forme seule : interdiction d'appliquer la clé pour départager.
   Chaque arbitrage est consigné (ligne, A, B, choix, motif) dans `RECONCILE.tsv`, gelé (sha256) avant la mesure.
5. Signe illisible dans les deux passes → `?` ; le mot compte comme non lu dans la mesure (il reste au dénominateur).
6. Écart déclaré : l'agent principal avait fait, avant ces passes, une passe exploratoire (T1-passe1-brut.txt pour B,
   quelques mots pour C) et entrevu une clé partielle ; c'est pourquoi la mesure ne porte que sur les passes aveugles
   arbitrées selon 3-4, avec la clé gelée sur la portion d'apprentissage.
