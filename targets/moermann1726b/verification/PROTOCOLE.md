# Protocole : BayHStA, Gesandtschaft Wien 159 (1726), vues 019 à 054
Écrit le 25/12/2026 avant que le coordinateur n'ouvre une image, réduite ou non, de Wien 159. Connu avant : le relevé du fil Recherche (minutes de Mörmann chiffrées sans déchiffrement, même code jugé à l'oeil) et les clés torring1726 et moermann1726. Un autre agent traite les vues 055 à 090 ; une minute à cheval revient à celui où elle commence.
Images : captures locales à 2000 px. Aucune requête réseau.

## Clé gelée
corpus/key-gelee.tsv = torring1726 (commit 63dbc701) complétée des nombres présents seulement dans moermann1726 (commit 8019ccc2) ; 384 nombres ; 857, contesté, mis en classe D. S = sans la classe D (329) ; T = toutes les valeurs (384). Une valeur à deux formes prend la première. Empreintes dans GEL-0.txt.

## Copie
Deux copistes aveugles par page (agents Claude Opus), consigne consignes/copie.md, le second en ordre inverse. Noeud w = 8. Les copistes ne reçoivent ni clé ni contexte.

## Choix des minutes
Sur les planches réduites : les minutes entières les plus longues au chiffré le plus dense, sans glose. Tout ce qui n'est pas copié est listé par vue.

## Mesures (une fois chacune)
Nombres communs aux deux copies. Score = modèle de lettres aux jonctions de deux nombres voisins qui ont une valeur dans S ; témoins : 200 clés à valeurs mélangées et 200 mélangées à longueur égale (graine 1). Réussite : au-dessus de tous. Deux modèles séparés : allemand (corpus-de-pg55171) et français (corpus-fr).
1. Pages allemandes copiées, dans l'ordre des vues ; on compte d'abord les jonctions sans score ; on s'arrête à la première page qui donne au moins 100 jonctions, puis on lance le score une fois.
2. Pièces françaises, s'il y en a : de même, au moins 60 jonctions.
3. Chaque pièce retenue d'au moins 40 jonctions, seule, avec le modèle de sa langue (langue jugée sur le clair de la page) : même critère. Une pièce qui échoue n'est pas lue. Une pièce de moins de 40 jonctions est dite « non mesurée seule ».
4. Valeurs de contexte de Wien 158 (classe D venue de moermann1726 seul) : relevé, place par place, de l'accord avec le sens ; ce n'est pas une mesure, elles restent en classe D.
Chaque mesure est aussi donnée sous l'autre modèle, et avec T, pour information.
S'il y a des gloses d'époque : clé S contre gloses concordantes, au moins 60 places, accord >= 0,80 et >= meilleur de 200 témoins + 0,30 ; et la pièce est dite déjà connue en clair.
Échec des mesures 1 et 2 : on ne lit pas, et on le dit.

## Lecture
Désaccords réglés sur l'image et listés (clé alors connue). Sûr = valeur publiée ou glosée ; {x} = classe D ou valeur nouvelle de contexte ; [x] restitué ; ‹n› irrésolu. Taux par mot chiffré, tronqués. « Lu » seulement à 95 % de mots sûrs ; sinon « lu en partie ». Pas de nouvelle mesure après les valeurs nouvelles.

## Clair d'époque
Cherché dans les vues 019-054 et sur les planches réduites du volume.

## Limites
Agents Claude seulement ; empreintes locales ; aucune relecture humaine ; DECODE non consulté.
