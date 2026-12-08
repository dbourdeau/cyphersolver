# Table du code Bonnac (1753) — v2 : extension sur N° 61, N° 63 et l'annexe du N° 61

Méthode : décodage des trois chiffres avec la v1, alignement suivi sur les clairs d'époque, valeurs des
codes nouveaux posées à la main puis contrôlées sur toutes leurs occurrences. Aucun autre dossier lu, pas
de web. Fichiers de travail dans `work2/` (`new.tsv` = codes nouveaux, `promo.tsv` = promotions,
`fix.tsv` = corrections de lecture par rang, `unk.tsv` = groupes tronqués sans code, `build.py`).

## Comptes

| statut | v1 | v2 | détail |
|---|---|---|---|
| sûr | 537 | **603** | 537 de v1 (inchangés) + 60 nouveaux + 6 promus de « probable » |
| probable | 40 | **56** | 34 de v1 + 21 nouveaux + 594 (« inconnu » en v1, valeur probable « mauvais ») |
| nul | 16 | **26** | 16 de v1 + 10 codes vus seulement dans le bourrage final du N° 61 |
| inconnu (sans valeur) | 2 | **4** | 862 (v1) + 701, 1065, 597 (nouveaux, aucune valeur attestée) |
| total | 595 | 689 | 94 lignes nouvelles |

- **Codes ajoutés avec valeur : 81** (60 sûrs, 21 probables), plus 594 qui reçoit une valeur probable.
- **Promus de probable à sûr : 6** — 487 ont (en ont ; ont remarqué), 1061 s (mots), 1088 j/i (faisoit),
  248 et (deux fois), 267 u (devroient, debaucher, vouloit), 444 v/u (degouter).
- Restés « probable » bien que revus : 715 bu (« bu·e·s » pour [?Buijs], nom douteux au clair), 463 ay (voir
  plus bas), 856 tes (l'occurrence de l'annexe est à lire 858), 835 z (seulement dans les têtes de bourrage).
- Règle de statut : celle de v1. J'ai en plus laissé « probable » (a) deux codes nouveaux adjacents vus une
  seule fois chacun (404·197 vrais principes ; 126·159 tentatives afin ; 406·970 qu'on form-), puisque le
  voisin n'était pas sûr au préalable ; (b) les codes dont un voisin demande une correction de lecture ou
  dont la valeur dépend d'un code v1 discuté (1046 zi, 573 as, 375 able, 156 gouverne, 823 go, 1158 onze,
  191 bien) ; (c) les codes dont le chiffre même est douteux (1104 fre, 193 des, 769 traité, 954 st) ;
  (d) 939 « ville » (nom [?Rovillere] douteux au clair), 141 « et » (pourrait être un signe de ponctuation),
  101 « à » (devant le 701 non lu), 174 « obligé » (une occurrence nette dans l'annexe, l'autre aberrante).

Part des groupes (avec v2) : N° 61, 809 groupes : 745 sûrs tels que lus, 14 corrigés, 15 probables,
28 hors texte, 3 tronqués sans code, 2 sans valeur, 2 « nuls » de v1 dans le texte (838, 574). N° 63,
221 groupes : 203 sûrs, 3 corrigés, 4 probables, 8 hors texte, 3 sans valeur (701). Annexe, 170 groupes :
160 sûrs, 1 corrigé, 6 probables, 3 hors texte.

## L'alignement

- **N° 63** : le chiffre ne couvre que la seconde moitié du clair. Les deux premiers alinéas (Comte de
  [?Finschetti] ; le Pensionaire incommodé) n'y sont pas ; le chiffre commence, après 5 groupes de tête
  `835 198 482 645 643`, à « La nouvelle de l'accommodement du Roi de Prusse… » et va jusqu'à « ni le
  succés », puis `1008 433 643`. Le passage répété par le copiste (`168 670 296 891 1156 727 421 737 195
  609 593`, « le Comte Schullenbourg des Enfa- ») est décodé tel quel.
- **N° 61** : tête `643 835 837 108 140 643`, texte du début (« Il me paroit qu'on est ici… ») jusqu'à
  « à Mons.r le controlleur General », puis 1037 et 21 groupes de bourrage. Les pages marquées dans le
  fichier « dépêche A » / « suite hors du lot » sont bien la suite du N° 61 : la réclame 291 (« du ») se
  raccorde sur « du Côté **du** Dauphiné », la réclame 332 sur « preten·d'·ent ». Le chiffre du N° 61
  **s'arrête avant** la pièce jointe.
- **Annexe** : voir plus bas — c'est la pièce jointe.

## Annexe du N° 61 : clair trouvé

La feuille « sans tête et sans queue » est le chiffre de la pièce jointe à titre centré du clair N° 61,
« Memoire pour Monsieur le Controlleur General ». Elle commence par le titre même
(`233 172 709 186 82 1132 872 1156 985 103` = memoire · pour · monsr · le · con·t·ro·l·leur · general),
suit le clair mot à mot jusqu'à « repasser en France » et se termine par `1037 589 140` (marques de fin
connues de v1). Elle a donc une fin régulière et pas de bourrage de tête. Elle a servi à l'extension :
572 marquis, 338 hollande (4 fois), 324 rendu, 985 leur, 440 seigneur, 502 sort, 720 intention, et en
probable 939, 1104, 126, 159, 174.
Écarts chiffre / clair dans l'annexe : « il aura **attention** à s'informer » (clair : intention) ;
« en la·i·ne » = en laine (clair [?Leine]) ; « supposé » est chiffré su·p·968·164 (voir 968 ci-dessous) ;
le nom du clair [?Rovillere] est chiffré ro·939·re.

## Contradictions ou tensions avec des valeurs « sûr » de v1 (rien n'a été modifié)

| code | v1 | ce que montrent les nouvelles dépêches |
|---|---|---|
| 35 | princes | N61 : `988 278 35` en face de « Vos Hautes **Puissances** » — valeur « puissances » très vraisemblable (v1 : 1 occurrence) |
| 5 | heureux | N61 : `1158 5` en face de « Onze **heures** » — heure/heureux (v1 : 1 occurrence) |
| 90 | mauvais | N61 : `890 90` en face de « Conseil **particulier** » (2 = particulier en v1) ; le chiffre dit peut-être autre chose que le clair, ou 90 est mal lu |
| 500 | quatre | N63 : « entre ces `500` cours » en face de « ces **deux** Cours » (v1 : 1 occurrence) |
| 173 | londres | N61 : « je ne puis pas `173` que la Cour de Vienne » = **croire** ; sans doute 113 (croi) mal lu, traité comme erreur de chiffre |
| 968 | posé | N61 : mi·re·`968`·i·838 = Mire**po**ix ; annexe : su·p·`968`·164(se) = sup**po**sé → la valeur paraît être « po » |
| 927 | u | gouverne·`927` (gouverneur, N63), ou·`927`·ir (ouvrir, N61), ou·`927`·ier (ouvrier), re·to·`927`·ner (retourner), de·co·`927`·ir (decouvrir) → la valeur paraît être « ur / vr » (v1 notait déjà « er ? ») |
| 828 | ami | `828`·573 = amas, ent·`828`·er = entamer → la valeur paraît être « am » (compatible avec amis = am·i·s ?) |
| 340 | ce | N63 : « dont `340` à present » en face de « dont **jusqu'**à present » ; partout ailleurs 340 = ce |
| 838 | nul | N61 : dans le texte, à la fin de « Mirepoi**x** » (mi·re·968·264·838) → vraisemblablement « x » |
| 574 | nul | N61 : dans le texte après « une reponse », là où le clair porte « **formelle** » |
| 554, 687 | venir, vé | « par·554·687 » = parvenue (venu·e) ; 687 sert de « ve » (preuve = pre·v·ve) — simple variante |
| 767 | mois | « chez moi » — variante moi/mois |
| 247 | peu | « je ne `247` pas croire » = puis (v1 notait déjà puis) |

463 (« ay », probable en v1) tombe en face de « prie » (pri·463) : « ay » ne convient pas (« e » ?) ; laissé
tel quel, probable.

## Erreurs de chiffres probables (fichiers CHIFFRE non modifiés ; rang compté à partir de 0)

| dépêche, rang | lu | supposé | clair |
|---|---|---|---|
| N63, 16 | 151 (à ; 1er chiffre épais) | 181 (la) | pour **la** Steuer |
| N63, 19 | 518 (rend) | 818 (er) | Steu**er** (st·eu·er) |
| N63, 178 | 906 (dis ; 6 ou 8) | 908 (cha) | **Cha**mbellan |
| N61, 43 | 193 (3 ou 5) | 195 (des) | **des** faits (193 gardé dans la table : des, probable) |
| N61, 389 | 824 (etat) | 524 (ga) | Ma**ga**zins |
| N61, 435 | 369 (par) | 569 (ici) | inquiet **ici** |
| N61, 553 | 174 | 172 (pour) | avoit **pour** objet |
| N61, 634 | 173 (londres) | 113 (croi) | **croire** |
| N61, 673 | 769 (6 surchargé) | 789 (traité) | **Traité** de commerce (769 gardé dans la table : traité, probable) |
| N61, 731 | 81 (taché) | 31 (à) | commencent **à** être |
| annexe, 139 | 856 (6, 8 ou 0) | 858 (ti) | aver**ti**r |

Groupes tronqués résolus par le clair : N61 `6?2`=612 (negociation), `118?`=1187 (Calai·s), `2?`=23
(augment), `82?`=828 (ent·am·er), `117?`=1173 (to·m·be·er), `2?`=276 (les), `67?`=675 (so·ir),
`?27`=327 (bien), `?5`=95 (con).
Non résolus (valeur connue par le clair, code inconnu, pas de ligne dans la table) : N61 rang 487 `[?]` = à
(à propos) ; rang 502 `33?` = fin de « attendant » (at·ten·…) ; rang 531 `[?]` = princesse.

## Ce que disent les groupes aux endroits « ---- »

- **N° 63, trois « ---- »** (« debite à ---- », « avec la permission de ce Prince à ---- », « pendant son
  sejour à ---- ») : chaque fois le **même groupe 701**, précédé de « à » (101, 151, 654). C'est donc un seul
  et même nom de lieu (ville ou cour) que le déchiffreur n'a pas écrit. Aucune occurrence ne donne le nom :
  701 reste sans valeur. 101 = « à », probable.
- **N° 61, « une Augmentation de ---- hommes par Compagnie »** : un seul groupe, **1065**, entre « de » et
  « homme » : un nombre, tenu en un seul code. Valeur non attestée : sans valeur.

## Autres écarts chiffre / clair (le chiffre fait foi)

- N61 : « me parlassent **d'[597]**, ne jugerez vous pas » : le chiffre a deux groupes (332 d' + 597) que
  le clair n'a pas ; 597 sans valeur. « une reponse 574 » : voir 574. « un Amas » : une·am·as.
  « tiranie » est chiffré ti·an·ni·e. « n'avoit **en** aucune façon besoin » (clair : [?eu]) : le chiffre
  porte 609 = en.
  « il n'**y** a pas été retenu » (N63 : 435 n'y + 151 à ; clair : il n'a pas eté retenu).
- N63 : le nom lu [?Verdel] est chiffré vé·de·l (Vedel) ; [?Minerai] = mi·ner·ai ; [?Buijs] = bu·e·s ;
  Schullenbourg = s·chu·l·l·en·bourg ; « Steuer » = st·eu·er (dans N62, v1 : de·eu·er).
- N61 [?repandent] = re·pa·n·de·ent ; [?Guarnisons] = ga·r·ni·son·s ; [?jugeroient] = juge·roient ;
  [?dont] = don (274) : lectures confirmées. [?eu] : le chiffre dit « en ».
- Bourrage final du N° 61 après 1037 : `94 163 182 258 300 292 559 50 295 464 18 370 542 566 590 644 837
  1131 382 227 589` — aucun sens ; `18 … 227` y encadre encore une suite, comme en v1. Dix codes n'y
  apparaissent que là (258, 292, 295, 300, 382, 464, 542, 566, 644, 1131) : classés « nul » par la même
  convention que v1, sans preuve qu'ils soient vides dans la table d'origine. 433 (nord, sûr par N61) figure
  aussi dans le bourrage final du N° 63.

## Limites

- 37 des 60 nouveaux « sûr » ne reposent que sur une seule occurrence encadrée ; plusieurs autres n'ont
  leurs occurrences que dans une même dépêche (93, 338, 572, 841, 1185, 488, 670, 891).
- Forme exacte des mots du répertoire indéterminable (735 avoi-/avoir, 717 envoy-, 275 commenc-,
  970 form-, 324 rendu ou « rendu » comme variante de 518, 1073 mepri-, 855 rompi-).
- 594 « mauvais » : appuyé par N61 (« être bien mauvaises ») et par le sens dans N59 (« un aussi [594]
  compte ») mais voisin 191 non sûr, et 90 = mauvais existe déjà : probable.
- 701, 1065, 597 : sans valeur ; je n'ai rien proposé.
- La colonne « preuve » des lignes v1 est celle de v1, complétée par « + N61/N63/ANNEXE (n) ».

## Écarts aux consignes

- Lignes v1 de statut « probable » non promues : reprises à l'identique aussi (valeur et statut).
- Statut « inconnu » conservé (v1) et étendu à 3 codes nouveaux sans valeur ; statut « nul » donné à
  10 codes nouveaux de bourrage (ce n'est pas une valeur attestée, seulement la convention de v1).
- Origine de 594 : « v2-nouveau » (inconnu en v1, valeur probable en v2).
- La colonne « occurrences » de v2 = occurrences v1 + occurrences telles que lues dans les trois nouveaux
  chiffres (répétition du copiste du N° 63 comprise, corrections non appliquées).
- DECODE : mêmes signes que v1 (`ø` nul, `‹n›` hors texte, `valeur{a←b}`, `valeur{?←b}`), plus `valeur?`
  pour une valeur « probable » ; les lignes de commentaire des chiffres sont recopiées, et une « lecture
  suivie » est ajoutée en fin de fichier.
- Un sous-dossier `work2/` a été créé dans le dossier de travail.
