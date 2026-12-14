# PREREG — mesure unique, Ms 437 système A, f. 87r-87v → déchiffrement d'époque f. 88r

Rédigé par Claude (🔓), le 2026-12-02, AVANT tout décodage de f. 87 avec la clé. Haché et horodaté par freetsa (MANIFEST-PREREG-f87-v1).

## Ordre des gels (déjà horodatés)
1. Chiffré f. 87r + f. 87v, transcription aveugle (agents C et D) : MANIFEST-F87-CHIFFRE-v1, freetsa 18:29:41 GMT.
2. Référence f. 88r, déchiffrement d'époque, transcrite avant toute clé : MANIFEST-F88-CLAIR-v1, freetsa 18:30:44 GMT.
3. Clé `cle/KEY-SYSA-v1.json` et outils `tools/m2.py`, `tools/run_f87.py` : leurs sha256 figurent dans le manifeste de ce PREREG. La clé est gelée en même temps que ce PREREG, et après les gels 1 et 2.

## Construction de la clé (apprentissage)
- Matériau : f. 92r-92v (chiffré, MANIFEST-CHIFFRE-v1) ↔ f. 93r (déchiffrement d'époque, MANIFEST-CLAIR-v1).
- Seuls les trois segments avant «del 1572» ont servi. Le segment après «del 1572» (holdout f. 92) n'a pas servi.
- Méthode :
  - les 6 sont retirés (ils sont nuls) ;
  - jetons de 2 chiffres ;
  - alignement monotone (EM avant-arrière, puis Viterbi contraint par la clé partielle) ;
  - valeurs fixées à la main à la lecture des alignements (homophones, syllabes de, di, ne, per, del, io, st, se, con, non, che, re ; nuls 11 à 18).
- 72 jetons ont une valeur.
- `logfreq` = fréquence d'apprentissage. Elle ne sert qu'à départager les découpages.
- **Écart déclaré « Sigismondo vu »** : deux outils exploratoires de phase 1 ont tourné sur le flux f. 92 entier, holdout compris. Il s'agit de la statistique des répétitions et de `ctx.py`. Ils ont fait voir la répétition de 16 chiffres `8044525054928056` (92r.06 et 92v.08, dans le holdout).
  - Aucune valeur de la clé n'a été tirée de ce contexte, mais le holdout f. 92 n'est plus vierge.
  - C'est pourquoi la mesure porte sur une autre lettre, f. 87/88, jamais décodée.
- Calibration sur l'apprentissage (dans l'échantillon, donc optimiste) :
  - score 0,681 ;
  - 200 témoins : max 0,221, moyenne 0,144.
  - On s'attend donc à ce que le seuil de 0,85 NE SOIT PAS atteint. Le seuil est maintenu tel que fixé par le fil.

## Mesure (une seule exécution : `python3 -I tools/run_f87.py <ms437> mesure-f87/RESULTAT-f87-v1.json`)
- Chiffré :
  - lignes 87r.01 à 87v.15 ; balises [..] retirées sauf [sus:chiffres] ; {a|b} → a ; chiffres seuls.
  - Le clair «F. Sarà annessa…» (87v.13) coupe le texte en 2 segments, 2774 et 143 chiffres. Le post-scriptum 87v.14-15 est inclus.
- Décodage `decode2` :
  - retrait des 6 ;
  - découpage par programmation dynamique en jetons de 2 chiffres, notés logfreq (non vu : `unseen`), saut d'un chiffre −8 ;
  - un jeton connu donne sa 1re valeur ; un jeton inconnu ne donne rien.
- Référence :
  - texte f. 88r, développements [ ] gardés, (?) retirés ;
  - minuscules, j→i, v→u, lettres seules : 1972 lettres.
  - Elle est très abrégée et commence en cours de phrase.
- Score :
  - lettres doublées réduites dans les deux textes ;
  - lettres appariées par `difflib.SequenceMatcher(autojunk=False)`, divisées par la longueur de la référence.
- Témoins : 200 clés obtenues en permutant les valeurs entre jetons (graine 1637), même décodage.
- **Critère (réussite si les deux sont vrais)** :
  - score ≥ 0,85 ;
  - score − max(témoins) ≥ 0,30.
- Aucun réglage après la mesure. Toute mesure ultérieure sera déclarée comme nouvelle (v2), avec ce résultat-ci publié.
- Si la mesure échoue, la lecture des passages sans déchiffrement d'époque (étape 5) n'est PAS faite.
