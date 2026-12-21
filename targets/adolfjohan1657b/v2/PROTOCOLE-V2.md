# PROTOCOLE V2 — E 1329 (R7000017), dépêches d'avril-mai 1657 : seconde lecture des Translat et mesure unique sur D2

Fixé le 18/12/2026 AVANT toute lecture des Translat par les nouveaux lecteurs et avant tout calcul de V2. Haché SHA-256 (PROTOCOLE-V2.md.sha256). Toute modification ultérieure = écart déclaré. Le protocole V1 (PROTOCOLE-E1329.md) et la mesure V1 (D3 : 0,834) restent acquis et grillés ; V2 ne les remplace pas.

## Pourquoi V2 (fait + hypothèse)
Fait : sur D3, accord caractères 0,834 pour un critère de 0,85. Hypothèse (non établie) : l'écart vient de notre lecture du Translat cursif (R3/R4 divergents). V2 teste cette hypothèse avec deux nouveaux lecteurs indépendants, puis fait UNE mesure sur D2, jamais utilisée pour la clé ni pour les valeurs ω.

## Aveux sur l'indépendance de D2 (déclarés d'avance)
- D2 n'a servi ni à la clé #2683, ni aux compléments (30, 60 : paires D1 ; ω : contexte D4). D2 ne contient aucun ω.
- Mais le déchiffrement de D2 a déjà été vu (FICHE-LECTURE.md, couverture 0,968 avec #2683 seule) et le Translat de D2 a été parcouru à l'œil après les mesures V1 (concordance notée comme observation non pré-enregistrée). D2 est donc « tenue à l'écart de la construction de la clé », pas « jamais vue décodée ». Les nouveaux lecteurs, eux, sont aveugles.

## Phase (a) — seconde lecture indépendante des 4 Translat
1. Lecteurs R5 et R6 : sous-agents Sonnet neufs, un par lecteur, qui ne voient NI la clé, NI le déchiffrement mécanique, NI les nombres, NI R1-R4, NI aucun fichier du dossier. Ils ne reçoivent que des fichiers image de bandes, nommés de façon neutre (B01, B02…), dans un dossier de travail isolé contenant seulement ces images. Aucune date, aucun nom de dossier, aucun contexte historique autre que « manuscrit allemand du XVIIe siècle, écriture Kurrent/cursive ».
2. Découpe : chaque page de Translat est découpée en bandes horizontales de 3 à 5 lignes, avec recouvrement d'une ligne, à partir des images locales à la plus haute résolution disponible (4000 px ; image 101 : 2400 px, seule disponible). Les bandes sont numérotées en continu dans l'ordre de lecture (page, puis haut vers bas) ; l'ordre est vérifié visuellement par l'agent principal AVANT l'envoi (planche de contrôle), à cause de l'erreur déjà vue sur Puebla (bandes hors ordre). Mêmes bandes pour R5 et R6, ordre d'envoi identique ; les lecteurs ne communiquent pas.
3. Consigne de lecture : orthographe d'époque conservée telle que vue (pas de modernisation, pas de normalisation) ; une ligne de sortie par ligne du manuscrit ; `‹…›` pour illisible ; `‹mot?›` pour douteux ; sauts de ligne et traits d'union de fin de ligne notés ; mots biffés notés `[biffé: …]`. Sortie : un fichier texte par lecteur.
4. Un lecteur qui ne peut pas ouvrir une image le dit ; il n'invente pas.
5. Mesures d'accord entre R5 et R6 (rapportées, non décisives), après la normalisation unique : minuscules, lettres seules, u=v, i=j=y, ß=ss, ä/ö/ü → a/o/u, ſ=s, ligatures défaites, ponctuation et espaces ôtés pour le caractère :
   - par mot : alignement difflib (SequenceMatcher, autojunk=False) des suites de mots normalisés ; accord = 2·M / (nR5 + nR6) ;
   - par caractère : même formule sur les suites de lettres.
   Rapporté par dépêche et au total.
6. Consensus : texte où les mots concordants sont gardés, les discordances sont gardées sous la forme `{R5|R6}` (jamais tranchées par le déchiffrement mécanique, ni par moi sur la base du déchiffrement). Le « squelette du consensus » = la suite des lettres normalisées concordantes (blocs concordants de difflib entre R5 et R6) ; il sert de référence pour la mesure.
7. Comparaison avec R3/R4 et les passages de V1 : faite APRÈS la construction du consensus, sans l'utiliser pour le construire ; écarts rapportés.
8. Gel SHA-256 : fichiers LECTEUR-R5.txt, LECTEUR-R6.txt, CONSENSUS-TRANSLAT.txt (+ squelette), puis GEL-MANIFESTE.md reprenant TRANSCRIPTION-NOMBRES.tsv, la clé #2683, CLE-COMPLEMENT-OMEGA.tsv, ce protocole. Le manifeste doit quitter la machine (commentaire posté par ✉️, convention #1014) AVANT la mesure ; l'agent s'arrête à ce point.

## Phase (b) — mesure unique sur D2 (lancée seulement après sortie du manifeste)
Clé gelée : cle-2683/key.tsv (SHA-256 inchangé) + CLE-COMPLEMENT-OMEGA.tsv (SHA-256 inchangé). Transcription : TRANSCRIPTION-NOMBRES.tsv gelée (segments D2 : P03, P04). Aucun ajout de code, aucune correction de clé, aucun arbitrage de transcription pour D2 après le gel.
1. Couverture D2 = part des jetons D2 présents dans la clé (lettre ou nulle).
2. Déchiffrement D2 : nulles ôtées, code inconnu = `?` (compté dans la longueur, jamais apparié), normalisation ci-dessus ; les segments sont concaténés dans l'ordre.
3. Accord caractères D2 = (somme des tailles des blocs concordants de difflib SequenceMatcher, autojunk=False, entre le déchiffrement concaténé D et la référence T) / len(D). Référence T = le squelette de consensus du Translat de D2 en entier (aucun alignement manuel segment par segment ; l'alignement est celui de difflib, identique pour tous les témoins). Rapportés à titre indicatif, non décisifs : le score contre R5 seul, contre R6 seul, et contre la version « R5 ou R6 au choix ».
4. Témoins : 200 clés obtenues en permutant au hasard les lettres entre les codes-lettres de la clé complète (nulles fixes), graine 1657, même score contre la même référence.
5. Critère fixé d'avance : succès si couverture D2 ≥ 0,85 ET accord caractères ≥ 0,85 ET accord ≥ meilleur des 200 témoins + 0,30. Une seule mesure ; aucun rejeu, aucune variante décisive. Échec = dit et publié tel quel.
6. Modèle de langue : AUCUN dans le critère (la référence est le consensus des deux lecteurs). Si un modèle est utilisé pour la fiche de lecture (non pour le critère), ce sera un modèle allemand du XVIIe siècle ; aucun corpus n'est disponible localement et rien n'est téléchargé : sans corpus, la fiche s'appuie sur le consensus du Translat et sur le sens.
7. Aucun arbitrage vers le déchiffrement mécanique : les mots du Translat ne sont jamais corrigés d'après le déchiffrement. Les désaccords R5/R6 restent des désaccords.

## Écarts connus d'avance
- #1014 : le manifeste sort de la machine par ✉️ ; cet agent n'écrit rien sur GitHub.
- Lecteurs = modèle (vision IA) : grade « modèle », pas lecture paléographique humaine.
- Image 101 seulement à 2400 px (aucun téléchargement permis).
- D2 : déchiffrement déjà vu avant V2 (voir aveux).
