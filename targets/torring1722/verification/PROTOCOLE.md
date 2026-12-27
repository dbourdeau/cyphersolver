# Protocole : BayHStA, Gesandtschaft Wien 143 (1722), deux passages sans glose
Écrit le 25/12/2026 (heure de Paris) avant toute copie et tout décodage par programme.

## Pièces
- Vue 091 gauche : fin d'une lettre de de Wilhelm au comte Törring, Munich, 11 janvier 1722.
- Vue 247 droite : début d'une minute de Vienne à de Wilhelm, 15 avril 1722 (la suite, vue 248, n'est pas à notre disposition). 247 gauche est la fin d'une autre minute, en clair.
Images à 2000 px, prises avant cette tâche. Vue 067 (glosée) : déjà publiée dans `torring1721`, hors travail. Aucune requête au site des archives.

## Déjà connu du coordinateur
Il a vu les trois vues en entier et les planches réduites du volume, et lu `torring1721` et la PR #3983 (Andrew Beling). Il a reconnu de tête 50 a, 204 de, 205 declaration, 381 la, 441 ne, 549 que. Les copistes ne voient ni clé, ni ce texte, ni l'autre copie.

## Clé
`torring1721/key.tsv` d'origin/main, non modifiée, grades A et B, nombres sous 723. Ses valeurs viennent des gloses de Wien 140 et de Wien 143 vues 055-056 et 062-067 : aucune ne vient de 091 ni de 247. Autres clés passées au même programme, sans critère : table de d'Alonne de 1707 (scan 094, copie d'A. Beling, mêmes numéros), `torring1718`, `mirandola1723`.

## Mesure 1 (une seule exécution)
- Échantillon : 091G et 247D ensemble. Deux copies aveugles, la seconde commençant par 247 ; hachées avant le calcul.
- Noeud couché = 8 partout (règle déjà publiée pour ce fonds), sans choix par groupe.
- Programme outils/mesurer.py, inchangé depuis Wien 139 : moyenne du log de probabilité des trigrammes à cheval sur deux nombres voisins, lus pareil dans les deux copies et pourvus d'une valeur. 200 clés mélangées + 200 mélanges à longueur égale.
- Réussite : au moins 60 jonctions ET score au-dessus des 400 témoins. Moins de 60 : non concluant. Ordre des pages : le programme les trie, comme les copies.
- Couverture donnée sans critère ; sous 60 %, on ne lit pas.

## Lecture (seulement si la mesure 1 réussit)
Texte figé : lecture commune ; désaccords tranchés sur l'image par le coordinateur, qui connaît la clé, et marqués. Mots chiffrés comptés un à un.
- Sûr : valeurs A ou B de la clé, ou valeur « both » de la table de La Haye, nombre lu pareil dans les deux copies.
- Probable {x} : valeur tirée du contexte et de l'ordre alphabétique, nombre tranché, ou écart d'orthographe à suppléer.
- Personnes (nombres au-dessus de 748) : sûres si une glose les donne ; probables si le numéro de 1718 + 27 ou le contexte les propose ; sinon ouvertes.
- Restitué [x]. Irrésolu ‹n›. Taux tronqués, donnés aussi avec la seule clé `torring1721`. « Lue » à 95 % seulement, pièce par pièce.
Un second agent lit sans voir notre lecture ; les écarts sont comptés et dits.

## Limites dites d'avance
Échantillon court. Tous les lecteurs sont des agents Claude ; empreintes locales seulement ; aucune personne n'a vérifié sur les images.
