# PREREG KC04 — re-test de la clé K-C04 sur une portion NEUVE, BnF fr. 16041 f. 272 r (v552) — 17/11/2026 (agent Opus, option B « reprise des partiels »)

Haché (SHA-256) AVANT toute transcription et tout décodage du bloc de mesure. Prolonge PREREG-KC02 (18bf6d3d…), PREREG-KC03 (a951b8bf…), PREREG-KC03b (10272c72…) + AVENANT-1 (44060a11…).

## Contrôle « portion neuve » (fait avant ce texte)
- Portions déjà mesurées (grillées) : Colbert 338 V1–V5 (pp. 436-438, 453-454, 504), p. 523 (H), p. 517 L4-fin (B KC02), BnF fr. 16041 f. 271 v (v551, B KC03b).
- f. 272 r (v552) : jamais transcrit, jamais décodé, jamais mesuré (PREREG-KC03b : « ni v552 … décodés avant la mesure » ; lecture f. 271 limitée à v551 : 160 mots / 677 signes).
  Vu seulement en vue réduite (900 px) le 17/11 pour la mise en page : page entièrement chiffrée, ≈ 26 lignes, quelques gloses interlinéaires courtes.
- Antériorité (17/11) : rien sur fr. 16041 f. 272 dans targets/ (seul targets/este1585 cite fr. 16041, f. 271), aucune PR ni issue d'un autre auteur
  (recherches gh « este1585 », « 16041 », « Este », « Villeroy ») ; Tomokiyo (targets/segur/henryiii.txt) cite « f. 259, 264, etc. » sans aucun déchiffrement publié.

## Clé (gelée, `K-C04.tsv`)
K-C04 = K-C03.1 + g8 = m et new3 = u, deux valeurs apprises APRÈS la mesure de f. 271 sur cette portion grillée (« retombe », « maladies », « coustumiers »).
Étalonnage sur portions VUES (informatif) : f. 271 v M5bi 0,462 (K-C03.1 : 0,451) ; p. 517 B 0,518 ; p. 518 0,518 ; témoins max 0,09-0,11.
Les formes absentes de la clé sont transcrites `new4…` et restent SANS valeur (coupure). Séparateurs `|` retirés mécaniquement (strip_sep.py, règle de l'AVENANT-1 KC03b).

## Bloc de mesure
**B = f. 272 r (Gallica btv1b9060909s, vue 552, image 3951 × 5877, SHA a28acdfe…), tous les signes chiffrés de la page dans l'ordre de lecture.**
Mots en clair éventuels omis, remplacés par `CLAIR` (coupure). Gloses interlinéaires NON lues pendant la transcription ; transcrites après le gel du chiffre seulement.
Si B < 300 signes après retrait des séparateurs : B s'étend à f. 272 v (v553) entier, mêmes règles. f. 271 r (v550), f. 272 v (v553) et f. 273 r (v554) ne sont pas décodés avant la mesure.

## Transcription
Noms de formes de `../A-colbert338/GLYPHES.md` + ceux de K-C03.1/K-C04. Passe A (moi, découpes de lignes) ; passe B par un sous-agent AVEUGLE (sans passe A, sans clé,
sans valeurs ; alphabet des formes + découpes). Chaque passe hachée avant l'arbitrage ; arbitrage sur l'image des seules divergences (`ARBITRAGE.tsv`) ;
`B-f272r-chiffre-sep.txt` puis `B-f272r-chiffre.txt` (sans `|`) gelés par SHA ; aucun décodage avant.

## Mesure (une seule) : `python3 -I tools/mlex2.py K-C04.tsv B-f272r-chiffre.txt 272`
M5bi = max(M5 fr, M5 it) (définition KC03, script identique b57eaff9…) ; 200 témoins (valeurs d'une lettre mélangées entre formes à valeur d'une lettre, graine 272).
Décision (deux barres, fixées maintenant, les deux seront rapportées) :
- **Barre du brief (17/11) « ≥ 0,85 et ≥ meilleur témoin + 0,30 »** : la barre 0,85 est celle d'une mesure par caractères contre un clair de référence. Il n'y a pas
  de clair de référence ici ; la mesure est lexicale, et son plafond est celui du clair lui-même : M5bi de nos lectures vues (clair) = 0,636 (p. 517), 0,600 (p. 518),
  0,668 (f. 271), 0,632 (p. 513), moyenne c = 0,634. On l'exprime donc en part du plafond : **R = M5bi / 0,634 ≥ 0,85 (soit M5bi ≥ 0,539) ET M5bi ≥ témoin max + 0,30 → VALIDÉE (barre stricte)**.
  Déclaré d'avance : aucune portion vue n'atteint R 0,85 avec la clé (0,73-0,82), l'échec de cette barre est probable et ne dit rien contre la clé à lui seul.
- **Barre de la lignée (KC02, KC03b) : M5bi ≥ 0,45 ET ≥ témoin max + 0,30 → VALIDÉE (lignée)** ; écart ≥ 0,30 seul → PARTIELLE ; sinon ÉCHEC.
B grillée après la mesure.

## Après
Lecture de la lettre ff. 271 r - 273 r (f. 271 v déjà lue) avec K-C04 + valeurs apprises déclarées ; règle de Daniel appliquée STRICTEMENT (mots sûrs seuls ≥ 95 % = read) ;
fiche sûrs / {probables} / [restitués] / ‹irrésolus› ; traduction anglaise ; images Gallica publiables avec « Source gallica.bnf.fr / BnF », jamais commitées.
