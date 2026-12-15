# PREREG pau-chauni-1567 v1 — 02/12/2026, AVANT la mesure sur le verso
Objet : rapport de l'espion « Chauni », sept. 1567 (Musée national et domaine du château de Pau, P.65.27.1 ; photographies B. Lécussan). Aucun clair d'époque ni édition connus → pas de référence pour un accord en caractères.
- Relevé aveugle : transcription/RELEVE.txt (sous-agent sans valeurs ni notes antérieures), gelé par transcription/SHA256-RELEVE.txt.
- Clé : KEY-v1.json, construite sur le RECTO seul (R01-R44), famille Fourquevaux 1568 + contexte du clair.
- Test : le VERSO (V01-V13, groupes chiffrés ≈ 326 signes).
- **Écart déclaré avant mesure** : (1) un premier agent (interrompu, ENOSPC) avait vu le recto avant le relevé aveugle et proposé des valeurs ; il n'avait pas transcrit le verso. (2) Par erreur, un décodage du verso avec la clé d'amorce KEY-v0 (24 valeurs) a été AFFICHÉ avant ce PREREG. Aucune valeur de KEY-v1 n'a été choisie d'après le verso ; les signes qui n'apparaissent qu'au verso restent « # ». La valeur probante de la mesure est donc réduite.
- Mesure faute de référence (adaptation déclarée du protocole maison) : **couverture lexicale** = part des lettres décodées du verso couvertes par des mots de LEXIQUE.txt (6 084 formes normalisées, ≥ 2 lettres, fréquence ≥ 2, tirées de Douais, Lettres de Charles IX à Fourquevaux, 1897, OCR archive.org, + clair du recto), découpage optimal par programmation dynamique, groupe chiffré par groupe ; normalisation u=v, i=j=y, lettres doublées réduites ; signe inconnu → « # » (jamais couvert).
- Témoins : 200 clés par permutation des valeurs entre signes (graine 1567), même mesure.
- Critère : RÉUSSITE si couverture ≥ 0,85 ET ≥ meilleur témoin + 0,30. UNE seule mesure :
  python3 -I tools/mesure.py KEY-v1.json transcription/RELEVE.txt LEXIQUE.txt --mesure
- La lecture par le sens (règle des 95 %) se fait ensuite dans FICHE-LECTURE.md, sur recto + verso.
