# PREREG — alignement syllabique nombres ↔ clair, AD Isère 1 J 1300

Rédigé le 2026-12-21 (UTC), AVANT toute exécution sur L13-L16. Empreintes des entrées : `frozen/SHA256SUMS`. Empreintes des scripts : en fin de fichier.

## 1. Objets comparés
- Nombres : `frozen/consensus-strict.txt` (consensus des deux lecteurs aveugles). Clair : `frozen/CLAIR-INTERLIGNE.txt` (écrit de la même main au-dessus de chaque ligne de nombres).
- Entraînement : L1-L12. Tenues à l'écart : L13-L16. L17 exclue. Les lignes L13-L16 ne sont lues par aucun script de mise au point (sous-test = `subtest.py`, `subtest2.py`, qui chargent `range(1,13)` et vérifient `max==12`). Seul comptage fait sur L13-L16 avant la mesure : nombre de nombres/jokers/lettres par ligne (59 nombres dont 5 jokers ; Brice avait annoncé 61 : l'écart de 2 est signalé, c'est 59 qui est utilisé).
- **Jokers (nombres)** : tout jeton entre crochets du consensus (désaccord A/B, incertain, ou lecture {a|b} chez un seul lecteur) = nombre inconnu. `[475|269/175|263]` (L8) = 2 jokers (les deux lecteurs lisent deux nombres). Un joker occupe une position, consomme 1 à 4 lettres, n'apprend rien, n'est pas prédit.
- **Normalisation du clair** (figée) : on retire le commentaire entre crochets de L3 (« 1re lettre … biffée/surchargée ») ; on garde le contenu de `[d?u?]` en L4 (lettres d, u + 2 jokers) ; minuscules ; v→u ; j→i ; « ij » reste « ij » (aucune occurrence) ; accents supprimés ; espaces, tirets, ponctuation et chiffres supprimés (le « 26 » de L5 est ignoré) ; mots coupés recollés (campagne = « camp » en fin de L6 + « agne » en début de L7 : chaque morceau reste dans sa ligne, puisque l'alignement est par ligne) ; `?` = lettre joker (reconnue par n'importe quelle lettre prédite ; non apprise).

## 2. Méthode (finale)
Modèle : chaque nombre → un seul segment de 1 à 4 lettres ; même nombre = même segment (lexique déterministe lu par argmax des effectifs d'alignement) ; un segment peut porter plusieurs nombres ; chaque ligne de nombres couvre exactement les lettres de sa ligne de clair.
Optimisation : « Viterbi itératif » avec effectifs « leave-one-line-out » : initialisation par découpage aléatoire (graine) respectant la somme ; puis balayages (ordre aléatoire des lignes) où l'on retire une ligne des effectifs, on la réaligne par Viterbi (programmation dynamique) avec
P(seg|n) = (c(n,seg) + α·B(seg)) / (C(n) + α), B(seg) = (f(seg) + β·Q(seg)) / (F + β), Q = prior longueur × lettres (fréquences du clair d'entraînement) ; jokers et segments contenant `?` : score log B.
Paramètres : α = 0,2 ; β = 2 ; 25 balayages max ; 30 graines (1…30), on garde celle de meilleur score d'ENTRAÎNEMENT ; support minimal = 1 (un nombre vu une seule fois a un segment appris, marqué fragile).
Prédiction : nombre non joker de L13-L16 ayant un segment dans le lexique → segment ; sinon inconnu.

## 3. Mesure officielle (une seule exécution : `scripts/run_mesure.py`)
- **Placement** : pour chaque ligne de L13-L16, les jetons sont placés de façon monotone sur le clair réel (un jeton non couvert ou joker prend 1 à 4 lettres, un jeton couvert aussi ; la ligne est couverte exactement) ; crédit = longueur du segment prédit si sa longueur est celle effectivement consommée ET s'il est identique aux lettres (les `?` du clair acceptent tout). Le placement maximise le crédit : la mesure est donc **optimiste** (une prédiction fausse en longueur ne décale pas les autres), de la même façon pour les témoins.
- **M** = lettres créditées / lettres des segments prédits (nombres couverts). **C** = nombres couverts / TOUS les nombres de L13-L16 (jokers au dénominateur).
- **200 témoins « lexique permuté »** : les segments du lexique appris sont redistribués entre les mêmes nombres (graines 1…200). **50 témoins « ligne décalée »** : ré-apprentissage complet (même méthode, 30 graines propres 1030…, par témoin) sur L1-L12 où le clair de la ligne i+1 est opposé aux nombres de la ligne i (cyclique dans L1-L12, sans toucher à L13-L16), puis évaluation sur le vrai L13-L16.

## 4. Critère (fixé après le sous-test, avant la mesure)
Sous-test (L1-L12 seulement, validation croisée 4 plis, plis L1-3, L4-6, L7-9, L10-12, 100 témoins permutés par pli ; `subtest2.py`) : avec α=0,2, β=2, 20 graines, M poolé = 0,36 pour 74/156 nombres couverts (C ≈ 0,47) ; M maximal des témoins permutés = 0,145 (moyenne 0,10) ; marge ≈ +0,21. Les plis isolés vont de 0,18 à 0,50 selon l'effectif (6 à 26 nombres couverts). Autres réglages essayés : M poolé 0,28-0,37, marge 0,10-0,21 ; le meilleur M d'aucun réglage n'approche 0,85, car plus de la moitié des nombres n'apparaissent que 1-2 fois et l'alignement d'une occurrence unique reste ambigu ; avec 12 lignes d'entraînement au lieu de 9 on peut attendre un peu mieux, pas un doublement. Le seuil initial (M ≥ 0,85 et marge ≥ 0,30) est donc inatteignable avec ces données ; il est conservé comme « niveau 0 » à titre de rapport, mais le critère de succès est corrigé :
- **Niveau 0 (critère initial de Brice)** : M ≥ 0,85 ET M ≥ max(M des 250 témoins) + 0,30 ET C ≥ 0,40 (rapporté, attendu non atteint).
- **Niveau 1 (critère corrigé, « succès partiel de l'alignement »)** : M ≥ 0,35 ET M ≥ max(M des 250 témoins) + 0,15 ET C ≥ 0,40. Ces seuils sont posés en dessous de la valeur de sous-test (0,36) mais au-dessus du niveau du hasard (témoins ≈ 0,10-0,15), et la marge de 0,15 est inférieure à la marge observée (0,21).
- **Niveau 2 (« indice, non concluant »)** : M strictement supérieur à tous les 250 témoins, sans atteindre le niveau 1.
- Sinon : « non concluant / négatif ».
Dans tous les cas, la classe honnête reste « clé partielle, non validée » : aucun niveau ne valide une clé (pas de paires par nombre, clair de même main).
Une seule exécution ; échecs et écarts rapportés ; si le script plante avant toute sortie, correction sans toucher au PREREG, et signalement.

## 5. Après la mesure (post hoc)
`KEY-PARTIELLE.tsv` à partir de L1-L16, étiqueté « post hoc, non mesuré ».
- scripts/align_lib.py : b4ea0de9fb43322ffd209102cca21601ccae485bf9de101639f51e2b478b00d7
- scripts/run_mesure.py : 890a79742de761395c7916278fe7a10cf1af02fb93ab6d9e9e6dfb4ea5f76f16
- scripts/subtest.py : d9add78e028e7b37115b383ecf536df1c9aa271c83d866e9d1817287b4065c5e
- scripts/subtest2.py : fa8e4c81a8eced9655e07c4959220b05eee1af8af6ac03b151910919b69601df
