# Seconde lecture, sans la première
Le fichier d'entrée donne des minutes diplomatiques françaises de 1720 (légation de Bavière à Vienne). Une ligne = une ligne du manuscrit, `== 346D` = une page.
- `{...}` : texte clair. `123<val>` : nombre chiffré et sa valeur (syllabe, mot ou lettre). `~` : valeur moins sûre. `H:` : valeur d'une feuille voisine, souvent juste, parfois à prendre en variante (`a | b`). `?` : inconnue. Nombre suivi d'une virgule : valeur tronquée (la fin tombe).
- Lignes `B` : seconde copie du même endroit quand elle diffère ; choisir la copie qui donne du français. `[barre:...]` : raturé, à ignorer. `[ajout:...]` : ajouté, à lire. Marges `m1`... : à insérer là où le sens l'indique.
- Nombres 723 et plus : personnes. Écrire `P723`, etc., sans les identifier.
- Le copiste lit parfois mal un chiffre (3/8, 0/6, 4/9, 5/8...). Une correction est permise si le mot est évident.
Écrire le français suivi, orthographe du temps, mots chiffrés recomposés sans tirets ; un passage illisible = `[?]`. Ne pas inventer : mieux vaut `[?]` qu'un mot deviné.
Sortie : un fichier, une ligne par page : `346D: texte de toute la page`. Tout le texte, clair et chiffré.
Interdits : ouvrir un autre fichier que la consigne et vos entrées (surtout pas lecture/, corpus/, work/) ; supprimer ou déplacer quoi que ce soit (aucun rm, rmdir, mv) ; utiliser /tmp ou /private/tmp ; accéder au réseau ; commit.
