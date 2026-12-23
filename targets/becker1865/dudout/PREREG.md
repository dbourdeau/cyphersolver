# PREREG — darmstadt-becker-1865 — lettre « in Geheimschrift » de Marie Becker née Maurer (StadtA Darmstadt 45/57 Nr. 23) — 30/11/2026 10:30 CET (agent Opus, fil 🔓)

Haché (SHA-256) AVANT toute transcription aveugle, tout comptage de fréquences et toute construction de clé.

## Pièce
- Stadtarchiv Darmstadt, Bestand 45/57 (Landsberg, Erika), Nr. 23 ; catalogue cyphersolver n° 611 (ar-296), verdict « open ».
- 2 photos de W. Neidhardt (HfV), reçues le 30/11/2026 : `20261130_093945_recto-1865.jpg` (p. droite : « 1865 », monogramme MB, titre souligné, §1–§5) et `20261130_094027_verso-ou-suite.jpg` (p. gauche : suite de §5, §6, puis 8 lignes finales en retrait). Images privées.
- Lignes numérotées R01–R20 (recto ; R01 = titre) et V01–V18 (verso), découpées par `work/scripts_copy/lines2.py` / `lines.py` (SPOF_2).

## Ce qui a déjà été vu (honnêteté)
- L'agent a regardé les deux pages en entier pour établir l'atlas des signes (vignettes). En lisant le titre et le début de §1, il a formé deux hypothèses de mots : titre = « Statuten » (motif A B C B D B : signe T en positions 2, 4, 6) et §1 premier mot « Das » (l + t). Aucune autre hypothèse, aucun comptage. Ces deux mots sont dans la portion d'entraînement.
- Observation de forme (sans valeur) : virgule après chaque mot = séparateur ; « = » en fin de ligne = trait d'union ; trémas (¨) sur O, + et c ; deux nombres écrits en clair (25, 50) en §2 et §3 ; § 1–6 = paragraphes de statuts ou de règlement.

## Hypothèses (fixées avant)
- H1 (principale) : substitution simple de lettres, langue allemande de 1865, un signe = une lettre ; les trémas portent sur la lettre de base (ä/ö/ü) ; ponctuation et chiffres en clair.
- H2 : quelques homophones (deux signes pour une même lettre, ex. t / T, o / O) ; à décider sur l'entraînement seulement.
- H3 : quelques nulles ou signes de digramme (ch, sch, ck) possibles.
- Contenu attendu : texte privé/familial ou de société (statuts d'un cercle, « Kränzchen », règlement amical avec amendes en Kreuzer : 25, 50) ; ne pas surinterpréter.

## Portions (fixées avant)
- ENTRAÎNEMENT (clé) : recto R01–R20 + verso V11–V18 (lignes finales en retrait).
- TEST tenu à l'écart (une seule mesure) : verso V01–V10 (fin de §5 et tout §6, jusqu'à « …•oo, » de V10). Estimation ≈ 300 signes (≥ 300 caractères visés ; le nombre réel sera rapporté dans le manifeste). Aucune valeur de la clé ne sera tirée de V01–V10 ; l'agent ne déchiffre pas V01–V10 avant la mesure (la transcription des signes de V01–V10 est faite, pas leur lecture).

## Transcription
- Alphabet de signes = atlas `atlas/ATLAS.md` (codes ASCII, vignettes sur SPOF_2 `atlas/`), établi d'abord et vérifié à l'œil.
- Double transcription aveugle par deux sous-agents Opus indépendants (A et B), sur les mêmes images de lignes, sans voir le travail de l'autre ni d'hypothèse de lecture. Comparaison signe à signe (taux d'accord rapporté) ; arbitrage des écarts à l'image par l'agent principal, AVANT toute construction de clé ; transcription arbitrée gelée par SHA-256.

## Mesure (à faire par l'orchestrateur, PAS par cet agent)
- Outil : `tools/holdout/measure.py` du dépôt cyphersolver (convention #1014), métrique « lex » (pas de clair de référence indépendant) ; lexique = `lang/lexicons/de.json.gz` du dépôt cyphersolver (indépendant), aplati en liste et gelé ; `|` aux virgules (frontières de mots) ; 200 témoins ; graine fixée dans PROTOCOL_v1.json.
- Critère (règle permanente) : score ≥ 0,85 ET ≥ meilleur témoin + 0,30. Avant le gel, le plafond de la métrique « lex » sera estimé sur l'ENTRAÎNEMENT seulement (clé appliquée au recto) et rapporté ; si ce plafond est < 0,85, l'orchestrateur décide avant le gel (rien n'est changé après).
- Le gel (manifeste) doit quitter la machine avant la mesure (hash posté sur #1023 par le fil ✉️).
- Après la mesure seulement : fiche de lecture (règle de Daniel, ≥ 95 % des mots lus par le sens, sûr / {probable} / [restitué] / ‹irrésolu›, chaque cas justifié).
- Aucune retouche de clé après la mesure (toute retouche = v2, portion grillée).
