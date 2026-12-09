# PREREG C — Van der Tocht → Fagel 1676-77 (NA 3.01.18 inv. 270) : mesure sur v0089 page gauche
Rédigé le 2026-12-08 par l'agent 🔓 (étape 2), AVANT toute ouverture de v0089 (ni vignette, ni recadrage, ni planche).
Le script de recadrage (crop.py) n'autorise que v0149 tant que ce PREREG n'est pas horodaté.

## 1. Objets figés (sha256 dans PREREG-C.sha256)
- Table de clé : `../c/TABLE-CLE-v4.tsv`, sha256 `3cc6e12517b98b914aadc11d0a77ac79d552c86d6ef8be82d8b0e1fa59395691`
  (gelée à 12:17 UTC, c2/TABLE-GEL.sha256). On n'y touche plus. 173 lignes ; 171 codes retenus par le décodeur
  (317 et 355 « inconnu » = absents) : 73 codes-mots (mot + nom), 98 codes-lettres.
- Décodeur et métrique : `measure.py` (figé AVANT l'ouverture de v0149 : c2/FREEZE-1-avant-v0149.sha256, 12:21 UTC).
- Corpus du modèle de langue : `CORPUS-LM.txt`, produit par `build_corpus.py` : lectures Paets 1674-1675 (b2/corpus_ref_paets_readings.txt,
  autre auteur, inv. 385) + gloses d'époque des seules pages d'apprentissage (c/TRANSCRIPTION-*.txt, TRANSCRIPTION-v0108.txt,
  TRANSCRIPTION-v0158-0159.txt). Rien de v0149 ni de v0089. 24 528 caractères.
- Graine : 20261208 (témoins ; tirage des 20 valeurs : graine 20261208 × 1000003 + rang du groupe, apparié entre tables).
- Étalonnage : `TRANSCRIPTION-v0149d.txt` (sha256 601ec82b…, figée 12:26 UTC) et sa sortie `ETALONNAGE-v0149d.txt`.
- Débogage fait AVANT v0149, sur une page d'apprentissage (v0156 d) : `debug/dbg-v0156d.txt`, `debug/measure_median.py` (voir § 5).

## 2. Décodeur (polyvalence)
- Valeurs candidates d'un code = toutes les valeurs attestées dans la table (séparées par « / »), repliées (minuscules, sans accents,
  ij → y, lettres seules, espaces retirés).
- Segment = suite de groupes chiffrés consécutifs non interrompue par du clair (une fin de ligne sans clair ne coupe pas).
  Un groupe absent de la table ou illisible coupe le segment.
- Modèle de langue : n-grammes de caractères d'ordre 5, Witten-Bell interpolé, appris sur CORPUS-LM.txt sans espaces
  (les frontières de mots sont inconnues dans les suites de lettres chiffrées).
- Choix des valeurs : Viterbi exact par sous-segment, objectif Σ log P(valeur | 4 caractères précédents) − Σ log P0(valeur)
  (P0 = probabilité de la valeur seule ; ce terme retire le biais de longueur, par exemple « in » contre « hadde »).

## 3. Métrique S (unique, décisive)
Pour chaque groupe couvert : score(v) = log P(v + 4 caractères suivants | 4 précédents) − log P0(v), les autres groupes gardant la
valeur choisie. Le groupe est un SUCCÈS si la valeur choisie bat STRICTEMENT chacune de 20 valeurs tirées au hasard parmi les valeurs
distinctes de la même classe (mots / lettres), différentes de la valeur choisie.
S = succès / TOUS les groupes transcrits. Comptent comme échecs : groupe absent de la table, groupe illisible, groupe seul entre deux
passages en clair (aucun contexte : égalité, donc pas de victoire stricte).
Pourquoi cette forme : contrairement à la métrique lexicale B2 (qui acceptait les permutations de codes-mots), un mot juste placé
au mauvais endroit perd contre des valeurs aléatoires, et une table permutée donne un texte sans contexte cohérent. Le terme P0 évite
qu'un mot court gagne par sa seule brièveté.

## 4. Témoins
200 tables : dans chaque classe (mots + noms ; lettres), toutes les valeurs (toutes les cases de valeur, polyvalentes comprises) sont
mélangées puis redistribuées, chaque code gardant son nombre de valeurs (structure de polyvalence conservée). Même décodeur, même
tirage apparié des 20 valeurs, même S.

## 5. Règle fixe (REGLES-AGENTS-VEILLE, jamais assouplie, une seule exécution)
**PASS si S ≥ 0,85 ET S ≥ meilleur des 200 témoins + 0,30. Sinon FAIL.** Pas de re-mesure, pas de changement de critère, de métrique,
de table ni de transcription après ouverture de v0089. La portion mesurée est grillée.
Note de transparence : la variante « bat la médiane des 20 » (debug/measure_median.py) a été essayée sur la page d'apprentissage
v0156 d AVANT l'étalonnage ; elle donnait des témoins trop hauts (max 0,73 pour S 0,97) et ne séparait pas. La version stricte,
écrite la première, a été gardée telle quelle. Aucun réglage n'a été fait après l'étalonnage.

## 6. Résultat de l'étalonnage (v0149 d, page tenue à l'écart, jamais apprise)
- 🔴 Constat : v0149 d n'a PAS de gloses interlignes suivies (8 groupes glosés en haut de page). Le déchiffrement d'époque y est écrit
  à part, dans la marge gauche et au bas de la page, d'une autre main. L'exactitude ne porte donc que sur 28 jetons
  (gloses interlignes + passages de marge nettement ancrés) : indicative.
- 85 segments, 917 groupes, couverture de la table 0,951.
- **S(vraie table) = 0,422** ; témoins : min 0,050, médiane 0,085, p99 0,116, **max 0,121**.
- Détail (non décisif) : lettres 350/670 = 0,52 ; codes-mots 37/202 = 0,18 ; absents 0/45.
- Exactitude contre les gloses (non décisive) : accord caractères 0,956 ; jetons exacts 24/28.
- Lecture : la métrique sépare nettement la vraie table des témoins (écart 0,30 tout juste atteint : 0,422 contre 0,421 requis). Mais
  le seuil absolu 0,85 est hors de portée : les codes-mots isolés entre deux passages en clair n'ont aucun contexte (toujours échec),
  et un code-mot juste bat rarement les 20 mots tirés au hasard (le modèle de caractères, appris sur 24 000 caractères, départage mal
  « van », « en », « te », « dat »).

## 7. Prédiction écrite d'avance
**Le critère NE sera PAS atteint sur v0089 g : FAIL attendu.** Attendu : S entre 0,30 et 0,50 si la page est du même type que
v0149 d (S plus haut si la page a surtout de longues suites de lettres) ; meilleur témoin entre 0,10 et 0,20 ; l'écart de 0,30 sera
peut-être atteint, le seuil 0,85 ne le sera pas. Un PASS serait une surprise à examiner, pas un succès attendu.
Conséquence : quelle que soit la lecture faite ensuite, la clé n'est PAS validée par cette mesure. La lecture de v0089 g sera une
**lecture partielle expliquée** (sûr / {probable} / [restitué] / ‹irrésolu›), pas « lu ».

## 8. Portion testée et règles de transcription
- Portion : **v0089 page gauche ENTIÈRE**, tous les groupes chiffrés, dans l'ordre, au même format que TRANSCRIPTION-v0149d.txt,
  SANS gloses (s'il y a des gloses d'époque, elles ne sont pas relevées avant la mesure).
- Groupe illisible (déchirure, tache, reliure, chiffres indéchiffrables) : écrit « ? » ; il compte au dénominateur comme échec.
  Groupe douteux mais lisible : lecture la plus probable, sans marque. ꝏ écrit 0 (ꝏꝏ = 00) ; codes à points entre accolades.
- La transcription est figée (sha256) AVANT le lancement unique :
  `/usr/bin/python3 -I measure.py ../c/TABLE-CLE-v4.tsv CORPUS-LM.txt TRANSCRIPTION-v0089g.txt --decode > MESURE-C.txt`

## 9. Après la mesure
Lecture de v0089 g (notation sûr / {probable} / [restitué] / ‹irrésolu›) ; « sûr » = code à statut sûr et valeur unique dans la table,
ou valeur polyvalente imposée sans ambiguïté par le contexte ; part des mots sûrs sur ≥ 300 caractères si atteinte. Puis, selon le
budget, autres pages non glosées avec la table gelée, SANS nouvelle mesure. Images NA privées : jamais copiées dans un livrable public.
Rien envoyé, rien publié, aucune PR.
