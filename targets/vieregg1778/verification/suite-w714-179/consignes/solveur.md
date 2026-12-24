# Consigne du solveur (lecture proposee)
Une lettre francaise du 16 fevrier 1779, en partie en nombres, de la correspondance entre le comte de Vieregg (Munich, ministre de l'Electeur) et Ritter (Vienne), a l'epoque des negociations de paix sur la succession de Baviere. Tu recois : la copie (chiffres.txt), la cle (cle-etats.tsv), la liste des mots a remplir (unites.tsv), et les pieces de la meme correspondance deja connues (pieces/). N'ouvre rien d'autre, aucune image ; aucune requete reseau ; aucun sous-agent ; ne supprime rien.
Systeme : un point separe les mots, un tiret joint les morceaux d'un mot ; une terminaison peut etre ajoutee en lettres (735-s) ; lettre + nombre = nom. Les nombres ne sont dans aucun ordre alphabetique. Un nombre peut valoir une racine : 1149 = engager et, ailleurs, engagemens.
Rends le meme tableau, une ligne par ligne de unites.tsv, dans l'ordre, 5 colonnes separees par des tabulations : ligne, mot chiffre, lecture, etat, raison courte.
- `S` : tous les nombres du mot ont une valeur A ou B dans la cle, le mot est ce que ces valeurs donnent (accord, forme voisine ou autre lecture notee admis) ET il va dans la phrase ;
- `P` : au moins un nombre sans valeur ou de grade C, ou mot qui s'ecarte de la cle, ou mot etrange dans la phrase ; propose d'apres le contexte ;
- `U` : aucun mot a proposer ; lecture `?`. N'invente pas pour remplir ;
- `clair` : mot en clair, recopie tel quel.
La lecture est le mot francais complet, orthographe de l'epoque. Un meme nombre a la meme valeur partout, sauf raison dite. Dis ce que tu juges bizarre.
Rends aussi, dans un second fichier, le texte suivi avec {probable} et ‹nombre› pour les trous, et la liste des nombres auxquels tu donnes une valeur nouvelle.
