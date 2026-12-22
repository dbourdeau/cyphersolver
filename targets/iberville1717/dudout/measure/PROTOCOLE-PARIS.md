# Protocole Paris → Iberville — clé du canal « Roi / Conseil des Affaires étrangères → d'Iberville, Londres, 1717 » (BL Add MS 61574)
Figé le 22/12/2026 par 🔓, AVANT tout tirage de portion tenue à l'écart et avant toute table. Distinct de la table de Châteauneuf (table3/), qui n'est utilisée qu'en comparaison informative, après gel de la table de Paris, sans fusion.

## 1. Données (fait)
- R8071 : copie d'une lettre du Roi (Louis XV, contreseing Pecquet?) à Iberville, Paris 9 avril 1717 (17 p. de lettre chiffrée + docket). R8072 : copie d'une lettre du Roi à Iberville, Paris 23 avril 1717 (même contreseing, 18 p. + docket ; le HANDOFF disait « 23 août » à tort). R8073 : lettre du Roi à Iberville, Paris 23 avril 1717 (autre lettre, même date), lue le 17/12 dans lot1/R8073.txt avec la réserve « clair étalé, attribution à un rang près ». Les trois : une même chancellerie, un même destinataire, un même mois ; on les prend ensemble comme canal « Paris → Iberville ».
- Transcriptions : paris/R8071.txt, paris/R8072.txt (22/12/2026, lecteurs Sonnet, recadrages pleine résolution, non modifiées) et lot1/R8073.txt. Format : `#GLOSE P<n> L<l> : clair de la ligne` puis `P<n> L<l> | nombres`. Aucun appariement mot/nombre. Hachées dans SHA256.txt avant le tirage.
- Nombres NULS (R8072 P18, note en anglais « These Cyphers stand for Nothing ») : 1 145 656 859 596 337 443 398 955 577 856 149 : exclus de la table et de la mesure.

## 2. Lignes retenues, portion tenue à l'écart
- Normalisation d'un mot : minuscules, accents retirés, ponctuation retirée, l'apostrophe sépare ; commentaires entre parenthèses et mots biffés entre crochets supprimés ; pour R8073 : mots de la colonne clair concaténés dans l'ordre de la ligne, sans appariement positionnel.
- Une ligne est retenue si elle a ≥ 3 nombres sans `?`, `!`, `??` (3 chiffres au plus) et une glose non vide.
- Tirage : 20 % des lignes retenues (arrondi supérieur) pour les trois fiches ensemble, par `random.Random(22122026).sample` sur la liste triée des identifiants `R80xx-P<n>-L<l>` (script prep_paris.py). Liste écrite (HELDOUT-PARIS.txt) et hachée AVANT la construction. Ces lignes ne servent ni à compter, ni à choisir un mot, ni comme voisines dans la fenêtre d'une ligne d'entraînement.

## 3. Fenêtre de clair
W(ligne) = mots de la glose de la ligne + de la ligne précédente + de la suivante de la même page (le clair déborde sur les lignes voisines ; les pages ne sont pas dans l'ordre des feuillets, on ne franchit donc jamais une page).

## 4. Construction (lignes d'entraînement seulement, build_paris.py)
Pour une valeur v : n_v = nombre de lignes d'entraînement contenant v (une ligne compte une fois) ; retenue si n_v ≥ 3. Pour chaque mot w : k = lignes dont W contient w ; accord = k/n_v ; base b_w = part des lignes d'entraînement dont W contient w ; p = P(Binomiale(n_v, b_w) ≥ k). Candidat : accord ≥ 0,80 ET p ≤ 0,001 ; plus petit p, puis ordre alphabétique. Provenance de chaque entrée (lignes d'accord) écrite dans table-paris.tsv. « Sûre » : n_v ≥ 5 et accord ≥ 0,90 ; « probable » : les autres entrées de la table.

## 5. Mesure (une seule, measure_paris.py)
Pour chaque ligne tenue à l'écart et chaque nombre propre dont la valeur est dans la table : prédiction = mot de la table ; juste si ce mot ∈ W(ligne). n_éval = nombre de prédictions ; justesse = justes / n_éval. 2 000 tables témoins (mots permutés entre les mêmes valeurs, random.Random(1..2000)) ; les 200 premières servent au critère.
- **Critère fixé (règle complète)** : n_éval ≥ 30 ET justesse ≥ 0,85 ET justesse ≥ (meilleur des 200 témoins) + 0,30. Sinon ÉCHEC (ou non concluant), rapporté tel quel.
- **Règle allégée (textes courts)** : si n_éval < 30 : seulement « clés mélangées ≥ 2 000 : aucune ≥ observé », verdict « décodé, non lu », aucune lecture annoncée.
- Pas de seconde mesure, pas de modification du critère, portion mesurée = grillée.

## 6. Limites dites d'avance
« Mot dans la fenêtre » est laxiste (mots grammaticaux) ; une justesse élevée ne dit pas que chaque nombre vaut un mot entier ni que la table lit une dépêche. La clé est celle d'un canal à clair d'étalement imprécis (≈ 0,6-1 mot par nombre, décalages de 1 à 3 rangs). Trois lettres du Roi, deux mois : une seule main de chancellerie, aucun test sur une autre date (Huxelles, U1590/O118) ; la clé du Roi peut changer entre avril et d'autres mois. Transcription par un modèle (grade « modèle ») ; P10 de R8071 (photo floue) quasi perdue. Une lecture par le sens ne serait envisagée qu'après un succès ET sur une dépêche de ce canal, jamais sur cette portion.
