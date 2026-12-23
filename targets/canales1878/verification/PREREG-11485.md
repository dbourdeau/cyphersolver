# PREREG — catalogue Bourdeau n° 11485 (AHSEDENA XI/481.4/9921, Servando Canales → Ministre de la Guerre, 1878)

Date : 2026-12-22 (après-midi CET). Agent Opus 5.5 (fil 🔓). Écrit et haché AVANT toute construction de clé et tout décodage des cibles.

## Ce qui a été vu avant ce protocole (déclaré)
- PDF Memórica exp. 9921 (49 p., SHA-256 a265c7e3…). Planche-contact 20 dpi de tout le PDF ; vues 150 dpi de p. 5, 6, 7, 13
  (rendues par la session du matin), rendus 150 dpi de p. 13, 14, 29, 30, 40, 41, 46, 47 (non lus à ce stade).
- Repérage du matin (HANDOFF) : paire d'époque p. 5-6 (chiffré, Matamoros 30/4/1878) / p. 7 (clair d'époque, « En Davis se dice… »),
  alignement de tête vérifié sur ~15 groupes (e = 8, 9, 10 ; n 26 ; d 18, 40 ; a 5 ; s 32, 54 ; i 11, 12 ; c 17 ; q 29 ; u 4).
  Système : substitution homophonique, nombres 1-59, séparés par des points.
- Aucune autre page chiffrée n'a été transcrite ni décodée.

## Portions
- P : paire p. 5-6 / p. 7 — apprentissage (clé K0 tirée de l'alignement chiffré ↔ clair d'époque).
- A : télégramme(s) chiffré(s) p. 13 (et suite p. 14 s'il y en a) — apprentissage (K1 = K0 + valeurs nouvelles établies sur A).
- **H : télégramme chiffré p. 40 (et suite p. 41) — PORTION TENUE À L'ÉCART.** Ne sert à rien (ni clé, ni lecture) avant la mesure.
- Autres pièces chiffrées (p. 29, p. 46, et 9925 Canales) : lecture après la mesure seulement ; non comptées dans la mesure.
- Si p. 40 n'est pas dans le même système (nombres hors 1-59 ou structure différente), H passe à p. 29, puis p. 46, dans cet ordre,
  et ce changement est consigné.

## Étapes
1. Transcription de P, A, H (groupes chiffrés + mots en clair intercalés ; ? = chiffre douteux), gelée SHA-256 + horodatage RFC 3161.
2. Clé K1 (P + A seulement), gelée SHA-256 + RFC 3161. Toute correction après la mesure = K2 avec avenant ; la mesure reste celle de K1.
3. Mesure UNIQUE sur H :
   - Si un clair d'époque de H existe dans l'expédient (déchiffrement interligne ou page jointe) : mesure principale =
     accord caractère par caractère entre H décodé par K1 et ce clair (lettres alignées par programmation dynamique, accord = lettres
     identiques / groupes chiffrés de H). Témoins idem.
   - Sinon : couverture lexicale, script scripts/measure.py adapté (même algorithme qu'en 11486) : chaque suite de groupes entre deux
     mots en clair est décodée par K1, normalisée (accents ôtés, j→i, ñ→n), segmentée par programmation dynamique en mots de
     `lex/lexicon_es_v1.txt` (SHA a404de88…) + mots de ≥ 2 lettres, plus « a y e o u » ; score = lettres couvertes / lettres.
4. Témoins : 200 clés obtenues en permutant au hasard les valeurs de K1 entre ses nombres (graine 1878), même mesure.
5. Critère (fixé ici) : score K1 ≥ 0,85 ET ≥ meilleur témoin + 0,30. Accord en mots rapporté, non décisif.
6. Lecture : fiche sûrs / probables {x} / restitués [x] / irrésolus ‹…›, règle des 95 % ; orthographe du chiffre gardée.

## Limites déclarées
- La paire P sert à la clé : elle n'est pas une portion tenue à l'écart.
- Profil cyphersolver : « decoded, not read » quoi qu'il arrive (pas de reading_review de notre main).
