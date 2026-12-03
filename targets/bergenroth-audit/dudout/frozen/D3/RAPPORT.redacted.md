# D3 — img01 (Isabelle à Puebla, août 1496), lecture en aveugle : rapport

## Chiffres
- 36 lignes, **234 jetons** : 140 nombres de code, 49 mots en signes (K2), 45 segments en clair.
- Statuts (lecture de la forme) : **sûrs 145 (62 %)**, **probables 72 (31 %)**, restitués 0, **irrésolus 17 (7 %)**.
- Hors nombres (94 jetons) : sûrs 60, probables 22, irrésolus 12.
- **Nombres « en attente K1 » : les 140** (62 valeurs distinctes). Le dossier `pares/2207755/` **n'existe pas** sur [local disk] au moment de la lecture. `pares/` contient 2207850, 2207854, 2207855 et SHA256.txt. Je n'ai ouvert aucun de ces dossiers ; 2207855 est peut-être K1 (faute de frappe 755/855 ?), à vérifier par l'orchestrateur.
- Valeurs distinctes : 50, 101, 125, 220, 232, 267, 281, 288, 569, 574s, 628, 638, 666, 680, 682, 706, 720s, 721, 730, 734, 738, 739, 766, 768, 772, 775, 776, 788, 1046, 1090, 1107, 1116, 1138, 1147, 1155, 1156(s), 1159, 1165, 1216, 1228, 1229, 1230, 1234, 1235, 1257, 1280, 1282, 1285, 1290, 1521, 1611, 1612, 1649s, 1650(a), 1694, 1695, 1712, 1745, 1785, 1790, 1794, 1796.
- Les plus fréquentes : 1785 (17 fois), 638 (14), 1228-1235, 232, 1794. Si l'on suit l'ordre alphabétique de K1, 638 (~27 %) devrait être « de » et 1785 (~74 %) « que ». C'est une hypothèse, non vérifiée.

## Conventions de lecture des nombres (doutes 1-2)
- « ꝑU » / « ηU » = IU = M (+1000). Si le préfixe n'est qu'un p̄ sans valeur, il faut soustraire 1000 à toutes les valeurs ≥ 1000.
- La ligature « mr / σr / ar / ır » vaut cc. « r » seul vaut c. Les finales « m » valent iii(j).

## Mots lus par le sens (signes K2)
se supo, pequeña, rece-vistes, maestre, embiastes, traslado, despacho, sera, doble, lo, diego lope‹…›, tornado, mi, tanbien, recebi, aclararos, nuestras, per-petua, al dicho, don pedro dayala, aclarandoos, mas, vos, la princesa.
Probables : lleuaua, uestras, se salua-ron, tripli-car, uedes, seguro, arnao.

## Difficultés
- Plusieurs mots en signes restent sans solution : l.6 λMẓ, l.15 Mαqẞẞshα R#‡, l.20 ſeẓ‡, l.23 aqσtHaẓ, l.35 ſtRlz46ẞbαqſẏ, Hq‡, l.36 aqHtſẓ‡.
- Certains signes ont plusieurs valeurs dans K2 : H vaut c ou u, ẓ vaut o, q ou y.
- Le clair est abrégé ou mal formé : teze, ofreſſido, ſtremstes, ſtymos.
- À la l.30, un nombre semble barré.
- Le texte espagnol suivi reste lacunaire tant que K1 n'est pas lisible.

## Sources
Je n'ai ouvert que D3/img01.jpg et K2/Puebla1.jpg. Je n'ai ouvert aucune image de `pares/` : K1 était absent, et je n'ai pas touché à 2207850, 2207854 ni 2207855. Je n'ai fait aucune recherche web. Je n'ai consulté ni BHO/Calendar, ni Cryptiana, ni cyphersolver, ni les dossiers puebla-*, ni pilote/D1. Je n'ai rencontré aucun déchiffrement.


## Mise à jour K1 (clé AGS PTR leg. 52 doc. 33, `pares/2207755/01-200`)
- **Préfixe ꝑU = IU = +1000 : confirmé.** Dans la clé, les entrées de E à Q s'écrivent « | V r » (IU c), « | V ar » (IU cc), « | V dr » (IU dc), « | V dm » (IU dcc). Les nombres croissent avec l'ordre alphabétique : escudo p.65 vaut IU c i, fin p.72 vaut IU cc xxj, que p.116 vaut IU dcc lxxxv. Par exemple, 785 = desvariar et 1785 = que.
- 62 valeurs distinctes ont été cherchées, 61 trouvées dans K1. La seule absente est 1285 (‹gast-›, entrée illisible). Les mots retenus pour 1090 (escarnio) et 50 (acometimiento) restent douteux.
- Contrôles par le sens : de (638), que (1785), no (1611), por (1694), nuestro/nuestra (1650/1650a), cortes (574s), despacho (766), despues (776), mensajero (1521), ganar la voluntad (1280), la princesa nuestra fija (1216, peut-être 1217).
- (v1, voir v2 plus bas)
- **Mots lus par le sens** : 24 mots en signes résolus par K2 et le sens (liste plus haut). S'y ajoutent 7 mots probables ; 38 nombres ont un mot K1 retenu sur le sens plus que sur la seule lecture.
- **Difficulté majeure** : le groupe ꝑU cc xxviij-xxxv (firme, firme cosa, firmemente, flandes, flamencos) revient 14 fois et donne un texte peu cohérent. Soit la ligature « mr/σr » ne vaut pas cc, soit ces entrées sont mal comptées. 12 doutes de comptage ont été ajoutés (doutes 31-42), avec les mots voisins en option.
- Le texte suivi (`lecture.txt`) reste lacunaire. La salutation, la fin (« la princesa nuestra fija ») et quelques propositions sont lisibles. Une seconde passe sur les nombres en « mr » est recommandée.
- K1 : je n'ai ouvert que `pares/2207755/`, sans toucher à 2207850, 2207854 ni 2207855.

## Recomptage des ligatures (règle de WAINUT sur la clé DOC.33, créditée)
Règle : ligature simple « ar » = CC ; avec o suscrit = CCC ; « m » large surmonté d'un trait = CCCC.
- J'ai revérifié à fort agrandissement les ~55 nombres de D3 qui contiennent une ligature (« mr », « dmr », « dσr »). Sur l'image à 1021 px, je ne vois ni o suscrit ni trait. Toutes ces ligatures restent donc des CC simples.
- Le groupe ꝑU mr xxviij-xxxv (firme, flandes…) **ne change pas** : 1228-1235. Les lire en CCCC donnerait liviandad, loar, locura, las, le (clé p.85-86). « le feziemos… le hauemos » serait tentant, mais rien dans la forme ne le justifie. C'est noté en doute 31.
- **Une valeur changée** : l.8 « d c mr xxx ». Le c, distinct, précède la ligature : DCCC xxx = **830 dize** (clé p.48), et non 730 desesperar.
- Cas ambigus ajoutés aux doutes 43-45. Je recommande un contrôle sur l'image haute définition pour un éventuel o suscrit.

## v2 — Index commun K1 + règle des ligatures (WAINUT, `pilote/K1-REGLES.md`)
- La version 1 est gardée dans `D3/v1/`. Mon premier relevé de la clé pour les pages 105-117 était décalé de 100 (j'avais pris la fin de la plage MDCC pour MDCCC). L'index commun corrige ce décalage.
- J'ai réexaminé les ligatures du chiffré ligne par ligne, à fort agrandissement (`work/D3/Z01-Z36.png`). D3 distingue deux formes. **« ar / σr » nu = CC** (ꝑU dar xc iiij = 1794 por ; ꝑU ır xvj = 1216). **« mr » = CCC.** La marque suscrite n'est pas visible à 1021 px. Deux contrôles par le sens valident pourtant « mr » = CCC : « ꝑU dmr Lxxxv » = **1885 que** (17 occurrences) et « dmr Lxxxviij » = **888 el rey de inglaterra** (l.26, l.32).
- **Changements, tous notés « règle ligatures WAINUT »** dans transcription.tsv. Le groupe 1228-1235 devient 1328 gravemente, 1329 **y**, 1330 **ya**, 1334 yerno, 1335 yndustria. On a aussi 1380 juramento de vuestras altezas, 1390 **la**, 875 **vuestras altezas**, 868 dura cosa, 821 dinero, 1896 quiera, 1812 por nuestro servicio, 320/367/381/388. Le cas 1695 reste « otro o otros ». 61 des 62 valeurs distinctes ont été relues à l'image indiquée par l'index.
- **Statut sur les 234 jetons (v2)** : sûrs 109 (47 %), probables 102 (44 %), restitués 0 (0 %), irrésolus 23 (10 %).
- **Mots lus par le sens** : 24 mots en signes résolus par K2 et le sens, plus 7 probables. Une quarantaine de nombres ont été tranchés par le sens : 1794 vs 1894, 1328-1335, 930, 838/839.
- Le texte devient plus suivi : « que se supo », « por medio del maestre », « embiastes … traslado », « el rey de inglaterra de juramento de vuestras altezas », « y don pedro dayala … lo que vos », « la princesa nuestra fij- ». Restent incohérents « gravemente » (6 fois, peut-être un autre mot) et plusieurs entrées des pages 47-48. Doutes 46-53.
- Isolement : je n'ai lu que `pares/2207755/`, `pilote/K1-index.tsv` et `pilote/K1-REGLES.md`. Je n'ai ouvert ni D1/ ni D2/.
