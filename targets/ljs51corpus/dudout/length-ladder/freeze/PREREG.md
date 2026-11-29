# PREREG — ljs51-echelle : courbe de réussite du solveur par mots selon la longueur (règle d'Ibn ʿAdlān)

Rédigé le 28/11/2026 vers 23 h UTC avant toute mesure sur les chaînes de l'échelle. Agent : campagne LJS 51, brief B
(Claude Opus 5.5 pour Brice Dudout). Base des données : dbourdeau/cyphersolver `d8ac608093e1149f9456eaa2c99bb456ca0abc92`
(`targets/ljs51corpus/` identique à `origin/main` = `ff183e6da8` au 28/11, diff vide).

## Antériorité
- Daniel Bourdeau : 199 clés `keys_eye/` tirées du clair du compilateur, « not independently confirmed » ; seul 48r.8 aveugle
  (`targets/ljs51f48r/`).
- Nous : piste 2 `ljs51-aveugle` (#1055 en préparation ; 6/16 validées, solveur de caractères ; première mesure de la
  règle sur 18 chaînes) et `ljs51-22r1-61r3` (solveur par mots, 8/10 chaînes fraîches validées à 89-130 signes ;
  empreinte 3674e420… postée sur #1023, issuecomment-7244936167).
- Nouveau ici : seulement la liste de chaînes (plus courtes, 40-85 signes) et ce PREREG. Solveurs, modèles et réglages
  sont repris TELS QUELS (sha256 identiques à ceux du MANIFEST de ljs51-22r1-61r3, vérifiés le 28/11).

## Question
Ibn ʿAdlān (XIIIᵉ s.) tient qu'un texte chiffré doit compter environ 90 lettres pour être cassé. Avec le solveur par mots
gelé, le taux de réussite chute-t-il sous ~90 signes, sur des chaînes réelles du XIVᵉ s. jamais mesurées ?

## Chaînes (`transcriptions/SELECTION.tsv`, `scripts/selection3.py`, tirage graine 2812)
- Éligibles : `keys_eye` présent, séparateurs présents (le solveur par mots les exige), clair du compilateur présent
  (`chains_all.json`, `answered == "yes"`), 40-100 signes.
- Exclues : toute chaîne citée dans `ljs51-aveugle/` (sauf `inventaire.tsv`, inventaire global du volume) et dans
  `ljs51-22r1-61r3/` (`EXCLUES-deux-dossiers.txt`, 57 identifiants) ; les chaînes citées par nos autres pistes LJS 51
  (`EXCLUES-autres-pistes.txt`, 98 identifiants, sources dans `EXCLUES-autres-pistes.SOURCES.txt`) ; les chaînes
  d'al-Mutarjim (piste correspondants) et les folios des pistes en cours.
- Tranches 40-55, 56-70, 71-85, 86-100 ; 7 chaînes par tranche, dans l'ordre `random.Random(2812).shuffle` de la liste
  triée ; une chaîne dont plus de 5 % des 12-grammes du clair figurent dans le corpus du modèle ou du lexique est sautée.
- **La tranche 86-100 est vide** : ses chaînes à séparateurs ont toutes été mesurées par ljs51-22r1-61r3 (ou exclues).
  Le point d'ancrage ≥ 89 signes est donc le résultat déjà publié (8/10), non remesuré.
- Résultat (21 chaînes) :
  - 40-55 : 29r.4 (55), 106r.11 (42), 97v.2 (43), 5r.12 (51), 86v.9 (41), 102r.12 (41), 71r.10 (48) ;
  - 56-70 : 2v.3 (67), 88r.12 (66), 69r.12 (68), 45v.13 (67), 81v.6 (68), 28r.2 (70), 45r.2 (60) ;
  - 71-85 : 34r.8 (77), 29v.2 (76), 32v.3 (76), 80v.9 (73), 97r.1 (76), 36r.11 (74), 25v.4 (72)
    (sautées pour fuite : 58r.11, 10r.2, 56r.4, 26v.11, 90v.12, 83v.12).
- Le clair n'a été lu que par script (éligibilité, fuite) et n'a jamais été affiché.

## Entrée
`transcriptions/<chaîne>.sig` = `cipher_lines` de `keys_eye/<chaîne>.json` seul ; `|` = séparateur (lecteur
`sigparse.py` de la piste 2).

## Solveurs et modèles (inchangés)
- MOTS (décisif) : `ljs51-22r1-61r3/scripts/salex`, mode 0, ρ = −5, λ = 8, lexique `ljs51-22r1-61r3/modele/lex.bin`,
  4-grammes `ljs51-aveugle/modele/lm4_sp.bin`.
- CARACTÈRES (rapporté, non décisif) : `ljs51-aveugle/scripts/sa`, λ = 8.
- 20 relances × 500 000 itérations, sens direct et inverse (le meilleur objectif décide), graine 2811, témoin i : graine
  2811+i, mélange `random.Random(2811·100003+i)`, séparateurs conservés. La fonction `job` de `mesure3.py` est identique
  octet pour octet à celle de `mesure2.py`.

## Mesure unique (`scripts/mesure3.py`)
- Refuse de tourner sans `--hash-poste=<URL>` ou si `mesure/RESULTATS.tsv` existe ; vérifie le MANIFEST.
- Accord en caractères = lettres appariées (difflib, autojunk=False) / la plus longue des deux (lettres seules), contre
  `chains_all.json` → `plaintext.text` normalisé.
- 200 témoins par chaîne et par solveur.
- **Critère par chaîne** : accord ≥ 0,85 ET ≥ meilleur témoin + 0,30. Accord en mots rapporté, non décisif.
- **Verdict sur la règle (solveur MOTS)** :
  - CONTREDITE si ≥ 4/7 chaînes de 40-55 signes sont validées ;
  - SOUTENUE si le taux global (21 chaînes, 40-85) est < 50 % ET taux(40-55) ≤ taux(71-85) ;
  - sinon INDÉTERMINÉ.
- Rapporté, non décisif : taux par tranche pour les deux solveurs ; L50 d'une logistique ajustée (grille) ; comparaison
  avec les 89-130 signes de ljs51-22r1-61r3 (8/10).
- Prédiction déclarée (non décisive) : réussite rare à 40-55, partielle à 71-85.
- Pas de seconde mesure ; aucun paramètre changé après le résultat.

## Biais et écarts déclarés
1. Classes de signes de Daniel faites en connaissant le clair (favorise le cassage).
2. Le lexique peut contenir des mots isolés de vers du recueil (fuite par 12-grammes contrôlée ≤ 5 % seulement).
3. ρ et λ ont été réglés sur des chaînes de 89-336 signes : un réglage pour chaînes courtes pourrait faire mieux ; ce
   test mesure le solveur tel quel.
4. Tranche 86-100 vide (voir plus haut) : la courbe s'arrête à 85 signes pour les chaînes neuves.
5. Gel par MANIFEST sha256 posté sur #1023, et non `freeze.py` (#1014), comme les deux pistes précédentes.
6. Les solveurs et modèles restent dans leurs dossiers d'origine ; leurs sha256 sont repris dans ce MANIFEST.
