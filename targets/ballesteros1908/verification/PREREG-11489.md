# PREREG — catalogue Bourdeau n° 11489 (AHSEDENA XI/481.4/14710, Luis Ballesteros, Ciudad Juárez → 2ᵉ Zone militaire, juin-juillet 1908)

Date : 2026-12-22 ≈ 10:15 CET. Agent Opus 5.5 (fil 🔓). Écrit et haché AVANT toute transcription et tout décodage des cibles.

## Ce qui a été vu avant ce protocole (déclaré)
- PDF Memórica exp. 14710 (118 p., SHA-256 4641a49a…), rendu 150 dpi ; planches-contact de tout le PDF (lecture des en-têtes seulement).
- Vu à l'œil à 150 dpi, sans transcrire : p. 2, 3, 4, 8 (clair, Durango), 9. En regardant p. 2, l'agent a remarqué de tête que
  « 9.38.40.6.23.16 » pourrait faire « anoche » si 9 = a, 38 = n, 40 = o (valeurs prises sur p. 84). Rien d'autre décodé.
- Déchiffrements d'époque au crayon (lettres écrites au-dessus des groupes), lus et alignés à 300 dpi : p. 84 (10/7/1908, n° 5),
  p. 86 (10/7, n° 4), p. 88 (11/7, n° 7 ; avec la note en bas « treinta y tres pres. »). Clé K0 tirée de ces trois seules pièces.
  Structure observée : substitution homophonique à nombres 1 à ~64, une lettre par nombre, valeurs grossièrement rangées
  dans l'ordre alphabétique (a 7-9, d 13-15, e 16-18, i 26-27, n 38-39, r 47-49, s 51-52, t 53, u 55-56) avec des exceptions
  (c = 4 et 6). Mots en clair mêlés aux groupes. Système DIFFÉRENT de celui de 1879 (n° 11486 : familles de dizaines).

## Cibles et portions
- Pièces : les télégrammes chiffrés de Ballesteros listés par la fiche (PDF p. 2-4, 9-11, 28-29, 32-35, 44-47, 54-57, 61-63,
  65-71, 84, 86, 88-89, 97, 99). Les autres télégrammes chiffrés du dossier (Mexico/Mier, Cosío, Parral, Ascensión…) ne sont
  pas des cibles de ce protocole ; ils peuvent servir après la mesure.
- Apprentissage : toutes les pièces sauf la portion tenue à l'écart.
- **PORTION TENUE À L'ÉCART : le ou les télégrammes chiffrés des PDF p. 65-66** (choisis sur la planche-contact, avant toute
  transcription, parce que longs et d'une main nette). Ils ne servent à rien (ni clé, ni lecture) avant la mesure.

## Étapes
1. Transcription de toutes les pièces (groupes + mots en clair, ? = chiffre douteux), y compris p. 65-66, gelée SHA-256
   AVANT la construction de K1. La transcription de p. 65-66 est faite sans la décoder.
2. Clé K1 = K0 + valeurs établies sur les pièces d'apprentissage seulement, gelée SHA-256. Toute correction après la mesure = K2.
3. Mesure UNIQUE sur p. 65-66 avec le script de 11486 (`scripts/measure.py`, adapté seulement pour le nom de la section) :
   chaque suite de groupes entre deux mots en clair est décodée par K1, segmentée par programmation dynamique en mots du lexique
   `lex/lexicon_es_v1.txt` (SHA a404de88…), score caractères = lettres couvertes / lettres décodées (groupe hors clé = non couvert).
   Accord en mots (suites entièrement couvertes) rapporté, non décisif.
4. Témoins : 200 clés obtenues en permutant au hasard les valeurs de K1 entre ses nombres (graine 1908), même mesure.
5. Critère (fixé ici) : score K1 ≥ 0,85 ET ≥ meilleur témoin + 0,30.
6. Fiche de lecture : sûrs / probables {x} / restitués [x] / irrésolus ‹…›, règle des 95 % ; orthographe du chiffre gardée.

## Limites déclarées
- Pas de clair d'époque pour la portion tenue à l'écart : mesure de lisibilité contre témoins, pas un accord avec un clair.
- Les trois pièces au crayon (p. 84, 86, 88) ont servi à K0 : ce ne sont pas des portions tenues à l'écart.
- Le lexique ne contient pas tous les noms propres ni toutes les formes (ex. « rurales » absent) : la mesure est prudente.
