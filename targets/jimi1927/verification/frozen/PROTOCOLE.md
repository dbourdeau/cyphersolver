# PROTOCOLE : 118-010100-0048-047 (何鍵 à 唐生智, notice 06/09/1927)
Écrit et haché le 31/12/2026, avant toute transcription et tout calcul.

## Déjà vu par le rédacteur (déclaré)
Les quatre pages ont été ouvertes pour le repérage et le recadrage. J'ai remarqué, à l'oeil, une dizaine de paires (富 8392, 師 8520, 軍 3542, 一 9112, 不 9119, 令 9211, 以 9214, 九 9187...) qui se répètent d'une page à l'autre, une adresse en code public, un nom de code qui semble être 集密, et l'idée que les groupes en 91-95 sont le début du code public. Le partage en moitiés était dans la demande ; il n'a pas été choisi sur ces paires. Mais l'issue de la mesure 1 est donc attendue, elle n'est pas une surprise.
Je connais aussi les règles des codes voisins (革密, 平密, 戰密, 相密, 新革密, 惟密).

## Transcription
- Position = page, colonne double (de droite à gauche), ligne de la grille (1 à 20).
- Moitié 1 = pages 1 et 2 ; moitié 2 = pages 3 et 4.
- Deux copies, A et B ; chacune faite par DEUX agents distincts, un par moitié : aucun lecteur ne voit les deux moitiés. Gel SHA-256 des copies d'une moitié avant leur comparaison.
- Tiers lecteur (un par moitié) : reçoit la liste des positions à trancher SANS les valeurs lues. Valeur retenue si deux lectures sur trois sont identiques ; sinon « non réglé ». Groupe et caractère tranchés séparément.
- Un chiffre illisible s'écrit « ? ». Un groupe avec « ? » n'entre dans aucune mesure.
- Formes du même caractère réunies : table VARIANTES dans scripts/commun.py, écrite avant lecture.

## Corps
Après le nom de code (dernier groupe public de l'adresse, 1378 密) jusqu'au dernier groupe avant la signature. Les groupes de la signature égaux au numéro public du caractère sont exclus : la signature est la suite finale continue de tels groupes. Adresse et signature : comptées à part.

## Mesure 1 (principale, une seule fois)
Table = groupe -> caractère majoritaire de la moitié 1 (égalité : groupe écarté et compté). Sur les positions réglées du corps de la moitié 2 dont le groupe est dans la table : accord = caractère identique.
RÉUSSI si accord >= 0,85 ET accord >= meilleur de 200 tables mélangées (caractères permutés entre les groupes de la table, graine 3112) + 0,30. Moins de 30 positions couvertes : non concluant. La couverture est donnée avec l'accord.
Portée : dit que groupe et caractère se correspondent de façon stable. Ne dit rien des groupes jamais vus.

## Mesure 2 (secondaire, une seule fois, même exécution)
Les deux derniers chiffres suivent-ils le numéro public ? Famille fermée : m = N ou N-1 ; p = m div 100, t = dizaines, u = unités ; chiffre 3 et chiffre 4 = tables libres de (t, u) ou de (u, t) ; chiffres 1-2 ensemble = table libre de p. Choix par un-laissé-de-côté sur les paires distinctes de la moitié 1 seule (groupes entiers justes, puis chiffres 3-4 justes ; égalité : premier de la liste). Tables = majorité (égalité : la plus petite valeur).
Contrôle : paires distinctes réglées de la moitié 2 dont le CARACTÈRE n'apparaît pas dans la moitié 1 et a un numéro public (tw, à défaut cn).
RÉUSSI si les chiffres 3 et 4 sont justes ensemble pour >= 0,85 des paires ET >= meilleur de 200 témoins + 0,30 (numéros publics permutés entre les paires du contrôle, tables inchangées, graine 3112). Case non vue : faux. Moins de 30 paires : non concluant. Groupes entiers : donnés sans seuil (dépend des pages vues).

## Règle explicite (facultative)
Si une formule complète se voit sur la moitié 1, elle est écrite dans ADDENDUM-1.md et hachée AVANT que la moitié 2 soit comparée ou regardée. Mesure 3 : groupes entiers sur le même contrôle que la mesure 2, mêmes seuils, mêmes témoins, une fois.

## Descriptif, sans seuil
Groupes distincts, répétitions, conflits (un groupe à deux caractères, un caractère à deux groupes) ; accord des règles voisines avec les paires ; adresse et signature contre le code public.

Aucune modification après hachage ; tout écart est dit dans le rapport. Lectures de modèles Claude, aucune relecture humaine.
