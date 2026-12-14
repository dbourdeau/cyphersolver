# PREREG-VH-3 — dernière tentative : table v2 de Van Haeften sur le N° 27 (NA 2.01.08 inv. 241) — 08/12/2026

Écrit avant d'ouvrir v0087, v0088, v0090, v0091 (aucune de ces vues n'a été ouverte par cette session ; seul le crible les décrit). Demandé par 🔎 (« une dernière tentative, et pas plus »). Suite du PREREG-VH-2 (N° 26 : ÉCHEC par la règle, test non discriminant car LCS saturé).

## Unité (une seule)
N° 27 (Weenen 3 fév. 1798) : chiffre = volet v0087 droite (~10 lignes) + fin v0088 gauche (~6 lignes) ; v0090 (deux volets, doublons) ne sert qu'à lever un doute de lecture ; clair d'époque = v0091 droite (et sa suite éventuelle, à déclarer). Le N° 27 n'a servi ni à la table v1 ni à la v2.

## Cloisonnement
Deux agents Sonnet distincts : chiffre (sans clair, sans table), clair (sans chiffre, sans table). Gel sha256 + DigiCert avant mesure ; clair non ouvert par la session avant la mesure. Une seule exécution.

## Nouveau montage (corrige la saturation du LCS global)
`mesure_vh3.py` (gelé ici avec la table et ce fichier). Aucun LCS global. Le chiffre décodé (valeurs « sûr » de la v2) est découpé en PLAGES = suites maximales de groupes consécutifs à valeur sûre ; on retient les plages de ≥ 5 lettres ; une plage « correspond » si elle se retrouve dans le clair entier (normalisé : a-z, j→i, v→u, y→i) comme sous-chaîne à au plus ⌊longueur/5⌋ éditions. Le clair n'a donc pas besoin d'être « aligné » : chaque plage est cherchée localement, ce qui définit à l'avance la portion alignée comme la fenêtre qui la contient.
Calibrage, déclaré : ce montage a été mis au point avant toute ouverture du N° 27, en l'essayant sur le N° 26 (déjà mesuré) et le N° 34 (en échantillon, aucune valeur de validation) : N° 26 → taux 0,89 sur 9 plages, témoins q99 0,54 ; N° 34 → 0,95 sur 22 plages, témoins q99 0,17. Les barres ci-dessous n'ont pas été réglées sur ces valeurs au-delà de ce constat.
Témoins : 200 tables aux valeurs permutées (graine 1798), q99 = 198ᵉ valeur.

## Contrôle de non-discrimination (avant le verdict)
Si les témoins sont trop proches du plafond (q99 ≥ 0,9) ou s'il y a moins de 8 plages de ≥ 5 lettres : le test est déclaré NON DISCRIMINANT, sans verdict sur la table.

## Barres (fixées)
- TABLE VALIDÉE : couverture ≥ 0,40 ET taux de plages ≥ 0,50 ET taux − q99 ≥ 0,25.
- ÉCHEC : taux − q99 < 0,10. Sinon INDÉTERMINÉ.

## Suite
Validée : décodage des dépêches sans clair (25 vues), une transcription gelée et un décodage chacune, lecteur indépendant ne voyant que les chaînes décodées, statut « décodé en partie », trous déclarés ; « lu » seulement au-dessus de 95 %. Sinon (échec, indéterminé ou non discriminant) : bilan et arrêt définitif du dossier pour la semaine. Pas de seconde mesure, pas de PR, rien de payant.
