# PREREG — alignement syllabique nombres ↔ clair, AD Isère 1 J 865 (Lionne, 21/02/1670)

Rédigé le 2026-12-21 à 16:41:22Z (UTC), AVANT toute exécution sur L12-L14. Empreintes des entrées : `frozen/SHA256SUMS`. Empreintes des scripts : en fin de fichier. Protocole reproduit de `1J1300/alignement/PREREG.md` (autre lettre : 1706, autre chiffre ; aucune table n'est reprise de 1 J 1300).

## 1. Objets
- Nombres : `frozen/consensus-strict.txt` (deux lecteurs aveugles accordés). Clair d'époque : `frozen/CLAIR-INTERLIGNE.txt`, L1-L14 (écrit au-dessus de chaque ligne de nombres).
- **Entraînement : L1-L11. Tenues à l'écart : L12-L14. L15 exclue** (pas de clair, 4 nombres). Justification : 1 J 1300 tenait à l'écart 4 lignes sur 16 (25 %) ; ici 3 lignes sur 14 (21 %), dans la fourchette « cinquième à quart », et ce sont les dernières lignes avec clair. L12-L14 = 41 nombres, 89 lettres de clair ; aucun script de mise au point ne les charge (`subtest_cv.py` : `range(1,12)` et `assert max==11`).
- Seuls comptages faits sur L12-L14 avant la mesure (entrées uniquement) : 41 nombres, 0 joker, 32 vus en L1-L11 (24 nombres distincts sur 33), 72 nombres distincts à l'apprentissage.

## 2. Adaptations déclarées par rapport à 1 J 1300
1. Séparateur : les lignes du consensus sont « L<n> : a:b:c » (nombres séparés par « : ») ; le clair est dans un fichier à part, « L<n> : texte », sans « | ». Parsing adapté.
2. Nombres surlignés « N~ » : le suffixe `~` est ignoré pour l'identité du nombre (274~ = 274), mais le nombre est compté et reste dans la mesure ; leur effectif est rapporté en descriptif (9 occurrences dans L1-L14).
3. Jokers : seul `[2{4|6}]` (L11, 2e chiffre douteux) = 1 joker (ni appris, ni prédit, consomme 1 à 4 lettres). Les remarques entre crochets (« [/[tache noire…]] » L7, « [[rature…]/] » L11, L12, L14) ne sont **pas** des nombres : ignorées. Conséquence : 218 nombres en L1-L14 (222 avec L15, conforme à l'annonce). Hypothèse non testée : la « tache noire ronde » de L7 pourrait cacher un nombre ; elle est traitée comme remarque, comme demandé.
4. Normalisation du clair : « & » → « et » (abréviation) ; minuscules ; v→u ; j→i ; accents et tréma supprimés (« païs » → pais) ; espaces, apostrophes, ponctuation, chiffres supprimés ; pas de « ? » dans L1-L14. Orthographe d'époque conservée (pas de modernisation : « mecontentements », « amys », « esté »…). Pas de mots coupés entre lignes (alignement par ligne).
5. Aucun changement d'hyperparamètres ni de mesure (voir §3-4).

## 3. Méthode (identique à 1 J 1300)
Un segment de 1 à 4 lettres par nombre ; même nombre = même segment (argmax des effectifs) ; chaque ligne couvre exactement ses lettres ; Viterbi itératif avec effectifs « leave-one-line-out » ; P(seg|n) = (c(n,seg)+α·B(seg))/(C(n)+α) ; α = 0,2 ; β = 2 ; 25 balayages max ; 30 graines (1…30), meilleur score d'ENTRAÎNEMENT ; support minimal 1. Prédiction : nombre non joker de L12-L14 ayant un segment dans le lexique.
**Mesure (une seule exécution : `scripts/run_mesure.py`)** : placement monotone optimiste maximisant le crédit ; M = lettres créditées / lettres prédites ; C = nombres couverts / TOUS les nombres de L12-L14. 200 témoins « lexique permuté » (graines 1…200) ; 50 témoins « ligne décalée » (réapprentissage complet, graines 1030+, clair de la ligne i+1 en face des nombres de la ligne i, cyclique dans L1-L11).

## 4. Critère et faisabilité (fixé AVANT la mesure)
Sous-test L1-L11 seulement (`subtest_cv.py`, validation croisée 4 plis L1-3, L4-6, L7-9, L10-11, mêmes hyperparamètres, aucun réglage essayé, 100 témoins permutés par pli ; sortie : `sortie/subtest_cv.txt`) : M poolé = 0,444 (92/207), C = 0,75, témoins permutés max 0,181 (moyenne 0,124), marge +0,26 ; plis isolés 0,29 à 0,50.
- **Niveau 0 (critère initial)** : M ≥ 0,85 ET M ≥ max(250 témoins) + 0,30 ET C ≥ 0,40 (rapporté ; sous-test très en dessous : inatteignable probablement).
- **Niveau 1 (« succès partiel de l'alignement »)** : M ≥ 0,35 ET M ≥ max(250 témoins) + 0,15 ET C ≥ 0,40 — mêmes seuils qu'en 1 J 1300, sous la valeur du sous-test (0,44) et au-dessus du hasard (≈ 0,12-0,18).
- **Niveau 2 (indice, non concluant)** : M strictement supérieur à tous les 250 témoins, sans niveau 1. Sinon : non concluant / négatif.
- **Faisabilité : FAISABLE.** 32 des 41 nombres de L12-L14 sont déjà vus à l'apprentissage (C plafond ≈ 0,78 ≥ 0,40) ; ≈ 60-70 lettres prédites attendues, ce qui est petit mais suffit pour séparer M ≈ 0,35+ de témoins ≈ 0,1-0,2. Réserve : à ce volume, l'écart-type de M est large (≈ ±0,06 de loi binomiale) ; l'échec du niveau 1 resterait possible et serait rapporté tel quel.
- Dans tous les cas, classe honnête : « clé partielle, non validée » (pas de paires par nombre ; clair de même main que les nombres ; le texte est déjà lu par l'époque).
- Une seule exécution ; échecs et écarts rapportés ; si le script plante avant toute sortie, correction sans toucher au PREREG, et signalement.

## 5. Après la mesure (post hoc)
`KEY-PARTIELLE.tsv` sur L1-L14, étiquetée « post hoc, non mesuré ». Diagnostic descriptif : nombres répétés, ressemblance des mécanismes statistiques avec 1 J 1300 (sans mélanger les tables). `scripts/subtest2.py` est une copie de 1 J 1300 NON utilisée ici.

## Empreintes des scripts
- ae7154b1984fe4001e2cb58b5a1e98ad87c45d060cddd08f1032bc5d56eb268c  align_lib.py
- 9c23415a05136872091587fb19643cd86087b420502c742c9993ac937df565d1  run_mesure.py
- 8df08f54ec51fb1d4aadc5471908949c0ed6ba24f45d46c3a754276a874b0227  subtest_cv.py
- 42d2a15c4389aa10c0d2568a58512eda62d8ec6d59fbd8eb48f8022e5386c4f5  key_post.py
