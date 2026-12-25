# Protocole 7 : vieregg1778, vues 26 et 27 de Gesandtschaft Wien 714 (test tenu a l'ecart)
Ecrit le 24/12/2026 13:31:02 CET, avant que l'agent present ou un copiste ouvre ces vues. Aucun score connu.

**Deja vu.** Le fil de recherche a vu ces vues au criblage du volume, le 24/12/2026 ; c'est lui qui les donne pour une lettre de Vieregg a Ritter de janvier 1778, en nombres, avec des mots d'epoque entre les lignes. Il n'a transmis ni nombre ni mot au coordinateur. La cle vient tout entiere du volume 713 : aucune de ses valeurs ne vient de ces pages. Le coordinateur connait la cle ; il n'ouvre pas les vues avant la mesure et ne tranche aucun desaccord.

## Gel
cle-117.tsv (key.tsv du commit 3488cea9, 117 valeurs : 94 A, 19 B, 4 C), **c'est elle qui decide**, choisie d'avance parce que la plus recente. cle-avant-erratum.tsv (110 valeurs, = suite-118/cle-publiee.tsv) : mesuree a cote, sans pouvoir de decision, dans la meme execution. outils/mesure.py, essaye seulement sur un exemple invente. consignes/.

## 1. Decoupe et copies
1. Un agent decoupe les lignes a nombres, une image par ligne : serie « lignes », mots entre les lignes masques ; serie « gloses », non masquee. Il ne rend aucun mot.
2. Deux agents, l'un sans l'autre, copient la serie « lignes » seule : nombres et mots en clair de la ligne. Un troisieme, aveugle a la cle, tranche les lignes en desaccord sur la meme serie ; sinon « ? ».
3. Deux autres agents copient la serie « gloses » : les mots au-dessus, chacun apres le groupe qu'il couvre. Un troisieme tranche ; sinon « ? ». Les nombres de cette copie servent seulement a placer les mots.
Aucun ne recoit la cle ni le but. Les copies sont hachees avant la mesure.

## 2. Est-ce le meme code ? Sur la copie des nombres seule, avant de lire les gloses
Oui si aucun nombre ne depasse 1400 et si la part des nombres copies (en places) qui ont une entree dans la cle est de 0,20 ou plus, avec p < 0,001 contre le hasard (117 sur 1335, loi binomiale). Sinon : autre code ou doute, pas de mesure, et on le dit.

## 3. Mesure, une seule
Places des valeurs A et B sous un mot d'epoque. Une suite de groupes va d'un mot en clair au suivant ; les mots d'epoque y gardent leur ordre ; chaque groupe prend 0 a 4 mots, partages entre ses nombres au meilleur placement (memes regles que suite-074). Accord : la valeur est exactement le morceau qui lui revient ; accents, casse et ponctuation ignores ; d' = de. Une variante d'orthographe compte comme un desaccord ; on la signale a cote. Groupe sans mot au-dessus, ou mot illisible : hors compte.
**Reussite : au moins 25 places, 0,85 ou plus, et 0,30 au-dessus du meilleur de 5000 cles aux valeurs melangees** (memes regles, graine 20261224). De 10 a 24 places : score donne, « trop peu pour valider ». Moins de 10 : « trop court ».
A cote, sans critere : par grade ; C compris ; nombres distincts ; sans les noms (lettre et nombre) ; l'autre cle.

## 4. Comptes en mots
Mots chiffres de la piece reposant sur des valeurs A seules, puis A et B : noms comptes comme trous s'ils n'ont pas de valeur, et hors compte. Faits avec la cle d'avant la lecture.

## 5. Ce qu'on dira
Reussite : cle « checked on pages kept out », valeurs A et B ; les lettres sans clair restent « decoded, not read » (95 % de mots surs et un second lecteur aveugle seraient exiges). Echec : « test failed » en tete. La piece elle-meme, si les mots d'epoque la couvrent, est « already known in clear », jamais une lecture nouvelle.

## 6. Ensuite seulement
Lecture de la piece et erratum de la cle, dates et marques « apres le test ». Une valeur sous un mot d'epoque : A si le decoupage est sur, B sinon.

**Limites.** Empreintes locales : le gel n'a pas quitte la machine avant la mesure. Decoupeur, copistes et arbitres sont des agents Claude. Le decoupeur voit les gloses.
