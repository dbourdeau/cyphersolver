# PREREG — martelli-roma-1496 (catalogue Daniel 11297, PR ouverte #2759 ; BNCF Ginori Conti 29.91.e, c. 62r)
Agent Opus 5.5, 19/12/2026. Écrit APRÈS la transcription passe A (transcription/c62r_passA.txt) et AVANT toute statistique
de fréquence, tout décodage, toute recherche de clé. Aucune clé connue (vetting de Daniel : « No key for Martelli or Bonsi held or found in the volume »).

Fait avant ce protocole : transcription à l'œil ; en la faisant, j'ai remarqué (sans rien calculer ni décoder) qu'une suite de
8 signes revient (F+cJeoo3, L05/L09/L16) et que dU est très fréquent. Ces observations portent sur T et L16-L21 ; les lignes
L12-L15 n'ont fait l'objet d'aucune hypothèse de sens : c'est pourquoi elles sont choisies comme portion tenue à l'écart.

## 1. Portions (signes chiffrés seulement : clair {…} et biffés [x: …] retirés, blancs retirés ; fonction cipher_stream)
- Apprentissage T = lignes L02-L11 et L16-L21. Toute recherche de clé (fréquences, recuit, cribs, sens) UNIQUEMENT sur T
  (et sur le clair de la lettre et des lettres sœurs cc. 60-63, qui ne sont pas chiffrées).
- Tenue à l'écart H = lignes L12-L15. Interdit : statistique, décodage ou lecture « par le sens » de H avant la mesure.

## 2. Clé
- Table signe -> chaîne (lettre(s), ou '' pour une nulle), produite sur T seul, gelée par SHA-256 (KEY.tsv) AVANT la mesure.
- Gate : T décodé doit atteindre une couverture lexicale S_T >= 0,55 et se lire en italien sur >= 3 lignes suivies. Sinon pas
  de mesure, H reste neuve.

## 3. Mesure UNIQUE sur H
- Programme : scripts/lexmeasure.py (SHA ci-dessous), lexique build_lexicon() (SHA c24b3739…), MINL 4.
  Calibration faite sur du clair seulement (acciaiuoli1513/191-clear.txt, exclu du lexique) : couverture 0,798 sur 600 lettres.
- Décodage de H avec KEY.tsv ; signe absent de la clé -> '#'.
- 200 témoins : mêmes signes, valeurs de la clé permutées entre entrées, graine 19122026, même H.
- **Succès si S_H >= 0,55 ET S_H >= max(témoins) + 0,20.** Sinon échec. H grillée dans tous les cas.
- Rapporté en plus (non décisif) : moyenne des témoins, accord en mots après lecture.

## 4. Écarts connus au protocole, dits d'avance
- Une seule transcription (pas de passe B aveugle) : la résolution de l'image (~1 000 px de large) laisse des signes douteux.
- Critère adapté au chiffré seul (couverture lexicale, précédent bianco-1466 / trezzo-1464) au lieu de l'accord caractères
  >= 0,85 / +0,30, qui suppose un clair de référence.
- Gel local seulement (SHA-256 dans ce dossier) : le manifeste n'a pas quitté la machine (convention #1014 non remplie ;
  interdit de pousser dans ce brief).
