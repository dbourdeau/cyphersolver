# MESURE-D2 — mesure unique V2 (18/12/2026)

Protocole : PROTOCOLE-V2.md (619bc840…, 22:40 UTC). Gel : GEL-MANIFESTE.md (4a9ae111…), posté par ✉️ sur #2683 à 22:55:44 UTC (issuecomment-7855687196), avant cette mesure. Hachages des pièces gelées revérifiés avant la mesure : inchangés. Script : scripts-v2/mesure_d2.py ; sortie brute : MESURE-D2.out. Une seule exécution, aucun fichier gelé modifié.

## Résultat (fait mesuré) : critère ATTEINT
| | valeur |
|---|---|
| Couverture D2 (189 jetons, clé #2683 + complément ω) | **1,000** (≥ 0,85) |
| Lettres déchiffrées | 164 |
| Accord caractères contre le squelette R5/R6 (937 lettres) | **0,854** (≥ 0,85) |
| 200 témoins (graine 1657) : meilleur / moyenne | 0,488 / 0,306 |
| Écart au meilleur témoin | +0,366 (≥ +0,30) |

Critère (couverture ≥ 0,85 ET accord ≥ 0,85 ET ≥ meilleur témoin + 0,30) : **atteint**, mais l'accord ne dépasse le seuil que de 0,004.

## Rapporté, non décisif
| Référence | longueur | accord | meilleur témoin |
|---|---|---|---|
| squelette (décisive) | 937 | 0,854 | 0,488 |
| R5 seul | 1091 | 0,878 | 0,567 |
| R6 seul | 1213 | 0,866 | 0,518 |
| consensus, R5 au choix | 1091 | 0,878 | 0,567 |
| consensus, R6 au choix | 1213 | 0,866 | 0,518 |
| consensus, R5 et R6 concaténés | 1688 | 0,927 | 0,652 |

## Réserves (analyse, pas fait mesuré)
- Le score est une précision (lettres appariées / lettres déchiffrées) contre un Translat bien plus long que le déchiffrement (164 contre 937 lettres) : c'est pourquoi les témoins montent à 0,49 ; le critère +0,30 tient quand même.
- Référence faible : accord R5/R6 sur D2 = 0,813 en caractères (0,561 en mots) ; le squelette ne contient que les lettres où les deux lecteurs concordent.
- Le Translat de D2 (image 101) est tronqué (il s'arrête en milieu de phrase) ; le texte chiffré mesuré (images 102-103) est donc comparé à une partie seulement.
- D2 : déchiffrement déjà vu avant V2 (aveu du protocole) ; les lecteurs R5/R6 sont aveugles.
- Lecteurs = modèle (grade « modèle ») ; mesure sur une seule dépêche de 164 lettres.
- Déchiffrement D2 : « unverhoffete todt des keisers · die coniunction mit dem Ragotzi und Cosaquen · der polnische gesanter Lessinski · polnische crohne · russen · höchsterwehnt ihr königliche maiestät · die Pohlen selbsten » (graphie normalisée, quelques lettres à code douteux : voir MESURE-D2.out).
