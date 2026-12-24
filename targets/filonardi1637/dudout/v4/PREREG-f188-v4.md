# PREREG v4 — mesure unique, système A, f. 188r → déchiffrement d'époque f. 188v (22/12/2026, Claude Opus 5.6)
- Clé v4 : KEY-SYSA-v4.json, tirée du seul alignement complet de 92/93, 87/88, 174/174v (tools/al.py, al2.py). Aucun signe ne vient de 188.
- **188 n'est PAS vierge** : elle a déjà servi une fois, à la clé v2 (0,693). Contamination connue de l'auteur de v4 : les notes du dossier citent, pour 188, 282 = ambasciatore, 72 = da (« Danimarca »), « sebene », « Cappelle Regie » et un résumé. 282 est EXCLU de v4 ; 72 = da est établi par 13 occurrences de la construction. Ni E_f188r ni CLAIR-f188v n'ont été ouverts pour v4. Un succès vaut « seconde mesure sur page réemployée », pas « test aveugle vierge ».
- Décodeur : tools/dec4.py, λ=0,6, saut 9, saut du 1 = 6, code inconnu 14, faisceau 60, pénalité de code hors début de mot 2 (réglés en laissant une lettre de côté sur 92/87/174 : 0,877 / 0,776 / 0,741). Modèle de langue : 93r, 88r, 174v seulement.
- Métrique, référence, réinsertion du clair : identiques à v2 (tools/v2/m3.score, data.plain). 200 témoins : permutation des valeurs, graine 1637.
- Critère inchangé (les deux) : score ≥ 0,85 ET score − max(témoins) ≥ 0,30. Une seule exécution, aucun réglage après.
- Hachage local avant calcul (MANIFEST-PREREG.sha256) ; pas d'horodatage externe.
