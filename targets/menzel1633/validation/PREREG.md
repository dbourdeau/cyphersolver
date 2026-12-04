# PREREG — validation de la clé (BayHStA KÄA 2451, Menzel 1633)
Figé AVANT la mesure ; mesure UNIQUE ; seuils jamais assouplis.

## Objet
Clé KEY.json (substitution simple de lettres par nombres de longueur variable : 1, 2–9 à un chiffre ; 10–29 à deux chiffres ; homophones 1/2 = a), construite sur f83r–f83v seulement (PARTITION.md, haché 9f447481…). Segmentation des groupes : recherche en faisceau (tools/vit.py, modèle 5-grammes du corpus allemand du XVIIᵉ s. de hesse-darmstadt-1640, pénalité −4 pour l'unité isolée « 1 »).

## Échantillon H
Groupes chiffrés de f84r (TRANSCRIPTION.txt, sha256 19524d4e…), sauf groupes contenant ‹?›/‹??› et groupes de moins de 3 chiffres. H n'a jamais été décodé avant ce gel.

## Mesure
M = proportion des groupes de H dont le décodage (KEY.json + vit.best) est un mot du lexique L = mots du corpus d'entraînement (normalisé par lang.norm) ∪ lang.NAMES.
Témoins : 200 clés obtenues en permutant les valeurs de KEY.json entre unités (graine 20261204), même décodeur, même lexique.
VALIDÉE si et seulement si M ≥ 0,85 ET M ≥ max(témoins) + 0,30. Sinon NON VALIDÉE, sans nouvelle mesure.

## Fichiers gelés (sha256 dans PREREG.sha256)
KEY.json, tools/vit.py, tools/groups.py, tools/measure.py, TRANSCRIPTION.txt, PARTITION.md, REGLE-SEGMENTATION.md.

## Règle de lecture (séparée de la validation)
Règle de Daniel : seuls les mots SÛRS comptent ; 95 % sur au moins 300 caractères de chiffre décodé. Le compte S/P/R/I est fait dans LECTURE.md.
