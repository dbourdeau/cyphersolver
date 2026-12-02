# D1 : rapport de lecture à l'aveugle (Isabelle à Puebla, 1496)

## Chiffres
- **233 jetons** (img01 : 36 lignes, dont 33 chiffrées et 3 en clair ; img02 : 12 lignes en clair). Types : 125 nombres K1, 69 mots en signes K2, 25 segments en clair, 8 η isolés (code), 6 nuls ou taches.
- Statuts : **sûrs 146 (62,7 %)**, **probables 71 (30,5 %)**, **restitués 0 (0 %)**, **irrésolus 16 (6,9 %)**.
  - Nombres K1 : 62 sûrs, 61 probables (surtout les finales m = iij et η = ij, difficiles à compter à cette résolution), 2 irrésolus.
  - Mots en signes K2 : 69 jetons. 60 sont sûrs, 7 probables (lo del, deudo, tou-/-en, faze, y, os) et 2 irrésolus (metat l.24, se ?bterna l.26).
- **Nombres K1 en attente : tous (125 jetons, 74 nombres distincts).** Les plus fréquents sont 1785 (×14), 1229 (×8), 638 (×6), 1290 (×5) et 768 (×4). Le dossier `pares/2207755/` indiqué dans la consigne **n'existait pas** au moment du travail. Je n'ai ouvert aucun autre sous-dossier de `pares/`, même pas `2207855`, qui pourrait être la clé : je n'en ai listé que les noms de fichiers. Il faudra lire la clé K1 dans un second temps.

## Mots lus par le sens (pas seulement par la table)
- Les valeurs de **X = m** et **ꝗ = z** ont été déduites du sens de plusieurs mots (voir K2-ecarts.md).
- **ℛ = m** dans muestra. **ꝫ à boucle = q** dans que, quien, quepa et porque, contre **ꝫ compact = o**. Je n'ai distingué les deux formes que par le contexte.
- Mots probables lus par le sens : deudo, lo del, toquen, faze, y (ℓ), os (l.31).
- En clair : {el} armada (l.34), {arribar} (l.36), et ‹entros› {auisos} (img02 l.6).

## Difficultés
- Résolution d'environ 25 à 30 px par ligne. Il est difficile de compter les jambages des finales ij / iij et de distinguer cr de crr. Je ne sais pas si « crr » vaut CCC ou DCC : je l'ai lu CCC (l.15, 19, 22).
- Deux mots chiffrés restent irrésolus : λ lz R q R (l.24) et ‡ t ꝫ p R lz 46 α M (l.26).
- Le signe η isolé (8 fois) est soit le nombre ij (2), soit une abréviation. Il reste en attente de K1.
- Le signe double barré ‖× (l.7, l.30) et trois taches.
- Le nombre M DCLXI est coupé sur deux lignes (l.13-14). Un suffixe « -o » apparaît sur 1057 (l.14).
- Le dos de img02 porte une analyse d'archiviste (« Decia en claro… »). Je ne l'ai pas transcrite, car elle ne fait pas partie de la lettre.

## Isolement
Je confirme n'avoir ouvert **que** ces fichiers :
- `aveugle/D1/img01.jpg` et `img02.jpg` ;
- `aveugle/K2/Puebla1.jpg` ;
- mes propres recadrages, dans `work/D1/`.

Je n'ai ouvert aucune image de `pares/` (ni `2207850/03-08`, ni `SHA256.txt`, ni aucun `NOTICE.txt`). Je n'ai consulté aucun site web : ni BHO, ni Calendar, ni Cryptiana, ni cyphersolver. Je n'ai ouvert aucun dossier `puebla-*`. Je ne suis tombé sur aucun déchiffrement.

Fichiers : transcription.tsv, lecture.txt, doutes.tsv (24 doutes, chacun avec son recadrage dans work/D1/z/ ou work/D1/q/), K2-ecarts.md. Scripts : crop.py et build.py (build.py lit data.txt et data2.txt).

## Mise à jour : décodage K1 (clé 2207755, 200 images)
- **Préfixe M confirmé = +1000.** Dans la clé, l'ordre alphabétique des mots court d'abord sans préfixe : a- de 90 à 200, b- vers 320-390, d- en D/DC/DCC (500-790). Avec le préfixe « ı V » (le jV/ηV du chiffré), il continue : es- vers 1127, f- vers 1190-1260, g- vers 1300, i- vers 1330-1380, l- vers 1390-1440, p- vers 1680-1784. Il finit par que = 1785, querella = 1793, etc. Dans la clé, C s'écrit « ꝛ », CC « ɑ », CCC « ɑ̃ », CCCC « ɑ̃̃ », D « 9/ǝ » et DC « Dꝛ ».
- **Nombres décodés : 30 jetons sur 125** (12 nombres distincts : que 1785 ×14, contra, amistad, ayudar, al ×2, asy, auer, albriçias, alguno(s), alongar, a lo menos, corte(s)).
  - 1785 = « que » est sûr.
  - Les 11 autres sont probables. Le mot dépend parfois d'un trait de plus ou de moins : les choix ouverts sont dans doutes.tsv D25-D29.
- **95 jetons numériques restent irrésolus.** Leurs pages de clé n'ont pas pu être lues dans le temps imparti : D 600-790, 1000-1300 et 1500-1720. Les pages concernées sont à peu près les n° 34-58, 62-70, 86-115 et 118-140.
- **Ensemble du texte (233 jetons) :**

  | Statut | Jetons | Part |
  |---|---|---|
  | Sûrs | 98 | 42,1 % |
  | Probables | 26 | 11,2 % |
  | Restitués | 0 | 0 % |
  | Irrésolus | 109 | 46,8 % |

  Les irrésolus sont surtout les nombres non décodés.
- **Mots lus par le sens : 13.** Ce sont les 7 lectures de signes de la première passe, plus 6 mots K1 tranchés par le contexte : auer, contra, asy, amistad, corte(s), albriçias.
- **Isolement :** dans `pares/` je n'ai ouvert que `2207755/*.jpg`. Je n'ai ouvert ni `2207855` ni `2207850`, ni aucun `NOTICE.txt`. Je n'ai utilisé aucun site web.

## Mise à jour 2 : K1 entièrement consulté et règle des ligatures (crédit : WAINUT, clé DOC.33)
- **Couverture de la clé.** Les 74 nombres distincts (125 jetons) ont tous été cherchés dans la clé : images 9-117, 101 et 103. Aucun ne reste « non lu » faute d'avoir ouvert l'image. Les mots et les numéros d'image sont dans k1map.tsv.
- **Règle des ligatures WAINUT (rr = CCC, Drr = DCCC, crr = CCCC).** Elle est appliquée à toutes les valeurs à ligature, avec la mention dans la remarque.
  - Elle confirme 1885 = que (img 116), 1329 = y, 1390 = la, 1825 = publicamente et 888 = el rey de inglaterra.
  - Exceptions : 253 asy et 1262 francia, gardés en CC parce que le sens est bien meilleur (« ello es asy que haya », « contra francia »).
  - L'o suscrit n'est pas visible sur le chiffré, d'où le doute D30.
- **Correction de ma lecture précédente.** Je donnais 1785 pour « que », c'était faux : la valeur est 1885. La clé place 1657 = o à l'image 103 ; l'image 101 en est une copie de 1859.
- **Ensemble du texte (233 jetons) :**

  | Statut | Jetons | Part |
  |---|---|---|
  | Sûrs | 108 | 46,4 % |
  | Probables | 111 | 47,6 % |
  | Restitués | 0 | 0 % |
  | Irrésolus | 14 | 6,0 % |

  Côté nombres : 24 jetons sûrs (que ×14, de ×6, o ×4) et 101 probables.
- **Mots lus par le sens : 17.** Ce sont les 7 lectures de signes de la première passe ; asy, francia, y et la, retenus contre ou avec la règle par le sens ; auer, contra, es, publicamente, matrimonio, obligados estamos et entrado.
- **Limites.** Plusieurs mots décodés n'ont pas de sens dans le contexte : querella, grande esfuerço, dura cosa ×4, juramento…, yunt, estura. Il reste probablement des décalages d'une ligne entre ma lecture des chiffres et les entrées de la clé (doutes D31-D35). Le texte suivi n'est donc **cohérent que par passages** : « contra francia o ronpiendo publicamente o a lo menos permitiendo y dando… », « ello es asy que haya entrado ».
- **Isolement :** dans `pares/` je n'ai ouvert que `2207755`. Je n'ai ouvert ni 2207855 ni 2207850. Je n'ai utilisé aucun site web.

## Mise à jour 3 (v3) : relecture de D1 contre K1-index.tsv et K1-REGLES.md
La version précédente est conservée dans les fichiers *_v2.*.

**Erreur systématique corrigée : le préfixe « ηV » vaut MM (2000), pas M.**
- La clé écrit M « ı V » et MM « ij V » (img 123-147). En v1-v2, j'avais lu comme M = 1000 les 14 jetons de D1 qui portent deux hastes devant le V. Ils sont maintenant lus MM.
- La correction donne d'emblée du sens :
  - « si ello es asy que haya entrado, deueis … apretar la negociacion » (si = 2102) ;
  - « si entrado no ha, fareis sobre este caso lo que se os escriue ; tanbien si vereis que faze alguna muestra de ronpimiento contra francia » (2102, 2138, 2200, 2035) ;
  - « sus … y vasallos traten » (2279).

**Contrôles.**
- **Aucun mot n'a été pris dans une copie ou un double.** Tous les mots viennent de l'original : img 9-147, et img 103 pour « o », pas sa copie img 101. Les doubles img 149-164 et 177-200 n'ont servi qu'à vérifier (jamas = 1333).
- **Pas de décalage de ligne mis en évidence.** Les mots relus (si, sobre, tanbien, ronpimiento, vasallos, querella = 1893, que = 1885) tombent sur la bonne ligne de la clé. Les non-sens de v2 venaient surtout du préfixe ηV.
- **Restent non résolus :** dura cosa (×4, 868 ou 768), juramento… (1381 ou 1281) et grande esfuerço (1320 ou 1220). Ils dépendent de la ligature CC/CCC, que le chiffré ne permet pas de trancher.
- **La règle WAINUT ne vaut pas partout dans la plage MM :** les deux mots MM qui font sens, tanbien (2200) et vasallos (2279), demandent CC. Doutes D37 et D39.

**Ensemble du texte (233 jetons) :**

| Statut | Jetons | Part |
|---|---|---|
| Sûrs | 109 | 46,8 % |
| Probables | 101 | 43,3 % |
| Restitués | 0 | 0 % |
| Irrésolus | 23 | 9,9 % |

Les irrésolus augmentent parce que les mots MM sans sens sont désormais marqués irrésolus au lieu d'être rangés sous un mot faux.

**Mots lus par le sens : 22.** Ce sont les 17 de v2, plus si, sobre, tanbien, ronpimiento et vasallos.

**Isolement :** je n'ai ouvert que `pares/2207755` et le chiffré. Aucun site web.
