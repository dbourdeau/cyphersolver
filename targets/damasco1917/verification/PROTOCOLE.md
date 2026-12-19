# Clave « Damasco » (cat. 10815) — protocole figé le 17/12/2026 AVANT tout calcul de clé
Document : télégramme du 5 mars 1917, México → Gral. Manuel M. Diéguez (Jalisco). Transcription : TRANSCRIPTION-PROFIL.md (profil sans clé).
## 1. Hypothèse (une seule)
Substitution simple monoalphabétique : chacun des 27 nombres (10 à 36) vaut UNE lettre de l'espagnol (alphabet a-z, ñ replié en n, accents ignorés) ; les segments chiffrés sont du texte continu sans espaces ; plusieurs nombres peuvent valoir la même lettre (ñ, ch/ll, homophone ou nulle), avec au moins 18 lettres distinctes dans la clé. Les mots en clair espagnol autour des segments ne servent PAS à la recherche (ni crib, ni contrainte) ; ils servent seulement de contexte de lecture après la mesure.
## 2. Données
Segments = suites de groupes séparés par des tirets, coupées par un mot en clair ou un groupe illisible (parse() de damasco.py) : 34 segments, 685 groupes (lecture douteuse `?` : valeur gardée telle quelle ; `??` : coupe le segment ; annotations entre crochets retirées).
## 3. Modèle de langue
Quadrigrammes de lettres (a-z, sans espaces), lissage Witten-Bell interpolé jusqu'au unigramme, appris sur Don Quijote (texte Gutenberg local, 1,65 M de lettres). Limite dite : espagnol de 1605, pas de 1917.
## 4. Portion tenue à l'écart et mesure
Tirage : random.Random(20261217).sample sur les numéros de segments : un tiers (11 segments sur 34), tiré par le script au lancement, après le hachage de ce protocole et du script. Clé apprise UNIQUEMENT sur les 23 autres segments (escalade : 10 départs, changement d'une lettre ou échange de deux nombres, premier gain accepté ; premier départ = fréquences, les autres aléatoires). Mesure : log-probabilité moyenne par fenêtre de 4 lettres (nats) des segments tenus à l'écart déchiffrés avec cette clé. 200 témoins : mêmes données d'apprentissage dont les nombres sont mélangés au hasard (même procédure complète de recherche), évalués sur les mêmes segments tenus à l'écart.
## 5. Critère fixé d'avance (calibré hors télégramme : espagnol −1,77 ; lettres mélangées −5,84 ; substitution au hasard −9,71)
SUCCÈS si et seulement si : score réel ≥ −3,2 ET score réel > meilleur témoin + 0,5. Sinon ÉCHEC, dit tel quel. Une seule mesure, aucune relance avec d'autres réglages.
## 6. Après un succès seulement
Clé refaite sur les 34 segments (même procédure), table de lettres publiée en interne, fiche de lecture (sûrs / probables / restitués / irrésolus) avec les mots en clair comme contexte, règle des 95 % pour toute publication. Après un échec : on dit pourquoi (clé non simple, segments trop courts, modèle) et on ne conclut rien sur le sens.
## 7. Limites dites d'avance
685 groupes en 34 segments dont beaucoup très courts (6 à 10 groupes) ; une clé à 27 valeurs sur ~450 lettres d'apprentissage est à la limite de ce qu'une escalade peut établir ; une clé fausse mais « plausible » pour le modèle reste possible : la lecture par le sens (mots en clair du contexte) est le vrai contrôle.
