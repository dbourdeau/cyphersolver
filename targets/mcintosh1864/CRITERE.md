# Critère de lecture (écrit avant ouverture de la clé et de la première lecture)

Hypothèse : 1-9 = a e i o u l m n r ; toutes les autres lettres en clair.

- **Confirmée** si (a) le texte obtenu est de l'anglais plausible sur au moins 10 mots consécutifs ET (b) le taux de mots anglais valides dépasse de 0,30 (strictement) le meilleur de 200 affectations aléatoires des neuf lettres aux neuf chiffres, sur la même transcription.
- Sinon **non confirmée**.
- Moins de 30 signes lus : **sans conclusion**.

Précisions fixées à l'avance :
- Corpus : les trois passages réunis (p. 29, 38, 42), découpés en groupes par les blancs du manuscrit. Lecture principale des signes douteux ; signes biffés [#] exclus.
- Mot valide : groupe présent, en minuscules, dans /usr/share/dict/words (web2). Groupes d'une seule lettre : seuls « a » et « i » sont valides (web2 contient tout l'alphabet). Aucune correction d'orthographe pour (b).
- (a) est jugé par le lecteur, en tolérant les graphies personnelles ; on publie aussi la plus longue suite de groupes tous présents dans web2, sans tolérance.
- Témoins : 200 permutations tirées avec random.Random(20261229), l'affectation testée étant exclue.
- Mesure annexe, sans effet sur le verdict : même calcul sur les seuls groupes contenant un chiffre.
- Script : mesure.py, haché avec ce fichier.

Limite connue avant mesure : la consigne reçue contenait déjà l'affectation des chiffres. La transcription n'est donc PAS aveugle à la clé, et le lecteur a pu deviner le texte en transcrivant. La règle suivie est de noter la forme vue, avec un doute, même quand elle donne un mot moins bon.
