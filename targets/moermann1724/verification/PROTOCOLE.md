# Protocole : BayHStA, Gesandtschaft Wien 147 (1724), vues 133 et 277
Écrit le 26/12/2026 (heure de Paris) avant toute copie et tout décodage par programme.

## Pièces
Deux ouvertures isolées, l'une et l autre au milieu d une minute allemande dont les autres pages ne sont pas ici en grand : 133 gauche et droite (entre les vues 127 et 139, planches datées juin 1724), 277 gauche et droite (entre les vues 241, 7 (?) 1724, et 283). Images locales à 2000 px. Aucune requête réseau vers l archive.

## Déjà connu du coordinateur
Il a vu les deux ouvertures en entier et toutes les planches réduites du volume avant d écrire ce texte. La consigne donnait déjà 206.221.60.123 = sa-ti-s-fa et 12.221.321 = c-ti-on (vue 277) : ce passage n est donc pas une découverte de la mesure. Il a aussi reconnu de tête, sur 133, 721 (kayserin ou voisin) et des syllabes isolées. Les copistes ne reçoivent ni clé, ni contexte, ni ce texte, ni l autre copie.

## Clés gelées (aucune valeur ne vient de Wien 147)
- M : `mirandola1723/key.tsv` d origin/main 4cd36013, classes A et B, 156 valeurs (corpus/cle-M.tsv). C est l hypothèse de la tâche.
- S : `moermann1726e/key.tsv`, commit local b8c02f32 (PR #4033, ouverte), même code étendu par les volumes 1719-1726, sans la classe D, 329 valeurs (corpus/cle-S.tsv).
- T : la même avec la classe D (406 valeurs), pour information seulement.
Noeud couché = 8 partout, règle déjà publiée pour ce fonds.

## Copie
Deux copistes aveugles, consignes/copie.md et copie-ajout.md, le second en ordre inverse. Copies hachées (GEL-1.txt) avant tout calcul.

## Mesure (une seule exécution)
Nombres communs aux deux copies ; score = modèle de lettres allemand aux jonctions de deux nombres voisins qui ont une valeur ; témoins : 200 clés à valeurs mélangées et 200 mélangées à longueur égale (graine 1). Programme mesurer.py inchangé depuis Wien 160-161.
- Mesure 1 : clé M, les quatre pages ensemble, au moins 40 jonctions.
- Mesure 2 : clé S, les quatre pages ensemble, au moins 40 jonctions.
- Mesure 3 : clé S, vue 133 seule, au moins 40 jonctions. Elle sert à écarter le passage connu d avance de 277.
Réussite : score au-dessus des 400 témoins. Moins de 40 jonctions : non concluant. La vue 277 seule est donnée pour information (trop peu de nombres attendus). Modèle français et clé T : pour information.
Si les mesures 2 et 3 échouent : rien n est lu, et on le dit.

## Lecture
Désaccords réglés sur l image et listés (clé alors connue). Sûr = valeurs publiées ou déposées, hors classe D ; {x} = classe D ou valeur nouvelle de contexte ; [x] restitué ; <n> irrésolu. Taux par mot chiffré, tronqués. Un mot coupé par le bord de la vue est compté irrésolu s il n est pas entier. « Lu » seulement à 95 % de mots sûrs ET pièce entière : les deux pièces étant des fragments, elles seront au mieux « lues en partie ». Pas de nouvelle mesure après des valeurs nouvelles.
Un second agent décode sans voir notre lecture ; les écarts sont comptés et dits. Les copies des mots en clair sont moins sûres que les nombres.

## Limites
Agents Claude seulement ; empreintes locales ; aucune relecture humaine. Propos rapportés par un envoyé, pas des faits.
