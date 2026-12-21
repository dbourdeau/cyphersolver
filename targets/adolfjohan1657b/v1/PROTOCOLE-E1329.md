# PROTOCOLE — E 1329 (R7000017), dépêches chiffrées d'Adolf Johan à M. G. De la Gardie, avril-mai 1657

Fixé le 18/12/2026 AVANT toute transcription, avant toute lecture de la clé de la PR #2683 et avant tout calcul. Haché SHA-256 (PROTOCOLE-E1329.md.sha256). Toute modification ultérieure = écart déclaré dans MESURE.md.

## Matériau (fait observé à la consultation des images)
- D1 : 20/30 avril 1657, chiffré images 97 (droite) et 98 (gauche) ; Translat images 99-100.
- D2 : lettre des images 102-103 (date à lire, vers le 22 avril 1657) ; Translat : à établir (aucun repéré à ce stade).
- D3 : 26 avril 1657 (s.v.), chiffré images 107 (droite) et 108 (gauche) ; Translat images 105-106.
- D4 : 4 mai 1657, chiffré images 109, 110 (deux pages), 111 (gauche) ; Translat images 111 (droite)-112.
- Les dépêches sont en allemand avec des passages chiffrés insérés ; un « segment » = suite de nombres entre deux mots en clair.
- Langue du clair : **allemand** (et non suédois comme supposé au brief) ; le modèle de langue est remplacé par le **Translat d'époque** quand il existe.

## Étape T — transcription des nombres (gelée avant la clé)
- Deux lecteurs IA indépendants (sous-agents Sonnet neufs, R1 et R2), recadrages anonymisés (noms P01…), sans contexte historique, sans clé, sans Translat. Sortie : un segment par ligne, nombres séparés par des points, `?` pour un nombre illisible, ordre de lecture.
- Accord mesuré par alignement (difflib) des suites de nombres : proportion de jetons identiques sur le total de R1. Rapporté, non décisif.
- Arbitrage des désaccords par l'agent principal sur recadrage agrandi de l'image 4000 px, sans clé ; chaque arbitrage noté. Transcription arbitrée = TRANSCRIPTION gelée (SHA-256).

## Étape L — transcription des Translat
- Deux lecteurs IA indépendants (Sonnet neufs, R3 et R4), sans voir les nombres ni la clé. Texte allemand ligne à ligne, `‹…›` pour illisible.
- L'agent principal aligne, pour chaque segment chiffré, le passage du Translat correspondant (repéré par les mots en clair qui l'encadrent dans la dépêche). Ces passages, établis sans la clé, sont gelés (SHA-256) avant la mesure.

## Étape K — clé de #2683
- `targets/adolfjohan1657/key.tsv` au commit `332e70b324cff77421ac44ef8c81968a16952526` de la PR #2683 (Precatio), récupérée et hachée SHA-256 seulement APRÈS le gel des étapes T et L.

## Étape M — mesure unique
Normalisation des clairs : minuscules, lettres seules, u=v, i=j=y, ß=ss, ä/ö/ü → a/o/u.
1. **Couverture** = part des jetons de D1-D4 présents dans la clé (lettre ou nulle).
2. **Accord caractères** sur D1, D3, D4 : déchiffrement par la clé (nulles ôtées, codes inconnus = `?`) comparé au passage du Translat ; score = somme des blocs concordants (difflib SequenceMatcher, autojunk=False) / longueur du passage du Translat, sur l'ensemble des segments concaténés.
3. **Témoins** : 200 clés obtenues en permutant au hasard les lettres entre les codes-lettres de la clé (nulles fixes), graine 1657 ; même score.
4. **Critère (fixé d'avance)** : la clé de #2683 « s'applique » à ces dépêches si couverture ≥ 0,85 ET accord ≥ 0,85 ET accord ≥ meilleur témoin + 0,30. Une seule mesure.

## Étape R — si la clé de #2683 ne s'applique pas (critère non atteint)
- Caractériser les nombres non couverts / mal rendus.
- Construire une clé par paires (segment chiffré ↔ passage du Translat, alignement lettre à lettre, nulles en surplus) **à partir de D1 et D4 seulement**.
- **Portion tenue à l'écart : D3** (images 107-108 ↔ Translat 105-106), jamais utilisée pour construire la clé. Mesure unique : accord caractères de D3 déchiffré par la clé D1+D4 contre le Translat de D3, contre 200 témoins (lettres permutées, graine 1658). Critère : accord ≥ 0,85 ET ≥ meilleur témoin + 0,30.
- D2 (si sans Translat) : déchiffrée par la clé finale ; lecture jugée sur fiche (sûrs / probables / restitués / irrésolus), sans mesure chiffrée décisive.

## Écarts connus d'avance
- Convention #1014 (gel sorti de la machine avant mesure) impossible : aucune écriture GitHub permise à cet agent. Gel local SHA-256 seulement ; dit dans la PR.
- Les Translat étant un déchiffrement d'époque, le clair n'est pas nouveau (EXISTING) ; l'apport est la transcription, la clé et son lien avec #2683.
