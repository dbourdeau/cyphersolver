# Consigne du solveur (lecture proposee, avant le clair)
Un P.S. francais de 1778, en nombres, de la correspondance entre le comte de Vieregg (Munich, ministre de l'Electeur) et Ritter (Vienne), sur la succession de Baviere. Tu recois : la copie des nombres (chiffres.txt), la cle partielle (cle-200.tsv), la liste des mots chiffres a remplir (unites.tsv), et les pieces de la meme correspondance deja lues (dossier pieces/). N'ouvre rien d'autre, aucune image ; aucune requete reseau ; aucun sous-agent ; ne supprime rien.
Systeme : un point separe les mots, un tiret joint les morceaux d'un mot ; une terminaison peut etre ajoutee en lettres (735-s) ; lettre + nombre = nom de personne, cour ou pays. Les nombres ne sont dans aucun ordre alphabetique.
Rends le meme tableau, une ligne par ligne de unites.tsv, dans l'ordre, 5 colonnes separees par des tabulations : ligne, mot chiffre, lecture, etat, raison courte.
- etat `S` (sure) : tous les nombres du mot ont une valeur A ou B dans la cle et le mot va dans la phrase ;
- `P` (probable) : au moins un nombre sans valeur, ou valeur C, ou valeur de la cle que la phrase contredit ; le mot est propose d'apres le contexte ;
- `U` : aucun mot a proposer ; lecture `?`. N'invente pas pour remplir : `P` seulement si le contexte limite vraiment le choix ;
- `clair` : mot en clair, recopie tel quel.
La lecture est le mot francais complet, orthographe de l'epoque comme dans les pieces. Un meme nombre a la meme valeur partout, sauf raison dite.
Rends aussi, dans un second fichier, le texte suivi avec {probable} et ‹...› pour les trous, et la liste des nombres auxquels tu donnes une valeur nouvelle.
