# Protocole 10 : vieregg1778, vue 179 de Gesandtschaft Wien 714 (16 fevrier 1779), passage sans clair connu
Ecrit le 24/12/2026 15:01:51 CET, avant que l'agent present ou un copiste ouvre cette vue. Le fil de recherche l'a vue au criblage ; il a transmis la date et l'absence de clair connu, ni nombre ni mot.

## Gel
cle-257.tsv (= key.tsv du commit 1f5e43a745cd). cle-etats.tsv : la meme, avec l'etat de chaque valeur : **eprouvee** (50 : jugee juste a toutes ses places dans un des deux tests reussis, avec la valeur qu'elle avait deja avant ce test, jamais fausse dans l'autre, inchangee depuis) ; **non eprouvee** (206, grades A et B) ; C (1). La cle n'est pas modifiee avant la fin des comptes. consignes/, outils/.

## Ordre, chaque etape hachee avant la suivante
1. Inventaire par un agent aveugle a la cle : pages en nombres ; mots au-dessus des nombres ou en marge ; il ne rend aucun mot.
2. Si aucune glose : deux copies aveugles de la page (ou des pages) en nombres ; desaccords a un troisieme agent ; sinon « ? ». S'il y a des gloses : elles sont masquees avant la copie, comme dans suite-w714.
3. Meme code ? Aucun nombre au-dessus de 1400, 0,20 ou plus des nombres dans la cle, p < 0,001.
4. Lecture proposee par un solveur qui ne voit aucune image : S (valeurs A ou B de la cle, et le mot va dans la phrase), P (contexte), U (ouvert). Un second solveur, sans la premiere lecture, fait de meme ; un mot que l'un des deux ne marque pas S, ou que les deux lisent autrement, passe de S a P. Commit.
5. Seulement ensuite : recherche d'un clair du passage dans les vues voisines (177, 178, 180, 181).

## Si un clair d'epoque existe (glose ou feuillet voisin) : troisieme test
Memes regles et meme seuil que ../suite-w714c/PROTOCOLE.md (25 places A et B, 0,85, 0,30 au-dessus de 5000 cles melangees), avec cle-257.tsv et outils/mesure2.py ; copies du clair par deux agents qui ne voient ni cle ni chiffre ; une seule mesure.

## Sinon : comptes, sans mesure de justesse
En mots chiffres, avec et sans les noms (lettre et nombre) ; un nom sans valeur est un trou.
- Part lue, compte strict = S seuls ; P et U sont des trous. **0,95 ou plus : « read » ; de 0,60 a 0,95 : « read in part » ; moins : « decoded, not read »** (seuils du README du depot). Le compte avec les noms decide.
- A cote : mots S dont toutes les valeurs sont eprouvees ; mots S avec au moins une valeur non eprouvee ; P ; U.
Ces comptes disent ce que la cle donne, non que chaque mot est juste. Aucune valeur tiree du seul contexte n'entre dans la cle au grade A ; a l'accord des deux solveurs et a deux places, B ; sinon C, ou rien.

**Limites.** Empreintes locales. Tous les agents sont des agents Claude ; les deux solveurs sont du meme modele.
