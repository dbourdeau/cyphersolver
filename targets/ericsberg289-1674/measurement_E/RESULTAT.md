# RESULTAT — la table v2 (21/10, 30/10, 18/11/1674) prédit-elle les gloses de la pièce E (2/12/1674, image 135) ?
Vol. 289 Ericsberg (Riksarkivet, A0040370). On mesure l'accord avec une vérité extérieure PARTIELLE : les gloses d'époque, d'une main non identifiée, lues par deux lecteurs aveugles. On ne mesure pas l'accord avec un clair.

**Classe : gloses prédites : table partiellement validée.** Le critère fixé d'avance (PREREG.md, haché d3b41e08…) est atteint pour A et pour B. Rien n'est « lu » ni « déchiffré » : une glose n'est pas un clair.

## Table v2 (FAIT, sortie/table_v2.json)
- Apprise sur 11 pages (P109-P132), lecteurs A et B, avec la méthode de mesure-D : 648 groupes glosés, gloses douteuses au poids 0,5.
- **151 nombres connus**, dont 22 nuls, 83 lettres, 19 digrammes et 20 valeurs de 5 lettres ou plus (par ex. 1009 armee, 967 ambassade, 2869 province).
- Par rapport à la table de mesure-D : 103 entrées identiques, 7 changées, 41 ajoutées, 13 retirées.
- Deux écarts sont documentés :
  - le « ( » que A met en tête d'arc est retiré ;
  - une glose marquée barrée, raturée ou illisible est exclue.

## Validation croisée : une pièce de côté, trois tours (portion et notation de E)
| tenue à l'écart | A | B | meilleur témoin |
|---|---|---|---|
| 21/10 | 0,726 | 0,752 | ≤ 0,238 |
| 30/10 | 0,673 | 0,647 | ≤ 0,270 |
| 18/11 | 0,624 | 0,589 | ≤ 0,220 |

En poolant les trois tours : 1195/1804 = 0,662, contre 0,174 au mieux pour les témoins permutés et 0,231 pour le témoin « fréquences ». La mesure est **faisable**.

## Faisabilité à la taille de E et critère
- Sans les gloses, E compte 22 groupes et 72 nombres. Parmi eux, 43 (A) et 40 (B) sont connus de la table v2.
- Simulation à 30 connus : le max des 200 témoins vaut au plus 0,400 (q99), l'accord réel a une médiane de 0,667, et la puissance du critère est de 0,95. Sur 12 000 tirages, aucun faux positif. Mesure **faisable**.
- **Critère, pour chaque lecteur** : accord ≥ 0,50, ET accord ≥ meilleur témoin + 0,15, ET au moins 30 connus.

## Mesure unique (sortie/mesure_E_brut.txt, un run)
| lecteur | groupes | connus | corrects | accord | témoins max / fréq. | rang | critère |
|---|---|---|---|---|---|---|---|
| A | 18 | 37 | 24 | **0,649** | 0,216 / 0,108 | 0/200 | atteint |
| B | 18 | 33 | 22 | **0,667** | 0,273 / 0,091 | 0/200 | atteint |

Gloses sûres : 0,85 (A) et 0,80 (B). Gloses douteuses : 0,54 et 0,61. Groupes lettre à lettre : 13/15 et 10/10. Groupes mixtes : 0,52 et 0,55.

**Attache des gloses (descriptif, hors critère).** Si la glose est rattachée au groupe d'avant ou d'après, l'accord tombe à 0,08-0,16, sous les témoins. ANALYSE : sur E, le rattachement au groupe du dessous, celui de B, est le seul cohérent avec la table. En portion « règle D » (nombres confirmés par l'autre lecteur), on obtient A 0,636 et B 0,682, sur 22 connus chacun.

## Écarts (rapportés, verdict inchangé)
- Chez B, la glose de g20 contient une remarque, normalisée en lettres. Le groupe n'a aucun connu, donc l'effet est nul.
- Analyse post hoc : sans g18 (1009 → armee, appris sur D), A est à 22/35 = 0,629 et B à 20/31 = 0,645.
- La mesure n'a eu lieu qu'une fois et rien n'a été ajusté après. Les horodatages manuels du LOG ont été corrigés dans le LOG lui-même.

## Limites
- La portion est très petite : 33-37 connus, 18 groupes. L'incertitude est large : en simulation à 30 connus, l'accord réel a un q05 de 0,49 pour une médiane de 0,67.
- Plus de la moitié des gloses de E sont douteuses.
- La main de la glose n'est pas identifiée : la glose peut elle-même être fausse.
- A et B lisent les mêmes groupes : la réplication porte sur la lecture, pas sur des données indépendantes.
- La notation est tolérante (0 à 4 lettres par nombre), calibrée par les témoins.
- Les mots du nomenclateur restent mal couverts : 1 connu sur 2 groupes « mot », et 0 correct.
- Divulgation : des gloses de E étaient connues de l'orchestrateur et citées dans la consigne. Elles n'ont pas servi à l'apprentissage, qui est automatique sur des fichiers gelés.
- La pièce E est désormais grillée.

## Suite
- Faire lire en aveugle une pièce nouvelle, plus longue, et la mesurer avec la table v2 gelée.
- Relire les 10 positions en désaccord de consensus-E.
- Couvrir les nombres à 4 chiffres (1746, 2308, 2998…) et les mots isolés. HYPOTHÈSE à tester : les gloses du vol. 290/269 pourraient y aider.
