# PREREG — N24 (inv. 346, scans 0541-0542) × clé 0240 v2 (une seule passe)

Rédigé le 01/12/2026 APRÈS le gel de la transcription (`N24-chiffre.txt`, GEL-N24.sha256 9a86d62a…0ace7) et AVANT toute
comparaison groupe à groupe avec la clé. Haché (PREREG-N24.sha256) avant le script d'application.

## Entrées gelées
- `N24-chiffre.txt` : 589 groupes (dont 11 douteux *), r01-r26 + m01 (marge) + v01-v14.
- `../R1895/cle-0240-v2.tsv` (sha256 1acd82d6…4265b) : 20 couples à valeur, dans l'ordre du texte de la feuille 0240
  (mon, ay, ant, c, s, ne, lié, voir, m, er, votre, lettre, li, vous, mes, que, la, is, r, n) + 432 sans valeur.

## Déjà vu avant ce PREREG (déclaré)
- En faisant le gel, j'ai vu que la lettre porte en tête un clair français (« Mon premier soin ayant toujours été de remplir… »)
  et que le scan 0542 montre, sous le feuillet rabattu, la lettre en clair complète (page 1). Je n'ai pas encore lu ce clair
  ligne à ligne ni comparé de groupe à la clé. J'ai remarqué en transcrivant que r01-r02 contiennent 36x, 720=, 510=
  (sans vérifier le reste).

## Mesure A (prédéclarée) — même lettre ?
Pour chaque couple de 0240 (dans l'ordre du texte), chercher le groupe dans N24 (ordre de lecture r → m exclu → v).
- A1 (chiffres + marque) et A2 (chiffres seuls).
- Score = longueur de la plus longue sous-suite **croissante** de positions (un groupe par couple, première occurrence
  compatible), divisée par 20.
- Critère « même lettre » : **A2 ≥ 12/20 (60 %)** en ordre croissant ET au moins 2 des 3 premiers couples
  (mon, ay, ant) dans r01-r03. « Indice » : 6-11/20. « Pas la même lettre » : < 6/20.
- Hasard (estimation) : un groupe de 3 chiffres donné apparaît dans N24 avec p ≈ 0,3-0,4 (chiffres seuls) ; une sous-suite
  croissante ≥ 12/20 en plus des 3 premiers en tête n'est pas atteignable par hasard à ce niveau.

## Mesure B — suites
Appliquer la clé 0240 (A2) à N24 : nombre de suites ≥ 3 groupes consécutifs tous couverts, et si elles donnent du français.
Attendu faible (20 couples) ; rapporté, non décisif.

## Si « même lettre » : phase 2 (prévue ici, une fois)
1. Lire le clair de la lettre (scan 0542 page de droite, et suite au scan 0543 si elle y est) et l'aligner sur N24,
   ancré sur les couples 0240 retrouvés.
2. Table élargie (chiffres + marque → valeur) : **sûr** = ≥ 2 occurrences alignées sur la même valeur, ou 1 occurrence
   confirmée par 0240 ; **probable** = 1 occurrence alignée sans ambiguïté ; **douteux** = alignement local incertain.
3. Dire si 0240 donne le clair complet ou partiel de N24 (comparaison texte de 0240 / clair 0542).
4. Couverture sur R1895 (sans valeurs) : proportion des 385 groupes de `R1895-chiffre.txt` (gelé) dont (chiffres + marque)
   figure dans la table élargie, et la même en chiffres seuls. Si ≥ 30 % (chiffres + marque) : rédiger
   PREREG-R1895-v2.md, le hacher, appliquer une fois. Sinon : arrêt.

Résultat dans RESULTAT-N24.md.
