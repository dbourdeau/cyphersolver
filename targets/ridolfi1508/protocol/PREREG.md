# PREREG — ridolfi-blois-1508 (lead 11291 de Daniel, PR #2759) — écrit le 19/12/2026 AVANT tout calcul de clé

Pièce : BNCF, Ginori Conti 29.111. cc. 1r-2r = Ridolfi → Soderini, Blois 25/11/1507, chiffre avec déchiffrement
interlinéaire d'une autre main (= paires d'apprentissage). cc. 3r-4v = Ridolfi → Soderini, Blois 20/1/1508 (+ copie de
la lettre du 17/1), entièrement chiffré, sans glose (= cible). Images Teca 831-865 px de large (seule résolution publique).

## Découpage fixé maintenant
- A (apprentissage) : toutes les lignes chiffrées glosées de c. 1r et de c. 1v jusqu'au bloc clair « del venire il Re ad Lione … ».
- H (tenue à l'écart, avec référence) : c. 1v, bloc chiffré final (lignes chiffrées après « Circha lo scrivere sarò diligente … »)
  + c. 2r, lignes chiffrées. Leur glose n'est transcrite qu'APRÈS le gel de la clé (le chiffre de H est transcrit avant le gel,
  sans servir à construire la clé).
- C (cible, sans référence) : cc. 3r-4v (chiffre seul).

## Méthode
1. Transcription du chiffre (étiquettes de signes, LEGENDE) et de la glose de A ; gel SHA-256 (TRANSCRIPTION_A, TRANSCRIPTION_H_chiffre).
2. Clé : alignement signe ↔ glose sur A (lettres, syllabes, doubles, mots-codes, nulles, sur le modèle florentin VI/82), comparaison
   avec la clé VI/82 de 1510 (machiavelli-1510/v134-v125/KEY.tsv). Gel SHA-256 de KEY.tsv avant toute ouverture de la glose de H.
3. Mesure UNIQUE sur H : décodage mécanique (decode.py, première valeur de chaque entrée, signe inconnu = '?'), normalisation
   (minuscules, lettres seules, j→i, v→u, y→i, k→c, h supprimé, doubles consonnes réduites), accord caractères = nombre de caractères
   de la référence couverts par l'alignement (difflib SequenceMatcher, blocs appariés) / longueur de la référence.
   Témoins : 200 clés obtenues en permutant les valeurs claires entre les entrées de la clé gelée (graine 11291), même décodage, même métrique.
   Critère : accord ≥ 0,85 ET ≥ meilleur témoin + 0,30. Accord en mots rapporté, non décisif.
4. C : décodage de la cible avec la clé gelée, lecture, fiche sûrs / probables {x} / restitués [x] / irrésolus ‹…›.
   Statistique secondaire (rapportée, non décisive) : part des mots décodés de C présents dans un lexique italien (mots des gloses de A + H)
   contre les 200 mêmes témoins.
5. Écart déclaré d'avance : le gel ne sort pas de la machine avant la mesure (pas de push autorisé dans cette mission) ; la mesure reste
   donc « locale » au sens de la convention #1014. Images basse résolution : confusions de signes possibles, signalées.
