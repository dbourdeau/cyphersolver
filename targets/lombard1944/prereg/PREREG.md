# PREREG — Radio « Lombard » (Vercors → section F, 23/6/1944) : reprise du 29/11/2026

Ce protocole est écrit **avant tout calcul sur le chiffré réel** dans ce dossier. Il est gelé dans `gel/MANIFEST.sha256`,
horodaté par FreeTSA (RFC 3161). Il complète l'essai du 25-26/11 (`../ww2-lombard-vercors/`, PREREG a7f0c7d6…) sans le
modifier.

## 0. Ce qui est déjà acquis (et ce qui ne l'est pas)
- **Le contenu du message n'est pas une lecture nouvelle.** Le clair a été déchiffré en 1944 et tapé sur la feuille
  SHD 4082 ; Schmeh l'a publié en 2022. C'est un déchiffrement d'époque, donc **EXISTING**. Seule la **clé**
  (ou le système) peut être un apport : Schmeh 2022 écrit que la méthode est inconnue, et aucune solution n'a été
  trouvée (vérifié le 29/11).
- L'essai précédent exclut la double transposition par colonnes ordinaire pour des clés de 5 à 30 lettres et pour
  des clés égales jusqu'à 45 lettres (variantes V320, VSGB, et 325 avec groupe rayé). Il exclut aussi le poème
  d'Albertelli, mais pas sur la variante avec groupe perdu. Les clés de plus de 30 lettres ne sont pas exclues :
  la méthode d'alors n'y voyait plus rien.
- Le développement de la méthode s'est fait **uniquement sur des chiffrés synthétiques** fabriqués à partir du clair
  (`scripts/dev/`). Le chiffré réel n'a pas été lu par ces scripts.

## 1. Données gelées
- Transcriptions : `transcription/` (SHA256SUMS du 25/11, revérifié le 29/11), plus `VERIFICATION-2911.md`.
- Corps du chiffré : 320 lettres, sans WMDAQ (au début et à la fin) ni SGBEZ.
- Variantes :
  - **V320** : le corps tel quel.
  - **VGAP** : 5 lettres perdues `?????` insérées après XDNBT (positions 50 à 54), soit 325 lettres.
  - **VSGB** : SGBEZ placé en tête (approche A seulement).
- Clair : 319 lettres (canonique). Avec V320 il manque 1 lettre, avec VGAP il en manque 6. Le score tolère ces
  insertions et suppressions.
- **Portion tenue à part** : 32 positions du clair (10 %), tirées par `random.Random(19440623).sample(range(319), 32)`
  (`common.holdout()`). Ces lettres sont remplacées par « . » dans tout ce qui sert à chercher (`train_plain()`).
  Elles ne servent qu'à la mesure unique (§ 4).

## 2. Système supposé
Double transposition par colonnes, de type SOE/BCRA :
- le clair est écrit en lignes sous K1, puis lu par colonnes dans l'ordre de K1 ;
- le résultat est écrit en lignes sous K2, puis lu de même ;
- les grilles sont incomplètes : les colonnes longues sont à gauche ;
- K1 et K2 sont quelconques. Les permutations sont cherchées directement, sans passer par un mot-clé.

## 3. Attaques (dans cet ordre)
**A. Clé-poème d'Albertelli** (`scripts/a1_albertelli.py`). Clés fixes, aucun réglage.
- Formes : « nature couleurs le le coucher tout » (29 lettres, Thomas) et « … couleur … couche … » (27 lettres, Bärtl).
- Conventions : K1 = K2 = clé entière, puis coupes aux frontières de mots dans les deux ordres.
- Variantes : V320, VGAP et VSGB.
- Mesure : accord aligné sur les lettres d'entraînement.

**B. Clair connu, recherche en faisceau** (`scripts/beam.c`, `scripts/run_grid.py`).
- Tous les couples (k1, k2) de **5 à 50**, sur V320 puis VGAP, avec B = 2000 et graine k1·100 + k2.
- Pour chaque couple, on retient K2, K1 et l'**accord LCS d'entraînement** : la plus longue sous-suite commune
  (bande ±10) entre le déchiffrement et le clair d'entraînement, divisée par le nombre de lettres connues.

**Calibration**, faite après le gel et avant le balayage réel (`scripts/calibrate.py`, `scripts/synth.py`).
- Les chiffrés synthétiques sont faits du clair réel avec des clés aléatoires.
- Modèle V320 : 1 lettre insérée dans le clair et 10 lettres du chiffré remplacées. 60 cas, graine 1.
- Modèle VGAP : 6 lettres insérées dans le clair, 10 lettres remplacées, et les lettres 50 à 54 rendues inconnues.
  30 cas, graine 2.
- On rapporte le taux de réussite (accord LCS ≥ 0,85) par bande de longueur (5-20, 21-35, 36-50).
- **Une bande où la calibration réussit dans moins de la moitié des cas est déclarée « aveugle ».** Un échec réel
  dans cette bande n'exclut rien.

**Témoins de recherche** (`scripts/null_shuffle.py`). On lance la même recherche sur 20 permutations aléatoires du
chiffré réel. Cela donne la distribution de l'accord LCS quand il n'existe aucune solution.

## 4. Critères (fixés maintenant)
- **Candidature** : un couple dont l'accord LCS d'entraînement atteint **0,85 ou plus** (approche A : accord aligné
  d'entraînement ≥ 0,85). Le meilleur candidat, et lui seul, passe à la mesure.
- **Mesure unique** (`scripts/measure.py`, verrou `mesure/VALIDATION-FAITE`). On calcule l'accord aligné sur les
  32 positions tenues à part, et l'on compare à **200 témoins** : des clés aléatoires de mêmes longueurs, sur la même
  variante, mesurées de la même façon.
- **Réussite** : accord **≥ 0,85 ET ≥ meilleur témoin + 0,30**. L'accord en mots n'est pas décisif.
- Sans candidat, aucune validation n'est lancée et la portion reste intacte.
- **Règle de Daniel** : sans objet pour le contenu, déjà lu en 1944. En cas de réussite, la fiche donnera
  sûrs / {probables} / [restitués] / ‹irrésolus› pour les lettres du chiffré que la clé n'explique pas (erreurs de
  Morse, groupe perdu).

## 5. Écarts interdits et budget
- Aucun réglage des paramètres après avoir vu le chiffré réel.
- Si la calibration montre une bande aveugle, on le dit. Toute nouvelle méthode exigera un nouveau PREREG.
- Budget de calcul : environ 2 h sur 4 cœurs, avec `nice`.
- Hors périmètre, à dire dans le résultat :
  - grilles à cases blanches et lectures en zigzag (WOK) ;
  - nulles insérées au milieu du texte ;
  - clés de plus de 50 lettres.
