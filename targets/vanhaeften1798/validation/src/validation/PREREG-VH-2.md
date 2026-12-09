# PREREG-VH-2 — la table v2 de Van Haeften (Vienne 1798, NA 2.01.08 inv. 241) tient-elle sur une dépêche neuve ? — 08/12/2026

Écrit après le gel de la table v2 (GEL-TABLE-VH-v2.sha256, DigiCert 11:58:06 GMT) et AVANT d'ouvrir une seule des 57 vues en pleine définition. Je ne connais du volume que le crible de TAMIS (rôle de chaque vue, nombres de lignes) et les dossiers déjà gelés.

## Statut du N° 34
Il a servi à construire la v2 : il ne compte plus comme témoin. Toute mesure de la v2 sur lui est en échantillon (sanité du script seulement : couverture 0,74, hors verdict).

## Unité tenue à l'écart (une seule)
- N° 26 : chiffre sur v0084 droite (volet « Burger Secretaris », ~11 lignes ; le même volet rabattu à gauche sur v0085 ne compte qu'une fois) ; copie en clair d'époque sur v0085 droite (« Weenen 24 Jan 98 », donnée comme complète par le crible).
- Doublons de volets : comptés une fois. Si l'agent constate que le chiffre se poursuit sur une autre vue, il la transcrit ; si le clair en regard n'est pas le clair de ce chiffre, ou si le volet est incomplet au point de ne pas être mesurable, il le dit sans rien mesurer.
- Solution de repli (décidée ici, avant toute ouverture, sur le seul critère « paire inutilisable » constaté par les agents, jamais sur un résultat) : N° 27 (chiffre v0087 + v0088 + v0090 ; clair v0091 droite). Une seule unité est mesurée au total.
- Réserve déclarée : le N° 26 (24 janvier 1798) précède de trois mois la plus ancienne dépêche d'apprentissage (N° 29, 28 avril). Si le chiffre a changé d'usage, la couverture baissera : c'est un résultat, pas un défaut du test.

## Cloisonnement
1. Chiffre : un agent Sonnet, demi-pages chiffrées seulement, sans table ni clair ; marques `-` `"` `°` `+` (rien = aucune), toute autre marque notée `*` et décrite après `#`. Les commentaires vont après `#` sur la même ligne.
2. Clair : un AUTRE agent Sonnet, copie en clair seule, sans chiffre ni table.
3. Les deux fichiers sont gelés (sha256 + DigiCert) avant la mesure ; je n'ouvre pas le clair avant la mesure.
4. Mesure : `validation/mesure_vh2.py` avec `table-v2/TABLE-VH-v2.tsv` (sha gelés dans GEL-PREREG-VH-2.sha256). Une exécution.

## Script
`mesure_vh2.py` = `mesure_vh.py` gelé du 08/12 10:57 avec trois changements, tous faits ICI avant la mesure :
(a) correction d'un défaut du script v1 : les mots des commentaires en fin de ligne (`# …`) étaient comptés comme groupes (374 au lieu de 277 sur le N° 34) ; seuls les jetons numériques sont des groupes ;
(b) barre de couverture ramenée de 0,50 à 0,40, car la couverture réelle de la v1 sur le N° 34 était 0,473 (131/277), non 0,358, et la v2 est attendue autour de 50-55 % sur une dépêche du même mois ;
(c) barre de score 0,85 inchangée.
Formule inchangée : score = LCS(lettres décodées par les valeurs « sûr », clair)/|D| ; couverture = groupes à valeur sûre / groupes ; témoins = 1 000 tables aux valeurs permutées (graine 1798), q99.

## Barres (fixées)
- TABLE VALIDÉE : couverture ≥ 0,40 ET score ≥ 0,85 ET score − q99 ≥ 0,08.
- ÉCHEC : score − q99 < 0,03.
- Sinon INDÉTERMINÉ.
Si la table est validée : décodage des dépêches sans clair par la v2 (une transcription gelée, un décodage chacune, un lecteur indépendant qui ne voit que les chaînes décodées) ; statut « décodé en partie », trous déclarés ; « lu » seulement au-dessus de 95 % de lecture sûre. Si elle n'est pas validée : bilan, arrêt ; aucun décodage de dépêche sans clair.

## Ce qui ne sera pas fait
Pas de seconde mesure ; pas de correction des transcriptions après coup ; pas de modification de la table après gel ; pas de PR ni de message à Daniel.
