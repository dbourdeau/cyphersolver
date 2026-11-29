# PREREG — mesure unique de la clé Nevers n° 46 (sans retouche) sur une lettre de Pisany tenue à l'écart — 28/11/2026 (agent Opus)

Haché (SHA-256) AVANT toute transcription du chiffre de la portion et AVANT tout décodage.

## Ce qui a déjà été vu (honnêteté)
- Vignettes 600 px de fr. 3983 (Gallica btv1b9059406b) vues 17-30 et 295-302, pour repérer les pièces.
- Images pleine résolution (IIIF max, ≈ 2450 × 3500) téléchargées sur SPOF_2 pour les vues 23, 24, 27, 28, 297, 298 (SHA-256 dans gel/PROVENANCE.tsv).
- Une seule découpe vue à 1400 px : haut de la vue 27 (f. 13r, lignes 1-25 environ), pour voir la structure. Constat : chiffre en
  nombres à 2 chiffres, barres au-dessus, déchiffrement de l'office écrit EN INTERLIGNE au-dessus des nombres. Aucune valeur de la clé
  appliquée, aucun décodage, même mental, n'a été fait.

## Clé (gelée, inchangée)
`gel/key46.txt` = `targets/nevers1593/key46.txt` de dbourdeau/cyphersolver au commit e6e5a5d8c4 (SHA-256 82e60e80…0a41).
Clé n° 46 de la collection Nevers (BnF fr. 3995 f. 87, « Chelles, octobre 1592 ») : repérée et publiée comme clé des lettres de
Pisany par Satoshi Tomokiyo (Cryptiana, page « Nevers ») ; transcrite en pleine résolution dans le dépôt de Daniel Bourdeau.
Aucune valeur ajoutée, aucune convention nouvelle hormis celles écrites dans `tools/measure_pisany.py` (1 chiffre seul = nulle).

## Portion tenue à l'écart
- Lettre de Jean de Vivonne, marquis de Pisany, au duc de Nevers, Vérone, 13 janvier 1593, BnF fr. 3983 n° 3-4 (« avec chiffre et
  déchiffrement, en double expédition »). **Portion = 2ᵉ expédition, f. 13r-v (vues Gallica 27-28)** : toutes les lignes en nombres qui
  portent un déchiffrement interlinéaire. La 1ʳᵉ expédition (f. 11r-v, vues 23-24) reste RÉSERVÉE (lecture après la mesure).
- Antériorité (28/11) : la lettre n'est dans aucun fichier du dépôt de Daniel (catalogue, leads, targets : aucune mention de fr. 3983
  n° 3-4) ; Tomokiyo la cite comme exemple de la clé n° 46 sans en donner le texte ; jamais transcrite ni décodée par nous.
  Le déchiffrement de l'office est d'époque : le CONTENU de la lettre est EXISTING ; il sert ici de référence, pas de lecture nouvelle.

## Transcription (avant tout décodage)
1. Chiffre : `gel/CT-f13.txt`, conventions de decode46.py (`_` barre, `:` deux points, `?` illisible, une ligne du manuscrit par
   ligne). Transcrit nombre par nombre sur découpes de la pleine résolution, SANS lire l'interligne. Haché dès la fin (horodatage.txt).
2. Référence : `gel/REF-f13.txt` = le déchiffrement interlinéaire de l'office sur les mêmes lignes, transcrit ensuite, tel qu'écrit
   (‹…› = illisible, exclu). Haché avant la mesure.
3. Écart déclaré d'avance : une seule passe (pas deux passes aveugles + arbitre, faute de budget), et le transcripteur a l'interligne
   sous les yeux (il est sur la feuille). Ce biais est rapporté avec le résultat.

## Gel et publication (convention #1014)
`PROTOCOL_v1.json` + `MANIFEST_v1.sha256` (freeze.py, copie locale de PR #1014) : PREREG, clé, CT, REF, outils. L'agent S'ARRÊTE.
L'orchestrateur publie l'empreinte du manifeste sur l'issue #1023, puis relance pour la mesure.

## Mesure (une seule, après publication) : `python3 -I tools/measure_pisany.py gel/key46.txt gel/CT-f13.txt gel/REF-f13.txt 1593`
- S = accord en caractères (difflib 2M/(|déc|+|réf|), normalisation a-z, j→i, v→u, y→i).
- 200 témoins : graine 1593, valeurs permutées à l'intérieur de chaque série (A, B, D, P).
- **PASS si S ≥ 0,85 ET S ≥ meilleur témoin + 0,30 ET ≥ 250 groupes** ; sinon FAIL (ou NON MESURABLE si < 250 groupes).
- Accord en mots rapporté, non décisif. Portion grillée après la mesure. Jamais rétroactif.

## Après la mesure
Lecture de la 1ʳᵉ expédition (f. 11) et de la lettre de Padoue (23/3/1593, fr. 3983 n° 81, vues 297-298) contre leur déchiffrement
d'époque = EXISTING (contrôle de la clé et des habitudes de chiffrement, pas lecture nouvelle) ; puis relecture des deux lettres de Nevers
à Pisany (fr. 3985 f. 209, fr. 3986 f. 168) avec ce qui aura été appris ; fiche sûrs / {probables} / [restitués] / ‹irrésolus›,
règle de Daniel (95 %). Aucune image publiée hors Gallica (« Source gallica.bnf.fr / BnF »).
