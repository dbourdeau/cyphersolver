# C03 — protocole (écrit le 2026-10-27 08:55 CET, APRÈS la transcription, AVANT tout calcul et toute reconstruction)

Matériau : brouillon de supplique de Stenbock à Charles XII, copié par Erlund (RA SE/RA/760004/42, R0000422 img 305–309,
p. 698–707), transcrit dans `transcription_697-707.txt` (nombres + ligne d'Erlund sous les nombres + clair).

## 0. Ce qui a été vu pendant la transcription (à déclarer, car cela oriente les hypothèses)
- Les nombres ≥ ≈ 450 qu'Erlund glose sont des MOTS entiers, et leur ordre numérique semble suivre l'ordre
  alphabétique des mots (danske 473 … folk 547 … Konung 653 … och 764 … til 997 … tro 1008). Hypothèse H1 ci-dessous.
- Les nombres < ≈ 450 sont des lettres ou syllabes, avec homophones (Tönningen = 59 29 81 282 245 et 59 30 47 282 245).
- Des codes en lettres répétées (eee, AAA, CCC, ggg, nn, ff) valent des noms de pays/lieux.
- L'alignement mot↔groupe d'Erlund est lâche : un mot peut être écrit sous le groupe voisin, ou en fin de la ligne
  précédente. Ses gloses sont donc des données BRUITÉES, pas une vérité terrain.

## 1. Hypothèses à tester
- H1 (code « one-part » pour les mots) : pour les groupes ≥ 450, valeur croissante ⇔ mot croissant dans l'ordre
  alphabétique (i = j, v = w, å ä ö traités de deux façons : (a) a/a/o, (b) en fin d'alphabet ; on retient la
  variante la meilleure SUR L'ENTRAÎNEMENT seulement).
- H2 (bas de table) : groupes < 450 = lettres / syllabes à homophones, SANS ordre alphabétique (test du même type).
- H3 (Lit. L) : les 15 nombres-codes sans glose des lettres Lit. L (1, 33, 38, 47, 72, 79, 87, 154, 178, 221, 238,
  243, 244, 281, 436) relèvent-ils du code de la supplique ? Test : leurs voisins glosés par Erlund dans Lit. L
  (242 Steenbock, 264 König, 265 Schweden, 200 Stanislaus, 129 Hamburg) contre les valeurs de la supplique.

## 2. Données d'entraînement et page tenue à l'écart
- Page TENUE À L'ÉCART : p. 705 (img 308 D, lignes 705.1–705.18). Aucune valeur n'en est tirée pour la table ;
  elle ne sert qu'à la mesure finale. (Elle a été lue pendant la transcription ; la mesure est mécanique, cf. § 4.)
- Table d'entraînement `train_pairs.tsv` : couples (groupe, valeur) tirés des AUTRES pages, chacun avec une note
  de sûreté : A = mot du clair au-dessus duquel Erlund écrit le nombre (^) ou glose répétée ≥ 2 fois au même groupe ;
  B = glose unique mais alignement net ; C = alignement corrigé (mot glosé décalé d'un groupe) ou valeur déduite
  d'un mot décomposé (ex. skam|l|ö|sa). Les C sont exclus du test H1 et utilisés seulement pour la reconstruction.

## 3. Étalonnage du test H1 (avant de l'appliquer aux vraies données)
- Statistique : ρ de Spearman entre numéro et rang alphabétique des valeurs A+B (groupes ≥ 450).
- Témoins mélangés : 10 000 permutations des valeurs entre groupes → distribution nulle de ρ ; p = part des ρ ≥ ρ obs.
- Positifs synthétiques : dictionnaire one-part simulé (mots suédois du clair d'Erlund, tirés au hasard, numérotés
  dans l'ordre), même nombre de couples que les données réelles, avec 0 %, 15 % et 30 % d'erreurs d'alignement
  (valeur remplacée par celle d'un groupe voisin) → ρ attendu sous H1 bruitée.
- Décision : H1 retenue si ρ obs. est dans la plage des positifs à ≤ 30 % de bruit ET p < 0,001.
- Même test pour H2 sur les groupes < 450 (attendu : non significatif).

## 4. Validation sur la page tenue à l'écart (p. 705)
- (a) Intervalles H1 : pour chaque groupe ≥ 450 de p. 705 glosé par Erlund, on calcule mécaniquement, à partir de la
  table d'entraînement seule, l'intervalle alphabétique [voisin inférieur ; voisin supérieur]. Score = part des gloses
  d'Erlund qui tombent dans leur intervalle. Témoin : même score avec les groupes de p. 705 permutés.
- (b) Bas de table : pour chaque mot de p. 705 qu'Erlund glose et qui se compose de groupes < 450, on décode avec la
  table d'entraînement (groupes connus seulement) ; score = lettres correctes / lettres décodées. Témoin : table
  décalée (valeur du groupe n prise pour le groupe n+1).
- (c) Seuils : H1 validée si (a) ≥ 0,80 et témoin ≤ 0,40 ; bas de table jugé utilisable si (b) ≥ 0,80.

## 5. Reconstruction des groupes non traduits (après validation seulement)
- Groupes ≥ 450 : intervalle alphabétique + contexte grammatical (suédois de chancellerie 1714 ; Tönning,
  capitulation de mai 1713, Görtz, Meyerfeldt, Holstein-Gottorp, captivité à Copenhague) → lecture {x} si
  intervalle + contexte concordent, [x] si contexte seul, ‹x› sinon.
- Groupes < 450 : valeurs de la table, puis complétion par le sens ; chaque nouvelle valeur doit être compatible
  avec TOUTES ses occurrences (sinon rejetée).
- Statuts : fait / hypothèse / essai négatif / candidate / corroboré. Rien publié, rien envoyé.
