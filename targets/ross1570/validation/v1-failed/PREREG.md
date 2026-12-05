# PREREG — validation de la clé, BL Cotton Caligula C III f. 474 (Ross → Norfolk)
Figé AVANT la mesure ; mesure UNIQUE ; seuils jamais assouplis. 2026-12-04.

## Objet
KEY.json : substitution simple (lettres → signes ; homophonies/ambiguïtés c=c/t, p=u/w, 7=y/i), nuls B et g, nomenclateur Y=the, Z=to ; autres signes rares/capitales (W D V K P O T F 5 J l S h R M N %) = codes non résolus, traités comme coupures et exclus du dénominateur. Clé apprise sur L01–L12 seulement (PARTITION.md).

## Échantillon H
L13–L23 de consensus.json (accord passes A et B selon REGLE-ARBITRAGE.md, haché fda98880…). Signes en litige ‹A|B› = coupures, exclus.

## Mesure (measure.py, paramètres figés : TOPN=5000, MINL=3, avec LEXIQUE-APPRENTISSAGE.txt)
M = part des caractères décodés de H couverts par une segmentation optimale en mots du lexique L
(L = 5 000 formes les plus fréquentes de Digges, The Compleat Ambassador 1655 [lettres anglaises 1570-73], longueur ≥ 3, normalisées v→u, j→i, y→i, ±e final ; + liste fermée de 24 mots de 1-2 lettres ; + LEXIQUE-APPRENTISSAGE.txt).
Témoins : 200 clés obtenues en permutant les valeurs-lettres de KEY.json entre signes-lettres (graine 20261204), même décodeur, même lexique.
VALIDÉE si et seulement si M ≥ 0,85 ET M ≥ max(témoins) + 0,30. Sinon NON VALIDÉE, sans nouvelle mesure.
Commande : /usr/bin/python3 -I measure.py <dossier> 13-23 KEY.json 200 20261204

Calibration faite sur l'apprentissage SEULEMENT (L01–L12, 30 témoins, sans lexique d'apprentissage) : M=0,874, max témoins 0,529.

## Règle de lecture (séparée)
Règle de Daniel : seuls les mots SÛRS comptent ; 95 % sur ≥ 300 caractères. Notation sûr / {probable} / [restitué] / ‹irrésolu›. Compte dans LECTURE.md.
