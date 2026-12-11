# Table du chiffre Van Haeften (Vienne, 1798) — reconstitution par clair connu, N° 29 à 33

Matériau utilisé : `chiffre/CHIFFRE-N29…N33.txt`, `chiffre/NOTES-CHIFFRE-APPR.md`, `clairs/CLAIR-N29…N33.txt`, `clairs/NOTES-CLAIRS-APPR.md`. Rien d'autre n'a été ouvert (ni `clairs/ECART/`, ni `chiffre-ecart/`, ni `validation/`, ni image, ni autre dossier). Aucun fichier existant n'a été modifié. Scripts et alignements de travail : `[private scratch folder, path withheld]/` (`b29.txt`…`b33.txt` = alignement groupe par groupe ; `final.py` = génération de la table et des décodages).

## 1. Nature du code

Répertoire (nomenclateur) mixte, à homophones nombreux :

- **mots entiers** pour le vocabulaire courant et diplomatique (`547` vertrouwen, `539` vergoeding, `410` tegenwoordig, `535°` dedommagement, `459°` gededommageerd, `235` souverein, `197-` gelegenheid…) ;
- **noms propres et titres** (`282+` Berlijn, `300+` Weenen, `220+`/`518+` Pruissen, `370+` Rusland, `371+` Saxen, `218+` Parijs, `266+` Keurvorst, `491+` Prins, `872`/`813-` Keizer, `896-` Koning, `393+` Graaf van Cobenzl, `946` Zijne Keizerlijke Majesteit) ; quelques entrées valent plusieurs mots (`530°` dat de, `231-` van de, `617"` om de, `803°` door zijn, `352+` Duitsche Rijk, `272+` [het] Hof van) ;
- **syllabes et fragments** pour composer le reste (`730`/`40` be, `650`/`409-`/`484-`/`131"` ge, `140"`/`760`/`764`/`653` ver, `690-`/`766-` heid, `800-` ing, `161"` lijk, `366"` sche, `791-` igen, `389` st, `927-` lo…) ;
- **lettres isolées** pour finir un mot ou épeler un nom (`580` g, `804`/`290"`/`602-` s, `954`/`881` d/t, `196`/`683-` t, `676-`/`682-` n, `807` e, `598-` ch) : Thugut = `683- 632- 580 901` (t-hu-g-ut), schynt = `602- 598- 675- 676- 683-`, Napels = `194" 504" 985* 290"` et `953 429" 985- 284"` ;
- **terminaisons** très fréquentes, toutes à plusieurs homophones : « en » = `102+ 108+ 178+ 831- 825- 83- 601- 590" 351 21° 77- 422-` (conjonction et désinence indifféremment) ; « te » = `12- 30+ 36+ 6- 331° 517" 753- 759- 272` ; « van » = `163- 255+ 981- 99° 402° 431`, etc.

D'où un nombre de groupes égal à environ 1,25 à 1,55 fois le nombre de mots (212/138, 229/183, 268/186, 314/228).

**Nuls.** Chaque dépêche sauf peut-être le N° 30 commence par quelques groupes sans rapport avec le texte (N29 : 5 ; N31 : 7 ; N32 : 6 ; N33 : 3) et finit souvent par du remplissage (N29 : 7 groupes après « geheim te houden » ; N32 : environ 7 après « te blijven… » ; N33 : 4 après « uitwerken zal »). Dans le N° 31, cinq groupes (`5- 903° 129- 828° 651°`) séparent les deux alinéas. Ces zones puisent en partie dans des nombres qui ont par ailleurs une valeur (N32 début : `161+ 107+ 350` = zich, de, de ; N32 fin : `590" 825- 830- 800-` = en, en, dat, ing) : le commis remplissait avec des nombres familiers. `828°` figure dans deux zones de nuls (N31, N33). Les jetons vus seulement dans ces zones sont notés `nul` (31 lignes) ; c'est une déduction de position, pas une preuve qu'ils n'ont pas de valeur.

**Ponctuation.** `846` suit deux fois une fin de phrase (N29 « opvolgen. », N32 « worden ; ») : point probable. `996`, `147+`, `781` restent non résolus autour de ces fins de phrase.

## 2. Rôle des marques

La marque **désigne la partie (page) de la table** ; elle ne marque ni flexion ni voyelle. Le même nombre sous deux marques a deux valeurs sans rapport : `606-` het / `606°` hij ; `161-` is / `161"` lijk / `161+` zich ; `358-` geworden / `358"` het / `358°` Ambassade ; `835` waren / `835-` zijn ; `800-` ing / `800` bij ; `282+` Berlijn / `282"`, `282` autres ; `492` voorschreeven / `492-` gele. Il y a donc cinq tables d'environ 1 000 numéros.

Chaque table couvre une **tranche de l'alphabet**, en plusieurs colonnes croissantes (ce qui donne les homophones) :

| Marque | Tranche alphabétique dominante | Exemples (ordre croissant dans une colonne) |
|---|---|---|
| `°` | A – D (et E) | 50 alle, 53 als, 81 ben, 89 blijven · 210 anderen, 229 begeer, 286 anders, 295 attaqu, 312 beweeg, 314 billijk, 396 buiten, 459 gededommageerd, 468 desselfs · 530 dat de, 535 dedommagement, 547 deze, 550 die, 556 dit, 595 courier, 618 derzelver, 622 dewelke, 676 dan, 687 deel, 694 des, 752 daar, 776 dien, 799 doen, 802 door, 887 eene |
| `-` | E – K (puis une colonne L – O vers 916–986) | 38 eenig, 40 eerd, 54 engageeren, 55 ens, 77 en, 83 en, 116 eerd · 182 fransche, 197 gelegenheid · 280 geval, 292 grond, 358 geworden, 365 groot · 409 ge, 414 geeven, 419 gelooven, 423 genom, 434 goed, 455 had · 480 gaan, 486 gedaan, 505 geweest, 510 goede · 591 kennen, 606 het, 620 hetwelk, 621 hier, 686 hebben, 690 heid, 707 huis, 743 komen, 745 kunnen, 762 hebben, 779 hof, 782 houden, 813 keizer, 896 koning |
| `"` | L – R | 68 land, 88 maar, 98 meer, 128 neemen · 142 laa, 162 maak, 173 mede, 184 minister, 188 moet, 194 na, 207 men, 218 laaten · 260 minister, 263 moe, 270 naam, 294 niets, 321 ongeacht, 332 oor, 369 niet, 372 nog, 407 oog, 445 niet, 470 onder, 558 ook · 739 om, 791 reden, 865 recht |
| (rien) | R – S (bas de table) puis T – V | 31 republiek, 162 staan, 166 sterk, 228 sluit, 235 souverein, 238 staat, 281 richt · 508 toe, 512 tour, 531 veldtogt, 539 vergoeding, 540 verklaar, 547 vertrouwen, 552 vijandelijk, 568 voortduuren, 570 vorder · 586 tot, 597 tusschen, 612 verder, 640 voor, 646 vorst · 661 toon, 674 twist, 697 verspreid, 699 vervolg, 716 voor · 735 uit, 747 troupes, 749 twee, 756 veel, 761 verander, 768 verlaat, 787 voer ; au-dessus de 800 : petits mots et lettres (802 heeft, 803 men, 804 s, 807 e, 809 met, 877 het, 881 d, 954 d…) et de nouveau W – Z (835 waren, 843 wezen, 844 wil, 857 zelfde, 861 zich, 867 zulks, 914 wel, 916 werk, 923 worden, 941 zoude, 961 zal, 994 willen) |
| `+` | W – Z (1–170), puis noms propres et titres (200–520) | 2 zaak, 5 zeker, 6 zegt, 8 zelven, 12 zo · 64 weeten, 65 welk, 70 win, 73 word · 80 zeker, 86 zien, 87 zo · 140 welke, 144 wier, 150 wijz, 152 zaam, 161 zich, 164 zoek, 166 zorg · 211 Duitschland, 218 Parijs, 220 Pruissen, 222 Russische, 266 Keurvorst, 282 Berlijn, 300 Weenen, 370 Rusland, 371 Saxen, 393 Graaf van Cobenzl, 491 Prins, 518 Pruissen |

Dans toutes les tables, des **petits mots très fréquents de n'importe quelle initiale** (de, en, te, van, het, dat, in, is, er, die…) sont répartis hors de l'ordre alphabétique. Cela explique les **suites de groupes de même marque** relevées à la transcription : le commis prend l'homophone qui se trouve sur la page déjà ouverte. La marque n'est donc jamais indifférente pour la valeur, mais un même mot peut s'écrire sous les cinq marques.

Code **à une partie** (ordre alphabétique = ordre numérique, par colonnes). Cet ordre n'a servi qu'à contrôler : aucune valeur n'est passée `sûr` sur la structure seule. Il a servi à rectifier trois valeurs probables (`714-` jemant entre 713 je et 720 im ; `137+` wat entre 135 want et 138 week ; `623°` dezer) et à signaler des valeurs probables mal placées (§ 6).

## 3. Règle des statuts

- `sûr` (367 lignes) : au moins deux occurrences cohérentes en des endroits différents, dont aucune notée faible ; ou une seule occurrence serrée entre deux voisins eux-mêmes sûrs par répétition (mention « unique, entre deux ancres répétées » dans la justification).
- `probable` (319) : une occurrence, ou plusieurs dont le découpage ou le mot reste discutable, ou valeur à plusieurs mots vue une fois.
- `nul` (31) : vu seulement en zone de nuls (début, fin, entre alinéas).
- `inconnu` (46) : aucune valeur proposée.

Total : 763 lignes (une par jeton marqué observé ; `985*` a sa ligne).

La colonne `justification` donne jusqu'à quatre occurrences sous la forme « N° g(rang du groupe) : valeur d'avant | valeur | valeur d'après ».

## 4. Couverture en échantillon

| Dépêche | Groupes | Valeur sûre | Sûre + probable | Part sûre |
|---|---|---|---|---|
| N° 29 | 212 | 141 | 195 | 66,5 % |
| N° 30 | 229 | 162 | 225 | 70,7 % |
| N° 31 | 283 | 189 | 271 | 66,8 % |
| N° 32 | 268 | 170 | 232 | 63,4 % |
| N° 33 | 314 | 210 | 300 | 66,9 % |
| Total | 1 306 | 872 | 1 223 | 66,8 % |

Sur l'ensemble : 351 groupes à valeur probable, 33 en nul, 50 inconnus. C'est une couverture en échantillon : sur une dépêche neuve elle sera plus basse, 487 jetons sur 763 n'apparaissant qu'une fois ici.

## 5. Désaccords chiffre / clair

Le clair est une copie du déchiffrement ; il suit le chiffre de près mais pas mot à mot.

- **N° 31 : le chiffre n'est pas incomplet au sens craint.** Les groupes 1 à 261 couvrent tout le premier alinéa (jusqu'à « zouden kunnen eisschen » = `31+ 729 745- 374- 161- 421°`). Après cinq groupes de séparation, les groupes 267–283 chiffrent le début du second alinéa, avec un ordre des mots propre au chiffre : « men zal nu in 't vervolg moeten zien of de Russische Ne-go-tia-teur Prins… ». La suite (à partir de « Repnin ») est sur une page non vue.
- **Mots du clair absents du chiffre** (articles et prépositions élidés ou compris dans une entrée) : « de » devant Keurvorst, Keizer, Graaf ; « van » dans « Prins [van] Oranje » (N30), « Koning [van] Pruissen » (N31), « Koning [van] Napels » (N32) ; « dat » après « verklaart had » (N31) ; « 'er » (N32 « dit Ministerie 'er door een Brief » : le chiffre porte `161+` zich).
- **Formulations différentes** : N29 « zou genomen » = chiffre « zou-de genom-en » ; N29 « meende » = `97" 904°` (me-ende) ; N29 « uitwijzens mijne voorige Depeches » = « uit-wij-zen-s mijne voor-igen de-peches » ; N30 « plotselings » épelé p-lo-t-sche-l-ing-s ; N30 « Keizerlyk Leger » en trois groupes mal résolus ; N30 « geduurende » (`282 271 813" 339-`) non résolu ; N32 « een Tractaat van Alliantie komt gesloten » : le chiffre n'a que deux groupes (`438 593-`) avant « ge-s-lo-ten » ; N32 « de Stipulatie van het getal » : cinq groupes non résolus (`5- 76- 243 451 353-`) ; N32 « niet dan als een declaratie van Oorlog zou » : quatre groupes seulement (`935° 355° 534° 13-`), non résolus ; N32 « Ik heb bij » (`147+ 172+ 781 641- 529-`) non résolu ; N32 fin : « intelligentie met hen » (`879- 607- 692-`) et « leeven » (`225" 616"`) non résolus ; N33 « daarop neder moeten komen » = chiffre « daar-[859°] moe-ten ne-der komen » ; N33 « Beide deze objecten het Hof van Berlijn » : le chiffre n'a que `381" 590" 629-` avant Berlijn ; N33 « krachten » : `61"` est dans la tranche L–R, le chiffre portait peut-être « machten » ; N33 « Wat betreft de » tient en un ou deux groupes (`934- 137+`).
- **Début des N° 32 et 29** : « Men heeft mij » (N32, `389" 102" 282" 182"`) et « Jemant » (N29) ne sont pas résolus groupe par groupe.

**Erreurs possibles de transcription du chiffre (fichiers non modifiés)** :

- N33 g164 `859°` : partout ailleurs « het » (N31 ×2, N32) ; ici le clair demande « op » (daarop). Lecture à revoir, ou « daar het op » dans l'original.
- N33 g245 `968"` : partout ailleurs « de » (zou-de ×2, bewus-te) ; ici le clair demande « u » (ge-u-sur-p-eerde).
- N33 g53–56 `189 889" 995" 271` pour « pretensien » : ne s'accorde pas avec `889"` = ge (N32, N33) ni `271` = in (N30, N31). Zone de la seconde main, à relire.
- N33 g118–120 `985- 920- 907-` après « zul-len » : le clair a « zullende het ras » ; un ou deux groupes en trop ou mal lus.
- N33 g8–10 `662- 309- 749-` (« enkeld ») : `749-` vaut « fer » dans Ferdinand (N31).
- N32 g100 `155°` (« beiden ») contre N33 g271 `155°` (be-vrij-den) : valeurs inconciliables, l'une des deux lectures ou l'un des deux alignements est faux.
- N32 g250 `445-` = had, à côté de `455-` = had (×3) : ce n'est pas forcément une faute, 444- hadden et 445- had se suivent dans l'ordre alphabétique.
- N29 g194 `903-` entre « oogenblik » et « van » : sans valeur dans le clair ; dans N33 le même jeton tombe dans « ver-e-[903-]-de » (vereenigde).

## 6. Ce qui reste incertain

- **Découpage des fragments.** Quand un mot tient en deux ou trois groupes vus une seule fois, la frontière est arbitraire (`918- 55 715-` leen-roe-rig, `819° 706° 984° 483°` ef-fec-tu-eeren, `887- 719° 66" 361` can-ce-la-rij, `376° 644- 930- 63` Bailluwschappen). Ils sont `probable`.
- **Valeurs à plusieurs mots vues une fois** (`19+` de zijnen, `334"` op een, `718` voor het, `100-` door het, `670"` van het, `753°` daar en boven, `196+` de baron van, `25+` koning van, `419+` den hertog van, `997"` de prins van) : l'entrée réelle peut être le seul mot plein, article ou préposition élidés.
- **`sûr` les plus fragiles** : `272+` (« het hof van » ou seulement « hof ») ; `393+` (« graaf van cobenzl », avec ou sans « de ») ; `968"` de et `859°` het (une occurrence contraire chacune, voir § 5) ; `442"` t (plo-t-…, in 't vervolg) ; `916-` lang ; `875` de, qui sert aussi de simple d (bewin-d, wier-d) ; `789-` je, qui sert aussi de -ie (Minister-ie) ; `374-` e et `791-` igen (e-igen, e-is-schen ; « ei » + « gen » n'est pas exclu) ; `21°` en (Articul-en, begeer-en, behoor-en, antwoord-en).
- **Probables mal placés dans l'ordre alphabétique** (donc douteux) : `36"`/`977-`/`435"` Mo-de-na, `132"` (furneeren, laissé inconnu), `381"` beid, `552°` keur, `846°` trier, `853°` hem, `633°` ge, `709°` had, `381°` hoor, `155°` vrij, `524-` vloot, `131-` naam, `395-` aartshertog, `889"` ge, `919"` tensie, `734"` tour, `50` naa.
- **Nuls** : statut déduit de la position seulement.
- **Début du N° 30** : `532°` = « De » ou nul ; « koelheid » = `592- 821° 690-` (ko-el-heid).
- `d`, `t` : `954`, `881`, `196`, `683-` rendent indifféremment d ou t final ; la table écrit `d` pour `954`/`881` et `t` pour `196`/`683-`.
- Orthographe des valeurs : minuscules, graphie du clair (ij pour y ; « voorschreeven » pour l'abréviation « voors: » ; « zijn » pour zijn/zyne).

## 7. Fichiers

- `table/TABLE-VH.tsv` — 763 lignes + en-tête.
- `table/DECODE-N29.txt` … `DECODE-N33.txt` — chaque ligne du chiffre puis son décodage (`[code]` = inconnu, `(nul)` = nul, `?` final = valeur probable, `_` relie les mots d'une même valeur ; dans les zones de nuls, les jetons qui ont une valeur ailleurs sont décodés par cette valeur).
- `table/NOTES-TABLE.md` — ce fichier.
