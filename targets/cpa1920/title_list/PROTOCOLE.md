# cpa1920 : protocole page de titres (écrit et haché avant toute page consultée dans cette séance)

Base : dbourdeau/cyphersolver main 564616ff, key_new.tsv inchangée (cellules tirées des seuls décodages du Bureau).
Acquis antérieur déclaré : le 22/12, des titres Little Leather Library ont été choisis en voyant les cellules (85/85). Rien de ce choix n'est repris comme preuve.

1. Source admise : page imprimée d'époque (numérisation), de l'éditeur ou d'une publicité, qui donne une liste de titres. Un catalogue moderne de collectionneur, une notice de vente ou un résultat de recherche ne comptent pas comme attestation (piste seulement).
2. Transcription de la liste telle qu'imprimée (numéro, titre, auteur), sans correction, avant comparaison.
3. Chaîne d'une ligne : lettres et chiffres imprimés, espaces et ponctuation retirés, dans l'ordre imprimé (numéro, titre, auteur s'il est sur la même ligne).
4. Appariement automatique : pour chaque ligne r de la clé, TOUS les titres de la liste sont essayés, numéro en positions 1-2 (titre seul à partir de la position 3). Un titre convient si toutes les cellules-lettres connues de la ligne (positions >= 3) concordent, avec au moins 3 cellules. Ligne attribuée seulement si un seul titre convient.
5. Test tenu à l'écart : les cellules-chiffres (positions 1-2) ne servent pas à l'appariement. On compte concordances et discordances entre numéro imprimé et cellules. Toute discordance est rapportée.
6. Témoin : 2000 permutations des cellules entre lignes (graine 1) ; nombre de lignes attribuées.
7. Une cellule vide passe en "attestée" seulement si sa ligne est attribuée par le point 4, sans discordance au point 5 sur cette ligne. Sinon elle reste "proposée". Aucune valeur n'est ajoutée à key_new.tsv par nous : décision à Daniel.
8. Si la numérotation ou le libellé varie d'un tirage à l'autre, chaque liste est comptée à part ; on ne compose pas une liste à partir de plusieurs.
