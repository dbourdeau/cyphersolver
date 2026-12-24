# Protocole : Preysing a van Eyck, images en pleine taille (BayHStA, Gesandtschaft Paris 20 et Paris 15)
Ecrit le 24/12/2026 a 03:48 (heure locale), avant toute copie sur ces images. Empreintes locales seulement.

**Deja vu par le coordinateur** : page entiere P20_115, bandes P20_115L_2 et P15_051L_2, et les resultats publies de la suite Paris 20 a 900 px, avec les six nombres du 11 septembre et leurs valeurs provisoires. Rien de P20 220-221 ni de P15 058-060. Il ne copie pas et ne partage pas de clair.
Des copies a 900 px des memes pages existent (P20 220-221 comprises, jamais mesurees) : aucun agent ne les recoit.

## Copies
Par lot : deux copies aveugles des nombres (n1, n2), deux du clair d'epoque (k1, k2). Hachees avant tout score. Accord mesure par accord.py.
Groupes comptes : lus pareil et sans « ? » par n1 et n2. Tout le reste est un trou. Pour les pages de cle seulement, un arbitre peut trancher sur l'image les nombres en desaccord, sans voir ni cle ni clair ; ces nombres sont marques.

## Code B (Paris 20, 1761)
Pages de cle : 114R 115L 165R 166L 166R 197R 198L 198R 210L 222L. Tenue a l'ecart : 220R 221L (octobre 1761).
1. Deux agents aveugles partagent le clair des pages de cle entre les nombres, avec key.tsv publiee, sans savoir quels nombres sont cherches ni que le passage du 11 septembre existe.
2. Une place compte si les deux agents y donnent la meme valeur. Cle etendue = places de key.tsv + places communes, meme regle de grade qu'avant (A : deux places au moins et deux tiers ; B sinon). Hachee AVANT toute mesure sur octobre.
3. Mesures sur octobre, mesure2.py inchange, une seule fois, clair k2 decide (k1 donne aussi) :
 - M1 : key.tsv publiee, grade A de deux lettres au moins. Criteres : 25 places, 0,80, 0,30 au-dessus du meilleur temoin (5 x 1000 cles permutees).
 - M2 : cle etendue, memes criteres.
 - M3 : seules les valeurs nouvelles ou promues A dans la cle etendue ; au moins 10 places, sinon « non mesurable » ; 0,80 et 0,30 au-dessus du temoin.
 M1 repond a « la cle publiee tient-elle ? », M2 a « la cle etendue tient-elle ? ». Un echec est publie comme tel.
4. Ensuite seulement, octobre est partage de meme par deux agents et ajoute a la cle ; la cle finale n'a pas de score propre.

## Passage du 11/9/1762
Nombres cherches : 134, 252, 304, 563, 889, 1034. Une valeur est retenue si, a une place au moins, le nombre est lu pareil sans « ? » par n1 et n2 et que les deux agents du partage donnent la meme valeur. Jamais par le contexte du 11 septembre. Grade A ou B par la regle ordinaire.
Deux comptes sur 35 mots, noms comptes comme trous : (i) mots entierement en grade A ; (ii) avec les grades B, « probables ». Seul (i) peut fonder « lu » : 95 % exiges, et une seconde lecture aveugle. Sinon « decoded, not read ».

## Code A (Paris 15, avril 1756, nombres jusqu'a 999)
Pages de cle : 029 030L 030R 031 032 050 051L 051R 052L 052R 053L. Tenue a l'ecart : 058 059L 059R 060.
1. Arret si moins de 0,80 des groupes des pages de cle sont lus pareil sans « ? ».
2. Deux agents aveugles partagent le clair des pages de cle, sans cle de depart, sans voir 058-060. Cle A = places ou ils s'accordent, meme regle de grade. Hachee.
3. Mesure unique M4 sur 058-060, mesure2.py inchange, clair k2 decide : 25 places, 0,80, 0,30 au-dessus du meilleur temoin.
4. Ensuite seulement : comparaison avec key.tsv (code B) et avec DECODE R8003 (nombres 1 a 1000) si une copie locale existe ; puis partage de 058-060 et cle finale sans score propre.

## Regles
Les clairs sont nettoyes par nettoie.py (blancs, mots barres, trous). Valeur douteuse « ? ». Textes deja connus en clair (dechiffrement d'epoque) : rien n'y est dechiffre par nous. Tout ecart est date dans un AMENDEMENT.
