# Règle écrite avant tout score — 23/12/2026 21:27 +0100

Pièce : Nationaal Archief 3.01.18 inv. 364, vue 0001, Willem van Haren, Stockholm, 21/31 août 1672.

**Le test n'est pas aveugle.** Le clair d'époque est sur la même page que le chiffre (marge, puis entre les lignes).
L'auteur de la règle a vu l'image entière, a aligné de tête une partie des nombres et sait déjà que la
substitution simple convient et que deux « 26 » de *fluctueert* tombent là où l'on attend e. Aucun score n'a été calculé.

1. Passage A : du « 43 » initial à « 27 . 22 » avant « van alle deliberatien » ; son clair est en marge.
   Passage B : de « 21 . 15 » après « alhier » à « 9 » avant « sulx » ; son clair est entre les lignes.
2. Un agent copie les nombres sur des découpes sans le clair ; un autre copie le clair sans avoir le chiffre pour tâche.
   Leurs copies sont hachées puis utilisées telles quelles ; les écarts avec la copie de l'auteur sont donnés.
3. Règle bruyninx1672 (rule.py, commit f722c1eebcd, inchangée) : appliquée telle quelle, puis avec chacun des 24 réglages
   de départ imposé à tout le passage. Mesure : lettres égales à leur place dans l'alignement du point 4, sur A et B.
   Elle « s'applique » si au moins 80 % des nombres rendent la lettre attendue.
4. Clé de la page : alignement nombre à lettre dans l'ordre sur A, i = j = ij/y admis sous un même nombre, u = v ;
   un nombre qui ne peut pas être une lettre est noté nul ou mot de code. La clé tirée de A SEUL est appliquée à B.
   Mesure : lettres justes sur tous les nombres de B ; un nombre absent de A compte comme faux.
   Témoins : 200 clés où les lettres de la clé A sont permutées entre ses nombres (graine 364).
   Attendu : au moins 80 % et 30 points de plus que le meilleur témoin.
5. Lettre de Stockholm du 6/16 janvier 1672 (inv. 2036) : la clé de la page y est appliquée sans réglage ;
   on dit quels codes de cette lettre (432, 435, 437, 1148 et les autres) figurent dans la paire.
6. Aucune valeur n'est ajoutée par supposition : les nombres jamais vus restent sans valeur.
