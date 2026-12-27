# Protocole 3 : nouveau compte avec la clé réunie de moermann1735 (écrit le 27/12/2026, avant tout comptage)

## Déjà vu au moment d'écrire
- Le mainteneur a demandé ce compte (PR #4194) et annonce environ 1 033 mots sûrs sur 1 637 après un essai rapide. Son programme n'est pas connu.
- Les deux clés ont été comparées ligne à ligne : 360 nombres communs, 101 propres à moermann1733, 34 valeurs écrites autrement. 73 nombres passent de la cote C ou D à la cote A ou B. Aucun compte de mots fait.
- Ce compte n'est pas un contrôle de la clé : elle a été bâtie en partie sur ces minutes.

## Clé
- Clé réunie de `targets/moermann1735/key.tsv` (691 lignes), sans changement de valeur ni de cote. Les 101 nombres qui n'y sont pas gardent la valeur et la cote de `targets/moermann1733/key.tsv`.

## Compte (même copie, même découpage, même sens : words.txt et words-new.txt, inchangés)
- Sûr : tous les nombres du mot ont la cote A ou B, et chaque valeur de cote A ou B est compatible avec celle qui a servi à la lecture (égale, ou l'une commence ou finit par l'autre : les traits enlèvent des lettres au début ou à la fin). Sinon le mot est listé et ne compte pas.
- Un mot marqué « ? » reste faible et un mot marqué « - » reste ouvert, même si la clé leur donne maintenant des valeurs. Deuxième code non compté.
- Probable, faible, ouvert : règle de PROTOCOLE.md.
- Contrôle du programme : avec l'ancienne clé (key-2.tsv) il doit rendre 847 sûrs et 1 316 avec les probables, sur 1 637.

## Ensuite, à part
- Les mots « ? » et « - » dont tous les nombres ont maintenant une valeur sont relus un par un. Un mot n'est ajouté que si les valeurs, avec les traits de la copie, donnent un mot français entier qui tient dans la phrase ; sûr seulement si toutes les cotes sont A ou B. Ces ajouts sont comptés séparément du compte mécanique.
- Aucune valeur nouvelle n'est tirée du sens dans ce travail.
