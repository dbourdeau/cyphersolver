# Protocole (écrit et haché avant tout essai ; 25/12/2026)

## A. Table Batz sur Bü 405 v.169
Table : clone, targets/normann1801/key.tsv, inchangée. Déjà vu d'elle : les 30 premières lignes (nombres 1-29) et les exemples cités dans les NOTES. Les codes de mot n'ont pas été consultés.
Accord d'une ligne : après minuscules, ä/ö/ü -> a/o/u, y -> i, ß -> ss : les 4 premières lettres sont égales (mot entier si l'un des deux a moins de 4 lettres).
A1 (gloses) : part de lignes accordées de batz_v169_gloses.tsv. 200 témoins : valeurs de la table permutées entre codes de même genre (graine 2512).
« La table s'applique » si part >= 0,50 ET >= meilleur témoin + 0,30. Le seuil 0,50 (et non 0,85) tient à la basse résolution ; ce n'est pas un seuil de lecture.
A2 (traits) : même mesure, mêmes témoins, sur batz_v169_traits.tsv. Le trait renvoie à la glose précédente si part >= 0,50 et >= meilleur témoin + 0,30. Ces groupes ne sont pas une lecture nouvelle : leur clair est dans la glose.
Aucune relecture des copies après la mesure ne change les chiffres.

## B. Second système d'Abel, abel_syst2.tsv
Vu avant ce protocole, à l'œil : mêmes débuts (dieses 66 83 82 86 74 61 ; Sieyes, Bü 699 v.53, 77 83 82 66 74 61 ; der 66 76 84 deux fois en v.20). D'où l'hypothèse d'alphabets successifs.
B0 : table fixe (période 1). B1 : période P de 2 à 30, compteur remis au début de chaque passage. B2 : même chose, compteur remis au début de chaque mot.
Statistique : parmi les paires d'occurrences de même phase et de même groupe, part où la lettre est la même. P retenu : la plus forte valeur de z.
Témoins : 200 permutations des lettres entre positions (graine 2512) ; pour chacune, maximum de z sur les mêmes P et les deux remises (corrige du choix de P).
Hypothèse retenue si z observé > maximum des 200 témoins ET part >= 0,80. Sinon : NON CONCLUANT.
v.20 et v.53 de Bü 699 ne servent pas à la mesure (vignettes de 750 px seulement en local).
