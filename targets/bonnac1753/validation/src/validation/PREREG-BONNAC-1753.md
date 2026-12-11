# PREREG-BONNAC-1753 — table du chiffre de Bonnac (Fagel 5177) mesurée sur des dépêches tenues à l'écart (08/12/2026)

Écrit AVANT toute ouverture d'une mise au clair (Fagel 5178, v0016–v0021). Je n'ai vu aucune de ces vues ; TAMIS m'a
donné leurs emplacements sans leur contenu.

## Pièces
- Chiffre : `CHIFFRE-A-v0052-v0058.txt` et `CHIFFRE-B-v0059-v0065.txt`, gelés et horodatés (GEL-CHIFFRE-1753, 06:32:13 GMT). Non modifiés.
- Clairs d'époque : Nationaal Archief, Fagel inv. 5178, série « Lettres de Mons. B. », N° 59 à 63 (14–29 nov. 1753), avec des tirets aux endroits que le déchiffreur d'époque n'a pas lus.
- Antériorité : ces dépêches ont un clair d'époque ; le test porte sur la TABLE, pas sur une lecture. Aucune lecture nouvelle n'est revendiquée.

## Partage (fixé ici)
- Apprentissage : N° 59 (1 826 groupes), N° 60 (405), N° 62 (496).
- Tenus à l'écart : N° 63 (221 groupes), test principal ; N° 61 (265 + suite de 544 groupes de v0059), test secondaire. La feuille annexe (170 groupes) est hors test.

## Cloisonnement
1. Agent T (apprentissage) : transcrit les clairs des N° 59, 60, 62 ; ne transcrit rien d'autre.
2. Agent H (écart) : transcrit les clairs des N° 63 et 61 dans `clairs/ECART/`. Je calcule le hash de ces fichiers SANS les ouvrir ; ils sont horodatés avant la construction de la table.
3. Agent C (table) : reçoit le chiffre et les clairs des N° 59, 60, 62 seulement (texte, pas d'image) ; construit `TABLE-BONNAC.tsv` (code, valeur, statut sûr/probable). Il n'a accès ni au chiffre ni au clair des N° 61 et 63. La table est gelée et horodatée.
4. Mesure : script écrit et gelé avec la table, AVANT l'ouverture des clairs tenus à l'écart. Une seule exécution par test.

## Mesure
- Décodage du chiffre tenu à l'écart avec les valeurs « sûr » de la table (codes nuls et codes sans valeur : rien). Les groupes douteux gardent leur meilleure lecture ; les groupes avec « ? » sont sans valeur.
- Normalisation des deux côtés : minuscules, sans accents, lettres a–z seulement, j→i, v→u.
- D = chaîne des lettres décodées ; C = lettres du clair de la même dépêche.
- score = LCS(D, C) / |D| ; couverture = groupes ayant une valeur sûre non nulle / groupes de la dépêche.
- Témoins : 1 000 tables où les valeurs sont permutées entre les codes ; q99 = 99ᵉ centile de leur score. (Une LCS de lettres a un plancher élevé, de l'ordre de 0,6–0,75 : seul l'écart au centile compte.)

## Barres (fixées, non déplaçables)
- TABLE VALIDÉE sur la dépêche : couverture ≥ 0,60 ET score ≥ 0,88 ET score − q99 ≥ 0,08.
- ÉCHEC : score − q99 < 0,03.
- Sinon : INDÉTERMINÉ.
- Verdict d'ensemble = celui du N° 63 ; le N° 61 est rapporté à côté, avec les mêmes barres, sans changer le verdict.

## Écarts prévus et déclarés d'avance
- Si l'agent C ne peut pas aligner (clair trop lacunaire, autre système) : pas de mesure, verdict « table non reconstituée ».
- Les tirets du clair d'époque font baisser le score (lettres décodées absentes du clair) : accepté, pas de correction.
- Si un emplacement donné par TAMIS est faux (dépêche ailleurs), l'agent le signale sans transcrire autre chose ; je corrige l'emplacement sans ouvrir le clair tenu à l'écart.
- L'agent T verra peut-être, sur une demi-page, la fin d'une dépêche tenue à l'écart : il ne la transcrit pas et le déclare.
