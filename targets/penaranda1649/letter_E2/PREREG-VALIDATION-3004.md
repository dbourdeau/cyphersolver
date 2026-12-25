# PREREG : validation de K2d sur la lettre du 30/04/1650 (non exécutée)

Portion : OSUNA,CT.12,D.1, pièce 5 (PARES 3939349), Peñaranda à l'Infantado, Bruxelles, 30/04/1650. Chiffre vues 25, 26 et haut de 29 ; clair d'époque vues 27-28. Toutes les lignes chiffrées, du premier au dernier jeton.
Exécutant : un agent qui n'a vu ni la lettre, ni ses vignettes, ni les planches-contact du 23/12/2026. L'auteur de ce protocole les a vues et ne l'exécute donc pas.

1. Clé : keys/K2c_penaranda1649_FROZEN.tsv + letter_E2/K2d_FROZEN.tsv + letter_E2/K2d_addendum.tsv (pa = ya), plus les valeurs attestées par REGLE-E3 sur la lettre du 16/04, le tout gelé et haché avant d'ouvrir les vues.
2. Deux sous-agents : l'un copie le chiffre par la forme (CONSIGNE-LECTEUR.md), l'autre le clair, sans se voir. Fichiers hachés avant alignement.
3. Score par signe : précision P = LCS / longueur du décodé, rappel R = LCS / longueur du clair, F = 2PR / (P + R), normalisation de tools/k2c.py. P, R et F sont donnés.
4. Un signe est VALIDÉ si : au moins 2 occurrences dans la portion ; sa valeur est seule au rang 1 en F parmi toutes les valeurs distinctes de la clé ; et F avec sa valeur dépasse F avec le signe masqué. Signe absent ou vu une seule fois : NON TESTÉ, jamais « validé ».
5. Témoins : 200 tirages permutant entre eux les seuls signes de K2d présents dans la portion (graine 20261224 ; graines 1 et 2 en contrôle), K2c restant fixe. K2d dans son ensemble est validée si F(K2c + K2d) dépasse le meilleur des 200 témoins ET F(K2c seule), pour les trois graines.
6. Une seule mesure. Aucune correction de transcription, de clair ou de valeur après avoir vu un score. Un échec est rapporté tel quel et la portion est alors brûlée.
