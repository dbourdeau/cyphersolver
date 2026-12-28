# Critère pour v009 (écrit le 28/12/2026, avant l'exécution de measure.py)

**Ce critère n'est PAS aveugle.** En regardant les images pour les transcrire, l'agent a déjà entrevu que la table de v017 donne « ?а?по?т » sur v009 et a pensé à « паспорт ». Le hachage prouve seulement que ce texte précède le calcul, pas l'ignorance de la lecture. La table de v017 a été reconstruite avec son clair.

1. Tables gelées : key.tsv (une table par vue : v017 et v027 se contredisent, elles ne sont pas fusionnées). En cas de contradiction interne : valeur majoritaire. Aucune modification ensuite.
2. Chaque table est appliquée UNE fois aux 7 groupes de transcription-v009.txt.
3. Mesure = proportion des 7 groupes dont la valeur est dans la table, SI le motif obtenu (trous = n'importe quelle lettre) est compatible avec au moins un mot russe de 7 lettres du lexique ; sinon 0.
4. Lexique : lexicon_ru.tsv du dossier pistes-2812c/sovietique-33/ref (14 228 formes tirées des lectures cyrilliques de targets/ sur origin/main). Il contient « паспорт » (2 occurrences) : aucun mot ajouté. Repli й→и des deux côtés.
5. Témoins : 200 tables permutées (graine 764 ; valeurs de la table redistribuées entre ses groupes), même mesure ; témoin = moyenne. Pour deux tables essayées, le témoin prend le maximum des deux.
6. Réussite si mesure >= 0,85 ET mesure >= témoin + 0,30. Sinon : échec, déclaré comme tel.
7. Avec 7 groupes, le test est TRÈS fragile : la lecture se juge au sens dans la phrase, et ne peut alors être dite que « lue en partie », avec les lettres restituées entre crochets.

Version 2, écrite avant toute exécution de measure.py : la v1 (CRITERION.md, SHA-256 8802707a…) disait à tort que « паспорт » manquait au lexique. Rien d'autre ne change.
