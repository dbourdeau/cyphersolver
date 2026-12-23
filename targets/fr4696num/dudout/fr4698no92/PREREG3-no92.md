# Protocole 3 : no 92 de BnF fr. 4698 (ff. 177r-178r), six clés Nevers
Écrit le 23/12/2026 18:16 CET, AVANT d'ouvrir les images BnF-fr4698-f179-reduit.jpg (SHA-256 494d6a69...) et -f180-reduit.jpg (01eb66e2...).

## Déjà vu (déclaré)
- Ces feuillets ont été copiés à 800 px, et ces copies décodées une fois avec la clé n° 35 (protocole 1) : f. 177, p = 0,658 et 0,815 ; f. 178, aucun score. Les décodages partiels n° 35 ont été affichés. L'essai n° 35 n'est donc pas neuf ; il est recompté dans la correction.
- Aucune autre clé n'a été appliquée à ces feuillets.
- Le message de commande signale des nombres isolés 24, 43, 36, « sans doute des noms ». Dans la clé n° 19 ils valent Nauarra, Papa, Spagna. Je l'ai vu en préparant ce protocole. Ces nombres isolés sont donc EXCLUS du score et ne comptent pas comme preuve.
- La clé n° 19 a servi au f. 120v (no 54, même volume, même destinataire) : hypothèse la plus probable d'avance. La même règle s'applique pourtant à toutes les clés.

## Clés gelées : liste fermée de six, dossier cles-92b/
n19, n35, n20, n37 (BnF fr. 3995, nos transcriptions ; n35 = key.tsv de targets/gonzaga1590), n25 (targets/champagne1590/texts/key25.md, transcription Brackx), n46 (targets/nevers1593/key46.txt), les deux dernières lues dans cyphersolver 88ac0da6.
- La clé numérique de fr. 4696 ff. 54-55 (reconstruite par Lasry) est la même que n19 : pas d'essai de plus.
- Hors liste : clé n° 57 (nombres à trois chiffres et signes), clés à signes, et clés numériques de la liste de Tomokiyo dont nous n'avons pas la table.
- Variantes douteuses : première variante, sauf n19 01 = i et 25 = i (alphabet de la feuille, f. 120v, clé de Lasry), 60 = e (alphabet, Lasry), 29 = h (alphabet ; Lasry a r). y compté comme i, v comme u. Aucune valeur ne change après le gel.
- Valeurs de 1 à 4 lettres minuscules : comptées. Noms et mots plus longs : coupure. Nulles : retirées.

## Copies
Planches agrandies tirées des deux images, rangées hors dépôt, rien n'est supprimé. Deux copistes (sous-agents Opus) séparés, sans clé, ni langue, ni hypothèse, ni accès aux copies antérieures ou au travail de l'autre. Format : une ligne par ligne du manuscrit, clair entre parenthèses, chiffres tels quels, « ? » pour un chiffre illisible, [nn] pour un nombre surligné ou un signe spécial. Copies hachées avant toute mesure ; ni corrigées, ni fusionnées. Seule une erreur de FORMAT peut être réparée par script, déclarée, sans toucher aux chiffres.
Le clair n'est lu qu'après la mesure.

## Mesure (scripts/mesure3b.py, une seule fois)
ff. 177 et 178 ensemble. Une suite = chiffres entre deux passages en clair, au moins 4 chiffres. Groupes de deux ; pour chaque suite, la meilleure des deux phases, pour la vraie clé comme pour les témoins. Score = somme des gains (log) sur le hasard, trigrammes italiens (corpus Gutenberg). Témoins : 2 000 par clé et par copie, où seules les valeurs d'une lettre sont mélangées entre leurs nombres (graine 20261224).
Seuil : 0,05 / 6 = 0,0083 (Bonferroni).

## Décision
- Une clé est montrée si p <= 0,0083 avec CHACUNE des deux copies.
- Une seule clé montrée : c'est la clé du no 92. Plusieurs : non tranché ; l'écart réduit z est donné à titre descriptif. Aucune : « aucune clé montrée ».
- Un échec n'écarte une clé que si sa puissance, recalculée avant la mesure avec les vraies longueurs et le vrai désaccord entre copies, est d'au moins 0,80. Sinon : « non concluant ». Une réussite reste valable quelle que soit la puissance.
- Une réussite montre la clé, pas une lecture. La lecture vient après, et ses mots sont marqués sûrs, probables ou irrésolus.
- L'allusion en clair du f. 177r à deux chiffres (l'un préparé, l'autre reçu du duc) sera relue après la mesure et ne change rien à la règle.

## Puissance prévue (puissance92b.json ; longueurs approchées, 134 chiffres ; les deux copies doivent passer)
Sans erreur : n19 0,945 (f. 120v réel), 0,99 (artificiel) ; autres clés 0,965 à 1,00. À 2 % d'erreur : n19 0,90 et 0,96 ; autres 0,92 à 1,00. À 5 % : n19 0,80 et 0,835 ; autres en cours de calcul au moment du gel.
Limite vue d'avance : une clé fausse passe dans 0 à 10 % des cas quand le texte vient d'une autre clé de la liste (au plus n25 sur un texte n20 : 0,105). D'où la règle « plusieurs = non tranché ».
Essai précédent déclaré : mesure3.py / puissance92.json (deux clés, témoins qui mélangeaient aussi « che », « per »... ; puissance n19 0,32 à 0,63). Abandonné pour ce défaut, avant toute image.
