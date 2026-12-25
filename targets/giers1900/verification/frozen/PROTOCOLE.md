# Protocole : Pékin 1900, chiffre de lettres russe (Giers aux amiraux de Takou)
Écrit le 24/12/2026, avant tout calcul de ce dossier. Source : transcriptions de George Lasry (ww1ciphers.com, PAAA RZ 201/18497, im. 627, 650, 669, 675, 684), lues en local ; aucune nouvelle requête au site. Images non vues.

## Déjà connu avant ce protocole
- [GL] Quatre alphabets mêlés en rotation ; la clé repart après chaque mot en clair ; les répétitions sont à des distances multiples de 4 ; pas d'alphabets normaux décalés.
- [Classement du 24/12] IC 0,044 -> 0,050-0,061 à la période 4.
- Antériorité : aucune solution trouvée (dépôt cyphersolver 6c195f5, PR, web ; DECODE seulement par moteur de recherche, base non consultée directement).

## Corpus et partie tenue à l'écart
- Cinq messages, segments séparés par les mots en clair, clé remise à zéro au début de chaque segment.
- TENU À L'ÉCART : les 120 dernières lettres de l'image 650 (lettres 139 à 258). Le programme de recherche ne les reçoit pas. Elles ne servent ni au choix de la clé ni à l'arrêt.

## Hypothèses sur le clair
- H1 : russe translittéré en lettres latines (26 lettres, comme les mots en clair des formulaires).
- H2 : russe cyrillique réduit à 26 signes au plus (sans ъ final, i=и, ѣ=е, etc.), rendu par des lettres latines.
- H3 : français.

## Méthodes prévues, dans l'ordre
1. Statistiques par alphabet (effectifs, IC), test d'une relation entre les quatre alphabets (même alphabet mêlé décalé).
2. Recuit simulé sur quatre permutations indépendantes, score de n-grammes (tétra à hexagrammes) appris sur des textes russes. Témoin positif d'abord : texte russe connu, chiffré avec quatre alphabets au hasard, mêmes longueurs, mêmes segments.
3. Selon 1 : version à alphabets liés ; mots probables (адмиралъ, десантъ, Тяньцзинь, посланники, etc.) seulement pour corriger une solution déjà amorcée.
4. Correction à la main de la clé sur la partie de travail seule, chaque changement noté.

## Témoins négatifs
- Même programme sur des textes mélangés (lettres permutées à l'intérieur de chaque alphabet) : au moins 5 mélanges, même effort.
- Partie tenue à l'écart : 200 clés mélangées et 200 textes mélangés, même score.

## Réussite
Tout est exigé :
a. score de la solution supérieur à tous les témoins mélangés, et même solution depuis plusieurs départs indépendants ;
b. clé gelée par SHA-256, puis UNE seule mesure sur la partie tenue à l'écart : score au-dessus des 200 + 200 témoins, et texte russe cohérent ;
c. second lecteur aveugle (sous-agent) qui reçoit la sortie brute, sans ma lecture, mêlée à une sortie témoin.
États : >= 95 % des mots sûrs + probables = « read » ; >= 60 % = « read in part » ; en dessous = « decoded, not read » si a et b tiennent, sinon « not read ».

## Arrêt
5 messages au plus, 90 minutes de travail, environ 300 000 tokens. Calcul local. Arrêt si le score n'avance plus après les méthodes 1 à 4, même sans résultat. Un texte plausible seulement par endroits n'est pas une lecture.

## Suite
Rien n'est publié. Une solution, même partielle, va d'abord à George Lasry, par le fil mails, après décision de Brice.
