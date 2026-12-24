# Regle T1 : cle gelee contre la vue 0019 (NA 3.01.18 inv. 417)
Ecrite le 23/12/2026 22:03:48 CET, avant toute ouverture de l'image 417_0019_4440.jpg par l'agent qui ecrit. Aucun score connu.
Ce que cet agent sait : trois lignes chiffrees, groupes entre 101 et 198, dechiffrement d'epoque au-dessus (dit par le coordinateur, qui a vu l'image en petit). Il ne connait aucun mot de la glose.
1. Cle : gel/key.tsv (commit f50cef78ba3, sha ec8757627e61). Table principale : toutes les valeurs d'une lettre. 142 = e (f compte a part). Les codes >= 200 ne comptent pas.
2. Un agent decoupe les bandes de chiffres sans les gloses et ne rend aucun mot. Deux agents copient les nombres sur les seules bandes, sans cle, sans glose, sans se voir. Copies hachees AVANT la copie de la glose. Copie principale : A ; B sert de controle. Groupe marque ? = premiere lecture.
3. Decodage par la cle, hache, avant la glose.
4. Un agent copie la glose, ligne par ligne, sans les nombres copies, sans cle, sans decodage. Un second agent la recopie, meme regle. Glose principale : la premiere. Mots illisibles : [...].
5. Mesure unique (mesure-t1.py) : une ligne chiffree = un segment ; alignement de Levenshtein, minimum de distance puis maximum d'identites ; minuscules, sans accents, i=j, u=v. Score = lettres identiques / groupes couverts par la cle. Donner aussi couverture, et le score par origine des valeurs : 0006, 0007, contexte.
6. Temoins : 200 tables aux valeurs permutees, graines 20261223, 1, 2.
7. Reussite : score >= 90 %, au moins 30 groupes couverts, superieur a tous les temoins des trois graines. Sinon : echec. Moins de 30 groupes : non concluant.
8. Score de la seule origine « contexte » : donne avec son effectif, sans seuil. C'est le vrai point neuf : ces valeurs n'ont jamais eu de clair.
9. Valeurs nouvelles : un nombre absent de la cle, ou contredit, est releve apres la mesure et marque « apres mesure ». Il ne change pas le score.
10. Aucune correction des copies apres ouverture de la glose. Toute relecture ulterieure est donnee a part.
