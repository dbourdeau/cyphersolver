# PREREG — catalogue Bourdeau n° 11486 (AHSEDENA XI/481.4/9925, Mier y Terán → Ministre de la Guerre, 1879)

Date : 2026-12-22 ≈ 05:50 CET. Agent Opus 5.5 (fil 🔓). Écrit et haché AVANT tout décodage des cibles.

## Ce qui a été vu avant ce protocole (déclaré)
- PDF Memórica exp. 9925 (59 p., SHA-256 97eaca87…). Vues à 150 dpi : p. 19-21, 26-32 ; planche-contact 40 dpi de tout le PDF.
- Paire d'époque p. 31 (télégramme chiffré du 8/4/1879, Mier y Terán) / p. 32 (clair d'époque) : alignée à la main.
  Clé K0 tirée de cette seule paire (substitution homophonique à 2 chiffres, ≈ 45 valeurs) ; structure observée :
  le chiffre des unités désigne la lettre à l'intérieur de trois familles de dizaines {6,7,8}, {2,3,9}, {1,4,5}.
- En regardant p. 21 (27/2/1879, 2ᵉ télégramme), l'agent a vérifié de tête que « 83.37.39.62.31.69.62.91.58.61.39.66.38.76.58.62.34 »
  donne « comandante militar » (83 = c, 91 = n par la structure) et « 63.53.61.52.58.72 » ≈ « cuesta » (52 = s). Rien d'autre décodé.
- Aucune des quatre cibles n'a été transcrite à ce stade.

## Cibles et portions
- T1 : 27/2/1879, 1ᵉʳ télégramme (PDF p. 19-20) — apprentissage.
- T2 : 27/2/1879, 2ᵉ télégramme (p. 21) — apprentissage.
- T3 : 20/3/1879, trois formulaires (p. 28-30) — apprentissage.
- T4 : 16/4/1879 (p. 26-27) — **PORTION TENUE À L'ÉCART**. Elle ne sert à rien (ni clé, ni lecture) avant la mesure.

## Étapes
1. Transcription de T1-T4 (groupes chiffrés + mots en clair intercalés, ? = chiffre douteux), gelée SHA-256.
2. Clé K1 = K0 + valeurs nouvelles établies sur T1-T3 seulement (structure des familles + contexte), gelée SHA-256.
   Toute correction après la mesure = K2 avec avenant ; la mesure reste celle de K1.
3. Mesure UNIQUE sur T4 : chaque suite de groupes chiffrés entre deux mots en clair est décodée par K1 ; segmentation
   par programmation dynamique en mots du lexique `lex/lexicon_es_v1.txt` (SHA a404de88…; mots ≥ 2 lettres, plus « a y e o u »),
   maximisant les lettres couvertes. Score caractères = lettres couvertes / groupes chiffrés de T4 (un groupe non clé = non couvert).
   Accord en mots rapporté (non décisif) : part des suites entièrement couvertes.
4. Témoins : 200 clés obtenues en permutant au hasard les valeurs (lettres) de K1 entre ses numéros (graine 1879), même mesure.
5. Critère (fixé ici) : score K1 ≥ 0,85 ET ≥ meilleur témoin + 0,30.
6. Lecture : fiche sûrs / probables {x} / restitués [x] / irrésolus ‹…›, règle des 95 % (Daniel) ; orthographe du chiffre gardée.

## Limites déclarées
- Pas de clair d'époque pour les cibles : la mesure est une mesure de lisibilité contre témoins, pas un accord avec un clair.
- Paire de contrôle (p. 31-32) déjà utilisée pour K0 : elle n'est pas une portion tenue à l'écart.
