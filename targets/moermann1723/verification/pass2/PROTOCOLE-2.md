# Protocole de la SECONDE PASSE : BayHStA, Gesandtschaft Wien 145, vues pleine taille
Écrit le 25/12/2026, avant les copies de cette passe. La première mesure (images de 900 pixels, PROTOCOLE.md, MESURE.txt : -2,699) reste rapportée et n'est ni remplacée ni refaite. Ceci n'est pas une confirmation indépendante : mêmes pages, même clé, même équipe.

## Ce qui est déjà connu
- La première passe a réussi ; ses copies, sa lecture et ses huit compléments de clé sont connus du coordinateur, comme le travail sur Wien 137.
- Avant d'écrire ce texte le coordinateur a regardé les 29 vues pleine taille (réduites à 2 000 pixels) et la clé, et a déjà lu de tête plusieurs passages (« Baron Bliemichen » 031, « die Kaiserin einen Wehtagen ... » 093, « verehrt worden » 062). Le résultat de la mesure est donc prévisible ; son intérêt est de chiffrer le gain et de fixer le texte.
- Les deux copistes n'ont vu ni la clé, ni un essai, ni ce texte, ni l'autre copie. Ils copient aussi le clair, dont le sens peut les influencer.

## Le noeud couché vaut 8 (fixé avant les copies)
Appuis : (1) signalé par l'agent de Wien 137, d'après des lettres de Munich qui recopient des nombres de minutes avec un 8 debout ; (2) dans le clair de Wien 145 même, la paix de Westphalie est datée « 164w » (vue 082 droite) et octobre s'écrit « wbris », c'est-à-dire 8bris (vues 032, 068, 086, 088, 090). Donc w = 8 partout, sans choix par groupe. L'ancienne valeur (0 ou 00) est calculée aussi, sans critère.

## Données
- 49 bandes sans recouvrement (outils/bandes.tsv) tirées des vues de 4 671 pixels, à la taille d'origine ; elles couvrent tous les nombres vus sur les 29 vues, y compris les nombres isolés que la première passe n'avait pas copiés.
- Copies copies/d1.txt et copies/d2.txt (consignes/copie.md), non corrigées pour la mesure, hachées avant d'être ouvertes par le coordinateur.
- Alignement par programme, bande par bande (corps et marge à part), sans sélection à la main. Groupe retenu : au moins une lecture commune aux deux copies ; règles de la première passe pour le reste. Un mot en clair ou un groupe non retenu coupe la suite. Les nombres barrés ne comptent pas.

## Mesure (une fois, clé publiée non modifiée : targets/mirandola1723/key.tsv, valeurs A, B et C ; aucun complément)
- Même score et mêmes témoins que la première passe (outils/mesure_p2.py : lettres qui passent d'un groupe au suivant ; 5 x 1 000 clés mélangées, 5 x 1 000 clés mélangées à longueur égale).
- Réussite : au moins 40 jonctions ; score au-dessus du meilleur des 5 000 premiers témoins ; au-dessus d'au moins 99 % des seconds, pour chaque graine. Échec dit en tête. Pas de troisième mesure.

## Lecture et état du texte
- Les désaccords sont tranchés sur l'image par le coordinateur, qui connaît la clé ; ils sont comptés et listés. Le clair de la lecture suit l'accord des deux copies ; un mot en clair non tranché est `[...]`.
- Un mot chiffré est « lu » s'il vient de la clé publiée seule. Il est un trou, au compte strict du dépôt, si une valeur ajoutée, une lettre suppléée ou un nombre sans valeur y entre. Les deux parts sont données.
- Valeurs ajoutées : fichier à part, grade D, sans score, avec leur origine (première passe, Wien 137, cette passe).
- « Lu en partie » (read in part) pour une minute datée seulement si : (a) ses phrases à nombres se lisent comme des phrases, au moins 70 % d'entre elles ayant au plus un trou pour dix mots (seuil READABLE de docs/_check_reading.py ; ici un trou = nombre sans valeur ou mot non lu) ; (b) elles sont traduites en anglais ; (c) chaque trou restant a un blocage extérieur (code ouvert, sans clair pour le donner). Sinon « decoded, not read ». Jamais « read ».
- La revue reading_review est laissée à une autre personne.

## Limites connues d'avance
Copistes : agents Claude, même modèle ; deux copies d'accord peuvent être fausses ensemble. Empreintes locales seulement. Aucune personne n'a vérifié les copies.
