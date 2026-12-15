# D6 — lecteur L1 (à l'aveugle), 29/11/2026

## Méthode
- Lu seulement : `aveugle/D6/img01.jpg`, `aveugle/D6/img02.jpg`, `aveugle/K2/Puebla1.jpg`, `../pilote/K1v2.1/K1-entrees.tsv`, `../pilote/K1-REGLES.md`, `PREREG-LOT2.md`, `tools/crop.swift`. Aucun témoin, aucune recherche, aucun réseau.
- img01 : 25 lignes. Position des lignes par profil d'encre (lecture BMP via `sips`, `python3 -I`), puis recadrages ×3 à ×7 dans `work/lot2/D6/` (bandes `B*`, lignes `l*`, `m*`, `y*`, zooms `z_*`, doutes `doute_XX.png`).
- Chaque nombre : préfixe (ıV = M, ηV = ijV = MM), D (∂), ligature des centaines, puis dizaines et unités ; valeur cherchée dans K1v2.1.
- Ligatures (AVENANT-3, règle 1) : colonne `ligature` = `r`, `ır`, `mr` ou `—`, avec la marque suscrite notée (`ır+o`, `mr+o`).
- Statuts (règle 3) : « sûr » seulement pour `r`, `ır` sans marque, ou `—` (pas de ligature des centaines), quand la valeur est unique. Toutes les `mr` sont « probable » (CCC/CCCC choisis par la syntaxe).

## Difficultés
1. **« ar » + o suscrit (`ır+o`).** Cette main écrit DCCC (888, 881) et MCCC (1825) avec un seul arceau + r, surmonté d'un o. Par le compte des jambages (AVENANT-3), c'est CC ; par la marque (K1-REGLES §4), c'est CCC. Ces 8 nombres sont mis en « probable ».
2. **« ar » sans marque où la syntaxe veut CCC.** L21 n4 (`ıV ar xx ix` : 1229 par le compte, 1329 « y » par le sens) et L24 n2 (`ıV ar xꝛ` : 1290 genova par le compte, 1390 « la » dans « de la liga »). La valeur du sens est retenue, en « probable », et signalée dans les doutes (n° 19, 25).
3. **Filigrane PARES** (« Archivos Estatales… ») sur les lignes 17-18 : un nombre irrésolu (L17 n2) et quelques mots en clair illisibles.
4. **Marge droite** : unités coupées en fin de L6 (`ıV ∂ xꝛ v[η?]`) et en fin de L17 (`ıV ∂ar x…`).
5. **Groupes non identifiés** : « ſſd » (L8), deux groupes cerclés (L17), « ∂x ∂ꝛ » (L21).
6. **⚠ Glose interlinéaire sur l'image.** Au-dessus du nombre de la ligne 2 (`∂am̃ xxj`), une main ancienne a écrit en clair une glose de 3 ou 4 mots. Elle est visible sur `img01.jpg` tel qu'il m'a été remis. Je ne m'en suis pas servi : la valeur vient de K1 (921) et reste « probable » (`mr`). L'orchestrateur doit cependant savoir que l'image donnée au lecteur contient un fragment de déchiffrement. L2 pourra le voir aussi (le recadrage `doute_01` est coupé sous la glose, mais elle n'est pas masquée sur l'image entière).

## Portion « clé inadaptée » (PREREG §3)
**img02 en entier (7 lignes à signes) : K2 ne donne pas d'espagnol.**
- Le chiffré est fait de groupes de 2 à 4 lettres latines ordinaires (lem, boz, dog, cap, hel, fab, fef, bud, hep, sum…). Les mêmes groupes reviennent : « cap » ×6, « hel » ×3, « fab » ×3. Cela ressemble à un code de mots ou de syllabes.
- Plusieurs lettres employées (l, h, k, z, u…) ne figurent pas dans l'alphabet chiffrant de la table Puebla1.
- Essai sur les premiers groupes : e → l, a → h, p → b, c → l, d → c, o → u/b, g → f. Cela donne « ?l? / i u ? / c u f / l h b »… Ce n'est pas de l'espagnol.
- La portion est déclarée « clé inadaptée » avant tout gel. Aucune unité n'est transcrite pour img02, et elle est exclue des taux.

## Comptes (img01 seule)
| type | sûr | probable | irrésolu |
|---|---|---|---|
| num (K1) | 45 | 44 | 1 |
| signe (K2) | 0 | 0 | 0 (img02 exclue) |
| clair | 76 | 61 | 5 |

Nombres par ligature :
- `r` : 24 sûrs, 1 probable ;
- `ır` sans marque : 12 sûrs, 3 probables, 1 irrésolu ;
- `ır+o` : 8 probables ;
- `mr` : 18 probables ;
- `mr+o` : 11 probables ;
- `—` : 9 sûrs, 3 probables.

**Mots sûrs du texte déchiffré (hors clair) : 45.** Les mots des nombres probables font 121 mots, dont 8 locutions longues comme « el rey de inglaterra ».

**Remarque pour le seuil de 300 mots.** La règle 3 met en « probable » toutes les `mr` et toutes les `ır+o`. Or ce sont les mots-clés de la dépêche (rois d'Angleterre et d'Écosse, duc d'York). La part « sûre » de D6 est donc faible.

## Sens général (pour contrôle de cohérence, non probant)
Les souverains écrivent à Puebla sur l'affaire du roi d'Écosse. Ils veulent :
- garder l'aide du roi de France et ôter au roi d'Angleterre l'embarras causé par celui « qui se dit duc d'York » ;
- traiter au plus tôt une amitié ou une trêve entre l'Angleterre et l'Écosse, publiquement ou en secret, comme il plaira au roi d'Angleterre ;
- pouvoir la faire passer « sous couleur de la ligue ».

Daté d'Almazán, le 27 avril [14]96.
