# Protocole 8 : vieregg1778, vues 127 et 128 de Gesandtschaft Wien 714 (test tenu a l'ecart)
Ecrit le 24/12/2026 13:56:51 CET, avant que l'agent present ou un copiste ouvre ces vues, meme recadrees. Aucun score connu.

**Deja vu.** Le fil de recherche a vu ces vues, clair compris, et les a signalees : un long P.S. en nombres, sans mots d'epoque au-dessus, page de droite de la vue 127 et page de gauche de la vue 128 ; son clair d'epoque serait page de droite de la vue 128. Il a prepare deux images recadrees sur le chiffre seul. Il n'a transmis au coordinateur ni nombre ni mot du texte. La cle ne doit rien a ces pages.
**Qui voit quoi.** Copistes des nombres : le chiffre recadre seul. Solveur : copie des nombres, cle, pieces deja lues ; aucune image. Copistes du clair : la page de droite de la vue 128 seule, recadree sans etre ouverte (x >= 2310) ; ni cle, ni chiffre, ni but. Le coordinateur connait la cle ; il n'ouvre aucune de ces images avant la mesure et ne tranche aucun desaccord.

## Gel
cle-138.tsv (= key.tsv du commit 9fdf30f53b32 : 138 valeurs, 114 A, 20 B, 4 C) : seule cle mesuree. outils/aligner.c et outils/mesure2.py (placement et mesure) ; outils/copies.py (= suite-w714/outils/mesure.py ; ici seulement « ecarts », « fusion » et « code »). consignes/. Le programme a ete essaye sur le P.S. de la vue 74 seulement (deja dans la cle) : il redonne les 60 places sur 63 de suite-074.

## Ordre, chaque etape hachee avant la suivante
1. Deux copies des nombres, l'une sans l'autre ; lignes en desaccord a un troisieme agent, aveugle a la cle ; sinon « ? ». Texte retenu : chiffres.txt.
2. Meme code ? Sur les nombres seuls : aucun ne depasse 1400, part des nombres qui ont une entree dans la cle de 0,20 ou plus, p < 0,001 (138 sur 1335, loi binomiale). Sinon, pas de mesure.
3. Lecture proposee par un solveur aveugle au clair : tous les mots chiffres, etats S (sure), P (probable), U (ouverte). Hachee, puis **commit** des copies, de la cle, de la regle et de la lecture.
4. Alors seulement : deux copies du clair, l'une sans l'autre ; desaccords a un troisieme agent, sur la meme image ; sinon « ? ». Si le texte continue manifestement sur la vue 129, la suite est copiee de la meme facon.
5. Une seule mesure (a), puis (b).

## Alignement (memes regles pour la vraie cle et les cles melangees)
Les mots de la lettre (chiffres et en clair) sont places dans l'ordre sur les mots du clair. Un mot chiffre prend 0 a 4 mots du clair, partages entre ses nombres ; un mot en clair, 0 ou 1. Points : +1 par morceau juste ; -0,3 par mot au-dela du premier ; -0,6 par mot du clair saute ou mot de la lettre sans mot. Le placement au plus haut total est retenu ; a egalite, celui qui donne le plus de places justes. Mots du clair avant le debut et apres la fin de la lettre : gratuits.
Clair partiel : si le clair compte moins de 0,70 mot par mot de la lettre, les bouts de la lettre sont gratuits aussi ; l'etendue est fixee par la vraie cle, et les places en dehors ne sont pas jugees.

## Comptage
Place = un nombre de la copie qui a une valeur A ou B dans la cle, une fois par apparition. Toutes comptent, mal placees comprises, sauf : nombre barre ; nombre avec « ? » ; place dont le morceau de clair porte « ? ».
Juste = la valeur est exactement le morceau qui lui revient ; accents, casse et ponctuation ignores ; & = et ; d' = de. Admis d'avance parce que la cle note une abreviation : D121 « la Cour I. » = la Cour Imp(ériale) sous toute abreviation prevue au programme ; 493 = Impérial ou Imp^l. Toute autre variante (orthographe, genre, nombre, autre lecture notee dans la cle) compte comme une erreur ; signalee a cote.

## (a) Cle seule : c'est elle qui decide
**Reussite : au moins 25 places jugees, 0,85 ou plus, et 0,30 au-dessus de la meilleure de 5000 cles aux valeurs melangees** (melange entre les nombres de la cle presents dans la piece, graine 20261224). 10 a 24 places : score donne, « trop peu pour valider ». Moins de 10 : « trop court ». Sinon : echec.
A cote, sans critere : par grade ; sans les noms ; nombres distincts ; sans les egalites admises ; avec la colonne other_reading.

## (b) Lecture proposee : rapportee a part, ne valide ni la cle ni la piece
Mots chiffres dont toute la lecture est celle du clair, par etat S, P, U ; avec et sans les noms. Lecture alignee mot a mot sur le clair (outils/mesure2.py lecture).

## Ce qu'on dira
Reussite : cle « checked on pages kept out », valeurs A et B. Les cinq pieces sans clair restent « decoded, not read ». Echec : « test failed » en tete. La piece, si le clair la couvre, est « already known in clear », jamais une lecture nouvelle.
Ensuite seulement : erratum et cle etendue, marques « apres le test ». Valeur lue dans le clair : A si le decoupage du mot est sur, B sinon.

**Limites.** Empreintes locales : le gel n'a pas quitte la machine avant la mesure. Copistes, arbitres et solveur sont des agents Claude.
