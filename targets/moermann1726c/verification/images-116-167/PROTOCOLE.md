# Protocole : BayHStA, Gesandtschaft Wien 159 (1726), vues 116-134
Écrit le 25/12/2026 avant que le coordinateur n'ouvre une image, réduite ou non, des vues 116-134. Connu avant : le lot des vues 055-115 (moermann1726c, commit 2e1e1485), dont le texte s'interrompt au bas de 115 droite sur « wie es auch obge- » ; une phrase de son HANDOFF dit qu'une image réduite de 121 parle encore de 1030. Images locales à 2000 px, aucune requête réseau vers l'archive.

## Clé gelée
corpus/key-2e1e1485.tsv = la clé de 399 nombres du commit 2e1e1485, sans changement. S = sans la classe D (328) ; T = toutes ; C = les 15 valeurs de contexte trouvées sur les vues 055-114 (403, 405, 427, 436, 505, 717, 827, 1008, 1023, 1133, 1176, 288, 826, 828, 1013) ; SC = S et C. Classe D signalée partout. 1065 est ouvert. Empreintes dans GEL-0.txt.

## Choix des pièces et raccords
Sur planches réduites, puis page entière si besoin : où finit la minute du 24 avril (texte, numéros de feuillet, date, formule finale), quelles vues sont une autre pièce, blanches ou en clair. Partage écrit (PROTOCOLE-ADDENDUM.md, pieces.tsv) et haché avant toute copie. Raccords à vérifier sur l'image et par le sens : 114 droite / 115 gauche (« dero stipula- / -tionen », feuillet 31, pages 2 et 3) et 115 droite / 116 (« wie es auch obge- »).

## Copie
Deux copistes aveugles par page, consigne consignes/copie.md et copie-ajout.md, le second en ordre inverse. Noeud w = 8. Ni clé ni contexte.

## Mesures (une fois chacune), sur les nombres communs aux deux copies
Score = modèle de lettres (allemand corpus-de-pg55171) aux jonctions de deux nombres voisins qui ont une valeur dans S ; témoins : 200 clés à valeurs mélangées et 200 mélangées à longueur égale (graine 1). Réussite : au-dessus de tous. Aussi donné avec T et avec le modèle français, pour information.
1. Les pages chiffrées dans l'ordre des vues, jusqu'à la première qui donne au moins 100 jonctions.
2. Chaque pièce d'au moins 40 jonctions, seule. Une pièce qui échoue n'est pas lue. Moins de 40 : « non mesurée seule ».
3. Les 15 valeurs de contexte : jonctions qui touchent l'une d'elles, l'autre nombre étant dans S ou C. 200 témoins : ces nombres reçoivent des valeurs tirées de S, le reste ne bouge pas. Au moins 10 jonctions, sinon « non mesurées » ; réussite : au moins 190 témoins battus. Par nombre : pour information.
4. Places des 15 valeurs : chaque phrase lue où l'une paraît, le mot effacé, est donnée à deux juges aveugles avec six choix (outils/places_contexte.py, graine 1). Au plus trois places par nombre, les premières dans l'ordre du texte. Hasard : 1 sur 6. « Appuyée » si les deux juges la choisissent à toutes ses places et si elle a au moins deux places ; à une seule place, « compatible ». Contredite si elle ne donne pas de sens. C'est un appui, pas une preuve : les valeurs restent en classe D, sauf glose.
Un nombre absent de ces pages n'est pas mesuré, et on le dit.

## Lecture
Désaccords réglés sur l'image et listés (clé alors connue). Sûr = valeur publiée ou glosée ; {x} = classe D ou valeur nouvelle de contexte ; [x] restitué ; ‹n› irrésolu. Taux par mot chiffré, tronqués. « Lu » seulement à 95 % de mots sûrs ; sinon « lu en partie ». Pas de nouvelle mesure après les valeurs nouvelles. Propos rapportés, pas des faits.
S'il y a des gloses d'époque : comparées à S, et la pièce est dite déjà connue en clair.

## Limites
Agents Claude seulement ; empreintes locales ; aucune relecture humaine ; DECODE et Cryptiana non consultés.
