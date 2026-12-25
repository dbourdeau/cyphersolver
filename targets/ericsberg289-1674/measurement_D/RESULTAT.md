# RESULTAT — une table apprise sur les lettres du 21/10 et du 30/10/1674 prédit-elle les gloses de la pièce D (18/11/1674) ?
Vol. 289 Ericsberg (Riksarkivet, A0040370). La mesure porte sur une vérité extérieure PARTIELLE (les gloses d'époque, d'une main non identifiée, lues par deux lecteurs aveugles). Elle ne porte pas sur un clair.

**Classe : gloses prédites : table partiellement validée.** Le critère fixé d'avance est atteint pour les deux lecteurs. Ni « lu », ni « déchiffré » : une glose n'est pas un clair.

## Table apprise (FAIT, sortie/table_apprise.json)
Source : P109, P111, P112 et P123, P126, P127, lecteurs A et B. On a gardé tous les groupes glosés (337 items, gloses douteuses au poids 0,5), sans exiger l'accord de A et B. Modèle : chaque nombre prend une valeur de 0, 1, 2-4 lettres ou un mot entier ; le groupe est aligné sur sa glose, et l'apprentissage se fait par EM. La table compte **123 nombres connus** :
- 18 nuls ;
- 73 lettres (ex. 11, 117, 187, 224 → a ; 88 → e ; 103 → o ; 107 → r ; 294 → t) ;
- 11 digrammes (25 → ss, 134 → ck, 265 → ll, 366 → tt) ;
- environ 20 syllabes longues ou mots (777 alliance, 1281 efter, 1495 den, 1636 engagement…).

La version v1 a été écartée avant D : 32 y sortait comme nul. Le détail est dans LOG.md.

## Validation croisée (avant D, même portion et même notation)
Pour chaque sens, l'accord est donné par lecteur, avec le meilleur témoin entre parenthèses :
- 21/10 → 30/10 : A 0,670, B 0,650 (témoins ≤ 0,279) ;
- 30/10 → 21/10 : A 0,735, B 0,727 (témoins ≤ 0,258).

Poolé : 546/784 = 0,696. Témoins sur 200 permutations, graine 20261221 : max 0,204. Témoin « fréquences » (lettre « a ») : 0,264. **Faisable** (0,696 > 0,264 + 0,15).

## Critère (PREREG.md, haché 42f33316…)
Pour chaque lecteur, trois conditions :
- accord ≥ 0,50 ;
- accord ≥ meilleur témoin + 0,15 ;
- au moins 80 nombres connus.

Si A et B réussissent, la table est partiellement validée. Sinon, le résultat est non concluant.

## Mesure unique sur D (sortie/mesure_D_brut.txt)
Portion : groupes glosés dont la suite de nombres figure à l'identique chez l'autre lecteur ; chaque lecteur est noté sur sa propre glose.

| lecteur | groupes | nombres | connus (couv.) | corrects | accord | témoins max / fréq. | rang | critère |
|---|---|---|---|---|---|---|---|---|
| A | 146 | 602 | 380 (0,63) | 239 | **0,629** | 0,184 / 0,208 | 0/200 | atteint |
| B | 143 | 595 | 375 (0,63) | 218 | **0,581** | 0,184 / 0,219 | 0/200 | atteint |

Détail par type de groupe et par qualité de glose :

| | A | B |
|---|---|---|
| groupes lettre à lettre | 0,70 | 0,64 |
| groupes mixtes | 0,62 | 0,57 |
| mots isolés (5 connus) | 0/5 | 1/5 |
| gloses sûres | 0,77 | 0,74 |
| gloses douteuses | 0,57 | 0,51 |

Les gloses douteuses font environ les deux tiers des groupes de D. Avec la notation stricte, pour référence, A est à 49/380 et B à 42/375 : c'est cette notation qui écrasait le signal dans la mesure de P112.

## Écarts (rapportés, sans changement du verdict)
- Le lecteur B écrit « barré(e) », « illisible » ou « mot raturé illisible » dans le champ glose. La règle d'exclusion ne visait que « biffé ». 12 groupes de B ont donc été notés (29 connus, 13 corrects). Sans eux, B passerait à 205/346 = 0,592 (analyse post hoc). Aucun cas chez A.
- L'accord sur D est en dessous de la validation croisée (0,58-0,63 contre 0,65-0,74). C'est cohérent avec la part plus forte de gloses douteuses. Ce n'est pas mesuré.
- Les mots isolés de D ne sont presque jamais prédits : 1009, 1283, 1777 sont absents de la table.

## Limites
- Les gloses sont douteuses pour près de la moitié en apprentissage et pour les deux tiers en D.
- La notation est tolérante : chaque nombre peut couvrir 0 à 4 lettres. Elle est calibrée par les témoins, mais elle reste généreuse.
- Les découpes en groupes diffèrent entre A et B.
- La table est apprise sur 337 items, dont la moitié en double (A et B lisent les mêmes groupes). Les comptes par nombre restent faibles.
- La main de la glose n'est pas identifiée : la glose peut être fausse elle-même.
- Divulgation (voir PREREG) : l'orchestrateur avait vu quelques gloses de D. Elles n'ont pas servi à l'apprentissage.
- La pièce D est maintenant grillée pour toute mesure future sur ses gloses.

## Suite
- Relire les 19 nombres en désaccord de consensus-D.
- Faire lire les images 133-136 en aveugle : ce serait une nouvelle portion tenue à l'écart, avec la table gelée telle quelle.
- Pièce E.
- Étendre la règle d'exclusion à « barré/illisible » dans un nouveau PREREG.
- Le nomenclateur à 4 chiffres reste à couvrir.
