# Protocole — caracena1664 (piste 3989), AHNOB FRIAS,C.81,D.23-49, PARES 3965987 — 22/12/2026, écrit AVANT toute mesure

Pièces : 81/34 (img 23-24, chiffre) ↔ 81/35 (img 26-27, déchiffrement d'époque) = APPRENTISSAGE.
81/36 (img 28, chiffre, ~6 lignes) ↔ 81/37 (img 30, déchiffrement d'époque) = PORTION TENUE À L'ÉCART.
État au moment du hachage : img 28 vue (chiffre) ; img 30 (clair de 81/36) JAMAIS ouverte.

1. Transcrire 81/34, l'aligner sur 81/35, tirer la clé (key.tsv). Geler la clé (SHA-256).
2. Transcrire 81/36 signe par signe SANS ouvrir img 30 ; geler la transcription (SHA-256).
3. Décoder 81/36 avec la clé gelée (signes inconnus = « ? »). Puis seulement ouvrir img 30, transcrire le clair d'époque (lettres seules, minuscules, sans espaces ni ponctuation, abréviations développées comme écrites), le geler.
4. UNE mesure : accord caractères = 1 − distance de Levenshtein(décodé, clair)/len(clair), sur lettres a-z seules (« ? » compte comme erreur).
   Témoins : 200 clés mélangées (permutation des valeurs de clé entre signes, graine 20261222), même calcul.
   Critère : accord ≥ 0,85 ET ≥ meilleur témoin + 0,30. Accord en mots rapporté, non décisif.
5. Aucune modification de clé après la mesure ne compte pour le test ; toute valeur ajoutée ensuite est marquée « after the test ».
Texte court (≈ 100 caractères ?) : si < 150 caractères, la PR dira « decipherment of the time; key validated on a short held-out letter ».
