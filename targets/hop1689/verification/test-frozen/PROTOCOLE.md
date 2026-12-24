# hop1689 : protocole, écrit le 2026-12-24 00:57 CET
NA 1.01.02 inv. 4033, résolution secrète des États-Généraux du 11/04/1689 pour Hop (Vienne).

## Ce qui est connu à cette heure
- Vues chiffrées 0179-0184 ouvertes par l'agent principal en petit format. Aucune des vues 0160-0173 (clair probable) n'a été ouverte par lui, et il ne sait pas si elles portent le même texte.
- Aucune clé à signature semblable (préfixes a, b, c, d, f suivis de nombres) trouvée dans le dépôt (origin/main 215289bd5ec) ni dans nos dossiers.
- Aucun score n'est connu.

## Portion tenue à l'écart
- Annexe D entière : vue 0184, page de droite, de la ligne 1 à la dernière ligne. Choix fait sur la page et les lignes seulement.
- Apprentissage : corps (0179 D, 0180 G et D), annexes A (0181 D, 0182 G), B (0182 D) et C (0183 D). Si une annexe continue sur la page suivante, elle reste dans l'apprentissage.

## Copies
- Chiffre : deux copies aveugles par deux sous-agents (images pleine taille, sans clair ni but lexical). Désaccords tranchés à l'image par l'agent principal AVANT l'ouverture du clair ; copie gelée (SHA-256).
- Clair : deux copies par deux autres sous-agents qui n'ont pas vu le chiffre. Ils ne rendent que des empreintes, le nombre de lignes et la présence ou non d'une pièce du 11/04/1689 avec annexes. L'annexe D est écrite dans un fichier à part, non ouvert par l'agent principal avant le gel de la clé.

## Clé
- Tirée des seules paires d'apprentissage. Une entrée = code -> suite de lettres. Gelée (SHA-256) avant l'ouverture du clair de D.
- Aucune valeur déduite de D n'entre dans la clé mesurée.

## Mesure (une seule fois)
- Normalisation des deux côtés : minuscules, lettres seules, j et y -> i, v -> u, ij -> i, abréviations développées dans le clair avant l'ouverture de D selon une liste gelée avec la clé.
- Alignement monotone par programmation dynamique : chaque groupe de D reçoit un segment du clair de D, tous les segments mis bout à bout couvrent le clair. Un groupe connu compte 1 si son segment est égal à sa valeur, 0 sinon. Longueur permise pour un groupe non égal : 0-2 lettres (nombres 1-99), 0-8 (100-235 sans préfixe), 0-22 (codes de mots).
- Accord = groupes connus égaux / groupes connus. Couverture rapportée à part.
- Témoins : 1 000 clés mélangées (valeurs permutées entre codes de la même classe), graine 1689.
- Réussi si accord >= 0,85 ET accord >= meilleur témoin + 0,30. Sinon : test échoué, dit tel quel.
- Si le clair de D n'existe pas ou diffère : pas de mesure sur D ; clé « proposed, not validated ».

## Si le clair des vues 0160-0173 ne correspond pas
- Clés fixées essayées : hop1687, hop1692, heemskerck1675, heemskerck1676, heemskerck1694, vandermeer1710, rumpf1675, wolfsen1673, wijngaerden1673. Sinon « not read ».

## Statut prévu
- « Already known in clear » : la publication porte sur la clé.
