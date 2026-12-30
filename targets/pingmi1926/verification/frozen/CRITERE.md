# CRITERE (écrit et haché avant la mesure) — 平密 1926, 116-010108-0566-005 et 0568-014

## Règle testée (fixe, aucun paramètre ajusté ensuite)
Code public n (0001-7999, tables modernes tw.csv puis cn.csv du clone). m = n-1 ; page p = m//100, colonne c = (m//10)%10, ligne u = m%10.
Groupe 平密 = [p//9 + 1][p%9 + 1][« 0864297531 »[c]][« 2468013579 »[u]].
Inverse : g1, g2 de 1 à 9 ; un groupe avec 0 en 1re ou 2e place n'a pas de sens (absent).

## Origine de la règle (déclarée)
Trouvée en regardant la table de la paire triée par groupe et ses écarts au code public. M1 est donc DANS L'ÉCHANTILLON : elle vérifie l'ajustement, pas une prédiction. Le corps de la cible n'a pas été passé dans la règle avant ce gel ; j'ai vu ses groupes, et reconnu à l'oeil quelques groupes déjà attestés (8382, 3962, 4702, 2752).

## M1 — ajustement sur la paire
Caractères distincts de TABLE-pingmi-1926.tsv, niveaux A et B (quatre chiffres), caractère présent dans le code public. Accord = groupe exact.
Témoins : 200 mélanges des clairs (graine 3012), même règle fixe.
Seuil : accord >= 0,85 ET >= meilleur témoin + 0,30.
En complément, sans seuil : accord chiffre à chiffre ; niveau C compatible ; règle réapprise avec un caractère mis de côté (majorité par valeur), et 200 mélanges.

## M2 — prédiction sur la cible (non vue par la règle)
Groupes du corps : page 2 ligne 1 colonne 6 à page 3 ligne 2 colonne 6 (105 cases), copie fusionnée ; seuls les groupes à quatre chiffres concordants ou complétés comptent (pas les désaccords ni les ouverts).
Statistique : part des groupes dont le caractère donné par la règle appartient au vocabulaire V = caractères des clairs d'autres télégrammes du fonds (tables 今密, 平密 1930, 備密, 心密, 昌密, 通密 du clone ; paires 1917 et 1919 du dossier taiwan-1917-2912-hd). La paire 0568-014 n'entre pas dans V.
Témoins : 200 règles de même forme avec les quatre permutations tirées au hasard (graine 3012).
Seuil : part >= 0,50 ET >= meilleur témoin + 0,30.

## Décision
Règle VALIDÉE si M1 ET M2 passent. Sinon, seuls les groupes attestés comptent. Une seule mesure, aucun seuil modifié après.
Prévision écrite : M1 passe ; M2 passe si 0566-005 est bien dans le même carnet que 0568-014.

## Comptage de la lecture (si validée)
- sûr : quatre chiffres identiques dans les deux copies, sans mention de doute, ET caractère attesté dans la table (A/B) ou donné par la règle ;
- probable : chiffre lu par une seule copie, ou identique mais avec doute noté ;
- restitué : désaccord ou chiffre ouvert où une seule des valeurs notées donne un caractère qui convient (TROU pour le compte) ;
- irrésolu : le reste.
Les groupes 6383 et 4573 (page 3 ligne 2, colonnes 7-8) sont rapportés à part, dans les deux codes.
