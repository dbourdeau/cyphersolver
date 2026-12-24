# Règle écrite avant toute copie et tout score — 24/12/2026 00:12 +0100

Pièce : Nationaal Archief 3.01.18 inv. 275, vues 0009 (droite) et 0010 (gauche), Hamel Bruyninx à Fagel, Vienne, 7 avril 1675,
première lettre de ce jour dans le volume ; déchiffrement d'époque entre les lignes.

**Le test n'est pas aveugle.** L'auteur de la règle a vu les deux vues entières, nombres et déchiffrement ensemble, et a reconnu
de tête la table (76 en tête des passages, 5 = a, 11 = c, 12 = d, 13 = e, 21 = n, 27 = t). Aucun score n'a été calculé.
Ce qui est indépendant : la table 76, tirée d'une autre pièce (rapport de la conférence du 23 septembre 1673, inv. 274) et déjà
sur GitHub avant l'ouverture des images de cette lettre par cet agent (PR #3412, commit 2c22ba03d13 du 23/12/2026).

1. Clé testée : lignes 76 de key.tsv au commit 2c22ba03d13, telles quelles (key_frozen.tsv). Rien n'est ajouté ni corrigé avant la
   mesure. Toute la lettre est donc hors de l'échantillon qui a fait la clé.
2. Deux agents copient les nombres sur des bandes où le déchiffrement est masqué autant que possible, sans connaître la clé. Deux
   autres copient le déchiffrement et le texte clair. Les copies sont hachées. En cas d'écart, l'image décide ; les cas sont listés.
3. Alignement nombre à lettre dans l'ordre, mot à mot ; i = j = y, u = v. Un mot dont les longueurs diffèrent est retiré de la mesure
   principale et listé. Les nombres au-dessus de 31 (indicateurs, mots de code) ne comptent pas.
4. Mesure principale : lettres justes sur tous les nombres alignés ; un nombre absent de la clé compte comme faux.
   Seconde mesure, sans aucun mot retiré : plus longue sous-suite commune entre toutes les lettres décodées et toutes les lettres du
   déchiffrement, divisée par le plus grand des deux nombres.
   Témoins : 200 tables où les lettres sont permutées entre les nombres (graine 275), pour les deux mesures.
   La clé « s'applique » si la mesure principale est d'au moins 0,90 et dépasse le meilleur témoin d'au moins 0,30.
5. À titre de comparaison, même mesure pour les tables 36, 43 et 44 et pour heemskerck1675.
6. Mots de code nouveaux : relevés après la mesure, sur le déchiffrement seul ; ils ne comptent pas dans la mesure.
7. Aucune valeur n'est ajoutée par supposition : un nombre jamais vu avec un déchiffrement reste ouvert.
8. Décompte des mots : un mot que les nombres écrivent autrement que le déchiffrement (hors i/j/y, u/v) est un trou.
