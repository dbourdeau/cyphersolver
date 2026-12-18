# PROTOCOLE swet1921-ext2 (écrit et haché AVANT toute mesure) — 18/12/2026

Cibles, lot A (ordre prédit par l'indicateur, présent dans la banque) : cat. 11197 (Kopp nr 621, 9/07/1921, p. 96), 11213 (nr 619, 8/07/1921, pp. 104-105), 11202 (nr 676, 20/07/1921, p. 76). Série CAW-WBH I.301.8.660 part 1 (PDF Wayback déjà en local, aucun téléchargement).
Lot B (indicateur absent de la banque : mesure seulement si la recherche d'ordre améliorée réussit son étalonnage, protocole B écrit et haché à part) : 11214 (indicateur 081), 11199 (071).
Clone lu : cyphersolver HEAD d26954b5d13b765ebfdaa561ab4e230f862e8c0e (lecture seule). Frère : swet1921-ext/ (11199-11201, autre agent : non touché).

## Antériorité (script, 18/12/2026)
catalogue.json (statut « no matching reading » pour les quatre ids), research/leads.json (11214 n'apparaît que comme n° d'un fonds hongrois sans rapport), targets/*/NOTES.md, unsolved.htm, wires.json de swet1921 (111 dépêches : 621, 676, 619, 322 absents), nos dossiers (seulement swet1921-ext, ids 11199-11201). PR et issues ouvertes (gh, lecture seule, 38 PR, 39 issues) : aucune ne vise ces ids ; les PR ajbeling (#2141-2145) = série 1920 SALAMBO (kopp 385/409/467/535) ; les autres occurrences de « 621/676/619/322 » sont des numéros étrangers (karolinsk, Florinda, Georgian...). Pas de doublon.

## Gel
- Table : targets/swet1921/key.tsv, SHA-256 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423, aucune cellule refittée (assert de replay.py).
- Transcriptions : data/11197.txt, 11213.txt, 11202.txt, 11214.txt lues à l'œil sur la copie WBH 150 dpi, une passe, compteurs omis, ? = chiffre illisible ; hachées dans FREEZE.sha256 avec les scripts (lib.py, measure.py, config.json) avant toute mesure. Écriture lisible (manuscrit net pour 11197/11213, dactylographié pour 11202) ; deuxième passe non faite (dit). Aucune correction après mesure sauf mention « post-mesure ».
- Chaîne de dépouillement = celle de swet1921 (replay.unwrap/invert : ouvreur écarté, 3e chiffre des 10 premiers groupes retiré, deux groupes avant le dernier retirés, fill terminal retiré, grille par colonnes, lecture par lignes, paires → table).
- 11202 : le groupe d'indicateur tardif 37007 (typographie ambiguë 0/8) est retenu comme 37007 car il fait de b l'égal de a (007) ; il est hors charge utile.

## Ordres et longueurs prédits par les indicateurs (fixés avant mesure ; aucune recherche)
- 11197 : indicateurs a=b=007, c=e=234 ; ordre de banque 007 (largeur 30) ; chiffres 235, fill 1.
- 11213 : a=b=091, c=e=322 ; ordre de banque 091 (largeur 22) ; chiffres 325, fill 3.
- 11202 : a=007, b=0?7 (lecture 007), e=550 = nombre de chiffres, c=950 incompatible (> nombre de chiffres) ; ordre de banque 007 (largeur 30) ; chiffres 550, fill 0.
- 11214 (lot B) : indicateur 081 (hors banque), taille 836 pour 855 chiffres bruts ; trois doublons de copie (82792, deuxième 00242, 44129) à supprimer car chaque intervalle de compteur qui les contient compte 26 groupes au lieu de 25 ; 855-15 = 840, fill 4. Ordre inconnu : recherche (protocole B).

## Score
swet1921/indicators.score_table() (statistiques de paires + gain lettre russe, figé). Score = moyenne par paire.

## Mesure unique et critère (lot A, pas de clair connu donc pas d'accord de caractères)
- Une seule mesure par id (scripts/measure.py crée un verrou, refuse le rejeu), message entier, ordre et fill ci-dessus.
- Témoins : 1999 flux permutés selon swet1921/indicators.shuffled (mêmes classes de forme de groupe, doubles adjacents préservés), même ordre et même fill.
- RÉUSSITE si (a) rang 1 (0/1999 témoins ≥ observé) ET score observé ≥ meilleur témoin + 0,30 (marge fixée ici, en unités de score par paire), ET (b) la lecture se fait par le sens en russe (fiche). Écart au protocole standard (accord caractères ≥ 0,85) dit : non calculable sans clair.
- Tout changement après mesure est « post-mesure » : les mots restitués après mesure sont étiquetés comme tels, jamais comptés « sûrs ».

## Fiche et seuil
Sûrs / probables {x} / restitués [x] / irrésolus ‹…›, russe + traduction anglaise. Dossier d'extension pour Daniel seulement si ≥ 95 % des mots lus par le sens (sûrs + probables) ET mesure réussie. Interdits : aucun GitHub (écriture), mail, image dans un livrable.
