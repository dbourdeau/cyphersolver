# PROTOCOLE — amendement 1 (17/12/2026, avant toute lecture de la portion M)

## Pourquoi (écart au protocole, dit)
Après téléchargement, un regard sur une bande de **00188R** (passage parallèle à 00183, hors M) montre que la glose du duplicata n'est **pas une glose par groupe** : c'est une ligne de texte allemand courant, écrite au-dessus de chaque ligne de chiffres, sans alignement mot à groupe. La mesure « par groupe » du §4 de `PROTOCOLE.md` est donc impossible telle quelle. J'ai aussi vu, à basse résolution, la vue d'ensemble de 00188 (parallèle à 00182R-00183, hors M) et la bande 00188R_b5. Je n'ai ouvert aucune vue de 00189 ni de 00190, où se trouvent M (parallèle à 00184) et le parallèle de 00185.

Ce que j'ai vu sur 00188 sans le vouloir, et qui touche la promotion des mots de 00183 : la tache `Pfer[?]` paraît être `91` dans le duplicata, avec la glose « Pferde » ; le code `290` apparaît dans une ligne glosée « … bis auf zwantzig tausend Mann starck bereits angefüllet sey, und der … » et le duplicata porte `281 290` où l'original a `28 290`. Ces deux mots sont donc **non aveugles** de mon côté ; seul compte le lecteur aveugle (§5 inchangé), et je le signalerai.

## Ce qui change
- **Unité de mesure = la ligne** (ligne de chiffres + ligne de glose au-dessus). Par ligne : déchiffrement de la ligne entière par la clé gelée (codes concaténés, code absent = vide) contre la glose de la ligne, même normalisation ; A = 1 − Σ Levenshtein / Σ max(longueurs) sur les lignes de M. Lignes dont la glose contient une partie illisible (`ILLEG`) : exclues, nombre rapporté. Texte en clair écrit dans la ligne de chiffres : ignoré.
- **Critère inchangé** : A ≥ 0,85 ET A ≥ meilleur témoin + 0,30 ; 200 témoins (valeurs de la clé permutées, graine 20261217) ; une seule mesure.
- **Délimitation de M inchangée**, faite par le script sur la suite des codes lue à l'aveugle ; une ligne compte dans M si la majorité de ses groupes y est.
- Script : `scripts/mesure_glose_lignes.py` (remplace `mesure_glose.py`, qui n'est pas lancé). Format du lecteur aveugle : `C<TAB>codes`, `G<TAB>glose`, `T<TAB>clair`, `# commentaire`.
- **Promotion d'un mot (§5, adapté)** : la ligne de glose lue à l'aveugle (ou la suivante, si le mot est coupé en fin de ligne) contient, comme mot, exactement le mot attendu (clé gelée + valeur probable fixée d'avance), à la place qui correspond, c'est-à-dire entre les mêmes mots voisins que dans `reading_00185.md` / `reading_00183.md` ; et les codes du mot dans le duplicata sont ceux de l'original hors positions trouées. Si les codes du duplicata diffèrent, le mot est rapporté à part.
- Les lecteurs aveugles lisent 00188, 00189 et 00190 (trois sous-agents Opus en parallèle, un par image, sans la clé ni les lectures).
