# PREREG C14 — 10/12/2026, écrit AVANT toute mesure sur D.202↔D.203 et AVANT toute lecture de D.156/D.164
Contexte : suite de C13. Feuille d'époque 1635 (PR #1669 de CraigVG, key1635/ ; copie C13 : working/c13/key_*.tsv) + règle de scission de CraigVG.
Antériorité (10/12) : D.143, D.145 = clé « 1634 » (targets/santacruz1634, CraigVG) ; D.157, 159, 161, 170, 215 = targets/santacruz1635/vandergalien (CraigVG, 97,7 %) ; D.194 = targets/santacruz1635/d194 ; restent sans lecture publiée : D.156 (cat. 5440), D.164 (cat. 5444).
Gelé ici :
 1. FEUILLE projetée sur nos étiquettes : working/c13/SHEET1635_ours.tsv (+ map_ours_to_sheet.tsv appris sur D.179 SEULE ; key_*.tsv) — hachés ci-dessous. Aucune valeur ajustée après lecture de D.202/D.203/D.156/D.164.
 2. RÈGLE DE SCISSION (CraigVG, #1669) : jeton R suivi de e/a/o = UN signe Ze/Za/Zo (be/ba/bo) ; R seul = Z = n ; (le = pe ; L+c = no, déjà dans la projection).
 3. NORMALISATION MAIN H2 : pour les pièces de la main H2 (D.202, D.205, D.208, D.213, probablement D.156/164 à vérifier par la forme), le jeton « g » est lu P (=a), car g barré/P sont confondus par cette main. Règle tirée du diagnostic de D.208 (C07, post hoc) ; JAMAIS regardée sur D.202.
 4. PIÈCE TEST : D.202 (3/9/1635, 137 mots, main H2) ↔ clair d'époque D.203. Jamais utilisée pour établir la feuille ni la projection ni la règle ; transcrite le 28/10/2026 (13:43) soit 6 semaines avant que la feuille soit connue (SHA c08/D202_transcr.sha256). Honnêteté : D.202↔203 a déjà servi de validation de KH2 (C09) et D.203 a été ouvert alors ; ce n'est pas un clair neuf mais il n'est entré dans aucune valeur de SHEET1635.
 5. MESURE UNIQUE : measure_c14.py, 200 témoins à valeurs permutées (graine 1). S = part des mots du clair retrouvés (LCS). PASS si S ≥ 0,85 ET S ≥ meilleur témoin + 0,30. Comme la clé est d'époque (publiée), la mesure vérifie transcription + projection, elle ne « valide » pas la clé. Tout autre résultat = NON, gain éventuel rapporté.
 6. Pièces inédites D.156 et D.164 (aucun clair connu) : lecture par le sens seulement, avec la même clé/règles ; aucune mesure possible ; transcription à deux passes indépendantes puis arbitrage.
SHA256 :
6536e66827daf4a1f3dd160ca84eb187b453e04e91e284f1a28f3b5e580529ba  ../c13/SHEET1635_ours.tsv
2fc2fff7c69f2a51bf6702ac88007db8b440090e38dcef9006cab39f7f823637  ../c13/map_ours_to_sheet.tsv
a5bc61c87442e678139380183b40ff1f892a6a95a3c5ad2fe67db44d483c6b69  ../c13/key_alphabet_syllables.tsv
413c7ba7d0899e9d2324b7239ce527c44e6c3bc5873ce67bfc0615226d59d5c9  ../c13/key_nomenclator.tsv
dec184d9f83088792d96b634c60acbdd98daf11825b57b5f962b4aaa4d1a28d6  ../c13/key_sheet_extensions.tsv
03692f68259e620eb1346208dd733a8f14b71d48ee4659ff1a946954fe3b5891  ../c08/D202_all_cipher.txt
1b3583ef72aa8c60c4ad4ec78dfe129924435abb9022471c4153f9d34ccc180b  ../c08/D203_all_clair.txt
5bd498d9ea630455aff8bc2bd384bf8e7176558d99826fa2151bf29c9f3bf8c4  measure_c14.py
