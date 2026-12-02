# PREREG-H1660 — Gosche von Buchwald → Frédéric III, La Haye, févr.-avril 1660 (Rigsarkivet TKUA Nederlandene, AO 261380)

Rédigé le 02/12/2026 par l'agent 🔓 (Opus), AVANT tout décodage de la portion R2. Brice Dudout with Claude.

## Objet
Tester si la clé B v1 (= clé A1 tirée des gloses d'époque de la dépêche danoise de La Haye 1659-60, Rigsarkivet 260610
v241-243, lead 3947, complétée seulement par 261380 v288 d. et ses résumés marginaux) lit les AUTRES passages chiffrés
de Buchwald, jamais décodés.

## Fichiers gelés (SHA-256 dans GEL-H1660.sha256)
- mesure/R2-chiffre.txt : portion réservée R2, 367 groupes (v279g 65, v284d 69, v263d 85, v277d 78, v278d 70),
  copie mécanique des transcriptions aveugles arbitrées transcription/T-arbitree.txt et T2-arbitree.txt (aussi gelées).
- cle/CLE-B-v1.tsv : clé (59 valeurs + 5 nuls hypothétiques 5/10/15/20/25).
- mesure/tools/lexmesure.py : métrique.
- Lexique : darmstadt-becker-1865/gel/lexicon_de_v1.txt (mots ≥ 4 lettres) + mesure/AJOUTS-LEXIQUE.txt (formes du XVIIe s.
  et noms génériques, fixés avant) + liste fixe de mots courts dans le script.
- mesure/CHOIX-RESERVE.md (74da7297…) et AVENANT-1.md (2771b965…).

## État de connaissance de R2
Aucun groupe de R2 décodé, ni à la main ni par script. L'agent a vu les notes marginales de chancellerie (résumés, ex.
« der Staten Couvert … Sicherheit halben ») et sait que v263 porte un déchiffrement interlinéaire partiel : la clé n'a
PAS été ajustée sur ces pages. v288 (portion de construction) est exclue.

## Métrique (pas de référence alignée : « lex », adaptation déclarée)
- Décodage de R2 avec la clé ; nombre absent → « # » (non couvert) ; code 3-4 chiffres connu et mot en clair = coupure ;
  nuls supprimés.
- S = part des lettres décodées couvertes par une segmentation optimale en mots du lexique (variantes i/j, u/v, y/i).
- 200 témoins : permutation aléatoire des valeurs-lettres de la clé entre ses nombres-lettres, graine 20261202.
- **Critère fixé avant : PASS si S ≥ 0,85 ET S ≥ max(S témoins) + 0,30.** Une seule mesure ; R2 grillée ensuite.
- Accord en mots : non applicable.
- Commande : python3 -I lexmesure.py ../../cle/CLE-B-v1.tsv <lexique> ../AJOUTS-LEXIQUE.txt ../R2-chiffre.txt --controls=200 --seed=20261202 --show

## Calibration (sur v288, portion de construction, donc optimiste)
S = 0,949 ; témoins max 0,531 (moy. 0,327) ; marge +0,418.
Limites : clé A1 issue d'un autre rapport (même système supposé) ; homophones manquants → « # » abaissent S ;
puissance réduite si beaucoup de nombres sont hors clé. Un FAIL n'invaliderait pas le système ; un PASS serait significatif.
