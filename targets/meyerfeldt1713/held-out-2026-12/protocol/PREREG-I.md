# PREREG-I — mesure d'étalonnage, pièce I (lettre du 1er juillet 1713)

Rédigé AVANT toute lecture du clair moderne (pages 25d et 26d) et avant tout déchiffrement de la lecture A. Haché dans PREREG-I.sha256.

**Nature.** C'est un étalonnage : on mesure jusqu'où la chaîne « lecture aveugle A + clé d'époque gelée » s'accorde avec un clair moderne. Ce n'est pas une validation. Le clair de référence est un déchiffrement moderne, qui n'est ni d'époque ni garanti sans erreur. Le résultat sert à fixer le seuil X de la portion tenue à l'écart (page 52, pièce N), dans PREREG-N.md.

## Entrées gelées (SHA-256 dans INPUTS.sha256)
- `key.tsv` (756b750d…, cyphersolver origin/main ffc417ae3ad), `decode.py` (b2f42c5e…, pour référence : le décodage est refait par `mesure_I.py` selon les règles ci-dessous).
- Lecture A : `lecture-I/lecteurA/I_27d.txt` (page 27, feuillet droit), puis `I_28g.txt` (page 28, feuillet gauche), dans cet ordre.
- `mesure_I.py` (ce dossier) : il exécute les règles ci-dessous. Il est haché avec ce protocole.

## Règles de décodage
1. Lecture de gauche à droite et de haut en bas : lignes L1… de I_27d, puis lignes de I_28g. On concatène tout sans séparateur.
2. `{a|b}` → on prend `a` (la passe 1). La variante `b` est rapportée à titre descriptif. Quand `a` contient plusieurs codes (par exemple `{TK TK|CU}`), on les prend tous.
3. `?` est ignoré : le code compte.
4. `XX`, `##`, `HP`, et `-` seul (y compris un `-` en position `a` d'une accolade, par exemple `{-|GH}`) → un caractère joker `·`. Le joker est compté comme une erreur : il n'égale aucune lettre.
5. `=` est ignoré. Les chiffres entre parenthèses sont ignorés.
6. XB → « ei » ; HO → « w » (la variante « v » est rapportée) ; DM → m ; DK → k ; LH → l. Les autres codes suivent key.tsv (lettre unique). Un code absent de la clé donnerait un joker et serait signalé.

## Normalisation du clair (clair_I.txt, ma transcription de la main moderne)
- Les lignes qui commencent par `%` sont exclues. On y met l'en-tête, l'adresse, les formules, la date et la signature, c'est-à-dire tout ce qui n'est pas le texte courant de la lettre. Le texte entre crochets `[...]` (notes du transcripteur) est supprimé.
- Mise en minuscules ; ä→a, ö→o, ü→u, ß→ss, ſ→s, j→i, y→i. Les signes diacritiques sont retirés (NFD), puis on ne garde que a-z. Espaces, ponctuation, chiffres et tirets sont donc supprimés.
- Les passages douteux de ma lecture sont notés `?` dans clair_I.txt. Le `?` disparaît à la normalisation : je garde ma meilleure lecture.

## Métrique
- Similarité = 1 − d / longueur(déchiffré). Ici, d est la distance de Levenshtein (coûts 1/1/1) en alignement SEMI-GLOBAL : on prend le minimum de lev(déchiffré, u) sur toutes les sous-chaînes u du clair normalisé de la pièce, ce qui laisse les extrémités du clair libres. Le calcul se fait par l'algorithme bit-parallèle de Myers, contrôlé par une programmation dynamique complète.
- La longueur du déchiffré se compte en caractères : XB vaut 2 caractères et un joker en vaut 1.

## Témoins
- T1 : 200 tables permutées. On permute aléatoirement les valeurs-lettres entre les codes à valeur de la clé (y compris HO=w et XB=ei ; les jokers restent des jokers), avec `random.Random(1713070101)`. Chaque table permutée sert à décoder et à noter de la même façon.
- T2 : 200 « chaînes mélangées ». Ce sont les caractères du déchiffré, mélangés avec `random.Random(1713070102)`, puis notés de la même façon.
- Pour chaque témoin, on rapporte : max, q99 (198ᵉ valeur sur 200 triées), médiane, rang du vrai = 1 + nombre de témoins ≥ vrai, sur 201.

## Une seule mesure
Une exécution, `python3 -I -B mesure_I.py key.tsv clair_I.txt I_27d.txt I_28g.txt`, sortie conservée dans RESULTAT-brut.txt. Aucune retouche de la clé, de la lecture A ou des règles après coup. Si clair_I.txt devait être corrigé après la mesure (par exemple pour une erreur de transcription découverte), la mesure d'origine resterait la mesure officielle. Toute mesure supplémentaire serait marquée « descriptive ».

## Rapport
Je rapporte la similarité, les témoins (max, q99, rang), le nombre de signes et de jokers, et la similarité avec HO = v.

Diagnostic descriptif, non décisif : une matrice code → lettre attendue d'après l'alignement optimal, pour repérer les valeurs douteuses (DM, HO, XB, HP, x, y, a, e, i…).

## Règle pour X (portion N, page 52)
X est la plus grande des valeurs 0,85 ; 0,80 ; 0,75 ; 0,70 ; 0,65 ; 0,60 qui reste ≤ (similarité d'étalonnage − 0,05). Si l'étalonnage est inférieur à 0,70, la validation est déclarée INFAISABLE avec cette lecture.
