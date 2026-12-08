# Inventaire des signes v3 — FORMES SEULEMENT

Document pour transcripteur : il décrit l'aspect des signes et la façon de les noter. Il ne donne aucune valeur.
Il remplace `v2/INVENTAIRE-V2.md`. Les codes v2 sont gardés quand la forme n'a pas changé ; les formes nouvelles
commencent à S40. Chaque code renvoie à une planche de vignettes `ref/<code>.jpg` (exemples d'entraînement, une rangée
par jeton, légende = jeton).

## Ce qui change par rapport à la v2 (formes)

| code v2 | v3 | remarque |
|---|---|---|
| S12, S12.ha | supprimé | forme à tête refermée de S06 → écrire `S06` ; quelques anciens S12 étaient des S40 ou des S20 |
| S33 | supprimé | forme à tête épaisse de S15 → écrire `S15` |
| S17 | supprimé | n'était qu'un morceau d'un S08.ta mal formé |
| S04 nu, S04.ha, S04.Ba ; paires « S02 nu + S04 » | S40, S40.Ba | un seul signe à deux lobes (NOUVEAU) |
| S04.Bb | S04.Bb | seul emploi restant du « 9 » (S04 nu = soulignement absent) |
| S08 nu (une partie) | S11 | barre à languette sans marque |
| S09, S16 (quelques-uns) | S41 | x barré sur deux jambes (NOUVEAU) |
| S18 (exemple de 1/26) | S31 | S18 ne reste que pour deux occurrences de 1/28 |
| S02.1b, S02.ha, S02.ha+hb, S06.hb, S06.ta, S08.1a, S08.ha, S08.ta+Ba, S09.hb, S13.1a, S13.1b | supprimés | marques appartenant à la ligne ou au signe voisin |

Codes de base : S01 à S11, S13 à S16, S18 à S22, S31, S32, S40, S41 (24). Ne pas employer S12, S17, S23 à S30, S33.

## Conventions de notation (inchangées)

- Un signe = un code `Snn`. Les variantes sont notées `Snn.<marque>` :
  - `.1a` / `.1b` : un point au-dessus / au-dessous ;
  - `.ta` : petit trait ou antenne montante au-dessus ;
  - `.ha` / `.hb` : petit crochet en « c retourné » (virgule courbe) au-dessus / au-dessous ;
  - `.oa` : petit anneau au-dessus ;
  - `.Ba` / `.Bb` : longue barre au-dessus / long trait souligné dessous ;
  - marques combinées avec `+` (ex. `S02.1a+hb`).
- ` / ` = point posé sur la ligne entre deux groupes ; ` | ` = grand blanc sans point ; `?` après un code = douteux ;
  `??` = illisible ou non identifié ; `[clair: …]`, `[dessin: …]`, `[encadré de points: …]` = hors chiffre.
- Position `pos.n` = n-ième code de la ligne (les éléments entre crochets ne comptent pas, `??` compte).
- Les nombres en chiffres arabes entourés de petits points ne sont pas des signes : `[encadré de points: …]`. Le dessin
  en parallélogramme avec des chiffres se note `[dessin: …]`.
- Emplacements d'exemple : fichiers `v3/TRANSCRIPTION-V3-<pièce>.txt` (pour 1/26 : lignes L01 à L11).

## Règles générales (à lire avant la liste)

1. **Marques qui comptent, marques qui ne comptent pas.** Les marques se notent toujours telles qu'elles sont vues.
   Elles sont décisives pour S08 (antenne `.ta` contre x plat) et pour S04 (soulignement). Pour les autres signes elles
   sont des variantes d'écriture, mais on les note quand même.
2. **À qui appartient une marque ?** Les lignes sont serrées. Un crochet, un point ou un trait placé HAUT au-dessus
   d'un signe est très souvent le crochet `.hb`, le point `.1b` ou le soulignement `.Bb` d'un signe de la ligne du
   DESSUS. Une marque ne se rattache à un signe que si elle est plus proche de lui que de la ligne voisine (moins
   d'une hauteur de signe). Seuls S09 (point), S11, S20 et S40 (barre) portent régulièrement une marque au-dessus.
3. **Le soulignement appartient au « 9 » qui suit.** Le trait `.Bb` de S04 passe sous le signe PRÉCÉDENT.
4. **Un anneau lié n'est pas un S02.** S02 est un anneau isolé. Un anneau tenu par un trait à ce qui précède ou suit
   est une boucle de S40, S04, S10 ou S18.
5. **Compter les lobes** : une boucle + queue = S04 ; deux lobes (« ℓ » + « 9 ») = S40 ; « 9 » + croix = S10.
6. Les lignes montent vers la droite : en recadrant, suivre la pente.

## Liste des signes

### S01 — dôme (inchangé)
Grande arche ouverte vers le bas : petite boucle fermée (souvent pleine d'encre) en bas à gauche, puis le trait
monte, passe en arc au-dessus et redescend à droite en crochet. Signe large (environ 100 px sur les images, deux fois
la largeur d'un signe moyen), plus large que haut, rien sous la ligne. Pas de marque propre : un crochet vu dessous à
droite appartient au signe suivant (S02.hb).
- Ne pas confondre avec S05 (boucle en bas et ouverture VERS LE HAUT), ni avec S40 (boucle haute à droite, pas d'arche).
- Exemples `S01` : 2335_1.27-1 L02 pos.21 ; 2334_1.26-1 L06 pos.2 ; 2334_1.26-1 L10 pos.22.
- Planche de référence : `ref/S01.jpg`.

### S02 — petit anneau (redéfini)
Petit « o » rond ou ovale penché, fermé, d'un seul tenant (une boucle, environ 45 px de large), sans trait intérieur.
- `S02.hb` : avec un crochet « c retourné » détaché, sous l'anneau, un peu à gauche. Forme de loin la plus fréquente.
- `S02` nu : anneau sans crochet. Rare. Avant de l'écrire, vérifier que l'anneau n'est pas la boucle de tête d'un
  signe S40 ou S04 (voir ces signes) : un anneau TENU par un trait au signe qui suit n'est pas un S02.
- Marques supplémentaires vues une ou deux fois, à noter telles quelles : `.1a+hb` (point dessus), `.ta+hb` (trait
  oblique détaché dessus).
- Ne pas confondre avec S03 (ovale plus grand, avec un trait ou une seconde boucle à l'intérieur).
- Exemples `S02.hb` : 2339_1.31-1 L01 pos.23 ; 2334_1.26-1 L07 pos.19 ; 2336_1.28-1 L02 pos.23.
- Exemples `S02` : 2336_1.28-1 L02 pos.24.
- Exemples `S02.ta+hb` : 2335_1.27-1 L02 pos.3.
- Exemples `S02.1a+hb` : 2335_1.27-1 L01 pos.8.
- Planche de référence : `ref/S02.jpg`.

### S03 — ovale double (« 8 » penché) (inchangé)
Ovale plus haut que S02 (environ 50 px), étranglé ou barré : deux boucles superposées ou un trait oblique intérieur
(aspect « 8 » penché ou « 0 barré »). Porte presque toujours le même crochet dessous que S02 (`S03.hb`).
- Critère contre S02 : deux boucles ou un trait intérieur nettement visibles ; dans le doute, noter `S02.hb`.
- Exemples `S03.hb` : 2334_1.26-1 L06 pos.26 ; 2337_1.29-1 L02 pos.24 ; 2337_1.29-1 L05 pos.1.
- Planche de référence : `ref/S03.jpg`.

### S04 — « 9 » souligné (redéfini : seulement le « 9 »)
Un « 9 » simple : UNE petite boucle fermée en haut à droite, puis une queue qui descend vers la gauche. La queue se
prolonge presque toujours en un long trait horizontal qui revient vers la gauche SOUS le signe précédent ; ce trait
est souvent détaché du « 9 », parfois doublé (deux traits parallèles), parfois pâle.
- `S04.Bb` : « 9 » avec ce soulignement (cas normal). Le soulignement se rattache au « 9 », pas au signe souligné.
- `S04` nu : « 9 » sans aucun soulignement visible. À n'écrire qu'après avoir cherché le trait sous le signe précédent.
- Les notations v2 `S04.ha` et `S04.Ba` n'existent plus : voir S40.
- Critère contre S40 : S04 commence directement par la queue ; S40 a, AVANT la boucle de droite, une première boucle
  haute en « ℓ » à gauche (deux lobes) et n'est jamais souligné.
- Exemples `S04.Bb` : 2335_1.27-1 L05 pos.8 ; 2334_1.26-1 L04 pos.7 ; 2339_1.31-1 L07 pos.13.
- Planche de référence : `ref/S04.jpg`.

### S05 — « L » couché à boucle basse (inchangé)
Boucle fermée en bas à gauche, posée sur la ligne, d'où part un trait qui remonte à droite en coupe ouverte vers le
haut et finit en crochet ; souvent un trait d'attaque horizontal venant de la gauche (aspect « ℒ » couché ou
« lettre x bouclée » allongée). Très large (environ 130 px), bas.
- Différence avec S01 : S01 est ouvert VERS LE BAS (dôme), S05 est ouvert VERS LE HAUT.
- Différence avec S22 : S22 est deux fois plus haut que les autres signes.
- Différence avec S10 : S10 se termine à droite par une croix de « t ».
- Exemples `S05` : 2337_1.29-1 L04 pos.32 ; 2339_1.31-1 L05 pos.15 ; 2337_1.29-1 L06 pos.5.
- Planche de référence : `ref/S05.jpg`.

### S06 — « 4 » à tête en v, boucle ouverte ou fermée (redéfini : absorbe S12)
Petit trait d'attaque en crochet à gauche (comme un « 2 » ou un « z » miniature), puis une tête en « v » dont la
branche droite monte, se recourbe et redescend en jambage court vers la gauche (aspect « ɥ », « 4 ouvert » ou « ψ »
sans branche gauche). La tête peut être OUVERTE (deux branches) ou REFERMÉE en boucle (aspect « ɤ », « 8 » penché ou
« ρ » précédé d'un crochet) : c'est le même signe, toutes les formes intermédiaires existent. Jambage court, finissant
en pointe, sans pied ni boucle basse. Largeur moyenne (environ 60 px). Aucune marque propre.
- Le code v2 `S12` (« 8 ») est SUPPRIMÉ : c'était la forme à tête refermée de S06. Écrire `S06`.
- Un grand trait oblique vu au-dessus à gauche d'un S06 est la hampe du signe précédent (S09), pas une marque.
- Différence avec S21 : S21 se termine par un PIED HORIZONTAL tiré vers la droite.
- Différence avec S31 : S31 est plus haut (environ 80 px), descend sous la ligne et finit en boucle ou crochet remontant.
- Différence avec S13 : S13 a une hampe droite et raide, sans retour, et un drapeau anguleux.
- Différence avec S07 : S07 n'a ni trait d'attaque ni jambage.
- Exemples `S06` : 2334_1.26-1 L06 pos.5 ; 2334_1.26-1 L10 pos.21 ; 2339_1.31-1 L05 pos.6.
- Planche de référence : `ref/S06.jpg`.

### S07 — coupe « u / v » (inchangé)
Petite coupe en « u » ou en « v » épais, posée sur la ligne, sans trait d'attaque, sans jambage, sans boucle. Rare
(trois occurrences).
- Critère contre S06 : aucun jambage descendant ; dans le doute noter `S06?`.
- Exemples `S07` : 2337_1.29-1 L02 pos.21 ; 2336_1.28-1 L02 pos.9.
- Planche de référence : `ref/S07.jpg`.

### S08 — « x » (LA MARQUE ET LE CORPS COMPTENT) (redéfini)
Trois jetons, deux corps différents :
- `S08.1b` : « x » large et symétrique fait de deux arcs dos à dos (aspect « ɔc »), bas, avec un point net juste
  dessous, au milieu.
- `S08` nu : le même « ɔc » sans point (le point manque surtout sur 1/28).
- `S08.ta` : corps DIFFÉRENT, plus étroit et plus haut : petite croix ou « h » anguleux à gauche, dont la branche droite
  se prolonge vers le haut en antenne oblique terminée par un point épais ou un crochet (aspect « ti », « ћ » ou « k »
  à drapeau). Pas de point dessous.
- Règle : antenne montante à droite = `S08.ta` ; x plat à quatre branches égales = `S08` ou `S08.1b` selon le point.
- Ne pas confondre `S08` nu avec S11 (UNE barre horizontale ondulée et un seul trait court dessous, pas de croisement
  en x), ni avec S41 (barre horizontale posée sur deux jambes), ni avec S09 (longue hampe oblique).
- Ne pas confondre `S08.ta` avec S16 (longue barre horizontale vers la droite, forme de « 4 »).
- Exemples `S08.ta` : 2337_1.29-1 L04 pos.31 ; 2334_1.26-1 L08 pos.27 ; 2334_1.26-1 L11 pos.21.
- Exemples `S08.1b` : 2334_1.26-1 L09 pos.13 ; 2334_1.26-1 L07 pos.24 ; 2334_1.26-1 L08 pos.3.
- Exemples `S08` : 2334_1.26-1 L05 pos.11 ; 2336_1.28-1 L01 pos.30 ; 2336_1.28-1 L02 pos.8.
- Planche de référence : `ref/S08.jpg`.

### S09 — x à longue hampe (inchangé)
Petit « x » à la base, dont la branche montante de droite se prolonge en une longue hampe oblique, droite ou à peine
bouclée, qui monte très haut vers la droite (hauteur totale environ 70 px, souvent jusque dans la ligne du dessus).
- `S09.1a` : avec un point au-dessus à gauche de la hampe (parfois un second point à droite). Noter le point s'il est vu.
- Différence avec S41 : S41 n'a pas de hampe ; il porte une barre horizontale en haut.
- Différence avec S19 : S19 n'a pas de x à la base (une seule oblique) et porte un drapeau en haut.
- Exemples `S09` : 2334_1.26-1 L05 pos.14 ; 2334_1.26-1 L11 pos.19 ; 2339_1.31-1 L06 pos.25.
- Exemples `S09.1a` : 2337_1.29-1 L04 pos.10 ; 2337_1.29-1 L02 pos.4 ; 2337_1.29-1 L04 pos.16.
- Planche de référence : `ref/S09.jpg`.

### S10 — « 9 + t » (inchangé)
Boucle de « 9 » à gauche (ou hampe bouclée), liée à une croix de « t » à droite (barre horizontale en haut, hampe
courbe) : grand signe penché, large d'environ 110 px. Les deux parties peuvent être séparées par un petit écart : un
« 9 » immédiatement suivi d'un « t » se note S10.
- Exemples `S10` : 2339_1.31-1 L06 pos.30 ; 2339_1.31-1 L08 pos.35 ; 2339_1.31-1 L01 pos.28.
- Planche de référence : `ref/S10.jpg`.

### S11 — barre à languette (redéfini : avec ou sans marque)
UNE barre horizontale ondulée, avec en son milieu ou à droite un trait court qui descend en oblique (languette) ;
aspect « τ » aplati, « ÷ » sans les points, ou « t » couché. Large d'environ 70 px, bas (40 px). Les marques varient
et ne changent pas le signe, mais se notent :
- `S11` nu ; `S11.ha` (crochet dessus) ; `S11.1a` (point dessus) ; `S11.ha+1b` (crochet dessus et point ou tiret dessous).
- En v2, plusieurs S11 sans marque étaient notés `S08` : critère = S11 n'a PAS deux arcs croisés, seulement une barre
  et une languette.
- Différence avec S20 : S20 a un petit ANNEAU fermé sous la barre et pas de languette qui touche la barre.
- Différence avec S41 : S41 a deux jambes écartées sous la barre.
- Différence avec S32 : voir S32.
- Exemples `S11` : 2334_1.26-1 L04 pos.23 ; 2339_1.31-1 L09 pos.17 ; 2334_1.26-1 L05 pos.6.
- Exemples `S11.ha` : 2337_1.29-1 L02 pos.15 ; 2337_1.29-1 L05 pos.11 ; 2335_1.27-1 L01 pos.22.
- Exemples `S11.ha+1b` : 2339_1.31-1 L02 pos.6 ; 2339_1.31-1 L03 pos.13 ; 2339_1.31-1 L07 pos.5.
- Exemples `S11.1a` : 2334_1.26-1 L06 pos.27.
- Planche de référence : `ref/S11.jpg`.

### S13 — « 7 à drapeau » (inchangé)
« 7 » à petit drapeau anguleux en « 5 » ou en « z » à gauche ; hampe droite et raide qui descend vers la gauche,
sans boucle ni retour. Aucune marque propre.
- Exemples `S13` : 2339_1.31-1 L10 pos.9 ; 2334_1.26-1 L07 pos.32 ; 2334_1.26-1 L10 pos.12.
- Planche de référence : `ref/S13.jpg`.

### S14 — « Z » à tête plate (inchangé)
« Z » avec un trait de tête HORIZONTAL (souvent épaissi à gauche), une diagonale et une base plate et longue posée
sur la ligne.
- Différence avec S21 : la tête de S21 est un petit « v ».
- Différence avec S15 : S15 est étroit (35 px), sans base longue.
- Exemples `S14` : 2335_1.27-1 L01 pos.27 ; 2334_1.26-1 L10 pos.16 ; 2337_1.29-1 L05 pos.9.
- Planche de référence : `ref/S14.jpg`.

### S15 — « 2 » étroit (redéfini : absorbe S33)
Petit « 2 » ou « ζ » étroit sans base : crochet en haut, pied court recourbé. Le plus étroit des signes (environ 35 px).
La tête peut être épaisse, pleine d'encre : c'est le même signe (le code v2 `S33` est SUPPRIMÉ, écrire `S15`).
- Différence avec S31 : S31 est deux fois plus haut et porte une tête en v.
- Exemples `S15` : 2334_1.26-1 L08 pos.2 ; 2336_1.28-1 L01 pos.5 ; 2334_1.26-1 L07 pos.12.
- Planche de référence : `ref/S15.jpg`.

### S16 — « 4 » à longue barre (inchangé)
Forme de « 4 » ou de « 5 » anguleux à gauche (petit carré ouvert et jambage court), d'où part vers la droite une
LONGUE barre horizontale en hauteur, souvent en deux marches. Large d'environ 90 px.
- `S16.1a` : avec un point détaché au-dessus à droite (vu une fois).
- Différence avec S08.ta : l'antenne de S08.ta monte en oblique et reste courte ; la barre de S16 est horizontale et longue.
- Différence avec S41 : S41 est symétrique (deux jambes), sans carré à gauche.
- Exemples `S16` : 2334_1.26-1 L10 pos.7 ; 2334_1.26-1 L11 pos.27 ; 2334_1.26-1 L01 pos.1.
- Exemples `S16.1a` : 2336_1.28-1 L02 pos.31.
- Planche de référence : `ref/S16.jpg`.

### S18 — oblique à anneau et drapeau (restreint)
Trait oblique montant de bas-gauche à haut-droite, prolongé en haut par une barre vers la droite, avec un petit
ANNEAU fermé accroché sous la barre, contre l'oblique. Deux occurrences seulement (pièce 1/28).
- Différence avec S19 : S19 a un POINT détaché sous le drapeau, pas un anneau lié.
- L'exemple v2 de 1/26 L10 n'est pas un S18 : c'est un S31.
- Exemples `S18` : 2336_1.28-1 L02 pos.33 ; 2336_1.28-1 L03 pos.1.
- Planche de référence : `ref/S18.jpg`.

### S19 — oblique à drapeau (inchangé)
Long trait oblique (de bas-gauche à haut-droite) coudé en haut en une barre ondulée vers la droite ; presque toujours
un point détaché sous la barre (`S19.1b`). Noter `S19` seulement si le point manque vraiment.
- Exemples `S19.1b` : 2334_1.26-1 L11 pos.14 ; 2339_1.31-1 L04 pos.10 ; 2334_1.26-1 L04 pos.3.
- Planche de référence : `ref/S19.jpg`.

### S20 — « fraction » (inchangé)
Barre horizontale avec une marque AU-DESSUS et un petit anneau ou une boucle ouverte AU-DESSOUS, les trois éléments
étant détachés (aspect de fraction).
- `S20.ha` : crochet dessus (cas courant) ; `S20.oa` : petit anneau dessus ; `S20.1a` : point dessus. `S20` nu : rien dessus.
- Différence avec S11.ha+1b : sous la barre de S20 il y a un ANNEAU (ou un « c »), non un point ; la barre de S20 ne
  porte pas de languette.
- Exemples `S20.ha` : 2334_1.26-1 L08 pos.10 ; 2334_1.26-1 L05 pos.20 ; 2334_1.26-1 L06 pos.29.
- Exemples `S20.oa` : 2337_1.29-1 L03 pos.32 ; 2339_1.31-1 L10 pos.2 ; 2334_1.26-1 L03 pos.14.
- Exemples `S20.1a` : 2336_1.28-1 L02 pos.6.
- Planche de référence : `ref/S20.jpg`.

### S21 — « Z » à tête en v (inchangé)
Tête en petit « v », puis un trait qui descend en diagonale vers la gauche et se termine par un PIED HORIZONTAL tiré
vers la droite (aspect « ʒ » anguleux).
- Différence avec S14 : tête en v au lieu d'une barre plate. Différence avec S06 : pied horizontal. Différence avec
  S31 : pied plat et non boucle.
- Exemples `S21` : 2339_1.31-1 L08 pos.26 ; 2339_1.31-1 L07 pos.20 ; 2339_1.31-1 L06 pos.6.
- Planche de référence : `ref/S21.jpg`.

### S22 — grand « L » à boucle (inchangé)
Grande hampe oblique HAUTE (environ 100 px, deux fois la hauteur des autres signes), bouclée en haut, croisée à
mi-hauteur ou au pied par un trait qui part vers la droite ; pied en patte à gauche (aspect « ℒ » ou « £ »).
- Différence avec S05 : S05 est bas et couché. Différence avec S09 : pas de petit x à la base, boucle en haut.
- Exemples `S22` : 2334_1.26-1 L09 pos.12 ; 2334_1.26-1 L04 pos.13 ; 2339_1.31-1 L05 pos.31.
- Planche de référence : `ref/S22.jpg`.

### S31 — tête en v à boucle basse (inchangé)
Signe étroit et haut (environ 50 px sur 80) : tête en « v » ou petit crochet, puis un corps en « ε » ou « ξ » qui
descend sous la ligne et se referme en boucle ou en crochet remontant, en bas.
- Différence avec S06 : plus haut, descend sous la ligne, boucle en bas. Différence avec S15 : hauteur double.
- Exemples `S31` : 2339_1.31-1 L09 pos.13 ; 2334_1.26-1 L01 pos.24 ; 2337_1.29-1 L07 pos.1.
- Planche de référence : `ref/S31.jpg`.

### S32 — barre à crochet gauche (inchangé, douteux)
Barre horizontale courte, épaissie à droite, avec à GAUCHE un trait qui descend (aspect « π » à une jambe ou « τ »
dont la jambe est à gauche). Une seule occurrence.
- Très proche de S11 nu. Critère : dans S11 la languette descend du milieu ou de la droite de la barre, vers la
  droite ; dans S32 la jambe est à l'extrémité gauche et la barre finit à droite par un empâtement. Dans le doute,
  noter `S11?`.
- Exemples `S32` : 2339_1.31-1 L05 pos.3.
- Planche de référence : `ref/S32.jpg`.

### S40 — double boucle « ℓ9 » (NOUVEAU)
Signe à DEUX lobes tracé d'un seul geste : à gauche une attaque oblique montante formant une boucle haute et étroite
en « ℓ » (parfois réduite à un jambage), puis un creux, puis à droite une boucle fermée de « 9 » en hauteur ; le trait
de liaison passe en bas (aspect « ℓ9 »). Large d'environ 90 px. Jamais souligné.
- `S40` nu : cas courant. `S40.Ba` : avec une barre ou un grand crochet horizontal détaché au-dessus (fréquent sur 1/29).
- En v2 ce signe était découpé en deux (`S02` nu + `S04`, ou `S02` + `S04.ha`), ou noté `S04` nu, `S04.ha`, `S04.Ba`,
  parfois `S12`. Écrire UN seul jeton `S40`.
- Critère contre S04.Bb : S04 n'a qu'une boucle et il est souligné ; S40 a deux lobes et pas de soulignement.
- Critère contre S10 : S10 finit à droite par une croix de « t » (barre horizontale), S40 par une boucle fermée.
- Critère contre S06 à tête fermée : S06 est plus petit (60 px), commence par un crochet anguleux et finit par un
  jambage descendant ; S40 finit par la boucle, en haut à droite.
- Exemples `S40` : 2339_1.31-1 L01 pos.9 ; 2339_1.31-1 L05 pos.30 ; 2335_1.27-1 L04 pos.13.
- Exemples `S40.Ba` : 2337_1.29-1 L02 pos.17 ; 2337_1.29-1 L06 pos.8 ; 2337_1.29-1 L02 pos.3.
- Planche de référence : `ref/S40.jpg`.

### S41 — « x » barré, sur deux jambes (NOUVEAU)
Deux jambes écartées en « Λ » ou en « x » (la jambe gauche descend vers la gauche, la droite vers la droite), coiffées
d'une barre horizontale ondulée qui déborde à droite, souvent avec un second petit trait parallèle au-dessus (aspect
« π » penché, « ж » simplifié ou « K » couché). Environ 65 px de large, hauteur d'un signe moyen, pas de hampe.
- En v2 ces occurrences étaient notées `S09` ou `S16`.
- Critère contre S09 : pas de longue hampe oblique. Critère contre S16 : pas de carré de « 4 » à gauche, forme
  symétrique. Critère contre S08 nu : S08 n'a pas de barre horizontale au sommet. Critère contre S11 : deux jambes.
- Exemples `S41` : 2334_1.26-1 L10 pos.10 ; 2334_1.26-1 L03 pos.21 ; 2336_1.28-1 L02 pos.7.
- Planche de référence : `ref/S41.jpg`.

## Tableau des confusions à surveiller

| paire | ce qui les sépare |
|---|---|
| S04.Bb / S40 | une boucle + soulignement (S04) contre deux lobes sans soulignement (S40) |
| S02 nu / boucle de S40 | anneau isolé (S02) contre anneau relié au lobe voisin (S40) |
| S08 nu / S11 / S41 | deux arcs croisés (S08) ; une barre + une languette (S11) ; une barre sur deux jambes (S41) |
| S08.ta / S08.1b | antenne montante, corps étroit (S08.ta) ; x plat à point dessous (S08.1b) |
| S09 / S41 | longue hampe oblique (S09) contre barre horizontale au sommet (S41) |
| S11.ha+1b / S20.ha | sous la barre : point ou tiret et languette (S11) contre anneau détaché (S20) |
| S06 / S21 / S31 | bas du jambage : pointe courte (S06), pied plat à droite (S21), boucle sous la ligne (S31) |
| S06 / S07 | jambage descendant (S06) contre simple coupe (S07) |
| S14 / S21 | tête : barre plate (S14) contre petit v (S21) |
| S01 / S05 | dôme ouvert vers le bas (S01) contre coupe ouverte vers le haut (S05) |
| S05 / S10 / S22 | S05 bas, sans croix ; S10 finit par une croix de « t » ; S22 deux fois plus haut |
| S18 / S19 | anneau lié sous le drapeau (S18) contre point détaché (S19.1b) |
| S02.hb / S03.hb | anneau simple (S02) contre ovale double ou barré (S03) |
| S11 / S32 | languette au milieu ou à droite (S11) contre jambe à l'extrémité gauche (S32) |
| S15 / S31 | petit et étroit (S15) contre haut, à boucle basse (S31) |
