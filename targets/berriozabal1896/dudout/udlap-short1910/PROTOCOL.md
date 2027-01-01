# Protocole udlap-courts (2445, 2822, 1838), écrit et haché avant la mesure, après la copie et après le calcul de pouvoir

**Ce que je sais déjà.** Le brief donnait une lecture des groupes de 2445 et de 1838 et les trois notices ; je les ai mises en regard à la main avant
d'écrire ce protocole. Je m'attends donc à : table de 1896 non applicable, trois tables différentes, structure 3x10 plausible. Ce n'est pas un test à
l'aveugle. Seules les copies le sont (copistes et arbitre sans clé, sans notice, sans groupes du brief), et encore : les lettres au crayon de 2822 et
1838 étaient sous leurs yeux. Je n'avais pas ouvert les valeurs des tables de 1910 de main au-delà de leurs premières lignes et du tableau de trevino1910.

1. Copies : deux copistes, un arbitre, hachés (GEL-HASH.txt). Sur 66 groupes, 20 restent douteux. Aucun groupe n'est corrigé d'après le sens.
2. Clair : partie chiffrée de la notice UDLAP, une case par lettre, « ch » en une case (le crayon de 2822 l'écrit ainsi). Longueurs égales :
   15/15, 33/33, 18/18 ; donc comparaison place à place, sans alignement réglable. Sur 2822, le « y » de « bien y » est compté dans le chiffré.
3. Tables : la clé de berriozabal1896 ; la même plus les valeurs de 1910 des PR #5656, #5666, #5667 (« 1896+1910 ») ; et chacune des 15 tables
   nombre -> lettre de 1910 présentes sur main (a89f4874). Rien d'ajouté, rien de réglé.
4. Mesure 1 : S = groupes en accord / groupes ayant une valeur dans la table. Témoins : 200 tables aux valeurs mélangées (graine 19101231).
   Critère : S >= 0,85 et S >= meilleur témoin + 0,30.
5. **Pouvoir (POWER.txt, calculé avant).** Groupes évaluables pour 1896 / 1896+1910 : 2445 : 5 / 6 ; 2822 : 13 / 17 ; 1838 : 3 / 6.
   Le critère n'est appliqué qu'à partir de 12 groupes évaluables. Pour 1896, il n'est donc appliqué que sur 2822 ; pour 2445 et 1838 le pouvoir est
   INSUFFISANT : chiffre donné, sans verdict. Les tables de 1910 ont 10 à 33 groupes évaluables. Comme on essaie 17 tables sur 3 feuilles,
   une réussite isolée serait à recontrôler. Des erreurs de copie peuvent faire manquer 0,85 à une bonne table.
6. Pour ne pas rejeter une table à cause de la copie, second chiffre « large » : un groupe est en accord si l'une des lectures notées par
   l'arbitre l'est ; même règle pour les témoins. Descriptif, ne change aucun verdict.
7. Mesure 2 : nombres communs à deux feuilles, et combien ont la même lettre. Mesure 3 : nombres répétés dans une feuille, une seule lettre ou non.
   Mesure 4 : structure des tables de 1910 de main (chiffre des unités + rangée de trois dizaines -> une case) : paires de groupes contradictoires pour
   la meilleure répartition des dizaines, contre 200 mélanges des lettres. Volume faible : descriptif.
8. Après : table partielle par feuille, nombre -> lettre, occurrences, doute de copie. Contradictions listées. Aucun trou rempli par la structure.
9. Une seule exécution de measure.py. Tout est publié tel quel. Lectures de modèles Claude, sans relecture humaine.
