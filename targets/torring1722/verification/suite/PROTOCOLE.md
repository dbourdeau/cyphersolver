# Protocole 2 : BayHStA, Gesandtschaft Wien 143 (1722), suite
Écrit le 26/12/2026 avant toute copie et tout décodage par programme. Il complète le protocole du 25/12 (dossier `verification/`), dont la mesure a déjà confirmé la clé sur ce volume.

## Pièces (images à 2000 px)
- L1 : vues 090 droite, début de la lettre de de Wilhelm du 11 janvier 1722 (fin : vue 091, déjà lue).
- L2 : vue 043, deux pages d'une lettre de Munich, sans date sur ces pages.
- M1 : vue 248 gauche, fin de la minute du 15 avril 1722 (début : vue 247, déjà lu).
- E : vues 248 droite, 249, 250 gauche, lettre au comte Törring, Munich, 14 avril 1722.
- M2 : vue 250 droite, minute à de Wilhelm, 11 avril 1722.
- M3 : vues 251 à 254, minute à de Wilhelm, avril 1722, avec une seconde version de son début (253 droite, 254).
- M4 : vues 255 à 260, minute à l'Électeur, 23 mars 1722.
- M5 : vues 261 à 264, minute « pas envoyée », sans date sur ces pages.
- X : vues 318 droite et 319, lettre au comte Törring, Munich, 17 février 1722 : nombres d'un autre aspect.
Vues 257, 263 à 266 et 320 : aucun nombre chiffré vu à l'inventaire ; les 257 et 261 sont données aux copistes pour vérifier.

## Déjà connu du coordinateur (dit d'avance)
Il a vu toutes ces pages en entier avant d'écrire ce texte et connaît la clé. Il a reconnu de tête « 381 385 204 159 » (la lettre de change), « 399 577 50 309 » (mariage), et a vu que la première version de M3 écrit en clair des personnes que la seconde écrit en nombres. Il a lu « la mort du 792 » dans M4. Le seuil de la mesure 2 est donc fixé après un coup d'œil, mais avant tout calcul. Les copistes ne voient ni clé, ni ce texte, ni l'autre copie.

## Mesure 2 (une seule exécution)
- Clé : `torring1721/key.tsv` d'origin/main, non modifiée, grades A et B, nombres sous 723. Aucune de ses valeurs ne vient des pages ci-dessus.
- Échantillon : L1, L2, M1 et E ensemble, seules pièces qui ont des suites de nombres. Deux copies aveugles, hachées avant le calcul. Noeud couché = 8.
- Programme outils/mesurer.py inchangé, sauf le nombre minimal de jonctions, passé en argument de tête. 200 clés mélangées + 200 mélanges à longueur égale.
- Réussite : au moins 20 jonctions ET score au-dessus des 400 témoins. L'ancien seuil de 60 est hors d'atteinte ici (une soixantaine de nombres en tout) ; un seuil plus bas prouve moins, ce sera dit. Moins de 20 : non concluant.
- X est passé à part au même programme avec toutes les clés, sans critère, pour information. Si aucune clé ne couvre 60 % de X avec un score au-dessus de ses témoins, X est dit « autre code, non lu » et rien n'en est proposé.

## Personnes : règle
Une personne est sûre si elle a une glose, ou si la même phrase, dans l'autre version de la même minute, l'écrit en clair à la place du nombre. Le passage est cité mot à mot. Ce dernier appui est établi sur deux copies indépendantes, l'une en clair, l'autre en nombres. Sinon elle est probable (1718 + 27, faits datés, contexte) ou ouverte. Un nom tiré du seul contexte n'est jamais sûr.

## Lecture
Mêmes classes que le 25/12 : sûr, probable {x}, restitué [x], irrésolu ‹n› ; taux tronqués à trois décimales, donnés aussi avec la seule clé torring1721 et sans les personnes. Mots chiffrés non barrés seulement ; nombres barrés notés à part.
Une pièce n'est dite « lue » que si ses pages sont complètes ici, si 95 % de ses mots chiffrés sont sûrs ou probables, et si ce taux est encore atteint en comptant comme ouverts tous les noms tirés du seul contexte. Une pièce qui n'a que des personnes est jugée sur la règle ci-dessus.
Les probables de la première lecture (vues 091 et 247) ne deviennent sûrs que par cette règle des personnes.
Un second agent lit le texte figé avec les tables, sans voir notre lecture ; les écarts sont comptés et dits.

## Limites
Tous les lecteurs sont des agents Claude ; empreintes locales seulement ; aucune personne n'a vérifié sur les images.
