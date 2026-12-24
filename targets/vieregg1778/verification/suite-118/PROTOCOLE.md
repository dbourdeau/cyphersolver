# Protocole 3 : vieregg1778, vue 118 en pleine taille (Gesandtschaft Wien 713)
Ecrit le 24/12/2026 11:43:38 CET, avant ouverture de la vue 118 en pleine taille. Aucun score connu.

**Deja su.** Les vues 24 et 113 ont ete copiees en pleine taille et comptees le 23/12/2026 (suite-024-113) : ni glose ni clair, 4 passages utilisables pour 8 exiges, juge non appele, aucun score. Elles ne sont pas recopiees. La vue 118 a ete vue a 900 pixels par un agent precedent, qui en jugeait les nombres peu surs ; l'agent present ne l'a pas vue. La cle n'a pas change depuis.

**Pourquoi ce troisieme essai est permis.** La regle 4b du premier protocole porte sur 24, 113 et 118 ensemble. Seule 118 manquait, et aucun score n'a ete pris. Le seuil n'est pas change.

**Cle testee** : cle-publiee.tsv (key.tsv de main), grade A seul (57 valeurs), sans retouche. B et C donnes a cote, sans critere.

**Copies** : deux agents aveugles (opus), sans cle, sans but, sans l'autre copie (consignes/copie.md). Un nombre compte s'il est lu pareil dans les deux.

**Test 1** (si gloses ou clair d'epoque au-dessus des nombres) : valeurs A egales a la glose ; 25 places, 0,80, et 0,30 au-dessus du meilleur de 5000 cles redistribuees.

**Test 2** (sinon) : passages de 24 et 113 (les 4 deja etablis) plus ceux de 118. Passage = suite chiffree d'une phrase portant au moins 2 valeurs A, absente des vues 66, 72, 73 et 123.
Decoupe de 118, faite par outils/compte118.py et non a la main : coupure apres un mot en clair suivi de . ; : ? ! , et avant une conjonction en clair (et ou mais car ni si puisque parce lorsque quand donc or). Une suite repetant 3 nombres de suite de 123, 66, 72 ou 73 est exclue.
Nombres en clair de la feuille (dates, numeros de lettre) : retires par une liste explicite, ecrite avant le comptage.
- Moins de 8 passages en tout : **non mesurable**, juge non appele.
- 8 ou plus : un juge aveugle (opus) recoit chaque passage rempli par la vraie cle A et par 4 cles redistribuees, ordre au hasard (graine 20261223), et choisit la version la plus coherente. Reussite : 7 choix justes sur 8 (0,875 si plus de 8). Hasard : 1 sur 5.

Une seule execution. Echec ou non mesurable : la cle reste « proposed, not validated ». Reussite : « validated on kept-out pages », grade A seulement ; « lu » demande toujours 95 % de mots surs et un second lecteur aveugle.

**Comptes en mots** de 118 : donnes avec les noms (lettre et nombre) comptes comme trous, et hors compte.

**Limite.** Empreintes locales seulement : le gel n'a pas quitte la machine avant le comptage.
