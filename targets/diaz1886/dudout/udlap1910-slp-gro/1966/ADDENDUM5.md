# 5e avenant au protocole udlap-slp (31/12/2026), écrit et haché AVANT la lecture de la notice complète de 1966

L'avenant 4 et son résultat (« pas de verdict », extrait à trou) restent tels quels. La notice complète a depuis été copiée sur le disque par un autre fil. Je ne l'ai pas lue.

## Ce que je sais déjà : ce test n'est pas aveugle pour qui l'écrit
- La sortie de la table sur les 17 groupes, les gloses, et le texte qu'elles donnent : « Recibo listas ruego a U se sirva dar cuenta al Presidente de la República con mi carta fecha 17 ».
  5 des 16 valeurs sont déjà retrouvées dans l'extrait, les gloses s'accordent avec les autres. Un bon résultat est donc attendu.
- Ce qui protège la mesure : la table (hachée avant #5705), les copies et `groups.txt` (hachés avant toute comparaison) ne changent pas. Seule la notice est neuve.

## Compte
Table, `groups.txt`, `mesure.py` inchangés. S = groupes justes / groupes ayant une valeur (16 des 17 copiés). Juste = la valeur se retrouve dans le passage chiffré de la notice, dans l'ordre et sans chevauchement.
Donnés aussi : le compte sur les 17 groupes ; celui des nombres jamais vus dans les paires de 1910.
Témoins, 200 tirages chacun, graine 19100620 : (a) tables aux valeurs mélangées à l'intérieur de chaque sorte, comme avant ; (b) vraie table contre les mots de la notice dans un ordre mélangé.
Critère : S >= 0,85 ET S >= meilleur témoin des deux séries + 0,30, sur au moins 12 groupes ayant une valeur. Sinon « non atteint ». Pas de verdict si moins de 12, ou si meilleur témoin + 0,30 > 1.
Ordre : `clear_full.txt` haché ; `pouvoir` ; `mesure`, une fois.

## Clair (`clear_full.txt`)
Le Contenido de la notice, mot pour mot, sauf destinataire, signature et la fin que la feuille donne en clair (« Con mi carta fecha 17 »). Si cette fin n'est pas dans la notice, tout est gardé.
Formes admises, celles de l'avenant 3, pour tous les mots : infinitif d'un verbe conjugué, singulier d'un pluriel, masculin singulier d'un adjectif, usted|ud, señor|sr, abréviations développées. Rien d'autre.
Un mot de la notice différent de la table ou de la glose compte faux et est signalé. Aucun nombre, aucune valeur, aucune glose n'est corrigé après lecture.
8062 n'a pas de valeur dans la table : il n'est pas évaluable. La notice est comparée à sa glose, à part. La valeur reste hors de la table.
2790 reste fermé. Résultat donné tel quel. Lectures de modèles Claude, sans relecture humaine.
