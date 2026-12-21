# FIGURES : comparaison K1 (premier agent) / K1' (réplication, sans P0007) / K2 (toutes pages)

Rédigé après la mesure (voir `RESULTAT.md`). Données : `sorties/phase3_figures.tsv`, `sorties/phase3_irresolus_causes.json`, `scripts/phase3_figures.py` ; K1 = `../mesure/sorties/K1.json`, K2 = `../mesure/sorties/K2.json` (non modifiés). Occurrences = A + B, toutes pages chiffrées, nomenclateurs exclus.

## 1. Synthèse

- 80 figures attestées (hors nomenclateurs). **59 sont identiques à Morier 1808 (K0) dans K1, K1' et K2** : ce noyau est stable à l'épreuve d'une réplication sur page tenue à l'écart.
- Figures **nouvelles** (absentes de K0), estimées sur l'apprentissage : K1 et K1' donnent 16 à 17 figures ; **stables entre K1, K1' et K2** : 10=t, 11/12/20/22=∅ (nulles), 14=m, 15=h, 18=e, 19=a, 27=i, 81=e, 88=z (et 52=t, seule dans K1 et K2 : K1' ne l'a pas vue, 52 n'apparaît que sur P0007, 1 occ.). Les 40 redémarrages de K1' convergent tous vers le même optimum (stabilité 1,0 pour les 16 figures), mais **stabilité de l'optimiseur ≠ stabilité de la valeur** : les figures à ≤ 4 occurrences dépendent d'un seul contexte.
- **6 figures instables** (valeur différente selon la clé) :
- **6** : K0 e · K1 e · K1' e · K2 k (8 occ. toutes pages, dont 0 sur P0007).
- **13** : K0 — · K1 m · K1' m · K2 c (2 occ. toutes pages, dont 0 sur P0007).
- **38** : K0 m · K1 m · K1' m · K2 q (4 occ. toutes pages, dont 2 sur P0007).
- **41** : K0 — · K1 e · K1' d · K2 e (4 occ. toutes pages, dont 2 sur P0007).
- **71** : K0 — · K1 ∅ · K1' ∅ · K2 g (2 occ. toutes pages, dont 0 sur P0007).
- **94** : K0 — · K1 d · K1' g · K2 d (4 occ. toutes pages, dont 0 sur P0007).

- Lecture : 13, 38, 41, 71, 94 reposent sur 1 à 4 occurrences (valeurs faibles ; 94 = q est fixée à la main dans K2, K1 donne d, K1' donne g). **6 est la plus importante** : 8 occurrences, K2 = k (kingdom, kings, like : gain 124 nats) alors que K0, K1 et K1' gardent e (K0 fixée par protocole, le recuit ne la ré-estimait pas) ; **ni K1 ni K1' ne contiennent cette correction**, donc les mots du type « kingdom » ne sont pas lus par les clés mesurées. 38 = q (acquired, equally) : même remarque.
- **Sur P0007** (page tenue à l'écart) les figures **15 (h, 4 occ.), 18 (e, 4), 38 (2), 41 (2), 52 (1)** y apparaissent ; 52 est inconnue de K1' (mot en échec), ce qui coûte 1 mot au lecteur B.
- Les figures **inconnues** ou hors plage : 1 (2 occ.) et 734 (1 occ.) : non décodables.

## 2. Tableau complet

| figure | K0 Morier | K1 (1er agent) | K1' (ici) | K2 (toutes pages) | occ. A+B toutes pages | dont P0007 | statut |
|---|---|---|---|---|---|---|---|
| 1 | — | — | — | — | 2 | 0 | stable |
| 2 | e | e | e | — | 0 | 0 | stable |
| 3 | c | c | c | c | 26 | 0 | stable |
| 4 | m | m | m | m | 16 | 0 | stable |
| 5 | h | h | h | h | 130 | 24 | stable |
| 6 | e | e | e | k | 8 | 0 | INSTABLE |
| 7 | t | t | t | t | 3 | 0 | stable |
| 8 | e | e | e | e | 210 | 32 | stable |
| 9 | a | a | a | a | 138 | 34 | stable |
| 10 | — | t | t | t | 2 | 0 | stable |
| 11 | — | ∅ | ∅ | ∅ | 50 | 0 | stable |
| 12 | — | ∅ | ∅ | ∅ | 16 | 0 | stable |
| 13 | — | m | m | c | 2 | 0 | INSTABLE |
| 14 | — | m | m | m | 4 | 0 | stable |
| 15 | — | h | h | h | 34 | 4 | stable |
| 18 | — | e | e | e | 28 | 4 | stable |
| 19 | — | a | a | a | 14 | 0 | stable |
| 20 | — | ∅ | ∅ | ∅ | 10 | 0 | stable |
| 22 | — | ∅ | ∅ | ∅ | 6 | 0 | stable |
| 27 | — | i | i | i | 1 | 0 | stable |
| 30 | d | d | d | d | 140 | 22 | stable |
| 33 | m | m | m | m | 122 | 11 | stable |
| 34 | k | k | k | k | 46 | 12 | stable |
| 35 | f | f | f | f | 66 | 9 | stable |
| 36 | o | o | o | o | 200 | 38 | stable |
| 37 | a | a | a | a | 258 | 42 | stable |
| 38 | m | m | m | q | 4 | 2 | INSTABLE |
| 39 | s | s | s | s | 204 | 36 | stable |
| 40 | e | e | e | e | 279 | 52 | stable |
| 41 | — | e | d | e | 4 | 2 | INSTABLE |
| 43 | r | r | r | r | 236 | 32 | stable |
| 44 | t | t | t | t | 221 | 44 | stable |
| 45 | w | w | w | w | 104 | 22 | stable |
| 46 | y | y | y | y | 54 | 10 | stable |
| 47 | o | o | o | o | 270 | 29 | stable |
| 48 | b | b | b | b | 53 | 10 | stable |
| 49 | x | x | x | x | 23 | 4 | stable |
| 50 | t | t | t | t | 223 | 41 | stable |
| 52 | — | t | — | t | 1 | 1 | stable |
| 53 | u | u | u | u | 99 | 18 | stable |
| 54 | a | a | a | a | 184 | 36 | stable |
| 55 | p | p | p | p | 102 | 14 | stable |
| 56 | w | w | w | w | 26 | 5 | stable |
| 57 | d | d | d | d | 94 | 14 | stable |
| 58 | m | m | m | m | 39 | 8 | stable |
| 59 | f | f | f | f | 104 | 10 | stable |
| 60 | h | h | h | h | 245 | 36 | stable |
| 63 | p | p | p | p | 36 | 4 | stable |
| 64 | g | g | g | g | 88 | 16 | stable |
| 65 | c | c | c | c | 87 | 14 | stable |
| 66 | s | s | s | s | 127 | 30 | stable |
| 67 | b | b | b | b | 8 | 0 | stable |
| 68 | l | l | l | l | 114 | 22 | stable |
| 69 | o | o | o | o | 129 | 30 | stable |
| 70 | n | n | n | n | 250 | 40 | stable |
| 71 | — | ∅ | ∅ | g | 2 | 0 | INSTABLE |
| 73 | y | y | y | y | 73 | 8 | stable |
| 74 | e | e | e | e | 411 | 46 | stable |
| 75 | i | i | i | i | 282 | 36 | stable |
| 76 | l | l | l | l | 72 | 10 | stable |
| 77 | t | t | t | t | 264 | 21 | stable |
| 78 | p | p | p | p | 13 | 0 | stable |
| 79 | r | r | r | r | 143 | 22 | stable |
| 80 | c | c | c | c | 93 | 15 | stable |
| 81 | — | e | e | e | 22 | 0 | stable |
| 83 | n | n | n | n | 125 | 21 | stable |
| 84 | u | u | u | u | 90 | 8 | stable |
| 85 | r | r | r | r | 96 | 21 | stable |
| 86 | f | f | f | f | 44 | 8 | stable |
| 87 | i | i | i | i | 143 | 36 | stable |
| 88 | — | z | z | z | 8 | 0 | stable |
| 89 | u | u | u | u | 113 | 8 | stable |
| 90 | n | n | n | n | 166 | 24 | stable |
| 93 | l | l | l | l | 61 | 20 | stable |
| 94 | — | d | g | d | 4 | 0 | INSTABLE |
| 95 | g | g | g | g | 54 | 12 | stable |
| 96 | d | d | d | d | 56 | 16 | stable |
| 97 | s | s | s | s | 196 | 20 | stable |
| 98 | i | i | i | i | 151 | 28 | stable |
| 99 | b | b | b | b | 54 | 4 | stable |
| 734 | — | — | — | — | 1 | 0 | stable |

Statut : « stable » = K1, K1' et K2 donnent la même valeur (et la même que K0 quand K0 existe) ; « INSTABLE » = au moins une valeur différente.

## 3. Mots qui empêchent d'atteindre 95 % de mots lus (82 irrésolus de `../mesure/LECTURE.md`)

Objectif : 95 % de 851 mots chiffrés = **808 mots lus par le sens** ; le premier agent en a 705 (82,8 %). Il manque **103 mots**. Or il n'y a que 82 irrésolus ; **même en les résolvant tous on plafonne à 787 (92,5 %)** : il faut en plus faire passer ≥ 21 des 64 « restitués » (orthographe du copiste, une lettre rétablie) au statut « lu » par une règle d'orthographe assumée (« lettre simple pour double »), ce qui est une décision de protocole, pas une relecture d'image.

Classement des 82 irrésolus par cause (affectation à la main d'après le texte décodé et le contexte ; `sorties/phase3_irresolus_causes.json`) :

| cause | n | mots | comment on la lève |
|---|---|---|---|
| C1 séparateur douteux : mot coupé/joint par le copiste (fragments) | 34 | `ment`, `emba`, `ient`, `d`, `t`, `n`, `b`, `e`, `o`, `f`, `m`, `y`, `al`×5, `hi`, `ta`, `ake`, `es`, `rom`, `itis`, `ary`, `t?o`, `haueneiter`, `wilbe`, `ofoursuces`, `suporthis`, `niuisioneuen`, `thatful`, `ffr` | relire l'image : où est le point ? Beaucoup se règlent en recollant le fragment au mot voisin (dis-bursement, em-barrassing, a-ll…) ; peu d'effet de clé |
| C4 orthographe d'époque / du copiste (lettre simple pour double) | 28 | `sucesion`×4, `sucesor`, `suport`, `trops`×2, `smal`, `wil`×6, `litl`, `cary`×2, `opresed`, `equaly`, `unsetled`, `kep`, `ful`×2, `tok`, `til`, `fal`, `aly` | pas de relecture : règle d'orthographe (« -l » pour « -ll », « suc- » pour « succ- ») ; déjà traité pour les restitués, pas pour ces mots |
| C5 erreur de lecture probable d'un chiffre (confusions 50/56, 66/69, 70/76, 35/57, 64/68, 54/53) | 11 | `tot` (50/56 : *wot* ?), `wsrk` (66/69 : *work*), `raled` (*ruled*), `kilg` (*king*, 76/70), `insufaec` (*insufficient*), `regunars` (*regulars*), `wili`, `trost` (*trust*), `dor` (*for*, 96/35), `oeiefluence` (*influence*), `od` (*of*, 57/35) | **relire à fort grossissement** : ce sont les lignes les plus rentables |
| C6 mot réel absent du dictionnaire / lecture non tranchée | 5 | `uenal` (*venal*), `lax`, `unite`, `posts`, `raw` | sans effet de clé ; le dictionnaire propre contient `unite` ; le reste est un problème de seuil, pas de lecture |
| C2 figure rare | 2 | `ane` ×2 (41 : e ? y ? ; 2 occ.) | trancher la valeur de 41 (K1 e / K1' d / K2 e) |
| C3 nomenclateur | 2 | `4087` ×2 (« the 4087 government », « commanded by 4087 Officer » : *English/British* probable) | non résoluble par l'image : établir le sens (contexte) |

**Mesure honnête de ce que la relecture peut rapporter** : C1 + C5 + C2 = 47 mots (57 % des irrésolus) lisibles sur image ; C4 + C6 = 33 mots se règlent par règle/dictionnaire sans image ; C3 = 2. Atteindre 95 % exige donc (i) les 47 mots d'image, (ii) la règle d'orthographe, (iii) les 64 restitués reclassés lus : sans (iii), 95 % est hors d'atteinte.

## 4. Ce que cette comparaison dit de la clé

- Le noyau Morier (59 figures) est **confirmé indépendamment** : sur P0007 les deux lecteurs obtiennent 0,583 / 0,680 avec K1' et le dictionnaire propre, 0,676 / 0,728 avec l'ancien dictionnaire (post hoc).
- Les écarts K1/K1' sont minimes (41, 94) et sans conséquence sur P0007 (0,593/0,689 avec K1 contre 0,583/0,680 avec K1' à dictionnaire égal).
- La figure **6 = k** (8 occurrences) et **38 = q** (4) sont les seules divergences de K2 par rapport à Morier ; elles ne figurent ni dans K1 ni dans K1' : la mesure ne les couvre donc pas. À confirmer par une page tenue à l'écart *avec* K2 apprise hors de la page (pas faisable ici sans casser le protocole).
