# Protocole : BayHStA, Gesandtschaft Wien 1625 (1811), code a quatre chiffres
Ecrit le 24/12/2026 03:53 CET, avant toute transcription et tout calcul. Aucun score connu.
Vu par le coordinateur : vue 079 (entiere, deux bandes), une bande de 126, une bande de 010 droite, une bande de 008 gauche. NON vues : 173-175 et 190-191 (tenues a l'ecart, choix ecrit le 24/12 a 00:26), le clair des vues 009, 012 droite et 013. Le sous-agent qui a pris les images les a vues, il ne copie ni ne mesure rien.

## Copies (agents aveugles, chacun son dossier d'images)
- Apprentissage, une copie : nombres et clair interligne, ligne a ligne, vues 079-080, 126-129, 153-159, 178-179.
- Tenue a l'ecart : nombres seuls par deux agents (D1, D2) ; clair seul par un troisieme (C1), vues 173-175 gauche et 190-191 gauche. Le clair est sur la meme image que les nombres : D1 et D2 le voient, consigne de l'ignorer.
- Pieces nues : nombres par deux agents (N1, N2), vues 007 droite, 008, 010 droite, 011, 012 gauche. Clair des vues 007 gauche, 009, 012 droite, 013 par un autre agent (K1) ; le coordinateur ne l'ouvre pas avant le gel de la lecture a la cle seule.

## Cle
Programme de cetto1799 (apprendre.py : alignement continu groupes/clair, segmentation de Viterbi), adapte seulement aux coupures de pieces. Grade A : valeur unique vue deux fois au moins et majoritaire aux deux tiers ; B : le reste. Aucune retouche a la main. Les chiffres barres par le dechiffreur de l'epoque sont des nuls. Deux codes voisins possibles (1799, 1804) : comparaison des valeurs apres le gel, sans critere.

## Mesure (une seule execution, apres hachage de la cle, des copies et des outils)
mesure.py de cetto1799 : sur les groupes lus pareil par D1 et D2 et de grade A, part dont la valeur figure dans l'ordre dans le clair de C1 (meme ligne, plus ou moins une). REUSSITE : 0,80, ET 0,30 au-dessus du meilleur de 200 cles permutees, ET 60 groupes A au moins. Sinon ECHEC, dit en tete ; cle proposee, non validee, et aucune lecture.

## Lecture des pieces nues (seulement si reussite)
1. Lecture a la cle seule, gelee avant d'ouvrir K1. Mot sur : tous ses groupes au grade A, lus pareil par N1 et N2, mot francais qui tient. Grade B ou deduit : probable, compte comme trou. Groupe sans valeur : trou.
2. Ensuite comparaison avec K1 : quelle part du texte a un clair d'epoque dans le volume, et ou il commence. Ce qui a un clair est « already known in clear » ; ce qui n'en a pas est la seule lecture neuve, comptee a part. Accord entre lecture a la cle et clair : description, pas un second test.
3. « Sans clair » seulement apres avoir regarde a 900 px les vues 001-020 et note lesquelles.
Pas de « lu » sous 95 % de mots surs ni sans second lecteur aveugle. Noms de code s'il y en a : deux comptes.
Copistes et lecteurs : agents Claude ; empreintes locales seulement.
