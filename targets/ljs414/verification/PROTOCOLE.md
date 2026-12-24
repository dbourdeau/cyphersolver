# Protocole LJS 414, n283-292 (figé le 24/12/2026, avant tout essai)

Déjà vu au moment du gel, à 2000 px : n283, n288, n292 seulement. Les vues n284-287 et n289-291 n'ont pas été ouvertes.
De ces trois vues vient l'hypothèse ; elles ne peuvent donc pas servir de portion réservée.

## Clé (aucun paramètre libre)
Valeur abjad orientale de la lettre, zéros supprimés (premier chiffre) ; groupe écrit de droite à gauche comme les lettres.
1: ا ی ق غ | 2: ب ک ر | 3: ج ل ش | 4: د م ت | 5: ه ن ث | 6: و س خ | 7: ز ع ذ | 8: ح ف ض | 9: ط ص ظ
Lettres persanes : پ=ب, چ=ج, ژ=ز, گ=ک ; آ=ا ; ة=ه ; ء et espaces ignorés.
Ordre retenu : chiffre le plus à droite = première lettre. L'ordre inverse est rapporté comme témoin.

## Relevés
Deux lecteurs aveugles (sans hypothèse ni gloses) relèvent tous les groupes de n283-292 ; gel SHA-256 ; puis comparaison.
Deux lecteurs lisent les mentions (marge, interligne) sans la clé ni les groupes. Une glose ne compte que si les deux lectures concordent, ou si un désaccord est réglé sur l'image avant calcul et signalé.

## Essais
T1 (gloses) : pour chaque groupe glosé, similarité = 1 - distance d'édition / longueur max entre groupe et glose codée. Somme sur les groupes. Comparée à 10 000 clés mélangées (permutation des 28 chiffres entre les 28 lettres). Glose à plusieurs mots : meilleur des mots seuls ou de l'ensemble, même règle pour les témoins.
T2 (réservé : groupes des vues n284-287 et n289-291) : nombre de groupes d'au moins 3 chiffres ayant au moins un mot EXACT dans lexique.txt (chaque entrée, et avec ال). Comparé aux mêmes 10 000 clés. Les groupes de n283, n288, n292 sont donnés à part.
Seuil : T1 et T2 dépassent le maximum de 99 % des témoins (p < 0,01 chacun). Sinon « not read ». Si T1 seul passe : « clé probable, lecture partielle ».
Quand plusieurs mots ont le même code, le dire ; le choix par le contexte est une analyse, non une preuve.
Un mot trouvé hors du lexique après coup est noté « après coup » et ne compte pas dans T2.

Aucun persanisant n'a relu. Lecteurs : modèles d'IA.
