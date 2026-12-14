# Table v3 du chiffre Van Haeften (Vienne, 1798) — v2 + volets N° 26 et « N° 27 »

Matériau : `table-v2/` (non modifié), `chiffre-n26/CHIFFRE-N26.txt`, `clairs-n26/CLAIR-N26-complet.txt`, `chiffre-n27/CHIFFRE-N27-v2.txt`, `clairs-n27/CLAIR-N27-complet.txt` (lu, sans usage : voir § 0). Aucune image, aucun réseau. Les dossiers `chiffre-n23/`, `clairs-n23/`, `validation/` n'ont pas été ouverts. Scripts et alignements de travail : `[private scratch folder, path withheld]/vh3/` (`al26.txt`, `al27.txt` = alignement groupe par groupe avec drapeau T forcé / B probable / S ambigu / Z zone non résolue / N nul / X queue).

## 0. Découverte à signaler : le « chiffre N° 27 » est la suite du chiffre du N° 26

`CHIFFRE-N27-v2.txt` (200 groupes) ne chiffre pas le texte de `CLAIR-N27-complet.txt` (Radstadt, Regensburg, « Zelve zoekt… ») : aucune de ses séquences n'y correspond (pas de « Minister der Buitenlandsche Zaaken », pas de « Radstadt »), alors qu'il s'aligne **groupe pour groupe** sur `CLAIR-N26-complet.txt` L51-L69, de « …te geeven, nog voegen, dat er my in allen opzigten aan gelegen zynde… » à « …in myne gecyfferde brief van den 3de Jan: te ontvouwen. » (147 mots pour 200 groupes ; le volet N° 26 donne 82 mots pour 110 groupes : même rapport 1,35). Preuves : « ik niets zal verzuimen om er het Succes van te verzekeren » (826- 294" 512" 776 108+ 424 422 877 398 670" 272 760 80+ 102+), « Burger Blaauw » (même mot que dans le volet N° 26, avec les mêmes paires d'homophones), « zal de Commissie » (512" 907- 731° 150), « Baron van Thugut » (683- 632- 580 901 comme au N° 29). Conséquences : (a) les 200 groupes ont été alignés sur le N° 26 ; (b) le N° 27 réel n'a pas de chiffre dans le matériau fourni, `DECODE-N27.txt` décode donc ce volet-là (en-tête explicite) ; (c) les fichiers du chiffre ne sont pas modifiés (rien à y changer, seul l'étiquetage « N° 27 » est à revoir par l'équipe : volet v0087-v0088 = suite du N° 26 ?). Dans la suite, « N27 » désigne ce fichier de chiffre, non la lettre N° 27.

Les deux volets du N° 26 laissent un trou de clair non chiffré dans le matériau : L12-L50 (39 lignes), sans chiffre fourni.

## 1. Comptes

| Statut | v2 | v3 |
|---|---|---|
| sûr | 439 | 467 |
| probable | 369 | 416 |
| nul | 36 | 41 |
| inconnu | 15 | 40 |
| Total | 859 | 964 |

105 jetons nouveaux (16 sûr, 59 probable, 5 nul, 25 inconnu). 43 lignes de la v2 changent ou sont revues (`CHANGEMENTS-v2-v3.tsv`) : 13 `probable` promus `sûr` (182" 34+ 77+ 390" 929° 932 448" 758° 134° 817" 128° 84- 32"), 1 `sûr` rétrogradé (556°), 4 valeurs corrigées (670" 117 50 715-), 17 `probable` confirmés restant `probable`, 8 tendus ou contestés sans changement (752- 954 617- 62" 737" 434" 961° 729). Les 25 inconnus nouveaux sont des groupes d'une zone non résolue (« Nationaale Vergadering », « Ministerie alhier… doch », « verkrygt », « vouwen »…) ou les 6 groupes de queue sans clair.

Règles appliquées : celles de la v2. Un jeton neuf n'est `sûr` que s'il est forcé (un seul mot possible) entre deux voisins `sûr` déjà appuyés sur ≥ 2 occurrences, ou répété en contextes différents ; tout découpage arbitraire reste `probable` (Commissie = 731° 150|226 117|970", Blaauw = 4 groupes, zullen, gecyfferde, gedrag…). Un `probable` v2 n'est promu que si une occurrence nouvelle est forcée et que l'occurrence v2 n'était pas marquée faible, ou si les deux contextes sont fermes. Dans plusieurs cas des promotions s'appuient les unes sur les autres (134° andere → 20 reden → 919 wilde) : c'est la seule chaîne, à reprendre si 134° est contesté.

## 2. Fiabilité de la v2 mesurée par ces deux volets

Mesure honnête : ces volets n'ont pas servi à construire la v2. 99 jetons `sûr` v2 distincts y reparaissent (140 occurrences sur 310 groupes).
- **94 confirmés** (133 occurrences : 41 + 92) avec la valeur attendue.
- **2 tendus** : `752-` « na » (N26 « Extraordinaris Envoyé naar Weenen » : « naar » ou « na »), `954` « d » (N26 « verzoch-t » : t ; il est confirmé « d » dans N27 « gemotiveer-d »). Ni confirmés ni réfutés : même tension que dans le N° 34.
- **1 contredit** : `556°` « dit » (v2 `sûr`, unique, N33 « van dit Hof ») ; ici la lecture 1:1 « zien, dat het gedrag » demande `11+ 2- 556°` = zien dat het. Rétrogradé `probable`. Contradiction non certaine.
- **2 non vus en clair** (zone) : `350`, `601-` (zone « van den 10de December » / « indien men »).
- Au niveau des jetons : 94/99 = 95 % confirmés, 1 % contredit ; aucun des `sûr` v2 dont la valeur est une lettre ou une syllabe (t, n, e, ge, be, ik, en…) n'est faux. Les `sûr` fragiles de la v2 listés en N° 34 (`272+`, `393+`, `968"`, `859°`, `442"`, `875`, `789-`, `374-`, `791-`, `182-`, `507`, `850`, `670-`, `906`, `340-`, `789°`, `299+`) ne reparaissent presque pas ; trois reviennent et sont confirmés : `442"` « t » (N26 ×2), `859°` « het » (N27 L11), `850` « wijz » (N27 « wyze »).
- Rappel de la v1 : un `sûr` v1 sur ~16 modifié par le N° 34 ; ici 1 sur 99 (moins de 2 % contre 6,3 %), sur un échantillon plus court et avec beaucoup de mots courants.
- Parmi les 45 `probable` v2 revus : 13 promus, 17 confirmés, 4 corrigés, 8 tendus ou en zone, soit environ 1 sur 11 corrigé, plus bas que sur le N° 34 (1 sur 3) : les corrections portent sur des valeurs déjà notées « faible » en v2.

Cas notables : `272` (lecture arbitrée de la relecture B, « te ») est confirmé par l'alignement ; `328-` aussi (« de ») ; `242` de la lecture A était faux (L04 « Succes van te verzekeren » : 272 = te, comme L01).

## 3. Couverture des dépêches par les `sûr`

Mesure indépendante (table v2, avant apprentissage) :

| Volet | Groupes | `sûr` v2 | confirmés / tendus / contredit / en zone | `sûr`+`probable` v2 | jetons absents de la v2 |
|---|---|---|---|---|---|
| N° 26 | 110 | 43 (39,1 %) | 41 / 2 / 0 / 0 | 61 (55,5 %) | 48 (43,6 %) |
| « N° 27 » (= N° 26 suite) | 200 | 97 (48,5 %) | 92 / 0 / 1 / 4 | 135 (67,5 %) | 65 (32,5 %) |
| Total | 310 | 140 (45,2 %) | 133 / 2 / 1 / 4 | 196 (63,2 %) | 113 (36,5 %) |

Avec la table v3 sur ces mêmes volets (non indépendant, apprentissage inclus) : N° 26 : 59 `sûr` (53,6 %), 95 `sûr`+`probable` (86,4 %) ; « N° 27 » : 118 `sûr` (59,0 %), 183 `sûr`+`probable` (91,5 %). La prévision de la v2 (« pas plus de 50 à 55 % en `sûr` » sur une dépêche neuve) est tenue au vu du N° 27 (48,5 %) et dépassée par le bas sur le N° 26 (39,1 %), plus riche en noms propres et en mots rares.

Alignement : N° 26, 59 groupes forcés (T), 28 probables (B), 3 ambigus (S), 13 zones, 7 nuls (6 de tête + `259-`). « N° 27 » : 97 T, 72 B, 7 S, 24 zones ou queue.

## 4. Enseignements pour la structure

- `259-` ouvre le texte dans une quatrième dépêche (N° 29, 31, 34, 26) ; N° 26 a 6 nuls avant lui (845 766 340" 711- 319- 617-).
- Mots pleins en un groupe : Zaaken = 77+ 108+, zending = 858 800-, bekend = 523- 815-, gemaakt = 131" 86" 442", gemerkt = 131" 105" 442", gehouden = 375- 782-, toegekomen = 508 375- 743-, kennende = 591- 32+, bedriegen = 777° 805° 498-, verzekeren = 760 80+ 102+ (80+ et 5+ : deux homophones « zeker »). « van den » en un seul groupe (237- 484° 507). `de` souvent non chiffré (dewelke, tot de, Weenen te…).
- Homophones « mij » : 182" (sûr, 4 occurrences), 929° ; « Commissie » s'écrit toujours 731° + (150 ou 226) + (970" ou 117) ; « Blaauw » = 301°/210" (b) 103°/66" (la) 706°/215" (u) 788°/361" (w) : les paires `706°`/`215"` valent toutes deux `u`, comme dans « zullen » (443"/931° z, 215"/706° u, 132"/710°/985- l, 590"/584"/83-/920- en).

## 5. Doutes

- **Zones non résolues** (inconnus nouveaux) : « gy » = 61" ou 437" (un groupe en trop : 61" garde « krach ») ; « Nationaale Vergadering » = 740" 273" 59" 62" 614 (62" « overle » v2 peu compatible) ; « Ministerie alhier onder de hand van te prevenieeren doch » = 467+ 319" 298- 749- 670" 202 996" 798° (8 groupes pour 9 mots, `749-` « fer » v2 et `670"` non appliqués) ; « verkrygt » = 378- 748- 749- ; « slagen / Voor 't overige » = 76 351 645" ; « van den 10de December » = 417 350 457° ; « formeelste » = 961° 315 ; « indien men » = 873- 601- (valeurs v2 « en » incompatibles) ; « ontvouwen » = 813 915 921 925 + 108+ ; `362- 531-` « goedgevonden heeft » en deux groupes non départageables (probables).
- **Découpages non prouvés** (`probable`) : Commissie, Blaauw, gecyfferde = 633° 524° 76-, gedrag = 633° 28- 627°, gemotiveerd = 131" 268" 434" 681 954, behoeve = 306° 43-, nominatie = 447" 33" 294°, Extraordinaris Envoyé = 241- (un groupe ?), Caracter van den = 414° 484°, brief van den 3de Jan: = 168° 484° 693° 637-, Styfheid = 389 127 737" 766- (737" en trop ; « ijf » 127 garde 2 occurrences).
- **Valeurs corrigées sur peu de preuves** : `50` « na »→« s » (Staat-s-minister ; la lecture de N29 « straks naa » = … 50 277 est à revoir : 277 « a » et 744" restent faibles) ; `715-` « rig »→« ig » (over-een-kom-st-ig) ; `117` « ie »→« sie » ; `670"` « van het »→« van ».
- **Conflits non tranchés** : 369 (« niet » dans « van er niet in » ET « schryven » dans « toe-schryven » : inconnu) ; 434" (« ti » ou « go ») ; 729 (« u » dans « zou » ou « ude ») ; 961° (« eel » ou « deel ») ; 556° ; 752- ; 954.
- **7 groupes de queue** (26+ 900 32- 968° 48- 810° 970°) après « ontvouwen » : aucun clair en regard ; nuls de fin ou formule de clôture (« Waarmede de eer heb… »). Les 6 jetons neufs sont `inconnu` ; 26+ garde « dat ». 
- Les promotions en chaîne (§ 1) et celles qui reposent sur « un seul mot possible » supposent qu'aucun mot n'a été omis par le chiffreur (les « de » omis rendent cette hypothèse fragile : dewelke, tot de, van de).

## 6. Erreurs probables de transcription

- `CHIFFRE-N26.txt` : 110 groupes, non 109 (L03 a 13 groupes comme L04). `294°?` (L07, « natie ») : la valeur v2 `294"` vaut « niets » (sûr) et n'a pas sa place ici ; c'est soit un autre jeton (anneau réel), soit une mauvaise marque. `740"` (L03) et `740-` (L06) restent distincts (van de / ken). Le filet de remplissage entre `362-` et `531-` (L09) n'est pas un groupe.
- `CHIFFRE-N27-v2.txt` : `737"` (L05) sans rôle dans « Styfheid » ; `921` (L16, sans marque) contre `921"` (v2, « de prins ») : marque omise possible ; `484°` et `485°` voisins (Caracter van den / Burger) : confusion 4/5 possible ; `369` à relire (deux lectures incompatibles) ; `873-` et `601-` (L14) en conflit avec leurs valeurs v2 : relire les marques. Les trois désaccords arbitrés (272, 328-, 970°) : 272 et 328- confirmés ; 970° dans la queue, non éprouvé.
- Hérités de la v2 et toujours ouverts : voir `table-v2/NOTES-TABLE-v2.md` § 5.

## 7. Fichiers

- `TABLE-VH-v3.tsv` — 964 lignes + en-tête (colonnes de la v2 : code, valeur, statut, occurrences, justification). Justification : état v3, occurrences des volets N26/N27 (« N26 gR : avant | valeur | après », R = rang du groupe dans le volet), puis la justification v2 reprise après « v2 : ».
- `DECODE-N26.txt`, `DECODE-N27.txt` — ligne de chiffre, décodage par la table v3, lecture alignée (ligne « = »).
- `CHANGEMENTS-v2-v3.tsv` — 43 lignes avec type et raison ; la mesure de fiabilité de la v2 est en tête.
- `NOTES-TABLE-v3.md` — ce fichier. `STRUCTURE.md` n'a pas été régénéré (non demandé).
