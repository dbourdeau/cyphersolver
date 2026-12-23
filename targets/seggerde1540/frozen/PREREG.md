# PREREG — seggerde-1540 (catalogue cyphersolver 11646), rédigé le 2026-12-22 AVANT tout décodage du chiffré de juillet

Cible : Joachim von Seggerde et Balthasar von Stechau au duc Henri le Jeune, 15 juillet 1540, HStAM 3 Nr. 774, ff. 22-27 (images Arcinsys 41-50).
Clé : feuille « Schlüssel », f. 4 (image 11), substitution simple lettre → signe (main moderne, XIXᵉ s. probable). Lettre sœur : Stephan Schmidt, 4 avril 1540, f. 2 (images 7-8), passages chiffrés numérotés ; lecture moderne f. 3 (images 9-10), passages 1-24.
État au moment du gel : j'ai VU la feuille de clé (f. 4), la lecture f. 3 (vue d'ensemble, non recopiée) et la première page de juillet (image 41) à basse résolution. Aucun groupe chiffré de juillet n'a été transcrit ni décodé.

## Gel
1. `key.tsv` (clé f. 4, signe ↔ lettre) transcrite et hachée (SHA-256) AVANT de transcrire le chiffré.
2. `transcription-juillet.tsv` (tous les passages chiffrés ff. 22-27, signes normalisés sur l'alphabet de la clé, signe inconnu = `?`) transcrite et hachée AVANT d'y appliquer la clé.
3. `transcription-avril-P.tsv` : passages chiffrés d'avril (f. 2) dont le numéro est dans P = {1,…,8} (les 8 premiers passages numérotés de f. 3 ; s'il y en a moins de 8 de lisibles, tous ceux de 1 à 8 qui le sont), transcrits et hachés AVANT décodage ; `lecture-f3-P.txt` : texte de la lecture f. 3 pour ces mêmes numéros, recopié et haché.

## Mesure 1 (validation de la clé sur la pièce sœur, une seule fois)
Décodage par la clé gelée de transcription-avril-P ; comparaison à lecture-f3-P en lettres a-z seules (minuscules, u=v, i=j, espaces et ponctuation ôtés), alignement Levenshtein ; accord caractères = 1 − distance / longueur de la référence.
Témoins : 200 clés obtenues en permutant au hasard (graine 11646) les lettres de la clé gelée entre les signes.
Critère (fixé avant) : accord ≥ 0,85 ET ≥ meilleur témoin + 0,30. Accord en mots rapporté, non décisif.

## Mesure 2 (texte de juillet, règle allégée « texte court » du 17/12)
Pas de clair de référence pour juillet. Contrôle par clés mélangées : score = log-vraisemblance moyenne par caractère sous un modèle de bigrammes de lettres (lissage add-1, alphabet a-z + séparateur de passage), entraîné sur lecture-f3 COMPLÈTE (passages 1-24, texte allemand indépendant de juillet). Clé gelée contre 2 000 permutations (graine 1540).
Critère : score de la clé gelée > maximum des 2 000 témoins. Rapporté aussi : z-score.
Puis feuille aveugle : un second lecteur (sous-agent Sonnet) découpe en mots le décodage brut des passages, sans voir ma lecture ; on compare mot à mot.

## Lecture
Fiche sûrs / probables {x} / restitués [x] / irrésolus ‹…› sur les mots des passages chiffrés de juillet. Étiquette : ≥ 95 % (sûrs+probables) et mesures réussies → « read » ; ≥ 80 % sûrs → « read in part » ; sinon « decoded, not read ».
Écarts au protocole connus d'avance : le gel ne quitte pas la machine (interdiction de push) ; horodatage RFC 3161 tenté à la place.
