# PROTOCOLE R9608 (Alonso Sánchez à Charles Quint, Venise, 21 mai 1522 ; RAH Salazar 9/24 ff. 96r-97r)

Écrit le 24/12/2026 02:24:09 CET par un agent Claude, AVANT toute copie et tout décodage machine. Haché aussitôt.

## Ce que l'auteur du protocole avait déjà vu (déclaré)
- L'ouverture publiée par Tomokiyo (2025) : « Estos dias han hovido los de esta republica cartas de costanti… ».
- Les deux ouvertures en vue réduite, et en grand les bandes 96r l. 1-4, 13-16, 19-22, 96v l. 16-20 et 22-25, 97r l. 16-19 (mise en
  page). Quelques mots de 96r et 96v décodés de tête à cette occasion (mensageros, madre, Andrea Griti…). Les valeurs de forme de la
  table B en ont été tirées en partie : B n'est donc PAS indépendante de 96r et 96v.
- **97r : aucun mot de chiffre décodé** ; seule la date en clair a été lue. C'est la page tenue à l'écart.

## Clé
- Codes : key_codes.tsv du dépôt (origin/main 5fcfb5c3f22), sans modification. Aucun code ajouté.
- Table A = signes du dépôt (dec2026/decode_signs2.py), sans modification, valeurs multiples gardées ; correspondance forme -> étiquette
  du dépôt fixée dans outils/tables.py (TO_REPO).
- Table B = la table dessinée de Tomokiyo (tomokiyo/AlonsoSanchez.png, dans le dépôt), relue colonne par colonne, une valeur par forme.
  **Proposition** : elle ne fixe pas le statut.

## Copies
1. Deux copistes (agents neufs, modèle opus), mêmes bandes agrandies 1,5 fois, sans clé, ni dépôt, ni texte, ni l'autre copie.
2. Accord calculé par alignement. Les écarts vont à un troisième agent neuf, sans clé, qui tranche sur l'image. Copie finale gelée
   (SHA-256) avant tout décodage.

## Mesure (une seule)
outils/mesure.py sur **97r entière**, table A puis table B, 400 témoins, graine 20261224.
PASS si au moins 300 caractères ET S > max des 400 témoins ET z >= 5. Échanges de valeur de B : annoncés dans SWAP, « confirmé » si
delta S > 0 et au moins 3 occurrences sur 97r. Pas de seconde mesure, pas de nouvelle copie de 97r après.

## Sens
Deux lecteurs (agents neufs, opus), chacun à l'aveugle de l'autre, reçoivent les décodages bruts A et B, pas l'image ni les lectures
d'autres lettres. Un mot jugé étrange porte [?]. Lecteur 1 = texte ; lecteur 2 = contrôle.

## Compte strict (règle du dépôt : seuls les mots sûrs)
Un mot chiffré est SÛR si : (a) la clé l'épelle exactement, sans signe à plusieurs valeurs ni code « ? » (outils/etiquette.py) ; (b) les
deux lecteurs lisent le même mot ; (c) aucun des deux ne le marque [?]. Tout le reste est trou (probable, corrigé, restitué, code sans valeur).
Comptes donnés avec et sans noms propres. Mots en clair hors compte.

## Statut (sur le compte A, noms compris)
- >= 95 % de mots sûrs : « lue » ; 60 % ou plus, phrases suivies et mesure A PASS : « lue en partie » ; sinon « décodée, pas lue ».
- La suite par lots de quatre fiches n'est engagée que si le compte A atteint 60 %.
- Le compte B est donné à côté, comme proposition, quel que soit son niveau.

Crédits : S. Tomokiyo (clé), G. A. Bergenroth (calendrier), minimumnz (valeurs de codes, r9610), D. Bourdeau (dossier). Pas de « nouveau chiffre ».
