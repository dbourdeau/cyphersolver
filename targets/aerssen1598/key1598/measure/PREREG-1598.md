# PREREG — clé Aerssen 1598 (NA 3.01.14 inv. 2016) — mesure unique sur portion réservée
Rédigé le 09/12/2026 AVANT toute ouverture des vues 0012-0020 (réservées par RESERVATION-1598.md, horodatée DigiCert 2026-12-08 23:31:41 GMT).

## Clé gelée
KEY-1598.tsv : 149 labels construits par build_key.py (vote majoritaire, alternatives ≥ 2 attestations) à partir de 1 159 paires
jeton ↔ morceau d'époque segmentées par trois transcripteurs (sous-agents Opus) sur les lettres d'entraînement :
7 juin (liste d'époque à repères), 14 juillet, 10 août (dont le feuillet 0031 déjà mesuré le 08/12), 11 septembre, 9 octobre ;
+ 50 labels de repli tirés de la clé aerssen1601 publiée (non attestés en 1598). ALIAS-1598.tsv : équivalences de notation.

## Portion réservée et transcription
Lettres des 13 et 19 juin 1598 (vues 0012-0014, 0018-0020) et leurs listes d'époque (0015-0016). Transcription et segmentation par UN
sous-agent Opus neuf, aveugle à la clé (CONSIGNE-TRANSCRIPTION-RESERVEE.md) ; il ne voit que ces vues. Son PASSAGES.tsv est figé tel quel
(sha256 consigné avant le calcul). Je n'ouvre pas les vues 0012-0020 avant la mesure.

## Score (mesure_1598.py, exécuté une seule fois)
S = part des paires (jeton, morceau d'époque) où la valeur de la clé gelée (ou une alternative) concorde ; morceaux '?', '-' exclus ;
label absent = échec ; règles d'accord et de normalisation dans l'en-tête du script (ſ→s corrigé par rapport à mesure_0031).
Témoins : 200 permutations des ensembles de valeurs entre labels (graine 1598).
**PASS si paires ≥ 60 ET S ≥ 0,85 ET S ≥ max(témoins) + 0,30.** Sinon ÉCHEC, publié comme tel.

## Écarts déclarés d'avance
- Le diagnostic de validation croisée (une lettre d'entraînement laissée de côté, diag/) a servi à ajuster le script AVANT gel
  (alias lscript→k conforme à la clé 1601, règle titres abrégés ≥ 6 car./sous-chaîne ≥ 5, repli sans barre). Résultats indicatifs :
  7 juin 0,847 ; 14 juillet 0,615 ; août-octobre 0,854. Le seuil 0,85 est donc atteignable mais non acquis.
- La segmentation d'une liste à phrases (sans glose par jeton) est elle-même une inférence du transcripteur : ses erreurs comptent contre la clé.
- Aucune retouche de clé, de script ou de transcription après le calcul ; une seule exécution.

## Empreintes sha256 des fichiers gelés
```
f9cd501d25d08017a30b3b47ede6b183d5cda7731e33631088bc41ac5f98d3a1  KEY-1598.tsv
fc3049cec59e510df00321614befd41df358290ff821c41aa00d62dd58ab42b0  ALIAS-1598.tsv
e678203191822ba5c261a91b9ff0f70dad0960fc006129646c03a164282c06a6  mesure_1598.py
547236c930c5a2ffb93e2b24544d2003f2230f2724dc79fef69d444f28c318d9  build_key.py
258371d6f059e10acf23a7f7dcd03f8a080eee20d0b4bca6d4d76420e90eadb2  CONSIGNE-ENTRAINEMENT.md
5709a5a053da3c55e20c0c3b95d7cc64f46bcaa4bd09427759d99eddd1aecb62  CONSIGNE-TRANSCRIPTION-RESERVEE.md
3856640d866cd972d69f3fee2b145c0da57af43666ed3470ed431b96404dc172  train/PASSAGES-0607.tsv
925b42b94680b24670c8c6094ffa4a94a26e05a11af2acce62d45d181eee0a5a  train/PASSAGES-1407.tsv
68fb8127674b8d94c05c95860311af659cc8be6a7ec3e714657160921e0d2c6e  train/PASSAGES-aug-oct.tsv
219f2b1065b3a17c7a021d1a6d14500efb8ba05d72ef36bee9850404c499557d  RESERVATION-1598.md
86d88c4ff2f5413e6d877b83f3fe773e78020292e19e691bdfb5990445d3e1d9  ../CARTE-2016.tsv
53176811a142294effa86b858fc514c79455fc7fc32f70ce10d58fa7bef347a1  ../ref/aerssen1601/key.tsv
```
