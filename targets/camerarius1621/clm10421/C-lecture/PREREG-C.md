# PREREG C — test 15=a, langue, règle sûr / probable / ouvert (v73-77, 22/12/2026)
Écrit avant tout calcul de cette étape. **Déjà vu par l'opérateur (un modèle, Claude)** : clé étendue, sortie brute, deux transcriptions et leur clair ; il y a reconnu des mots italiens. Aucun des tests n'est donc aveugle pour lui ; seuls les deux lecteurs le sont. Gel local (hash), sans horodatage externe. La clé B-mesure-cle/cle-etendue.json (87299738…) n'est pas modifiée.

## Alignement
A = A-v73-77/transcription.txt, B = A-v73-77-HD/transcription-B.txt, alignés vue par vue (même distance que compare.py). Nombre ≤ 77 = lettre, sinon code. Un nombre raturé dans B est retiré. Position = colonne d'alignement. Série = nombres consécutifs de B sans mot clair entre eux (le passage à la ligne ne coupe pas ; un point ou un code non plus, le code reste dans la série). ACCORD = même nombre dans A et B, « ? » ignoré ; si les deux portent « ? », pas d'accord.

## T1 — 15 = a (séparé)
Modèle : 4-grammes de lettres, italien, corpus indépendant (Gutenberg 56498, 61704, 61705, 61706, 45334 ; accents ôtés, j=i, v=u, 21 lettres abcdefghilmnopqrstuxyz sans k/w). Positions en ACCORD seulement. Pour chaque lettre candidate, somme des log10 P sur les séries contenant 15 ; nombres inconnus = coupure.
Réussite si : a est premier ET marge ≥ 2,0 sur le deuxième ET étalonnage ≥ 0,80 (même procédure sur chaque nombre CONNU ayant ≥ 4 occurrences en ACCORD, retiré de la clé : part retrouvée au premier rang).
Secondaire : autres inconnus, ≥ 2 occurrences, marge ≥ 2,0 : « proposés par le modèle », jamais mieux que probables, non montrés aux lecteurs.

## T2 — langue
Glose d'apprentissage : français (à constater sur paires-relues.tsv). Texte = séries en ACCORD décodées par la clé gelée SEULE (sans 15). Score = log10 P moyen par lettre. Témoins : 5000 clés, lettres permutées entre les nombres couverts. Réussite : score réel > meilleur témoin ET z ≥ 5. Annexe non décisive : même score sous modèles français et latin (chacun comparé à ses propres témoins).

## Lecteurs
Deux sous-agents neufs, modèles différents, sans outil. Ils reçoivent : séries numérotées, une lettre par position (clé gelée, plus 15=a si T1 réussit), ‹n› si nombre inconnu, x/y si A et B divergent, [CODE] sans valeur. Ni clair, ni cote, ni date, ni langue, ni nom, ni proposition d'autrui. Rendu par série : texte segmenté, une lettre par position, « _ » si non lu, « - » si position à supprimer.

## Règle (positions)
- SÛR : ACCORD, nombre dans la clé gelée (ou 15 si T1 réussit), les deux lecteurs donnent cette lettre ET le même mot (mêmes bornes, mêmes lettres).
- PROBABLE : les deux lecteurs donnent la même lettre dans le même mot, mais une condition du SÛR manque (transcriptions divergentes, nombre hors clé, lettre corrigée contre la clé).
- OUVERT : tout le reste.
Mot : SÛR si toutes ses positions le sont ; PROBABLE si aucune n'est OUVERTE ; sinon OUVERT.
Fraction lue = positions SÛR+PROBABLE / toutes les positions-lettres ; donnée aussi en mots (dénominateur : mots du lecteur qui en propose le plus). Rendu de longueur fausse = série OUVERTE.

## Codes
Sources de gloses d'époque : 10421 v497-503 ; clé camerarius1621 du dépôt cyphersolver (gloses de Clm 10397/10398, WAINUT). Contrôle d'abord : sur les codes communs aux deux sources, concordance de sens ≥ 0,80, sinon pas de transfert. SÛR : ACCORD, glose non douteuse, pas de conflit entre sources ni avec le clair voisin. PROBABLE : une réserve. OUVERT : sinon. Les codes sont comptés à part.

## Annonce
Sous 95 % de mots SÛR+PROBABLE : « lu en partie ». Noms propres : SÛR seulement par la règle, identification historique à part.
