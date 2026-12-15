# Table du code Bonnac (1753) reconstituée sur N° 59, 60, 62

Méthode : alignement monotone chiffre ↔ clair (proportionnel d'abord, puis lecture suivie), valeurs posées
à la main sur les répétitions, contrôlées sur toutes les occurrences. Aucune table extérieure ; aucun autre
dossier lu. Scripts et fichiers de travail dans `work/` (`map.txt` = valeurs, `fix.txt` = corrections de
lecture par position, `build.py` / `final.py` = contrôle et production des livrables).

## L'alignement tient

Le décodage suit le clair du début à la fin des trois dépêches. Contrôle automatique (alignement des
lettres décodées sur les lettres du clair, dans l'ordre) :

| dépêche | groupes | lettres décodées retrouvées dans le clair | lettres du clair couvertes |
|---|---|---|---|
| N59 | 1 826 | 96,5 % | 95,0 % |
| N60 | 405 | 96,2 % | 95,6 % |
| N62 | 496 | 96,5 % | 92,4 % |

Le reste vient des écarts réels entre chiffre et clair (voir plus bas), des abréviations du clair et de
l'orthographe (le chiffre épelle « Dunkerque » du·n·ke·r·que, « lendemain » le·n·de·main, etc.).

## Nature du système

- Code numérique à **table désordonnée** (non alphabétique) : codes voisins = valeurs sans rapport
  (1 republique, 2 particulier, 3 le roi de prusse, 5 heureux, 11 je, 12 faire, 13 la, 14 mais, 15 que, 19 du…).
  L'ordre alphabétique n'a donc servi à rien, ni comme contrôle ni pour combler.
- Étendue : groupes observés de 1 à 1198, donc un répertoire d'environ 1 200 nombres ; **595 codes distincts**
  vus dans les trois dépêches (2 727 groupes), dont 183 vus une seule fois.
- Contenu des 577 codes à valeur : environ **313 mots** (ou locutions : « etats generaux », « le conseiller
  pensionaire », « le greffier », « le roi de prusse », « l'imperatrice reine », « sa majesté », « de la »,
  « qu'il », « l'on »…), **208 syllabes ou radicaux** (communiqu-, satisfait-, connoiss-, arrang-, -tion, -ment,
  -roient…), **51 codes de lettre** (a b c e f g i j l m n p r s t u v w y z, à, é), **5 codes de point**
  (50, 68, 198, 1070, 1084 = fin de phrase). Le partage mot / radical est approximatif : beaucoup de mots
  servent aussi de syllabe (« bon·tés », « pour·roit », « par·fait·e·ment »).
- **Homophones nombreux** pour les mots outils et les lettres : que 15/54/674 ; de 133/337/718/974 ;
  à 31/151/325/654 ; et 44/62/96/162 (+ 248, 482) ; la 13/181/241 ; le 168/186 ; les 276/385 ; qui 311/402/751 ;
  je 11/53/287 ; qu'il 135/361/408 ; s 188/296/381/645/1152/1187 ; t 98/237/517/822/1042/1132 ; i-j 264/396/1088 ;
  er 235/818/953, etc. (environ 85 valeurs portées par 2 à 7 codes).
- **Nuls** : pas de nuls semés dans le texte. En revanche chaque dépêche est encadrée de groupes hors texte :
  N59 tête `643 72 140 94 108 1001 589`, fin (20 groupes) `1008 96 444 18 643 289 163 182 283 1008 140 108
  1090 515 838 835 589 248 227 1037` ; N60 fin `1037 589 198` ; N62 tête `68 198 482 574 589`, fin
  `1037 482 50 643`. Ces suites ne donnent aucun sens avec la table (bourrage). 589 précède le texte dans N59
  et N62, 1037 le suit dans N60 et N62 : marques de début / fin probables. 16 codes n'apparaissent que là
  ou comme marque et sont classés « nul » : 18, 72, 94, 108, 140, 163, 182, 227, 283, 574, 589, 643, 838,
  1001, 1008, 1037. Dans N62, `18 … 227` encadre « le chevalier de Bonnac c » placé AVANT « Je ne crains
  point… », alors que les mêmes mots reviennent plus loin à leur place : 18 et 227 semblent être des
  signes d'annulation d'un passage chiffré par erreur (hypothèse ; ils encadrent aussi une partie du
  bourrage final de N59).

## Comptes

| statut | codes |
|---|---|
| sûr | 537 |
| probable | 40 |
| nul | 16 |
| sans valeur (statut « inconnu » dans la table) | 2 (594, 862) |

Part des 2 727 groupes des trois dépêches :
- valeur sûre, telle que lue : 2 607 = **95,6 %** ; valeur sûre après correction d'une lecture : 23 (0,8 %) ;
- valeur probable : 46 (1,7 %) ;
- hors texte (têtes et fins) : 42 (1,5 %) ; nuls d'annulation dans le texte : 2 ;
- groupes tronqués dont le code reste inconnu : 4 ; sans valeur : 2 ; réclame : 1.

Règle de statut appliquée : « sûr » = au moins 2 occurrences dont la valeur se retrouve dans le clair à
l'endroit attendu, ou 1 occurrence entièrement retrouvée entre deux voisins eux-mêmes sûrs ; sinon
« probable ». J'ai en outre rétrogradé à la main en « probable » quelques valeurs à 2 occurrences dont
l'une cadre mal (487, 588, 1090, 248, 444, 835).

## Endroits où chiffre et clair ne s'accordent pas

### Erreurs de chiffres probables (fichiers CHIFFRE non modifiés ; liste complète dans `work/fix.txt`)

| dépêche, rang du groupe (compté à partir de 0) | lu | supposé | clair |
|---|---|---|---|
| N59, 62 | 592 (marqu) | 529 (tems) | perdre de **tems** |
| N59, 522 et 532 | 53 (je) | 83 (avoit) | qu'on **avoit** fermé ; qui **avoi**ent |
| N59, 684 | 598 (dre) | 558 (le conseiller pensionaire) | chez **le Conseiller Pensionaire** |
| N59, 688 | 655 (la cour) | 658 (fu) | **fu**rent (658 signalé possible) |
| N59, 1073 | 262 (j'ai) | 282 (doi) | ils **doi**vent (282 signalé possible) |
| N59, 1694 | 868 (ner) | 866 (ar) | **ar**rivé |
| N60, 50 | 53 (je) | 13 (la) | à **la** Republique |
| N62, 262 | 994 (pas) | 984 (avant) | **avant**ageuse |

Groupes tronqués ou douteux résolus par le clair : N59 `92?`=921, `86?`=863, `1?`=153 (françois), `47?`=473,
`4?`=467 puis 487, `13?`=135, `10?0`=1010 (Y·or·k), `6?`=609 (deux fois), `34?`=343, `7?` = réclame 750 ;
N60 `46?`=467, `49?`=498 (fer·a, et non 495) ; N62 `1?`=15, `37?`=377.
Non résolus (valeur connue par le clair, code inconnu, absents de la table) : N59 `26?` = v (sui·v·re),
`77?` = lettre, `3?` = ce ; N62 `114?` = tri (1144 plutôt que 1149 = pli).

Restent inexpliqués (probablement des erreurs de chiffres que je n'ai pas su corriger) :
- N59 gr. 92 : « premiere le·**379**·tu·re » : 379 = d' partout ailleurs, on attend un c (244 ou 425) ;
- N59 gr. 1340 : « an·non·**918**·t » (annonçoit) : 918 = co ;
- N59 gr. 1416 : « de·co·v·u·ir » (decouvrir), ordre des lettres bousculé ;
- N59 gr. 1669 : « ses **168**, et le Conseiller Pensionaire » : on attend « remarques », 168 = le ;
- N62 gr. 382-386 : « de **409 363 828 348 862** le desir » (clair : « de vous devoiler ») : pa·p·ami·l·[862]
  ne donne rien ; un autre verbe, ou des chiffres mal lus (820 pe au lieu de 828 donnerait a·p·pe·l·ler) ;
- N62 gr. 349-350 : « interessant · 997 · 13 · le roi de prusse » : 997 = entre (probable), 13 (la) en trop.

### Le clair s'écarte du chiffre (le chiffre fait foi)

- N60 : le chiffre porte « tout ce qui avoit été **fait dans cette affaire avoit été** par pure complaisance » ;
  le copiste du clair a sauté du premier « avoit été » au second. Le chiffre n'a pas « du Sr » devant
  Berkenroode, ni « ce » dans « Reste à savoir ce que ». « Nous **saurons** donc » au lieu de « apprendrons ».
  « **les** representation[s] de l'Angleterre ».
- N59 : « ce qui regarde **le transport des** Materiaux » (clair : « les Materiaux ») ; « qu'on y faisoit,
  **et qui leur en avoient rendu un aussi [594] compte** » (membre de phrase absent du clair ; 594 = un
  adjectif, bon / fidele / exact, non attesté ailleurs) ; « tous **les travaux** » (clair : tout le travail) ;
  « auquel je **devois** remettre » (voulois) ; « il s'exprime **assez** mal » (fort) ; « il m'a **promis**
  de raporter » (parû) ; « ce**ci** pourra tarder » (ce qui) ;
  « bien » manque dans le chiffre une fois (« vouloit [bien] faire au Memoire ») ; « Sa Majesté » y est
  toujours un seul groupe (196), sans « T. Chr. ».
- N62 : le chiffre ne porte pas « qui » devant « se trouve », ni « avec » devant « Elle » (982 = avec vient
  après « terminer ») ; « un de **mes** amis » (clair : un des Amis) ; « Steuer » est chiffré de·eu·er.
- Partout le chiffre abrège : « le roi » 161 souvent sans article distinct, pluriels et finales verbales
  non marqués, « pourra » chiffré pour·roi(t).

## Limites

- 183 codes ne sont vus qu'une fois ; ceux classés « sûr » le sont par encadrement, pas par répétition.
- Les valeurs sont données sous leur forme la plus fréquente ; un même code sert à plusieurs finales
  (143 = é / er / r ; 346 = ez / és ; 851 = roi / roit ; 473, 485 = il / ils ; 911, 965 = au / aux ;
  264, 396, 1088 = i / j). Ces variantes sont notées dans la colonne « preuve ».
- Je ne peux pas distinguer, pour un mot du répertoire, sa forme exacte dans la table d'origine
  (« satisfait » ou « satisfaire », « present » ou « presenter », « arrang- » ou « arrangement »).
- Environ la moitié du répertoire (≈ 600 nombres sur 1 200) n'apparaît pas dans ces trois dépêches.
- 409 = pa (pa·ru, pa·rié, sou·p·pa) ; la lecture « a » reste possible.
- 588 (« ay·ant » dans N60, « en ait porté » dans N59) et 487 (« ont été envoyés », « ont remis », mais
  « se feront » dans N62) : valeur hésitante, laissée « probable ».

## Écarts aux consignes

- La colonne « valeur » contient, quand il le faut, une apostrophe ou une espace (« qu'il », « de la »,
  « etats generaux ») et le signe « . » pour les cinq codes de point.
- Deux codes sans valeur (594, 862) figurent dans la table avec le statut « inconnu », qui n'était pas prévu.
- La table n'a de lignes que pour les 595 codes observés (pas pour les nombres jamais vus) ; les groupes
  tronqués (« 46? », etc.) n'y ont pas de ligne. La colonne « occurrences » compte les groupes tels que lus
  dans CHIFFRE (sans les corrections).
- Dans les DECODE, en plus de « · » et « [n] » : `ø` = nul, `‹n›` = groupe hors texte laissé en chiffres,
  `valeur{a←b}` = lu b, décodé comme a, `valeur{?←b}` = groupe tronqué, valeur tirée du clair, `{réclame b}`.
- La colonne « preuve » est produite par alignement automatique : elle donne le ou les mots du clair en face
  du groupe ; pour quelques codes courts le mot cité est le voisin immédiat.
- Un sous-dossier `work/` (scripts, fichiers intermédiaires) a été créé dans le dossier de travail.
