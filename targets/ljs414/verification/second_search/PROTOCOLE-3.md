# Protocole 3, LJS 414 : groupes hors n283-292 (figé le 24/12/2026, avant ouverture de toute nouvelle vue)

## Ce qui est déjà connu
- Une IA a lu toutes les vues à 400 px (TAMIS v16) et dressé un inventaire (traces/414_inventaire.tsv), lu par l'auteur de ce protocole. Il ne signale aucun groupe de chiffres souligné hors de n283-292.
- n304 et n312 ont été vues en plein format par un autre fil (signes, talismans).
- L'auteur n'a ouvert aucune image du volume avant ce gel. Il connaît la clé, les huit groupes et les lectures proposées.
- Les groupes n283-292, dont 83215 et 696, ne sont ni réessayés ni comptés.

## Hypothèses figées
Clé H1 : valeur abjad, zéros supprimés, droite à gauche.
1 ا ی ق غ | 2 ب ک ر | 3 ج ل ش | 4 د م ت | 5 ه ن ث | 6 و س خ | 7 ز ع ذ | 8 ح ف ض | 9 ط ص ظ
پ=ب چ=ج ژ=ز گ=ک آ=ا ة=ه ى=ی ; ء et espaces ignorés.
Hampes H2 : la hampe traverse le trait si et seulement si la lettre vaut une centaine ou mille (ق ر ش ت ث خ ذ ض ظ غ). Les chiffres 5 et 8 sont sans information. Marque « ? » = sans information.

## Lexique
lexique-2.txt = premier lexique + ajouts écrits de mémoire avant ouverture (dont اشخار et قلیاب). Chaque entrée, avec et sans ال. Aucun ajout ensuite ; un mot trouvé hors lexique est « après coup » et ne compte pas.

## Recherche des groupes
- Toutes les vues sauf n283-292, par paires (deux vues par image, environ 1000 px de large chacune), noms neutres, réparties entre lecteurs qui ne connaissent ni la clé, ni l'hypothèse, ni les groupes connus.
- Témoins de sensibilité : n284, n285, n288 et n292 glissées sous noms neutres. On rapporte combien sont retrouvées. Moins de 3 sur 4 : la recherche est dite peu sensible.
- Groupe admissible : au moins 2 chiffres, souligné ou surligné, à la place d'un mot dans une phrase ou en marge en regard d'une phrase. Exclus : dates, folios, réclames, tables, carrés, jetons de calcul, degrés, quantités et poids, sommes abjad, renvois, nombres expliqués par le texte.
- Tri admissible / exclu fait en plein format par un second lecteur aveugle, sans la clé, avant tout calcul. Cas indécis : exclus de l'essai, listés à part.
- Copie des chiffres : deux lecteurs aveugles en plein format, gel SHA-256. Désaccord : le groupe compte avec la copie A seulement si B l'avait donnée comme variante ; sinon il sort de l'essai.
- Hampes : lecteur aveugle distinct (« o », « n », « ? » par chiffre).

## Mesure, une seule fois (mesure.py)
Groupes d'au moins 3 chiffres, groupes identiques comptés une fois.
- E1 (clé) : S = somme des longueurs des groupes ayant un mot exact du lexique. Témoins : 10 000 clés mélangées (28 valeurs permutées), p1 ; et 10 000 mélanges de l'ordre des chiffres dans chaque groupe, p2. Réussite : p1 < 0,01 ET p2 < 0,05.
- E2 (hampes) : parmi les groupes ayant un mot exact, nombre dont un mot au moins respecte aussi les marques. Témoins : 10 000 permutations des marques entre les chiffres 1, 2, 3, 4, 6, 7, 9 de tous ces groupes. Réussite : p < 0,01.
- Moins de 3 groupes admissibles distincts d'au moins 3 chiffres : aucun verdict ; on rapporte les relevés, « trop peu ».
- Aucun groupe : on le dit et on arrête, sans mesure.
- Un échec est rapporté tel quel. Une réussite reste sous réserve d'un lecteur de persan.

Lecteurs : modèles d'IA. Aucun persanisant.
