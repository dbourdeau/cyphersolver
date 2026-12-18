# Pièce 1040 • Série de tests sur la structure

Le fichier NOTES.md expose les résultats et leurs limites. Pour le premier relevé et le détail des numéros, consulter l’autre dossier de l’archive. La visionneuse autonome est livrée séparément. Les scans restent sur la machine du destinataire.

## Données

- bas-photo.txt et marges-photo.txt contiennent les lectures photographiques. wff.txt reprend les nombres du bas avec la variante de la page 8. marges.txt suit les nombres de la page 5.
- Les caractères de crib_patterns.json sont les classes d’égalité des lettres du [texte de la Library of Congress](https://tile.loc.gov/storage-services/service/rbc/rbpe/rbpe06/rbpe061/06101500/06101500.pdf#page=1). Le premier tableau décrit le français et le deuxième l’anglais. On normalise en lettres minuscules sans accents, sans espaces ni ponctuation, puis on numérote les lettres par ordre de première apparition en partant de zéro. Les deux strophes de chaque langue sont jointes dans leur ordre d’impression. On omet les points de suspension et les textes en prose.
- Les fichiers fr.answer, en.answer et de.answer contiennent des textes témoins inventés. Leurs coupures reproduisent les neuf longueurs de la pièce. Aucun extrait ne prétend donner un déchiffrement.
- Les fichiers JSON et TSV produits par les tests sont fournis pour contrôle. Les sorties textuelles brutes des recherches de clé sont des hypothèses mécaniques, sans statut de déchiffrement. Le fichier field_scores.tsv distingue les cas par langue, hypothèse, mode et contraintes. Le caractère # regroupe les chiffres et _ indique un séparateur. Les nombres de 01 à 54 désignent les formes de Friedman.

## Reproduire les calculs

Depuis le sous-dossier structure, avec Python 3.10 ou plus récent et NumPy, lancer `sh calculs.sh`. Le script utilise uniquement les données fournies pour les correspondances, les années et les comparaisons au poème. Il réécrit les tableaux JSON correspondants. Utiliser `python3 verifier.py` pour contrôler les résultats fournis et les totaux de l’analyse.

Pour les essais linguistiques, placer ce sous-dossier dans `targets/winterhalter1855/work/structure` d’une copie de [Cyphersolver](https://github.com/dbourdeau/cyphersolver). Il faut les corpus installés pour fr-modern, en-modern et de-modern, ainsi que NumPy et un compilateur C++17. Lancer `python3 grids.py`, puis `sh more.sh` pour les grilles, ensuite `python3 model.py`, `sh experiment.sh` et `python3 eval_fields.py` pour les substitutions mixtes. Les résultats des méthodes aléatoires peuvent varier selon les bibliothèques et les corpus disponibles. Le test des correspondances est exhaustif et déterministe.
