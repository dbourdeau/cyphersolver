# Protocole prepare : NA 3.01.18 inv. 417, test sur la vue 0007
Ecrit le 23/12/2026 21:15 CET. Aucun score n'existe. A cette heure, l'agent qui ecrit n'a PAS ouvert 0004, 0005, 0007 ni 0008. Il a ouvert 0006 et, a 900 px, 0013-0018, 0029-0031, 0051-0054, 0073-0077. Le balayage v10 avait deja vu 0004-0007.
1. Images reprises en grand. Les copies a 900 px ne servent ni a la cle ni au test.
2. Cle : tiree de la seule fiche 0006 et de son clair (papier brun). Deux copies aveugles des nombres, sans le clair ; desaccords tranches sur l'image avant l'alignement. Table gelee (SHA-256) avant toute ouverture de 0007. Une valeur deduite de l'ordre alphabetique seul est marquee a part et ne compte pas dans le score principal.
3. Test : un agent copie les nombres et les mots en clair de 0007, sans cle ni 0004-05. Un autre copie 0004-05, sans cle ni 0007, et ne rend que l'empreinte. Fichiers geles.
4. Appariement : un troisieme agent dit, sur les seuls mots en clair et la date, si 0004-05 est le clair de 0007, et borne chaque segment. Il n'a ni cle ni score. Fichier gele. S'il conclut non, il n'y a pas de test.
5. Mesure unique : pour chaque segment apparie, alignement de Levenshtein entre lettres decodees et clair normalise (minuscules, sans accents, i=j, u=v). Score = lettres identiques / groupes de 0007 ayant une valeur dans la table gelee. Donner aussi la couverture sur tous les groupes.
6. Temoins : 200 tables aux valeurs permutees, graine 20261223, meme alignement. Rejouer avec les graines 1 et 2.
7. Reussite : score >= 90 %, au moins 60 groupes couverts, et superieur aux 200 temoins pour les trois graines. Sinon « decoded, not read ».
8. Ensuite seulement : 0014, 0017, 0029-30, 0052-53, 0074-76.
