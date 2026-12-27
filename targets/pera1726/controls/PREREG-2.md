# Protocole : 166PO/A/130, médias 45 (15 juillet 1726) et 110-112 (24 janvier 1727)

Écrit et haché le 26/12/2026, avant tout calcul et avant la copie chiffre à chiffre au grossissement fort.

## Déjà vu (à dire dans tout compte rendu)
- Les quatre captures v122 (m045, m110, m111, m112) en vue d'ensemble agrandie, et la clé publiée de `pera1726` (origin/main e18c193b, key.tsv, 168 valeurs : 151 par gloses de 1725, 17 par contexte).
- À l'oeil, en regardant m045 : 452 105 180 32 298 48 229 = des Moscovites. À l'oeil sur m110 : 454 412 30 48 200 170 383 130 267 531 = Le Docteur Fonseca. L'hypothèse « même chiffre » n'est donc PAS aveugle ; la clé testée, elle, était publiée avant que ces pages soient ouvertes par nous.

## Mesure 1 (la clé de 1725 vaut-elle pour les paires de janvier 1727 ?)
- Portion tenue à l'écart : toutes les paires interlignées des médias 110-112. Aucune n'a servi à la clé.
- Clé testée : les 151 valeurs « gloss » de key.tsv, telles que publiées. Les 17 valeurs de contexte sont comptées à part (nombre confirmé / infirmé / non vu), sans seuil.
- Découpage des mots en groupes : fait par nous. Pour limiter le biais, la mesure 1 se fait par suite : clair de la suite entière contre valeurs prédites, sur les seules suites dont tous les groupes sont dans la clé (1a), et par groupe aligné et couvert (1b, décisive comme dans pera1726).
- Accord en caractères (1 - distance d'édition / longueur la plus grande ; minuscules, sans accents, u=v, i=j=y). Témoins : 200 clés permutées (graine 1727).
- Réussi si 1b >= 0,85 ET >= meilleur témoin + 0,30.

## Mesure 2 (média 45, même chiffre ?)
- Clé : les 151 valeurs « gloss » plus les valeurs nouvelles tirées des paires de 1727 (gelée avant la mesure).
- Score de trigrammes de lettres et témoins comme mesure 2 de pera1726 (script mesure.py, même corpus), 5 000 permutations, graine 1727. Même chiffre si p <= 0,001. Le texte est court (~55 groupes) : un échec est possible même si le chiffre est le même ; il sera dit et le seuil ne changera pas.

## Lecture
- Sûr : tous les groupes du mot donnés par une glose d'époque, sens suivi.
- Probable {x} : au moins un groupe déduit du contexte et qui tient à au moins deux endroits indépendants (toutes pièces confondues).
- Restitué [x] : déduit une seule fois. Irrésolu : <n>.
- Lecture « partielle » sous 95 % de mots sûrs + probables.
- La barre portée sous certains nombres (note en marge de m045) : toute règle proposée est une hypothèse, avec la liste de tous les cas pour et contre.
- Aucun push permis dans cette tâche : le manifeste ne quitte pas la machine (écart à la convention du dépôt, à dire).
