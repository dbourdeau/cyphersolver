# NOTES — répertoire Bourdeaux (Berlin 1799-1800), proposition de clé et lecture de 0224R

## 1. Méthode (scripts dans `scripts/`)
1. **Collecte** (`coll.py`) : tous les témoins (lettre, position, valeur, confiance) des 17 alignements (N01 N02 N04 N07 N09 L0109
   T0113 … T0174) → 1 464 codes distincts. Valeurs canonisées avec `table_v3.canon` (normalisation `outil.norm`).
2. **N10** (non aligné) : alignement par ancres (`anch.py`) — programmation dynamique monotone entre les groupes dont la valeur
   est un mot entier connu et les mots du clair, pondérée par la rareté du mot, bande de pente ±25 % → 289 ancres / 1 146 groupes /
   860 mots. Dans les intervalles entre ancres où nb de groupes inconnus = nb de mots (≤ 3), attribution 1:1 automatique
   (68 valeurs, poids MED). **Contrôle de la méthode** sur 7 lettres déjà alignées : 41/53 = 77 % d'accord avec les valeurs HIGH
   (≈ fiabilité d'un MED, d'où ce poids). + 7 lectures manuelles en contexte ancré (727v twee, 120~ den, 632 van, 549: willen,
   714~ Prins, 95= geen, 275= -grond).
3. **Vote** (`key.py`) : poids HIGH 3 / MED 1 / LOW 0,3 ; formes ne différant que par les tirets (sterk / sterk-) fusionnées pour la
   part de voix. **HIGH** = ≥ 1 témoin HIGH, aucune valeur concurrente HIGH/MED non expliquée, part ≥ 0,6 ; **MED** = HIGH avec
   concurrence, ou MED ≥ 2 lettres, ou MED seul sans concurrence ; **LOW** sinon. Révisions manuelles (`final.py`) notées
   « RÉVISÉ » dans la colonne note (11 codes).
4. **Structure section × ordre alphabétique** (`sect.py`) : par marque, corrélation de Spearman entre numéro et rang alphabétique
   des mots pleins (MED/HIGH, hors mots-outils), contre 500 permutations.
5. **Validation croisée « une lettre exclue »** (`loo.py`, `loo2.py`, `loo3.py`) : clé reconstruite sans la lettre X, testée sur X.

## 2. Résultats chiffrés
| test | résultat | témoin négatif |
|---|---|---|
| exactitude des valeurs HIGH (lettre exclue, positions HIGH de X) | 0,973 (n = 837) | valeurs permutées : max 0,023 |
| idem MED / LOW | 0,814 (n = 591) / 0,527 (n = 150) | — |
| `mesure_v3` lettre exclue, clé HIGH seule | moy. 0,875 (min 0,80 ; ~69 mots décodés/lettre) | contrôles permutés moy. max 0,294 |
| idem, HIGH ∧ ≥ 2 lettres témoins | moy. 0,883 (min 0,786 ; 5/17 lettres < 0,85) | — |
| idem, HIGH + MED | moy. 0,766 (min 0,636) | 0,198 |
| idem, tout (HIGH+MED+LOW) | moy. 0,688 | 0,181 |

Conséquence : **pour la mesure gelée, n'utiliser que les HIGH** (`KEY-PROPOSAL-VALIDATION-HIGH.tsv`, 280 codes HIGH avec ≥ 2 témoins).
Pronostic honnête : score attendu ≈ 0,85–0,89 sur une lettre inconnue, soit **à la limite du seuil 0,85** ; l'écart aux contrôles
(+0,5) devrait passer. Une part de l'échec résiduel vient des copies abrégées/divergentes (plafond < 1 même avec une clé parfaite).
Les estimations ci-dessus portent sur les étiquettes des agents (positions HIGH), donc sont optimistes.

## 3. Structure du répertoire
- **Codes** : 1–999 × 9 marques (sans, `+`, `=`, `~`, `v`, `:`, `"`, et de rares `-` `.` sans doute fautes de transcription).
  Codes attestés : sans 254, `=` 317, `~` 245, `:` 244, `v` 243, `+` 130, `"` 22.
- **Ordre alphabétique par section** (Spearman, n, seuil 95 % des permutations) : `=` 0,557 (174 ; 0,128) ; sans 0,470 (126 ; 0,153) ;
  `~` 0,432 (138 ; 0,144) ; `v` 0,419 (114 ; 0,142) ; `+` 0,306 (72 ; 0,199) ; `:` −0,354 (132 ; 0,140) ; `"` n.s. (6).
  Structure **confirmée** mais **non monotone sur toute la section** : chaque marque est faite de plusieurs **séries alphabétiques
  successives** (colonnes/pages du répertoire). Ex. `=` : ge-…gunstig (1–200), puis ge-…grond (162–285) ; `:` : W (67–82), V/W
  (100–155), W (208–227), V (246–262), Z (336–520 : Zastrow, zeggen, zelfs, zig, zo, zoeken, zulks), W/Z (548–677), puis **noms de
  pays** (743 russische, 747 Frankryk, 814 Pruissen, 817 Spanje) ; `v` : R–S–T (2–516), V (591–994) ; `+` : A (477–785),
  B–C (816–990) ; sans marque : C (21–188) puis D (192–527) ; `~` : M–P (6–719…) ; `"` : noms et locutions (102 demarcatie linie, 168 Sandoz Rollin,
  230/290 den Burger Sieyes, 263 Potsdam, 288/357 Haugwitz, 291 het Bataafsch Gouvernement).
  ⇒ L'interpolation n'est utilisable que **localement** (voisins à ± 10 numéros dans la même série) et ne donne qu'une fourchette.
- **Grappes de mots-outils** : dans chaque section, des petits blocs de homophones (ex. `v` 630–643 : voet, de, is, om, de, van ;
  `v` 480–486 : dat, en, zal, de ; `=` 137–147 : hebben, hy, zo, daar, de ; `:` 611–622 : heb, heeft, wezen, wierdt).
- **Homophones** (codes MED/HIGH) : de 22, het 14, en 14, te 13, van 13, ge- 11, dat 10, is 9, den 6, op 6, zyn 5, der 4, in 4 —
  répartis dans toutes les sections.
- **Syllabique** : préfixes (ge-, ver-, be-, in-, con-), infixes (-a-, -ci-, -tro-, -schre-), suffixes (-ven, -en, -heid, -ing,
  -lyk) ; des codes de mots servent aussi de syllabes (binnen + zy + den ?). Noms propres épelés : Zastrow = 336: 561+ 648v 938v (×3).
- **Nuls / ponctuation chiffrée** (MED+) : 484, 845, 239:, 987:, 26=, 171=, 517=, 891=, 347v, 457~, 761~ ; 271v et 347v en
  T0147 font office de **séparateurs de phrase** ; fins de lettres : quelques groupes de remplissage (739=, 638= en T0113).

## 4. Contradictions non résolues (voir `CONTRADICTIONS.tsv`, 238 codes avec valeur concurrente, dont 2 HIGH expliqués)
- `5` : de- / prin- (T0113, LOW) contre -ci- (N10 ×2) → retenu -ci- (MED) : les deux alignements T0113 s'expliquent par un décalage d'un groupe.
- `722~` : « zedert » (N01 LOW) incompatible avec la série `~` 714–730 (prins, project, proponeren, predikt) → non retenu.
- `27v` algemeen (T0147 MED) : mot en A dans la série R–T de `v` (homophone ? erreur ?).
- `739=` : -seeren (T0122b MED) / nul (T0113) ; incompatible dans 0224R.
- `488` : van (N01) / zyn (T0167), tous deux LOW ; `195v` : het (LOW) ; `916=` : -len- / nul ; `271v` : nul / Ik / het / antwoord.
- `648v` : « -te- » (T0113 MED) contre -trok- / Zastrow → -tro-.

## 5. Points techniques à signaler à l'équipe de validation
- **`outil.py` (regex `GR`) n'accepte pas la marque `"`** : tous les groupes `xx"` sont silencieusement supprimés par
  `outil.groupes` (et donc par `mesure_v3.py`) — 0224R passe de 81 à 78 groupes. Les entrées `"` de la clé sont inertes à la mesure.
  Je n'ai pas modifié les outils gelés.
- `mesure_v3.score` = précision (LCS / mots décodés) : toute entrée LOW fausse coûte ; d'où la recommandation HIGH seule.

## 6. Groupes de transcription suspects (0224R, cf. images)
633+? (marque composée « +t ») ; 978+ (point + croix) ; tirets de fin de ligne après 371= (L02) et 927+? (L03) — coupure de mot ? ;
275" (marque peut-être de 634) ; 419~ et 319v soulignés ; 577~ et 273~ avec point supplémentaire ; 695~ (hampe) ; 486v (coche
crochue) ; L09 `459 632v` non visible sur les images fournies.

## 7. Ce qui manque pour conclure
- 29/81 groupes de 0224R n'apparaissent dans **aucune** lettre disponible : il faut d'autres paires chiffre/clair du même répertoire
  (autres dépêches de Bourdeaux 1800 dans inv. 363, minutes de réponse de van der Goes chiffrées avec le même code, ou le
  **répertoire original / sa copie** au bureau des relations extérieures — 2.01.08 ou papiers van der Goes).
- Un éventuel **pli joint à l'encre sympathique** (si la lecture « citroen » est juste) : chercher dans le même dossier une feuille
  « blanche » ou révélée, ou une mention de réception (« met citroen geschreven », « over het vuur gehouden ») dans la réponse.
- Réalignement manuel complet de N10 (≈ 1 150 groupes) : seuls ~75 couples ont été tirés ici.

## 8. Anomalie de 0224R (nouveau test, à prendre au sérieux)
- **Codes jamais vus** : 30/81 = 37 % des groupes de 0224R n'apparaissent dans aucune autre lettre ; pour chacune des 18 lettres
  appariées, la même proportion (codes absents des 17 autres) vaut 10–22 % (max sur fenêtres de 81 groupes : 26 %).
- **Même numéro sous plusieurs marques** dans un texte de 81 groupes (638/638:/638=, 273/273+/273~, 275/275=/275", 695~/695v,
  861/861~, 144/144", 632/632v, 27"/27v, 648v/648=) : 9 familles dans 0224R contre moy. 1,9 et **max 5** sur 468 fenêtres de
  81 groupes de toutes les autres lettres (p < 1/468).
- Les **numéros** eux-mêmes sont presque tous connus (77/81 sans tenir compte de la marque) ; aucune permutation simple des marques
  n'explique l'écart (la diagonale reste la meilleure pour `=`, `~`, `:` ; `+` n'est retrouvé que 1/7, mais 5/7 existent en `v`).
- Interprétations possibles, non tranchées : (a) **erreurs de lecture des marques** dans la transcription de 0224R (à revérifier
  groupe par groupe, surtout `+`/`v`/`"`) ; (b) **répertoire modifié** en 1800 (la dernière lettre appariée date de nov. 1799 ;
  0224R est de juillet 1800) ; (c) contenu inhabituel (procédé d'encre sympathique, noms propres épelés) expliquant des codes rares.
  Exemple : si `633+` était `633v`, on lirait « de » (HIGH en v), ce qui coïncide avec la restitution [De].
- Conséquence : même une clé parfaite pour 1799 pourrait ne pas suffire pour 0224R ; il faut d'abord une révision des marques
  sur l'original (ou une meilleure image) et, idéalement, une autre dépêche chiffrée de 1800 avec copie.
