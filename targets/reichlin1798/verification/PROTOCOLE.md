# Protocole : BayHStA, Gesandtschaft St. Petersburg 26 puis Wien 144, images pleine taille
Ecrit le 23/12/2026 15:09 CET. **C'est un essai de plus.** Les memes pages ont deja ete essayees le 23/12/2026 sur des images de 900 pixels, et les deux tests ont echoue (St. Petersburg 26 : 2 places sur 3, 25 exigees ; Wien 144 : 12 sur 28, seuil 0.80). Les images pleine taille ne sont pas ouvertes a cette heure ; seuls leurs noms, dimensions et empreintes sont connus.

Deja connu du coordinateur : la cle, la decoupe et les copies de la vue 123 du premier essai ; les chiffres globaux des deux tests. Pas lus : les copies anciennes de la vue 124 (H1, H2) et de la page 103 droite de Wien 144, ni la liste de leurs ecarts. Les copies et cles du premier essai ne servent pas a la nouvelle cle.

## Regles communes
- Images decoupees a leur taille d'origine, sans filtre.
- Copies par agents aveugles : chacun ne recoit que ses images et une consigne de forme, sans cle, sans autre copie, sans savoir ce qui est teste. Illisible = "?" ; jamais de valeur devinee.
- Le clair est copie en entier et ecrit avant les groupes, par deux agents, pour toute page qui sert a faire une cle.
- Le coordinateur n'ouvre ni l'image ni les copies d'une page tenue a l'ecart avant que la cle soit hachee.
- Programmes : dossier outils/, haches avec ce protocole, essayes sur des donnees fabriquees seulement. Normalisation : fonction norm.
- Une seule mesure par piece. Reussite : toutes les conditions du programme, avec cinq graines de temoins (cle A aux valeurs redistribuees). Sinon : echec, dit en tete, cle "proposee, non validee" ou non publiee.
- Une fois la mesure faite, une cle finale peut etre tiree de toutes les pages ; elle n'a pas de score.

## A. St. Petersburg 26, minute allemande du 2 octobre 1798
- Cle : vue 123 seule. Copies T1, T2. Desaccords tranches au vu de l'image, sinon "?". Chaque mot souligne est coupe entre ses groupes par le coordinateur (decoupe.txt).
- Grade A : nombre lu par les deux copies, une seule valeur, et (seul sur un mot entier, ou deux places au moins). Grade B : le reste.
- Test : vue 124 entiere, copies H1, H2. Programme mesure_places.py mots, 25 places, 0.80, 0.30 au-dessus du meilleur temoin. Une place compte si les deux copies ont le meme nombre et un mot lisible ; succes si la valeur est dans le mot des deux copies.

## B. St. Petersburg 26, lettre du 13 juin 1798 (vues 059-060 chiffre, 061-062 clair)
- D'apres le premier essai : lettre en francais, autre chiffre probable. Mise en page non connue.
- Cle : vue 059 et la partie du clair qui lui repond. Tenue a l'ecart : vue 060. Si la vue 060 ne porte pas au moins 40 groupes, la partie tenue a l'ecart devient le dernier tiers des lignes chiffrees, fixe par un amendement avant toute lecture des copies.
- Copies : deux du chiffre, deux du clair. Alignement par le coordinateur : fichier decoupe, meme forme et memes grades que A.
- Test : mesure_suite.py, 25 places, 0.80, 0.30 au-dessus du meilleur temoin.
- Si la piece n'est pas ce qui est dit ici, elle est decrite et laissee, sans mesure.

## C. Wien 144, rescrit de fevrier 1723
- Apprentissage : pages 101 droite, 102 gauche et droite, 103 gauche, 104 gauche et droite. Tenue a l'ecart : 103 droite entiere. Meme partage qu'au premier essai.
- Copies T1, T2 des pages d'apprentissage et H1, H2 de la page tenue a l'ecart, toutes par agents aveugles.
- Cle : cle_gloses.py (memes nombre et glose dans les deux copies ; A : deux places au moins et deux tiers).
- Test : mesure_places.py gloses, 60 places, 0.80, 0.30 au-dessus du meilleur temoin.
- La cle a 34 valeurs du premier essai n'est pas publiee, quel que soit le resultat.

## Limites connues
Tous les copistes sont des agents Claude : deux copies aveugles ne sont pas tout a fait independantes. Dans A et C, le copiste voit le mot et le nombre sur la meme image. Empreintes locales seulement. Aucune personne n'a verifie les copies.
