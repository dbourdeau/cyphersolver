# PREREG v2 — inv. 363 — lettre tenue à l'écart L0109 — 04/12/2026 (N09 brûlée, PREREG-N09 = ÉCHEC, non refait)

Lettre tenue à l'écart : **L0109** = lettre de Bourdeaux dont le chiffre commence scan 0109 page droite (en-tête
« Gelykheid Vryheid … Confidentieel », août 1799 d'après la vignette), suite 0110 page gauche, fin probable 0111
page droite (« Heil en respect / Bourdeaux ») ; copie d'époque en clair attendue 0110 page droite (non lue :
vue seulement en vignette illisible de 440 px). Elle ne sera recadrée lisiblement qu'après le gel de la table v2
et de la transcription fusionnée de son chiffre. Si la copie fait < 300 caractères ou ne correspond pas au chiffre,
la mesure est déclarée « non concluante » et aucune autre lettre n'est substituée sans nouveau PREREG.

Table v2 (règle fixée ici, avant tout alignement des nouvelles lettres) :
- sources : alignements de N01, N02, N04, N07 et des nouvelles lettres d'entraînement (jamais L0109, jamais N09) ;
- une entrée = code sans `?` → valeur « mot entier » (pas d'affixe `-`, pas d'espace, pas de `?`, pas de `<…>`) ;
- on compte, par code et valeur, les témoins HIGH (poids 1) et MED (poids 1) ; une valeur est retenue si
  (a) elle a ≥ 1 témoin HIGH, ou (b) elle a ≥ 2 témoins MED provenant d'au moins 2 lettres différentes ;
  puis majorité stricte sur les témoins retenus (égalité → code exclu) ;
- script : scripts/table_v2.py (écrit et haché avant la mesure), sortie TABLE-entrainement-v2.tsv, gelée.

Mesure (une seule exécution) : `outil.py mesure TABLE-entrainement-v2.tsv transcriptions/L0109-chiffre.txt
clairs/L0109-clair.txt 1799 200` ; le clair de mesure = corps de la copie SANS en-tête ni « (get.) Bourdeaux ».
Seuils : score ≥ 0,85 ET score − max(contrôles) ≥ 0,30, avec ≥ 40 groupes décodés (sinon « non concluant »).
Jamais assoupli ni refait.

Lecture visée si validation : la lettre chiffrée SANS copie trouvée en 0224 page droite (« Confidentieel, Berlin
le 1. Juillet 1800 », ≈ 85 groupes, signée), notation sûr/{probable}/[restitué]/‹irrésolu›, règle de Daniel
(95 % de mots sûrs sur ≥ 300 caractères) ; à défaut, lecture partielle déclarée comme telle.
