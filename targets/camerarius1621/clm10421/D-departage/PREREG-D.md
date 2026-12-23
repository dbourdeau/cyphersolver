# PREREG D — départage par une troisième lecture (v73-77, 22/12/2026)
Écrit et haché avant l'appel du troisième lecteur. **Déjà vu par l'opérateur (un modèle, Claude)** : A, B, clé, lectures L1/L2, image v73 : il n'est pas aveugle ; le lecteur C l'est. Gel local, sans horodatage externe.
Clé inchangée : B-mesure-cle/cle-etendue.json, champ « lettres » (sans 15). L1, L2 et la règle de PREREG-C inchangés. Aucun nouveau lecteur de texte.

## Lecteur C
Un sous-agent neuf, images natives (1251 px, pleine définition servie). Il reçoit entree-C.txt : vue, ligne, contexte en clair, rang. Ni clé, ni lettres, ni valeurs A et B. Une seule passe, sans relance sur le fond. Portée : positions-lettres non ACCORD des mots PROBABLES + les séries ayant une position OUVERTE (9 au décompte de lecture-regle.tsv : S9 S25 S30 S33 S47 S50 S88 S94 S103 ; la consigne disait 10, écart signalé).
Mode R (rang) : nombre précédent | cible | suivant. Mode G : groupe entier (séries ouvertes, et cas où A et B n'ont pas le même compte de nombres).

## Règle
1. C douteux (« ? ») ou illisible : aucun changement.
2. Mode R : valable seulement si le voisin précédent ou suivant rendu par C est celui de A ou de B ; sinon aucun changement. Sans voisin numérique (S18, S30) : pas de contrôle.
3. Mode G : alignement du groupe C sur les colonnes A/B (coût 0 si égal à A ou B, 0,9 substitution, 1 insertion/suppression ; à égalité, substitution d'abord).
4. Position non ACCORD : C = A ou C = B → ACCORD sur cette valeur (2 sur 3). C absent là où A ou B est absent → position supprimée, aussi dans L1 et L2. C différent des deux → aucun changement.
5. Position déjà en ACCORD, rejugée seulement dans les séries ouvertes : C net et différent, ou absent → ACCORD perdu.
6. Nombre vu par C seul : +1 position OUVERTE.
7. Puis règle PREREG-C telle quelle : SÛR = ACCORD + lettre de la clé = lettre des deux lecteurs + même mot ; PROBABLE = même lettre, même mot, une condition manque ; OUVERT = reste.
Conséquences connues : un mot contenant 15 reste PROBABLE (15 hors clé, T1 échoué) ; une série ouverte parce que L1 et L2 coupent autrement reste OUVERTE même si les nombres sont confirmés.

## Publication
Ancien et nouveau décompte, positions et mots. Codes à part (59 positions, statuts inchangés, non relus). Décompte strict selon juel1647 : mots lus / (mots + codes), codes comptés comme trous ; donné avec SÛRS seuls (chiffre principal) et SÛRS+PROBABLES. T1 et T2 restent ÉCHOUÉS et sont dits tels.
Contrôle du programme : sans lecture C il doit redonner 256/67/52 et 18/46/11.
