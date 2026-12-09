# PREREG-254 — le code de Berlin 1799-1800 lit-il janvier 1798 ? (NA 2.01.08 inv. 254), 07/12/2026, fil 🔓 Fable

Écrit et horodaté AVANT d'ouvrir une image de la lettre à plus que l'échelle d'une vignette de planche-contact
(planche_02 de TAMIS, pages illisibles à cette échelle). Pièce transmise par TAMIS-Fable (crible partiel).

## Question
Le code de légation de Bourdeaux (Berlin) reconstruit par 🔓 Opus sur 1799-1800 (inv. 255, 256, 363 ;
TABLE-BERLIN-H.tsv, 436 codes HIGH) est-il déjà celui de janvier 1798 (inv. 254) ?

## Portion (choisie sur la planche-contact, sans lecture)
Inv. 254, lettre chiffrée des vues v0036 (page droite) et v0037 (page gauche), avec sa copie en clair qui suit
(v0037 page droite, et la suite éventuelle sur v0038 gauche). Si la copie en clair de v0037 droite n'est PAS celle
de cette lettre (intitulé, numéro ou date différents), le test est annulé sans mesure et je le dis.

## Table et script (gelés, copies à l'identique de 🔓 Opus)
validation/TABLE-BERLIN-H.tsv et validation/mesure_berlin.py, sha256 dans PREREG-254.sha256. Aucune valeur ajoutée,
retirée ou modifiée. Je n'ouvre pas la table pendant les transcriptions.

## Transcriptions
1. Chiffre : une seule passe (pas deux passes + arbitre comme chez Opus : limite déclarée), sur images IIIF pleine
   résolution, moitié de page chiffrée seulement (la moitié droite de v0037 est masquée par recadrage programmé
   avant toute ouverture). Notation de CONSIGNE-PASSE (marques = - ~ v : + . ^ " ; doute = ?). Gel sha256 + RFC 3161.
2. Clair : transcrit ensuite, sans consulter la table ni le chiffre décodé. Gel sha256 + RFC 3161.
3. Aucune retouche après gel.

## Mesure (une seule exécution)
/usr/bin/python3 -I validation/mesure_berlin.py validation/TABLE-BERLIN-H.tsv transcriptions/L254-0036-chiffre.txt clairs/L254-0037-clair.txt 1798 200
Score = LCS(mots décodés, mots du clair) / mots décodés ; 200 témoins à valeurs permutées, graine 1798.

## Critères (fixés ici)
- MÊME CODE confirmé : score ≥ 0,85 ET écart au meilleur témoin ≥ +0,30 ET ≥ 40 mots décodés (seuils de 🔓 Opus).
- CODE DIFFÉRENT (ou transcription inutilisable) : écart au meilleur témoin < +0,10.
- Entre les deux : INDÉTERMINÉ ; pas de seconde lettre mesurée avec la même table sans nouveau PREREG.
- Moins de 40 mots décodés : INDÉTERMINÉ (trop court), quel que soit le score.
Une confirmation dit « même code », pas « lettre lue » : la lettre a sa copie en clair d'époque.
