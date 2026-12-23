# PREREG 2 : extension de la clé 1699 et mesure unique sur une page tenue à l'écart (NA 1.01.02 inv. 11691)

Écrit et haché avant toute transcription de 0244, 0245, 0246, 0248, avant tout accès au CADN 166PO/A/6 et avant toute extension de clé.

## Page tenue à l'écart : 0248 (les deux pages du scan)
Choisie sur la mise en page seule (environ 200 groupes, assez pour >= 40 paires ; laisse 0244 et 0247, les plus denses, à l'extension).
Contamination déclarée : l'auteur a vu une planche réduite (700 px par scan) des quatre scans, 0248 compris, pour choisir. Il n'ouvre plus
ni l'image, ni les découpes, ni les transcriptions de 0248 avant la mesure. Les lecteurs de 0248 écrivent des fichiers dont seul le hachage est relevé.

## Transcription
Deux lecteurs aveugles (Sonnet 5.6, sans clé, sans HTR, sans l'autre lecture). Seulement les groupes gardés si A = B ; sinon trou.
Pages d'extension : les désaccords peuvent être tranchés par une troisième lecture de l'image. 0248 : jamais ; consensus brut.

## Extension (pages permises : 0244, 0245, 0246, 0247 ; plus gloses d'époque de 166PO/A/6 si consultables)
Base : cle-1699.tsv (38 valeurs). Une base R peut être corrigée ; c'est alors une valeur ajoutée, dite telle.
SÛR : au moins 3 attestations dans au moins 2 mots différents, chacun lu dans une suite qui fait sens ; ou glose d'époque.
PROBABLE : moins que cela, ou seulement ordre alphabétique du code et contexte.
Interdit : valeur choisie d'après 0248. Fichier cle-2.tsv haché avec les transcriptions de 0248 et mesure2.py avant la mesure.

## Mesure unique sur 0248
Score S et corpus : ceux de mesure_v2.py. Valeurs ajoutées = codes de cle-2.tsv absents de cle-1699.tsv ou dont la valeur a changé.
- M1 (décisive) : paires adjacentes connues contenant au moins un code ajouté. Témoins : 9 999 permutations des valeurs entre codes AJOUTÉS
  seulement, base fixe, graine 1693. SUCCÈS si p <= 0,005 et >= 40 paires ; sinon ÉCHEC, ou non concluant si < 40 paires.
- M2 (secondaire) : même test, valeurs ajoutées SÛRES seules (les probables retirées).
- Descriptif : couverture ; S de la base seule.
- Si un double déchiffré d'époque de la dépêche est trouvé : accord en caractères sur 0248 contre 200 témoins, rapporté à part.
Un succès dit : les valeurs ajoutées sont meilleures que le hasard et le code est le même. Il ne dit pas « lu », et ne valide pas chaque valeur.
Après la mesure : lecture de 0248 clé gelée ; mots sûrs / probables / irrésolus. « Lu » seulement à >= 95 %.
Le gel ne quitte pas la machine (consigne : rien publier) : la convention holdout de cyphersolver n'est donc pas remplie.
Crédit : clé 1699 d'après la transcription de Youngwoo Yoon (issue #1743).
