# AVENANT n° 1 au PREREG-K2 : règle unique pour les petits traits BS et les virgules `|` (page 33, pièce K)

Rédigé par le fil 🔓 sur instruction de ✉️ (21/12/2026), AVANT le gel des lectures et AVANT toute lecture du clair de K. État de ma connaissance au moment de l'écrire : j'ai lu le rapport et les premières lignes du fichier du lecteur A (aucune virgule `|`, 72 codes BS) ; je n'ai PAS lu le fichier du lecteur B (en cours de transcription).

## Contexte
PREREG-K2 prévoyait de retirer mécaniquement les coupures `|` notées par les lecteurs. Le lecteur A n'en a noté aucune : il a codé BS (petit trait oblique sous la ligne) tout ce qui pouvait en être. On ne sait pas, pour l'instant, si les « virgules » visibles sur l'image sont ces BS ou autre chose.

## Règle unique, mécanique, identique pour les deux lecteurs (seule règle qui compte pour le verdict)
1. **Tous les codes BS écrits par un lecteur sont conservés et décodés comme lus (BS = valeur de la clé gelée), rien n'est retiré, déplacé ni réinterprété.**
2. Le jeton `|` seul, s'il apparaît chez un lecteur, est supprimé par la commande `sed` déjà déclarée dans PREREG-K2 (aucune autre modification). Un `|` à l'intérieur d'une variante `{a|b}` n'est pas concerné (traité par l'outil).
3. Pour le reste, les règles de mesure_I.py (sha256 d73c9d45…) restent inchangées : `XX`, `##`, `HP`, `-` = joker ; `(nombre)` ignoré ; `?` retiré ; variante `{a|b}` = première lecture dans la mesure, les deux rapportées à part. Clé gelée key.tsv (sha256 756b750d…) : aucune correction.
4. Le critère reste celui de PREREG-K2 (S ≥ 0,65 ET S ≥ meilleur témoin + 0,30, par lecteur).

## Variantes autorisées uniquement en descriptif (post hoc, sans effet sur le verdict)
Toute autre lecture des BS (par exemple retirer tous les BS, ou seulement ceux suivis d'un groupe de plus de N signes, ou les traiter comme séparateurs) est autorisée comme analyse descriptive, étiquetée « post hoc », calculée APRÈS le verdict de la règle ci-dessus et jamais présentée comme un résultat de la tentative.

## Ordre
Cet avenant est haché (AVENANT-K2-1-REGLE-BS.sha256) avant le gel ; le gel hache lectures brutes, lectures prétraitées et cet avenant avant que quiconque ouvre le clair.
