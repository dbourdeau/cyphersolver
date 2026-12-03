# D4 : notes de lecture, étape 1 (aveugle, avant K1v2)

Lettre chiffrée sur 3 images. On voit la cote « P.R. 52-132 », « T.c.Y.2 », le cachet AGS et la foliotation « 723 ». L'img01 porte une note postérieure, « La Reyna » : ces éléments d'archive ne sont pas transcrits comme jetons. La lettre compte 36 lignes (img01), 40 (img02) et 40 (img03). Une tache d'encre couvre le centre de chaque image : environ 60 jetons portent la mention « sous la tache ».

## Comptes (transcription.tsv : 808 jetons)
| Type | sûr | probable | irrésolu | total |
|---|---|---|---|---|
| num | 86 | 294 | 3 | **383** |
| signe | 208 | 38 | 39 | **285** |
| clair | 88 | 20 | 21 | **129** |
| nul | 10 | 1 | 0 | **11** |
| **total** | 392 | 353 | 63 | 808 |

Répartition par image : img01 134 num / 64 signes / 33 clairs / 1 nul ; img02 121 / 131 / 49 / 3 ; img03 128 / 90 / 47 / 7.

doutes.tsv : 40 doutes (la limite), chacun avec un recadrage dans `[local]/D4/`.

## Problèmes principaux
1. **CC ou CCC (doute D01, 252 jetons).** La ligature des centaines s'écrit presque toujours « mr » : ıVdmr…, dmr…, ıVmr…, mr…. Son r porte un trait horizontal qui le relie au signe suivant. Je l'ai lu comme le **crochet de CCC** (K1 §4). Toutes les valeurs « mr » sont donc données en CCC, et la remarque indique « CC si crochet absent ». Une forme « ar » nue, distincte de « mr », n'apparaît pas clairement. Si K1v2 tranche pour CC, il faut retirer 100 à tous ces nombres. Les valeurs avec ꝛ (C), Dꝛ (DC) et D seul ne sont pas concernées.
2. **Formes de nombres non canoniques.**
   - XXXX pour XC : ꝛLxxxxbη 4 fois, ıVmrLxxxx 2 fois.
   - x tracés comme des r, dans plusieurs dꝛxxxbm.
   - « ꝛc » (3|20).
   - ıVdxbj sans C (3|15).
   - Nombre sans centaine, xxxm (3|3).
3. **Suffixes accolés aux nombres** : « a » (1|4, 1|5, 1|7, 2|14), « as » (1|4), « es » (1|18, 1|24), « ʃ » (2|8, 2|22, 2|25, 2|27). Il s'agit sans doute de flexions (genre ou pluriel). Ils sont notés dans la forme et en remarque. La valeur numérique ne les prend pas en compte.
4. **Λ ambigu (m ou o)**, **η = a** absent de la table, **ð = x**. Voir K2-ecarts.md.
5. **Mots coupés en fin de ligne.** Un mot est noté une seule fois, sur la ligne où il commence, avec « + » à la coupure et « coupé : … » en remarque. Les nombres coupés suivent la même règle (ıV | dmrLxxxb, ıVmr | xxix).
6. **Clairs abrégés.** Les abréviations q(ue), aq(ue)llo et p(ro)curar sont développées dans la colonne valeur. Plusieurs clairs restent irrésolus : hama ſtro, gnia, vmjero, aqua, ge, quirado, dugña, anre/anreqme, nmnenga, desengramados.
7. **Les nombres ne sont pas convertis en mots.** C'est la consigne : « → en attente K1v2 ». Les nombres les plus fréquents, avec la lecture CCC, sont : 1885 (41), 638 (36), 1329 (34), 1390 (19), 839 (17), 868 (16), 1611 (14), 680 (14), 388 (12) et 2356 (10).
8. **Nuls et marques** : //, ////, ✕, croix de renvoi, long ʃ en fin de ligne. Ils sont tous typés « nul ». Aucun nul alphabétique sûr n'a été identifié parmi les signes.

## Méthode
J'ai lu les recadrages ×3 à ×8, avec contraste automatique (script PIL), ligne par ligne, en deux demi-colonnes qui se recouvrent. Je n'ai consulté aucun autre fichier que les 4 images autorisées et K1-REGLES.md.


---

# Étape 2 : décodage avec K1v2

J'ai ouvert seulement `K1v2/K1-entrees.tsv` et `K1v2/part-*-NOTES.md`, en plus des fichiers de l'étape 1.

## Comptes après décodage (transcription.tsv : 808 jetons)
| Type | sûr | probable | irrésolu | total |
|---|---|---|---|---|
| num | 211 | 153 | 19 | 383 |
| signe | 208 | 38 | 39 | 285 |
| clair | 88 | 20 | 21 | 129 |
| nul | 10 | 1 | 0 | 11 |

Pour les signes et les clairs, les statuts sont ceux de l'étape 1. Les signes n'ont pas été relus à l'étape 2.

**lecture.txt** : 1209 mots au total, dont **631 sûrs** (hors {…}, […] et ‹…›). Un mot de K1v2 composé de plusieurs mots compte pour autant de mots. Les clairs abrégés sont développés entre parenthèses.

## Ligature « mr » (doute D01) : correction de l'étape 1
À l'étape 1, j'avais lu toutes les formes « mr » comme CCC. Je les avais comptées à 252 ; le compte exact est **245**. Avec K1v2, cette règle uniforme est **fausse**. Les mêmes formes « mr » donnent les trois valeurs selon la suite :
- **160 en CCC** : que 1885, y 1329, la 1390, el rey de inglaterra 888, nos 2356, principe 1856, julio 1383, ynfante 1353…
- **79 en CCCC** : en 968 (16 fois), el 939 (17), con 488 (12), los 1433, liga 1410, como 481, casamiento 423, le 1435, embaxadores 976, letra 1405, luego 1450…
- **6 en CC** : para 1712 (3 fois), pero 1761, todo(+a) 2235…

Sur les recadrages agrandis, je ne distingue pas la marque suscrite. Le choix ne repose donc pas sur la forme : il est **syntaxique**. Pour chaque jeton, la remarque donne les 3 candidats et leurs mots dans K1v2.

Statut retenu pour ces jetons :
- **sûr** seulement pour les formes répétées dont les autres candidats ne font suite nulle part, et hors tache : 1885, 1329, 1390, 968, 939, 488 et 2356 ;
- **probable** quand un seul candidat fait suite ;
- **irrésolu** quand deux candidats font suite, ou aucun. Les cas : dmrxL, ηVmrLxbη+a, ıVmrLxxxy, ıVmrxxbm, mrLxxxb, ıVmrxcbm, mrL, dmrxxxbm, mrLm/mrLııj, ıVdmrLxxxbm, mrLxbj.

Conséquence pour K1 : dans cette lettre, « mr » recouvre CCC et CCCC. Ce ne sont pas les formes « ar » / « ar̊ » / « am̊ » de la clé. Ce point est à vérifier sur la clé par un autre lecteur.

## Autres règles appliquées
- **XXXX = XC** : ꝛLxxxxbη = 197 « amenguar » (4 fois) et ıVmrLxxxx = 1390. Le candidat XXX (187 « a mi ») est noté en remarque.
- **Flexions après le nombre** : +a (todo → toda, otro → otra, del+a), +es (condiçion → condiçiones), +s (principe, estar, corte). Elles sont notées « mot (+a) » ; la valeur numérique ne les prend pas en compte.
- **Sens non suivi** : 103 « agua » (5 fois, forme ꝛm nette) et 1611 « no » en 2|39, 2|40 et 3|24. La forme est nette mais le mot ne fait pas suite. Ces jetons sont descendus en probable. Il s'agit peut-être d'erreurs de chiffrement ou d'une autre valeur de ꝛm : à vérifier sur la clé.

## Problèmes restants
1. **Choix syntaxique sans marque visible.** Une partie des choix CCC/CCCC « probables » repose sur la seule suite (environ 80 jetons). Il faut les revoir à plus fort grossissement, ou avec une image en meilleure résolution.
2. **Entrées K1v2 longues.** Certaines entrées sont des expressions (« casamiento o casamientos del principe… », « el archiduque hijo del rey de romanos »). Je les reprends telles quelles dans la lecture, sans choisir la variante.
3. **Passages non lus.** Plusieurs mots en signes restent non lus (pom46Rq, ʃ isolé, mots à lettres sûres non identifiés), ainsi que des clairs abrégés et la ligne 37 de l'img03. Ils sont notés ‹irrésolu›. Je n'ai inventé aucun sens.
