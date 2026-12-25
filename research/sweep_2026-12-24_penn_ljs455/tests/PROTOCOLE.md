# Protocole, Penn LJS 455, n123 (travail) et n124 (à l'écart)
Écrit le 23/12/2026 23:54:04 +0100, avant tout essai de clé sur le manuscrit. À ce moment : j'ai vu n123, pas n124 ; copies A et B gelées (GEL-COPIES.txt) ; solveur réglé seulement sur des extraits artificiels ; PDF d'Ibn Waḥshiyya (Hammer 1806) pas encore ouvert.

## Texte
Copies A et B, classes de forme fixées dans lire.py (qui regroupe les formes que les copistes jugent douteuses). Chaque test est fait sur A et sur B. Marques rouges, points seuls, boucles de fin de ligne et marges exclus.

## Hypothèses
- Substitution à clé inconnue, homophones permis, vers 28 lettres : M0 tous les signes ; M1 le trait vertical (A) est nul ; M2 « trait vertical + signe suivant » forme une seule unité.
- Alphabets fixés (fixes.json), M0 et M1 : formes prises pour ce qu'elles sont (lettres, chiffres = valeur abjad) ; abjad inversé ; alphabet d'al-Qummī (de mémoire, non vérifié) ; formes de LJS 456 (correspondance faite sur la description écrite des formes, approximative).
- Ibn Waḥshiyya, Shawq al-mustahām : pour chaque alphabet du livre qui donne une valeur à chaque lettre, un lecteur à part note quelle lettre porte chacune de nos classes de forme (d'après signs.md, sans score, sans texte courant). Une classe sans équivalent = trou. Testé seulement si au moins 50 % des signes de n123 (copie A) ont une valeur. Le nombre d'alphabets relevés et testés est donné, retenus ou non.

## Mesures et seuils
1. Clé inconnue, sur n123 : score du recuit (sol.c, 40 départs, 400000 pas, T 8 à 0,8, PEN 1) contre 200 mélanges de l'ordre des unités, résolus de la même façon. Passe si le vrai texte bat les 200, sur A et sur B.
2. Témoin positif : 33 extraits de Jawbarī (10 % non vus par le modèle) chiffrés avec autant de signes. Si moins de 50 % sont retrouvés à 60 %, un échec est « non concluant » pour ce modèle.
3. Alphabets fixés, sur n123 : 2000 permutations des valeurs. Passe si p <= 0,01 / nombre d'alphabets testés x 2 (M0, M1), sur A et sur B. Pas de résultat sous 30 quadrigrammes complets.
4. Tout ce qui passe 1 ou 3 : clé gelée (SHA-256), puis une seule mesure sur n124 : couverture >= 80 %, p <= 0,0033 (2000 permutations), sur A et sur B.
   Limite connue : un texte répétitif sans langue peut passer 1 ; c'est 4 qui décide.
   Si rien ne passe 1 ou 3, le mode « ecart » n'est lancé qu'à titre de description, et cela ne change pas le verdict.
5. « Lu » exigerait en plus des mots suivis et une seconde lecture aveugle. Sinon : « not read ».
Aucun arabisant n'a validé quoi que ce soit, ni les signes, ni l'arabe en clair.
