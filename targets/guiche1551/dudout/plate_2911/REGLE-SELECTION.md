# Règle de sélection — planche « guiche1551-2911 » (128-guiche1551), 29/11/2026, écrite AVANT toute vignette

Cible cyphersolver `guiche1551` (La Guiche à Montmorency, Rome, 22 nov. 1551, BnF fr. 3138 n° 22, f. 60v ; transcription
« llm from images », aucune relecture humaine ; read_share 0,887). Clone origin/main 27d52356, lu sans modification.
Image : Gallica btv1b90601662 vue 65, domaine public (« Source gallica.bnf.fr / BnF ») ; région x 1200-4000, y 1400-4300 de
l'image pleine résolution (8030 × 5821) recomposée de 4 tuiles IIIF openapi.bnf.fr → SPOF_2
`relectures-ia-2911/guiche1551/f65_crop_x1200_y1400.jpg`. Coordonnées ci-dessous = pixels de ce recadrage.
Localisation faite avant ce hachage : zooms à grille sans vignettes de planche, plus une planche-contact de cadres
(contact1/contact2, scratchpad) pour ajuster les cadres ; aucune vignette de planche générée. Toute correction de cadre
après hachage passe par un avenant daté (cibles, options et critères inchangés).

Sigles de formes (codes de `guiche_ct.txt`) : g = q à boucle sur hampe (f) ; Q = triangle sur hampe (t) ; 4 = 4 ouvert (o) ;
3 (e) ; e = thêta ɵ (u) ; A = a cerclé ⓐ (v) ; f (d) ; F = ff (q) ; W = Ш (l) ; # (i) ; 8 = ꝏ sans hampe (p) ; P = ꝏ sur
hampe (y) ; p (c) ; :: = signe à quatre points (code).

## Cibles (10) : un signe dont la lecture IA bloque ou fausse un mot
| code | lieu | lecture IA | cadre | options | réf. d'équilibre | effet si la forme est choisie |
|---|---|---|---|---|---|---|
| G2 | L0 (rayée) 8ᵉ signe, x≈730 | Q (t) « dielt t it » | (708,140,750,225) | g · Q · 4 | g | g → « Dom Die[g]o fit constituer prisonnier » |
| G3 | L0 (rayée), trace pâle après « cest », x≈2520 | non transcrit | (2495,140,2550,200) | 3 · :: · e | 3 | 3 → « ceste ville » ; :: → signe-code ; « pas un signe » → « cest ville » (lapsus) |
| G4 | L1 (rayée) « croy q?e », x≈1475 | g (f) | (1450,270,1500,345) | e · g · A | e | e ou A → « croy que » ; g → lapsus gardé |
| G5 | L1 (rayée) signe « 5 », x≈1080 | 5 (sans valeur) | (1058,270,1100,335) | 3 · e · Q | 3 | 3 → 5 = e (noté seulement, le mot reste obscur) |
| G6 | L4 « Dom » 1er signe, x≈2215 | F (q) « qom » | auto (2180,1040,2250,1150) | f · F · g | f | f → « Dom » par la clé |
| G7 | L6 « faci?ement », x≈640 | X (g, signe unique) | auto (610,1595,670,1670) | W · # · F | W | W → « facilement » ; # → lapsus ; aucune → X signe propre |
| G8 | L6 « reduiroi? au », x≈1615 | 4 (o) | auto (1585,1595,1650,1680) | Q · 4 · P | Q | Q → « reduiroit » |
| G9 | L6 dernier signe « ro? », x≈2585 | 8 (p) « rop » | (2555,1595,2620,1680) | P · 8 · 4 | P | P → « roy » |
| G10 | L10 « in?ormer », x≈1460 | p (c) « incormer » | auto (1440,2360,1480,2460) | g · p · P | g | g → « informer » par la clé (plus de lapsus) |
| G11 | L10 « ser?ice », x≈2150 | g (f) « serfice » | (2105,2355,2195,2435) | A · e · g | A | A ou e → « service » par la clé ; g → lapsus du scripteur |

Non interrogés : L0 x≈260 et x≈640 (4 ouverts nets à l'œil : « Dom », « Diel[g]o ») ; L4 Ш de « Diego » ; le signe
:: de L5 (code, une occurrence : aucune forme ne le lirait) ; plafond de 10.

## Exemples (jamais sur un lieu de question ni de contrôle)
g : L6 x≈400 « facilement » (f), L5 x≈1050 « fiore », L8 x≈2545 « faire » · Q : L4 x≈400 « party », L5 x≈1870 « satisfaict »
· 4 : L4 x≈645 « pour », L6 x≈2500 « roy » · 3 : L6 x≈330, L5 x≈960 · e : L6 x≈280 « que », L10 x≈1910 « du » ·
A : L10 x≈1060 « vous », L6 x≈2045 « service » · f : L6 x≈1270 « reduiroit », L6 x≈2285 « du » · F : L6 x≈200 « que »,
L3 x≈530 « ss » · W : L5 x≈185 « le », L3 x≈195 « l' » · # : L6 x≈550, L5 x≈755 · 8 : L4 x≈570 « pour », L4 x≈170 « party » ·
P : L4 x≈475 « party », L8 x≈2320 « moy » · p : L6 x≈490 « facilement », L10 x≈2285 « que » · :: : L5 x≈2445.

## Contrôles cachés (3)
| code | cadre | attendu | options |
|---|---|---|---|
| K1 | L6 x≈690 « 3 » (facilement) | 3 | 3 · # · e |
| K2 | L6 x≈1555 « # » (reduiroit) | # | # · W · F |
| K3 | L5 x≈915 « Q » (sainct) | Q | Q · 4 · P |

## Garde-fous (vérifiés par le script)
1. Aucun cadre d'exemple ne recoupe un cadre de question ; pas deux fois le même exemple dans une question.
2. Aucune valeur ni glose dans la page (« forme 1, 2… » seulement) ; clé privée SPOF_2 `relectures-ia-2911/guiche1551/prive/`.
3. Paire « même valeur possible » (u/v) : (e, A) jamais côte à côte. Graines : questions 29128 ; options 29129, +1 jusqu'à
   respect de la paire (graine finale notée dans la clé).
4. Noyau : PLANCHES/_outils/planche_core.py v2 + TEXTES (« aucune / autre forme », « impossible à distinguer »,
   « illisible », « pas un signe »), comme la copie tagliavia-1583/planche-518-06-2911.

## Critères d'intégration (écrits avant toute réponse)
1. Contrôles : 3 sur 3, sinon rien n'est intégré (réponses notées seulement).
2. Concluante = une seule forme, sans remarque contraire. Les quatre options texte = non concluantes (pour G7, G11,
   « aucune / autre » = indice d'un signe propre, noté sans application).
3. Effets : colonne « effet » ci-dessus, occurrence par occurrence ; aucune autre retouche de clé. G4 et G11 : si les deux
   donnent la même forme (e ou A), noter que la « 9 à queue » est un homophone u/v probable (hypothèse, sans application
   ailleurs).
4. Re-mesure de read_share (v2_score) sur la lecture corrigée ; seuil de 95 % visé mais non attendu (les lignes rayées
   L0-L1 restent fragmentaires). Rien n'est publié ni poussé ; mention si transmis : « relecture aveugle sur forme,
   Brice Dudout, planche guiche1551-2911 ».

## Page
Page autonome (base64), export `reponses-guiche1551-2911.json`. Copies : `_planches-tel/128-guiche1551.html`,
`_planches-serve/guiche1551-2911/planche.html` (index.html non modifié).
