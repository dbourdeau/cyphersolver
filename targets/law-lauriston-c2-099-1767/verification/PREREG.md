# PREREG — ANOM COL C2 99, Law de Lauriston au duc de Praslin, Pondichéry « 20 8bre ? 1767 » (vues 084-089)

Écrit le 21/12/2026, AVANT toute transcription des vues 086-089 et AVANT tout calcul. Haché (SHA-256 dans PREREG.sha256) avant la suite.
État au moment de l'écriture : seules des vignettes de 420 px des vues 086-089 ont été regardées (mise en page : nombre de rangées, place des gloses). Aucune glose n'a été lue, ni à cette taille, ni plus grande.

## Matériau
- Images : ../RECUS-ARCHIVES/anom-C2-099-law1767/img/C2-099_HD_084…090.jpg (SHA256SUMS vérifié OK le 21/12). Usage privé ANOM. Recadrages par `sips` dans le scratchpad de session seulement.
- Chiffre : rangées de nombres séparés par des points, vues 086 (bas), 087, 088, 089 (haut), avec glose d'époque en interligne.

## Découpage décidé MAINTENANT (avant lecture de toute glose)
- **A (apprentissage)** = toutes les rangées chiffrées des vues 086, 087 et 089.
- **H (tenue à l'écart)** = toutes les rangées chiffrées de la vue **088**, entière.
- Ordre de travail imposé :
  1. transcrire A (codes + gloses), geler (SHA-256) ;
  2. construire la clé K_A à partir de A seul, la geler (SHA-256) ; geler aussi les copies des clés externes (K_V5, K_F5A) ;
  3. SEULEMENT ENSUITE transcrire la vue 088 (codes puis gloses), geler H (SHA-256) avant toute application d'une clé ;
  4. mesurer, une fois par hypothèse.
- Dans H n'entrent que les codes placés sous une glose (sélection par présence de glose, pas par contenu) ; codes non glosés et nombres illisibles (`?`) retirés de la référence et du flux.

## Hypothèses (nommées avant calcul ; une seule mesure chacune)
- **H1** : la table de C2 95 (pondichery1759, `targets/pondichery1759/K_glosses_partial.tsv` à origin/main 848681edd84 = tableau V5, 49 entrées) lit H.
  Conversion fixée : toutes les lignes gardées quel que soit le grade ; valeur = premier mot avant « / » ; code répété (79) : on garde le grade le plus haut (human-confirmed > sure > probable > doubtful) ; entrées à plusieurs nombres (946.321.120…) appliquées par plus long appariement en tête.
- **H2** : la table K_A apprise sur la portion A de C2 99 lit H.
  Méthode fixée : clé faite à la main à partir des couples code → glose explicitement alignés dans la transcription de A (glose écrite au-dessus/au-dessous du nombre) ; valeur = glose majoritaire du code (égalité : première occurrence) ; groupes à plusieurs nombres pour un mot = entrée à plusieurs nombres ; aucun réglage après la mesure.
- **H3** (ajoutée avant calcul, parce que la finale de la minute ANOM COL F5A 45 v113 dit que Law « se servira du chiffre qui lui a été remis en 1766 ») : la clé du « chiffre de l'Inde 1766 » reconstruite dans `../missions-f5a45/cryptanalysis/K_AB_key.tsv` (SHA-256 6e1db28a…, brouillon EM, colonne `value`) lit H.

## Mesure (identique pour les trois)
- Script : scripts/measure.py (repris de missions-f5a45/cryptanalysis/validate_norm.py : normalisation minuscules, sans accents, j→i, v→u, y→i, lettres a-z seules ; alignement Needleman-Wunsch en bande ; accord caractères = lettres de la glose couvertes par une lettre identique du déchiffrement / lettres de la glose). Ajout : plus long appariement en tête pour les entrées à plusieurs nombres. Code inconnu → `#`.
- Référence : gloses de H transcrites (normalisées), dans l'ordre.
- Témoins : 200 tables obtenues en permutant les valeurs de la clé entre ses entrées (graine 20261221).
- **Critère de succès (pour chaque hypothèse)** : accord caractères S ≥ 0,85 ET S ≥ meilleur témoin + 0,30. Sinon ÉCHEC, rapporté tel quel ; aucun ajustement ni seconde mesure.
- Rapporté aussi (sans valeur de critère) : couverture (part des codes de H présents dans la clé), accord mots, exactitude sur codes couverts.

## Ce qui ne sera pas fait
- Pas de lecture « inédite » revendiquée : la glose d'époque est un déchiffrement existant (statut EXISTING).
- Pas de publication, pas de PR, pas d'envoi.
