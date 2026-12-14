# PREREG BERLIN — table du code de Berlin (Bourdeaux → Van der Goes, 1799-1800) — NA 2.01.08 inv. 255/256 — 07/12/2026

Statut : haché et horodaté (freetsa d'abord, DigiCert RFC 3161 si freetsa refuse) AVANT tout développement sur inv. 255/256
(hors lettre N° 41 déjà brûlée) et AVANT l'ouverture de toute vue d'inv. 256. Une seule mesure. Fil 🔓, agent Opus 5.5.
Dossier de travail : `berlin/` (dans na-20108-363-bourdeaux-1799). Images privées (SPOF_2, licence non établie).

## Question
Une table du code de Berlin reconstruite sur les paires chiffre / copie au net d'inv. 363, 255 et 256 (hors lettre tenue à
l'écart) lit-elle une lettre chiffrée de 1800 jamais vue (inv. 256) ?

## Ce qui a été fait AVANT ce PREREG (déclaré)
- Aucune vue d'inv. 256 ouverte par l'agent (seule la liste texte du crible Sonnet `planches/na20108-256/crible_sonnet.tsv`
  a été lue pour choisir la lettre tenue à l'écart).
- Inv. 255 : seules les vues 0009-0010 (P1, contrôle visuel des marques), 0165-0169 (lettre N° 41, brûlée par PREREG-L255).
- **Contrôle de développement sur N° 41 (brûlée, autorisé)** : les tables d'inv. 363 appliquées au chiffre gelé de N° 41
  (mesure_l255.py, 50 témoins, graine 1) donnent : TABLE-fusion-v3-fable 0,830 / 129 mots / écart +0,56 ; TABLE-entrainement-v3
  0,849 / 126 mots ; TABLE-fusion-v3-opus 0,725 / 189 mots. Le code d'inv. 255 (1799) est donc, en développement, celui
  d'inv. 363. Ce n'est pas une mesure préenregistrée et cela ne compte pas pour la validation.

## Lettre tenue à l'écart (choisie maintenant, sur la liste du crible seulement) : **B256-0325**
- Chiffre : moitiés 0325 droite, 0326 gauche, 0326 droite, 0327 gauche, 0327 droite, 0328 gauche (6 demi-pages « H » du crible,
  consécutives). Copie au net attendue : 0328 droite, 0329 gauche + droite, 0330 gauche (non classées « chiffre » par le crible ;
  0330 droite reprend le chiffre).
- Zone interdite au développement : vues 0321-0334 d'inv. 256 (garde de `crop_berlin.py`).
- Découpage (fait AVANT l'ouverture de la copie, sur les lignes CLAIR: du chiffre ; puis appariement mécanique par N° / date
  des intitulés de la copie) : si plusieurs lettres commencent dans les 6 moitiés, on garde toutes celles dont l'intitulé
  (N° ou date) se retrouve dans la copie 0328R-0330L, et seulement celles-là ; si l'appariement est impossible, on garde la
  DERNIÈRE lettre du chiffre. Le corps de copie des lettres non gardées est retiré du clair avant le gel.
- Copie introuvable, < 300 caractères, ou sans rapport avec le chiffre → « non concluant », sans substitution.
- Choix : plus longue suite de demi-pages chiffrées consécutives d'inv. 256 suivie de demi-pages non chiffrées, pour viser
  ≥ 40 mots décodés. Risque déclaré : inv. 363 contient aussi des lettres de 1800 ; B256-0325 peut doubler une lettre de 363.
  Les alignements d'inv. 363 utilisés ne portent que sur 1799 et jusqu'à 0198 (copie de 1800 L0198 comprise) ; si un doublon
  est découvert APRÈS la mesure, il est déclaré dans le bilan, sans changer le verdict.

## Développement (tout ce qui n'est pas la zone 0321-0334 d'inv. 256)
- Sources de la table : alignements d'inv. 363 (`alignements/*.tsv`, y compris lettres brûlées N09, L0109, L0127, L0198 :
  elles ne servent plus de test) ; table validée `TABLE-fusion-v3-fable.tsv` (1daded0d…) comptée comme UNE attestation
  « T363 » par code ; nouvelles paires d'inv. 255 et 256 (vues HD téléchargées à ≥ 9 s d'intervalle) transcrites en deux passes
  aveugles A/B + arbitre C (`CONSIGNE-PASSE-BERLIN.md` 0c1c4b64…, `REGLE-ARBITRAGE-BERLIN.md` 59f0e265…, fusion
  `scripts/fusion_berlin.py` 7999533e…), copies en clair selon `CONSIGNE-CLAIR-BERLIN.md` (254a2ad1…), alignées dans
  `berlin/alignements/<lettre>-align.tsv` (même format que les alignements d'inv. 363 : pos, page, ligne, code, valeur,
  confiance HIGH/MED/LOW, note) ; lettre N° 41 d'inv. 255 comprise.
- Comparaisons descriptives (hors mesure) : code français de 1808 (`inv319-fr/TABLE-FR-v1.tsv`) et codes de R1944
  (`inv255/ALIGN-R1944.tsv`, transcription Daniel).

## Construction de TABLE-BERLIN.tsv (règle fixée maintenant)
Colonnes : code, valeur, classe, n (attestations de la valeur retenue), N (attestations du code), lettres (liste), conflits
(autres valeurs : effectif). Attestation = une ligne d'alignement de confiance HIGH ou MED (code sans `?`, valeur sans `?`,
valeurs normalisées comme `table_v3.canon`), ou l'entrée T363. Valeur retenue = la plus attestée (égalité → classe LOW).
- **HIGH** : n ≥ 2, au moins 2 lettres (T363 compte comme une lettre), et n / N ≥ 0,8.
- **MED** : non HIGH, n ≥ 1 et n / N > 0,5.
- **LOW** : le reste (égalités, valeurs minoritaires, codes douteux). LOW n'entre pas dans la mesure.
Homophones : plusieurs codes peuvent porter la même valeur ; aucune contrainte d'unicité.
Table mesurée = `TABLE-BERLIN-HM.tsv` = sortie de `scripts/extrait_hm.py` (8ac8f696…) sur TABLE-BERLIN.tsv (HIGH + MED).

## Règle de gel
1. TABLE-BERLIN.tsv, TABLE-BERLIN-HM.tsv et le script qui construit la table : sha256 écrits dans `berlin/GELS-BERLIN.sha256`
   AVANT toute ouverture d'une moitié de B256-0325 (`crop_berlin.py` refuse la phase `chiffre` sans ce gel). Après le gel :
   aucun ajout, retrait ou changement de valeur ou de classe.
2. Chiffre de B256-0325 : deux passes aveugles + arbitre (mêmes consignes), fusion → `transcriptions/B256-0325-chiffre.txt`,
   sha256 dans GELS-BERLIN.sha256 AVANT l'ouverture de la copie (`crop_berlin.py` refuse la phase `clair` sans ce gel).
3. Copie : deux passes selon CONSIGNE-CLAIR-BERLIN.md → `clairs/B256-0325-clair.txt`, gelée (GELS-BERLIN.sha256) avant la mesure.

## Métrique et seuils (une seule exécution, depuis le dossier na-20108-363-bourdeaux-1799)
`/usr/bin/python3 -I berlin/scripts/mesure_berlin.py berlin/TABLE-BERLIN-HM.tsv berlin/transcriptions/B256-0325-chiffre.txt berlin/clairs/B256-0325-clair.txt 1800 200`
`mesure_berlin.py` sha256 **7b1943e12bc4e3bc83a733b1f5f6c95d2f9b660452db20d6f8f4cc7c66cb8a48** (copie à l'identique de
mesure_l255.py, en-tête seul changé). Score = LCS(mots décodés, mots du clair) / mots décodés ; témoins = 200 permutations des
valeurs entre codes de la table, graine 1800. `crop_berlin.py` sha256 **7ac773499db1463e4f4a4b4a591b203142b68c7a7db1ea8c3336e724a88f0cb0**.
**VALIDÉ seulement si score ≥ 0,85 ET score − max(témoins) ≥ 0,30 ET ≥ 40 mots décodés.**
« Non concluant » si < 40 mots décodés ou copie inexploitable ; sinon ÉCHEC. Jamais de seuil assoupli, jamais de nouvelle
mesure ; B256-0325 est brûlée après la mesure quel que soit le résultat.

## Interprétation fixée d'avance
- Validé : la table de Berlin lit une lettre de 1800 jamais vue → même code de Berlin en 1799 (inv. 255, 363) et 1800 (inv. 256),
  table utilisable sur R1944 (1801) à titre descriptif.
- Échec avec écart ≥ 0,30 : code commun probable, table trop imprécise ; pas de preuve.
- Échec avec écart < 0,30 : code changé en 1800, ou table fausse.
- Non concluant : trop peu de mots ou copie inexploitable.
