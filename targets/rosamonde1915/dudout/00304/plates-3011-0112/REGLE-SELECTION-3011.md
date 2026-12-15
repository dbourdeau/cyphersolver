# Règle de sélection — grande planche 150 « Rosamonde, toutes les lettres douteuses » (rosamonde-grande-3011), 30/11/2026

Écrite et hachée (REGLE-SELECTION.sha256) AVANT la construction des vignettes de la planche. Claude Opus 5.5 (sous-agent).
Demande de Brice (30/11) : « pour les prochaines planches ajoute une image du caractère à lire dans son environnement proche et tu refais
une planche pour tous les caractères douteux. Je tiens beaucoup à ces télégrammes et je pourrai relire plus sur mon téléphone. »
Les boîtes ont été posées sur des recadrages de travail privés (vue/chk*.png, vue/z_*.png), avant cette règle ; elles figurent ci-dessous.

## Pièces (images privées, SPOF_2, lecture seule ; jamais publiées)
- n° 00304 du 1/1/1915, JACAR B03050087500 : f. 1 et f. 2 = p. 49 (image 0160), 400 dpi (`../rosamonde-f1-2911/img/f0160-droite-rot90.png`,
  `../rosamonde-f2-2911/img/f0160-gauche-rot90.png`) ; f. 3 = p. 50 (image 0161), extraite ici à 400 dpi (`img/f0161-f3-rot90.png`).
  Même copiste pour les trois feuillets (ALPHABET-AO.md § 1 ; f. 3 : même formulaire, même signature, même tracé).
- 9/3/1915 (1er formulaire), B03050087700 p. 5 (image 0225) → `img/p0225-0309a-rot90.png` ; 25/2/1915, B03050087600 p. 47 (image 0209)
  → `img/p0209-0225-rot90.png` ; 7/7/1915, B03050087700 p. 50 (image 0270) → `img/p0270-0707-rot90-median5.png` (filtre médian 5 : la
  numérisation est tramée ; le filtre enlève la trame sans toucher au tracé). Extraction `pdfimages -png`, 400 dpi natifs, rotation +90°.
- Clé réciproque `cryptanalysis/c35/ns/key-rosamonde.json` (SPOF_2 : /Volumes/SPOF_2/Archives-Veille-cyber/wenmi/cryptanalysis/c35/ns/) et
  table `laisaosang1915` (f. 1) : **inchangées**.

## Deux tranches (plus de 40 questions)
- **150a** = `rosamonde-grande-3011` : le télégramme du 1/1/1915 (f. 1, 2, 3), 40 cibles + 12 contrôles = 52 questions.
  Graines : questions 2026113001, options 15001. Export attendu `reponses-rosamonde-grande-3011.json`.
- **150b** = `rosamonde-grande-3011-b` : février–juillet 1915, 27 cibles + 9 contrôles = 36 questions.
  Graines : questions 2026113002, options 15002. Export attendu `reponses-rosamonde-grande-3011-b.json`.
- Au moins 3 contrôles par tranche de 15 questions (52 → 12 ; 36 → 9). Ordre des questions tiré au sort ; ordre des options équilibré
  (noyau v2, `build/planche_core_ctx.py`, dérivé de `../rosamonde-relecture-2911/build/planche_core.py`).

## Présentation (nouvelle règle de Brice), identique pour cibles et contrôles
1. (a) le signe isolé agrandi, cadre rouge, voisins floutés et éclaircis comme avant (masque à une demi-lettre) ;
   (b) le signe dans son environnement proche : environ 2,5 largeurs de lettre de chaque côté (au moins 130 px), **net**, cadre rouge sur
   la cible, sans glose ni valeur.
2. Options = vignettes de formes de la même main (2 exemples quand la main en offre 2 sûrs), cadre rouge, voisins floutés ; pour les formes
   **a, o, u, w**, chaque exemple est aussi montré dans son petit contexte (net, cadre rouge).
3. Options texte : « aucune / autre forme », « impossible à distinguer », « illisible », « pas un signe (tache, trait) » + remarque libre.
4. Téléphone : une question par écran, images en pleine largeur (portrait), boutons « précédente / suivante », compteur, export .json
   (téléchargement + presse-papiers + zone de secours), réponses gardées dans le navigateur.

## Inventaire : ce qui est posé
Une question par lettre douteuse. Les mots à plusieurs lettres douteuses (G2 fin, G3, G18 du f. 2 ; milieu du 9/3 ; de[vou]t du 25/2 ;
« …xa » du 7/7) sont posés lettre par lettre. Les formes proposées = les lectures en concurrence (passes A/B, lectures de Claude et de Brice)
+ une forme voisine de la même main.
### Tranche a

| id | lieu | boîte | formes proposées | mot / passage | effet (clé ou table inchangée) |
|---|---|---|---|---|---|
| A01 | f. 2 G2 r3 | 1066,118,1146,185 | u · n · w | bearer | u → bea… ; n → bev… |
| A02 | f. 2 G2 r5 | 1232,124,1300,184 | a · o · u | bearer | o → bearer ; a → bearur |
| A03 | f. 2 G2 fin (signe 11) | 1530,120,1600,178 | o · a · n | ‹G2 fin› | fin de « to se… » |
| A04 | f. 2 G3 r4 | 1978,100,2046,182 | t · l · b | ‹G3› | chu?o??man |
| A05 | f. 2 G3 r6 | 2104,100,2168,182 | d · s · c | ‹G3› | chu?o??man |
| A06 | f. 2 G3 r7 | 2162,110,2238,205 | z · q · g | ‹G3› | chu?o??man |
| A07 | f. 2 G4 r3 | 356,230,446,285 | u · n · w | cable | u → cable |
| A08 | f. 2 G6 r5 | 1996,266,2054,308 | a · o · u | mother | o → mother ; a → mothur |
| A09 | f. 2 G9 r4 | 2012,396,2092,448 | u · m · w | marry | u → marry |
| A10 | f. 2 G9 r10 | 2428,396,2488,446 | o · s · a | one | o → one |
| A11 | f. 2 G13 r7 | 620,612,678,702 | q · g · z | [p]lan | q (usage q pour p) ; g → blan |
| A12 | f. 2 G16 r1 | 250,738,300,850 | q · g · z | [p]lan | q (usage q pour p) ; g → blan |
| A13 | f. 2 G17 fin | 1600,780,1652,812 | o · n · p | take | o → take |
| A14 | f. 2 G18 r4 | 2045,765,2108,825 | u · n · w | ‹G18› | you ? ? ? ile |
| A15 | f. 2 G18 r5 | 2104,765,2150,825 | r · i · v | ‹G18› | you ? ? ? ile |
| A16 | f. 2 G18 r6 | 2148,760,2202,825 | i · r · n | ‹G18› | you ? ? ? ile |
| A17 | f. 3 G1 r3 | 248,45,318,125 | q · g · z | Ja[p]an | q (usage q pour p) |
| A18 | f. 3 G3 r6 | 2118,70,2190,120 | n · u · w | want | u → want ; n → wvnt |
| A19 | f. 3 G4 r7 | 485,160,560,210 | n · u · w | cable (f. 3) | u → ca… ; n → cv… |
| A20 | f. 3 G4 r10 | 710,150,770,210 | s · o · a | cable (f. 3) | o → …le ; s → …lc |
| A21 | f. 3 G5 r7 | 1345,150,1420,225 | l · t · b | result | t → result ; l → resutt |
| A22 | f. 1 G1 r7 | 525,335,630,480 | j · y · z | 女 (ouverture) | j → poju 女 ; y → 妓 |
| A23 | f. 1 G1 r8 | 625,340,690,410 | u · n · w | 女 (ouverture) | u → poju 女 |
| A24 | f. 1 G1 r9 | 712,318,795,455 | p · k · b | 士 (instable) | p → podo 士 ; k → kodo 吳 |
| A25 | f. 1 G2 r5 | 1208,352,1250,412 | s · z · r | 之 妹 (hypothèse x) | forme de « sc » |
| A26 | f. 1 G3 r9 | 1280,465,1380,600 | p · k · b | 姊 | p → poqi 姊 |
| A27 | f. 1 G4 r4 | 1752,495,1825,545 | n · u · w | ‹jnqa› | u → juqa (逐 ?) |
| A28 | f. 1 G4 r5 | 1850,500,1912,585 | g · q · z | ‹jnqa› | g/q |
| A29 | f. 1 G5 r7 | 668,610,740,665 | v · n · r | 所 | bovu 所 |
| A30 | f. 1 G5 r9 | 800,605,860,665 | r · v · n | 願 | r → rume 願 |
| A31 | f. 1 G7 r1 | 1880,610,1975,725 | g · q · z | 救 | g → gaho 救 ; q → 涂 |
| A32 | f. 1 G7 r2 | 1962,622,2015,675 | a · o · u | 救 | a → gaho 救 ; o → 凊 |
| A33 | f. 1 G8 r4 | 383,728,445,775 | o · a · u | 兄 | o → foya 兄 |
| A34 | f. 1 G9 r3 | 1105,730,1205,845 | j · y · z | 女 (令女子) | j → poju 女 |
| A35 | f. 1 G9 r4 | 1198,740,1265,800 | u · m · n | 女 (令女子) | u → poju 女 |
| A36 | f. 1 G10 r6 | 2215,745,2275,800 | a · o · u | 送 | a → jufa 送 |
| A37 | f. 1 G13 r3 | 1952,840,2028,935 | b · f · l | 他 | b → cobi 他 |
| A38 | f. 1 G14 r8 | 598,945,672,1030 | k · p · z | ‹l. 6› | nabelen?ak? |
| A39 | f. 1 G14 r11 | 885,985,955,1030 | u · n · m | ‹l. 6› | nabelen?ak? |
| A40 | f. 1 G15 r1 | 1095,950,1175,1040 | i · j · r | ‹l. 6› | ?oeicobubi |

Contrôles cachés (attendu fixé ici) :

| id | lieu | boîte | formes | attendu | pourquoi sûr |
|---|---|---|---|---|---|
| CA01 | f. 2 G8 r10 | 1542,375,1608,428 | a · o · u | **a** | « you » (hea), mot sûr |
| CA02 | f. 2 G13 r5 | 476,622,526,670 | o · a · u | **o** | G13 sûr (« help so ») |
| CA03 | f. 2 G12 r4 | 1830,522,1887,566 | u · n · w | **u** | « you » (heau…), u→a |
| CA04 | f. 2 G14 r7 | 1378,628,1505,682 | w · u · m | **w** | « him » (w→m) |
| CA05 | f. 1 G6 r3 | 1244,618,1325,672 | n · u · w | **n** | nacu 求, sûr |
| CA06 | f. 3 G3 r5 | 2025,68,2122,120 | m · w · n | **m** | « want » (m→w), sûr |
| CA07 | f. 1 G3 r6 | 1088,495,1140,545 | a · o · u | **a** | nayo 母, sûr |
| CA08 | f. 1 G11 r6 | 515,850,568,900 | o · a · u | **o** | gope 到, sûr |
| CA09 | f. 1 G16 r5 | 2180,960,2258,1045 | h · k · b | **h** | l. 6, h net |
| CA10 | f. 2 G6 r9 | 2222,250,2352,310 | d · s · c | **d** | « and » (motherand), sûr |
| CA11 | f. 3 G1 r2 | 180,40,248,95 | u · n · w | **u** | « Japan » (u→a), sûr |
| CA12 | f. 3 G4 r4 | 335,135,412,210 | l · t · b | **l** | « to » (l→t), sûr |

### Tranche b

| id | lieu | boîte | formes proposées | mot / passage | effet (clé ou table inchangée) |
|---|---|---|---|---|---|
| B01 | 9/3 G7 r2 | 278,400,326,460 | c · e · o | 9/3 milieu | lcuuvd / levud |
| B02 | 9/3 G7 r3 | 350,400,402,460 | u · v · a | 9/3 milieu |  |
| B03 | 9/3 G7 r4 | 410,400,474,460 | u · v · a | 9/3 milieu |  |
| B04 | 9/3 G7 r5 | 486,400,570,460 | v · u · a | 9/3 milieu |  |
| B05 | 9/3 G8 r4 | 1440,375,1500,485 | j · y · g | 9/3 milieu | youjevd / youqeno |
| B06 | 9/3 G8 r6 | 1543,420,1592,470 | v · u · a | 9/3 milieu |  |
| B07 | 9/3 G8 r7 | 1590,415,1632,470 | d · o · a | 9/3 milieu |  |
| B08 | 9/3 G10 r2 | 258,540,310,595 | c · e · o | 9/3 milieu | icuu / iesu |
| B09 | 9/3 G10 r3 | 330,525,392,595 | u · s · v | 9/3 milieu |  |
| B10 | 9/3 G10 r8 | 738,540,787,595 | u · e · v | 9/3 milieu | …ruvl / …renil |
| B11 | 9/3 G10 r9 | 782,540,830,595 | v · i · u | 9/3 milieu |  |
| B12 | 9/3 G11 r2 | 1236,535,1305,595 | v · o · u | 9/3 milieu | evso / eosa |
| B13 | 9/3 G11 r4 | 1398,530,1458,595 | o · a · e | 9/3 milieu |  |
| B14 | 9/3 G11 r9 | 1735,500,1808,595 | d · e · l | 9/3 milieu | …ojdi / …ojei |
| B15 | 9/3 G12 r4 | 2274,535,2318,595 | e · c · o | 9/3 milieu | rmuee / rmuce |
| B16 | 9/3 G12 r6 | 2372,535,2422,595 | w · u · m | 9/3 milieu |  |
| B17 | 9/3 G13 r3 | 345,668,400,715 | u · v · a | 9/3 milieu | wau / wav |
| B18 | 9/3 G14 r1 | 1150,668,1208,725 | u · a · i | 9/3 milieu | udy / ady |
| B19 | 9/3 G14 r5 | 1575,650,1630,742 | g · y · j | 9/3 milieu | gg / qq |
| B20 | 9/3 G14 r6 | 1652,650,1712,742 | g · y · j | 9/3 milieu | gg / qq |
| B21 | 9/3 G14 r8 | 1792,668,1846,725 | u · v · a | 9/3 milieu | …uad / …vad |
| B22 | 25/2 G1 r7 | 628,170,702,272 | g · n · z | de[vou]t | n → devout |
| B23 | 25/2 G1 r8 | 695,190,762,252 | o · a · u | de[vou]t | a → devout |
| B24 | 25/2 G1 r9 | 765,120,860,255 | c · e · o | de[vou]t | e → devout |
| B25 | 25/2 G8 r9 | 1688,448,1805,502 | v · u · n | throw of[f] … | ejotrubu?d |
| B26 | 7/7 G1 r9 | 852,288,925,362 | g · z · j | lovesick … | …xa |
| B27 | 7/7 G1 r10 | 925,295,1030,347 | a · n · v | lovesick … | …xa |

Contrôles cachés (attendu fixé ici) :

| id | lieu | boîte | formes | attendu | pourquoi sûr |
|---|---|---|---|---|---|
| CB01 | 9/3 G9 r4 | 2214,405,2298,455 | m · w · u | **m** | « two » (m→w), mot sûr |
| CB02 | 9/3 G9 r10 | 2640,405,2700,455 | a · o · u | **a** | « you » (hea), sûr |
| CB03 | 9/3 G2 r10 | 1848,150,1892,205 | o · a · e | **o** | « return to me », sûr |
| CB04 | 9/3 G3 r5 | 2354,145,2420,200 | h · l · d | **h** | « with your », sûr |
| CB05 | 9/3 G9 r6 | 2358,410,2402,455 | e · c · o | **e** | « two of » (e→o), sûr |
| CB06 | 25/2 G2 r3 | 1158,195,1236,250 | n · u · v | **n** | « love » (n→v), sûr |
| CB07 | 25/2 G2 r6 | 1418,195,1496,250 | u · n · v | **u** | « ask » (u→a), sûr |
| CB08 | 7/7 G3 r3 | 278,410,372,470 | w · v · n | **w** | « merciful » (w→m), sûr |
| CB09 | 7/7 G3 r2 | 222,415,282,470 | o · a · e | **o** | « be merciful » (o→e), sûr |

### Exemples de formes, tranche a (main de la p. 49–50)

- a : clair rosamonde, a F1 (2228,375,2280,420) · f2 G5 r8 F2 (1398,260,1456,302)
- o : clair soong, o (3) F1 (348,470,400,522) · f2 G7 r9 F2 (690,360,740,405)
- u : f2 G16 r3 F2 (395,742,475,795) · f2 G14 r2 F2 (1112,630,1178,682)
- n : clair soong, n F1 (395,470,452,522) · clair rosamonde, n F1 (2436,382,2486,422)
- w : f2 G4 r8 F2 (735,228,845,295) · f3 G2 r6 F3 (1220,48,1325,105)
- m : f2 G1 r3 F2 (350,110,445,170) · f2 G16 r5 F2 (556,745,640,797)
- g : f2 G2 r1 F2 (975,95,1035,215) · f1 G11 r5 F1 (440,845,505,960)
- q : f1 G4 r1 F1 (1595,478,1665,580) · f1 G5 r1 F1 (200,590,275,700)
- z : f2 G12 r6 F2 (1998,515,2055,605)
- s : f2 G15 r1 F2 (1848,636,1905,690) · f2 G8 r4 F2 (1085,358,1138,420)
- r : f1 G11 r3 F1 (290,850,345,890)
- p : f1 G1 r5 F1 (450,330,545,460) · f1 G11 r1 F1 (155,845,240,958)
- k : f1 G12 r7 F1 (1440,838,1535,910) · f1 G12 r5 F1 (1250,830,1325,910)
- b : f1 G7 r5 F1 (2175,595,2262,692) · f2 G8 r7 F2 (1340,335,1430,418)
- l : f1 G4 r9 F1 (2120,470,2215,545) · f2 G15 r7 F2 (2258,615,2315,695)
- t : f2 G15 r6 F2 (2185,626,2250,696)
- d : f2 G11 r1 F2 (925,476,992,555) · f2 G12 r8 F2 (2196,498,2260,566)
- c : f2 G15 r4 F2 (2058,638,2108,696)
- j : f2 G8 r1 F2 (878,383,965,475) · f1 G4 r3 F1 (1690,470,1750,610)
- y : f1 G3 r7 F1 (1150,490,1245,605)
- i : f2 G2 r6 F2 (1298,100,1340,185) · f1 G11 r4 F1 (365,825,408,900)
- v : f2 G16 r4 F2 (478,742,558,795) · f2 G11 r3 F2 (1038,508,1088,553)
- f : f1 G8 r3 F1 (280,695,390,835)
- h : f2 G12 r1 F2 (1658,480,1725,560) · f1 G7 r3 F1 (2035,598,2112,672)
- e : f2 G5 r7 F2 (1336,258,1375,300) · f1 G6 r2 F1 (1222,615,1265,665)

### Exemples de formes, tranche b (une main par formulaire)

- M9 c : 9/3 G4 r6 (494,275,552,330)
- M9 e : 9/3 G1 r2 (294,155,332,200) · 9/3 G9 r5 (2302,410,2346,455)
- M9 o : 9/3 G4 r5 (425,290,475,332) · 9/3 G2 r2 (1210,160,1262,205)
- M9 u : 9/3 G3 r10 (2700,140,2790,200)
- M9 v : 9/3 G2 r6 (1503,150,1597,205)
- M9 a : 9/3 G3 r7 (2525,150,2582,200)
- M9 j : 9/3 G9 r7 (2405,380,2490,500)
- M9 y : 9/3 G3 r4 (2258,145,2322,240)
- M9 g : 9/3 G4 r1 (178,270,240,360)
- M9 d : 9/3 G1 r6 (645,95,730,205)
- M9 s : 9/3 G3 r9 (2644,140,2702,200)
- M9 i : 9/3 G3 r8 (2602,120,2640,200)
- M9 l : 9/3 G9 r3 (2152,375,2218,455)
- M9 w : 9/3 G2 r9 (1708,150,1812,205)
- M9 m : 9/3 G3 r1 (1950,150,2036,200)
- M9 h : 9/3 G9 r8 (2518,375,2590,455)
- F25 g : 25/2 G13 r4 (212,700,295,815)
- F25 n : 25/2 G13 r8 (550,700,665,760)
- F25 z : 25/2 G2 r8 (1595,180,1650,255)
- F25 o : 25/2 G2 r4 (1236,195,1300,250)
- F25 a : 25/2 G4 r2 (160,320,218,372)
- F25 u : 25/2 G4 r5 (418,318,498,372)
- F25 c : 25/2 G2 r7 (1540,195,1590,250)
- F25 e : 25/2 G4 r7 (598,318,655,372) · 25/2 G2 r2 (1106,195,1146,250)
- F25 v : 25/2 G4 r3 (213,318,280,372)
- J7 g : 7/7 G3 r1 (150,410,228,495)
- J7 z : 7/7 G1 r8 (757,260,857,340)
- J7 a : 7/7 G3 r9 (795,420,868,475)
- J7 n : 7/7 G1 r3 (330,275,412,335)
- J7 v : 7/7 G2 r2 (1330,300,1416,360)
- J7 e : 7/7 G1 r2 (258,280,305,335)
- J7 o : 7/7 G3 r4 (368,415,428,470)
- J7 w : 7/7 G4 r3 (1330,420,1452,478)
- J7 j : 7/7 G3 r8 (685,380,765,510)

Aucun exemple n'est une cible ni un contrôle de la même tranche (vérifié par script). Les contrôles ne servent pas d'exemple.

## Inventaire : ce qui est exclu (faute de copie certaine, lettre absente, ou déjà tranché par une planche valide)
- f. 2 : [you] G1 (u absent) ; [to] G15 (t fondu) ; G1 r3 m (contrôle de la 146, juste) ; G5 r4 « than » (v, planche 139, 3/3) ;
  G7 « sister » (lu, 139) ; G12 r5 « asked » (e, 139 : faute de copie) ; G14 r3 « ask » (d, 139, remarque « x » : ni d ni x ne donnent c) ;
  G11 « like » (une lettre de trop : faute certaine) ; G10 r2 y/n (« whom », groupe sûr : la lettre ne décide pas d'un mot non sûr).
- f. 1 : G4 r1, G4 r7, G5 r1 (q), G8 r1 (r), G13 r5 (b), G10 r5 (f) : lus par la planche 145b (3/3) ; {秘} (code rare : question de
  table, pas de lettre) ; ‹儷›‹觱› (`fona`, `bele` : lettres nettes, codes rares) ; `korohepuri` (lettres nettes, hors phase).
- 9/3 milieu : seules les lettres où les deux lectures aveugles (Claude, Brice R17, `dx-reader-r17/answers/r17-comparaison.json`) divergent
  sont posées ; lettres concordantes non posées. Divergences **non posées faute de pouvoir isoler le signe avec certitude** : G13 r5 (l/b),
  G13 r7 (i/u), G14 r4 (u/ri) ; G7 : Claude lit 10 signes, Brice 9 : les signes r3–r5 posés sont les trois traits visibles entre « c » et « d ».
- 25/2 : « throw of[f] … » (`ejotrubuvd`) : lettres concordantes sauf r9 (w/v), seule posée ; le reste du passage n'est pas une question de forme.
- 7/7 : `tenocrszqu` r9 et r10 lus q et u par les deux lecteurs ; posés à la demande de Brice. Cette main n'offre ni q ni u ailleurs :
  formes proposées g · z · j (r9) et a · n · v (r10) ; q ou u = « aucune / autre forme » + remarque.
- Lettres entre crochets de 1915 et de mai 1916 : vérifiées à l'image le 15/10 comme erreurs du formulaire (fautes de copie certaines) ;
  « Chang Ki », « Tai » : noms, pas des lettres douteuses. **Mai 1916 : rien à poser.**

## Critères d'intégration (par tranche)
1. **Contrôles tous justes dans la tranche, sinon rien n'est intégré de cette tranche** (150a : 12/12 ; 150b : 9/9). Les tranches sont jugées
   séparément.
2. Une lettre compte si la forme choisie donne un mot (ou un caractère) cohérent **unique** sous la clé / la table **inchangée** ; le mot passe
   alors de {probable} à lu (ou le caractère à sûr). Pour un passage ‹irrésolu› à plusieurs lettres (G2 fin, G3, G18, 9/3, de[vou]t, …xa),
   les lettres choisies ne comptent que si **toutes** les lettres douteuses du mot sont choisies et donnent ensemble un mot unique ;
   sinon elles sont notées à titre d'information.
3. « aucune / autre forme », « impossible à distinguer », « illisible », « pas un signe » : le mot garde son état.
4. Une remarque peut retirer une lettre (la rendre douteuse), jamais en ajouter.
5. Les réponses des planches 139, 145, 145b, 146, 146b, 146c ne s'additionnent pas : à titre d'information seulement.
6. Aucune valeur tirée du seul sens n'est promue. Clé et table inchangées. Rien sur juin 1917.
7. Aucune modification de LECTURE/RESULTAT des dossiers f1/f2 ni du site ici : le résultat est consigné dans RESULTAT.md de ce dossier
   et signalé à l'agent de publication.

Écarts éventuels (boîtes corrigées après la planche-contact) : notés au HANDOFF, formes et attendus inchangés.
