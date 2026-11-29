# D7 — lecture L1 à l'aveugle (Isabelle → Puebla, 25 août 1496)

## Accès
Fichiers lus, et eux seuls :
- `aveugle/D7/img01.jpg` et `img02.jpg` ;
- `aveugle/K2/Puebla1.jpg` ;
- `../pilote/K1v2.1/K1-entrees.tsv` et `../pilote/K1-REGLES.md` ;
- `PREREG-LOT2.md` et `tools/crop.swift`.

Je n'ai fait aucune recherche web et n'ai ouvert aucun autre fichier ni dossier. Les recadrages sont dans `work/lot2/D7/` (chemin relatif au dossier de l'audit sur SPOF_2).

## Méthode
1. J'ai recadré par tuiles de 300 × 90 px agrandies ×3 : 13 bandes pour img01, 6 pour img02. Chaque zone douteuse a ensuite été reprise à ×4 ou ×5.
2. **Nombres.** Lecture des formes, valeur romaine, puis recherche du mot dans K1v2.1.
   - Le compte des jambages devant le r est noté dans la colonne `ligature`.
   - La colonne `remarque` donne les trois candidats (retenu et écartés), produits automatiquement par lecture de K1v2.1 (`r` : C/CC/CCC ; `ır` : CC/C/CCC ; `mr` : CCC/CCCC/CC).
   - Les ligatures `mr` tranchées par la seule syntaxe restent {probable}, conformément à la règle 3. Le statut `sûr` ne vaut que pour une valeur dont l'autre candidat est hors plage (> 2400) : 2365, 2305, 2356 (×2), 2319.
3. **Signes.** Substitution K2 (table Tomokiyo) et formes de la règle 7 (η = a, ð/x = o ou x, lz = e). Ils sont rendus en lettres, puis en mot.
4. **Lecture.** Le texte est assemblé par `lecture.txt`, une ligne par ligne du manuscrit.

## Observations de paléographie (sans recours aux témoins)
- **ηV = MM** (« ij V ») de façon constante. Exemples : 2032 Roma, 2165 son, 2365 mucho, 2235 todo, 2122 syno, 2114 syn, 2212 tener, 2356 nos. **ıV = M.**
- C s'écrit souvent **c simple** (Dc, cLxj, cccc). Ces formes sont notées ligature `—` ou `r` selon le cas, et la remarque le précise.
- Les **suffixes accolés aux nombres** modifient le mot. Ce sont des lectures probables, jamais rangées en « sûr » à cause du suffixe :
  - genre ou nombre : 1650+a « nuestra », 2235+a « toda », 1161+ſ « estos », 1390+ſ « las », 682+ſ « de las », 501+ſ « condiçiones » ;
  - autres suffixes : 638+L « del », 1361+eſ « yguales », 941+o « ello », 2319+o « visto », 1902+e « quiere », 122+emos « ayudemos », 2370+ierdes « escriuierdes ».
  - Dans ces cas, ſ final vaut s, et non d.
- **Variantes K2** absentes de la table ou ambiguës :
  - k = e (forme ɧ) ;
  - x = o (dans « pedro », « propio », « asento ») ;
  - ℒ = o le plus souvent, q dans « quiere » ;
  - p = b ;
  - o = u/v ;
  - b = i/y ;
  - c = l (« dayala ») ;
  - un 9 bouclé, lu z (« cada vez »), alors que la colonne z de la table est vide.
- **Ligne 13** : « p o t 46 46 b η » donne littéralement « buerria ». J'ai retenu {querria} en probable, parce que p = b dans K2.

## Portions « clé inadaptée »
**Aucune.** K2 donne de l'espagnol sur toutes les portions à signes, soit 71 groupes, dont :
- sigue, traslado, auemos, sabido, procurasedes, capitolar, aprouechar, intelligencia, negocios ;
- a don pedro dayala, scocia.

Le seul groupe irrésolu est une croix « + » isolée (img02 L9).

## Difficultés principales
- **Ligatures `mr`.** CCC et CCCC sont indistincts. Elles représentent 118 nombres sur 228, d'où la masse de {probable} :
  - toutes les occurrences de 1885 « que » (contre 1985) ;
  - 1329 « y » (contre 1429) ;
  - 968 « en », 939 « el », 888 « el rey de inglaterra ».
- **r ou ır devant xj.** La forme est difficile à trancher : 1611 « no » ou 1711 « papa ». Le compte est net en img01 L13 et en img02 L5 (no). Ailleurs, la lecture reste probable : « papa » en img01 L7 et img02 L3, « no » dans les autres cas.
- **Début de la copie (img01 L1 et L4).** Trois nombres sont sans sens trouvé (938, 958, 775) et déclarés irrésolus.
- **Formes « rrm » (L27, L33) et « ıV r » isolé (L30)** : irrésolues.
- **img02 L2, « ηV cLviij »** (2158 solenemente) : la valeur est nette, mais le sens est obscur. Irrésolu.
- **Entrées K1 elles-mêmes douteuses.** Elles sont reprises telles quelles, sans correction :
  - 2098 « seta (secta) (?) », dont le contexte appelle « sea » (×3) ;
  - 291 et 682, dont les entrées sont irrésolues.
- **Clair.** Les mots en clair (formule d'adresse, scrita, suyo, pudiesedes, parece, ay, tenga, viene, tenemos, sabreys, ouiere, hauemos, lo, y, date) sont transcrits en type `clair` et ne comptent pas.

## Comptes (transcription.tsv)
| type | sûr | probable | irrésolu | total |
|---|---|---|---|---|
| num | 80 | 137 | 11 | 228 |
| signe | 57 | 13 | 1 | 71 |
| clair (hors dénominateur) | 17 | 2 | 0 | 19 |

Détail des nombres par ligature :

| ligature | sûr | probable | irrésolu |
|---|---|---|---|
| `—` | 41 | 8 | 1 |
| `r` | 26 | 12 | 1 |
| `ır` | 8 | 10 | 3 |
| `mr` | 5 | 107 | 6 |

**Mots sûrs du texte déchiffré, hors clair : 146.** C'est le nombre de mots espagnols portés par les unités « sûr » de type num et signe. Une locution K1 compte pour plusieurs mots.

## Sens général (pour mémoire, non utilisé pour promouvoir des statuts)
La lettre recopie des instructions d'Isabelle :
- On a appris, par l'ambassadeur à Rome, que l'Angleterre est entrée dans la Ligue.
- Il faut presser le mariage des enfants : « no ay agora en el mundo rey que tenga fija con que pueda casar su fijo syno la nuestra ».
- Il faut ménager l'Écosse, par Pedro de Ayala, « con tanto secreto que no sienta el rey de Escocia que tiene inteligencia con nos ».
- La réponse doit être envoyée par « este mi repostero ».

Date en clair : « fecha en Laredo a xxv de agosto de xcvj años ».
