# PREREG-BENAKI — test de la clé des notes de Zante (Benaki 1/26–1/31)
Date : 7 décembre 2026. Rédigé AVANT la reprise sur image et avant toute lecture de la portion de test.

## État au moment du pré-enregistrement (contamination déclarée)
- Clé v1 (≈20 lettres) tirée de 1/27, 1/28, 1/29, 1/31. Appliquée à 1/26 r° : j'ai vu le décodage brut des lignes L01–L14 seulement
  (numérotation de transcriptions/2334_1.26-1.txt). Les lignes L15–L26 et le verso ont été transcrits à l'aveugle (v1) mais leur décodage
  n'a pas été lu ; il existe sur disque dans lecture/LECTURE-BRUTE.txt, que personne n'ouvre d'ici la mesure.
- Les notices du musée donnent déjà auteur, destinataire, dates, sujet (« questions financières » pour 1/26).

## Portion de test
1/26 recto, lignes L15 à L26 (fin de la lettre), plus le verso. Attendu ≥ 300 signes ; si la portion retranscrite compte moins de 300 signes,
le test est déclaré « corpus trop court » et le résultat donné à titre indicatif seulement.

## Procédure
1. Entraînement (non aveugle, clé en main) : 1/27, 1/28, 1/29, 1/31 et 1/26 r° L01–L14. Produit : inventaire des signes v2 (formes seules),
   clé v2. L'agent d'entraînement n'ouvre ni 1/26 L15–L26, ni le verso, ni lecture/LECTURE-BRUTE.txt.
2. Gel de la clé v2 et de l'inventaire v2 (sha256 + RFC 3161).
3. Transcription aveugle de la portion de test par un agent qui reçoit l'inventaire v2 (formes) SANS aucune valeur de lettre ni lecture. Gel.
4. Décodage mécanique par script avec la clé v2. Aucune retouche de la transcription ni de la clé après gel.
5. Lecture : un lecteur indépendant (agent Opus qui n'a vu ni les images ni les pièces d'entraînement, seulement la chaîne décodée, la règle
   d'orthographe phonétique et le sujet général « lettre grecque de 1826 à une éphorie, questions d'argent ») segmente et marque chaque mot
   LU (mot grec identifié, forme normalisée donnée), DOUTEUX ou NON LU.
## Mesure et barres (fixées)
- score = signes appartenant à des mots LUS / signes décodables de la portion (signes illisibles sur l'image exclus et comptés à part).
- LU ≥ 95 % : clé validée, lecture au sens de la règle des 95 %.
- 80 % ≤ LU < 95 % : clé validée comme clé (substitution établie), lecture partielle.
- LU < 80 % : clé non validée sur portion neuve.
- En plus, donnée brute sans jugement : part des signes de la portion qui ont une valeur dans la clé v2 (couverture).
Une seule mesure. Les mots DOUTEUX ne comptent pas comme lus.
