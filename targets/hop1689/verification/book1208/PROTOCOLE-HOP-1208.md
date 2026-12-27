# hop1689 contre le livre Van Citters (NA 1.10.29 inv. 1208), protocole ecrit le 27/12/2026 avant toute image du livre

## Deja connu a cette heure (declare)
- La table des lettres de key_v2 (tiree du clair de Hop) a les memes blocs que la table du livre 1208 citee dans l'issue #3900 : c'est ce qui a donne l'idee. Vus aussi des deux cotes : 124, 142, 212, 213, d868, d861.
- NOTES.md, profile.json et les 60 premieres lignes de key.tsv de hop1689 lus. Les 19 premieres lignes de la transcription lues. key_v2.tsv et clear_text.txt non ouverts au-dela des premieres lignes de titre.
- Aucun score calcule avec le livre. Aucune image du livre ouverte par moi.

## Hypothese
Le livre de l'inv. 1208 est la cle de la resolution des Etats Generaux a Hop du 11 avril 1689.

## Cle mesuree
- key_1208.tsv : chaque code de la transcription, valeur lue sur l'image du livre a la place du numero, dans l'orthographe du livre. Liste des codes triee, sans aucune valeur de key.tsv ni key_v2.tsv sous les yeux. Case vide ou illisible : pas de valeur.
- Aucun changement de la transcription. Aucune valeur corrigee d'apres le sens ou le clair avant la mesure.
- Empreinte SHA-256 de key_1208.tsv prise avant toute mesure.

## Mesure (une fois)
- measure2.py et fold.py de hop1689/verification/v2, inchanges (deja publies le 24/12, avant que le livre soit connu de nous).
- Mesure principale : annexe D (tokens_D.txt, clair clair_D_L1_corrige.txt), 1 000 cles melangees, graine 1689.
- Reussi si accord >= 0,85 et >= meilleur temoin + 0,30 (regle du 24/12, inchangee).
- Mesure secondaire, meme regle : tous les groupes chiffres des annexes A a D contre le clair des articles. Donnee a part.
- Temoin de decalage : la meme cle dont les codes de mots prennent la valeur du rang suivant ou precedent de la liste triee (de -5 a +5, sauf 0). Attendu : proche des cles melangees. S'il depasse accord - 0,30, resultat non valide.
- Une faute de copie du livre trouvee apres la mesure se corrige dans une version 2, dite comme telle ; la premiere mesure reste publiee.

## Lecture
- Comptes stricts par mot : un mot est lu si tous ses groupes ont une valeur du livre et si l'ensemble donne le mot du clair (memes regles de graphie). Sinon trou.
- Quel que soit le score : « already known in clear », le clair de l'epoque est dans le meme volume.
