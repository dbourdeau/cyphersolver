# PROTOCOLE — berleburg-paris-1801 (LAV NRW / VWA, Berleburg Ber.A - M 20 ; cat. Daniel n° 2436)
Écrit le 09/11/2026 (agent K3, Opus 5.5) AVANT tout inventaire complet, toute transcription et tout calcul
(aucune fréquence, aucun indice, aucun essai de clé). Critère : BRIEF-VAGUE23 point 9, fixé ici, jamais rétroactif.

## Ce que j'ai vu en écrivant
- Entrée du catalogue (vetting : vues 008-012 ; ≈ 25 valeurs à 3 chiffres 110-320, lignes chiffrées alternant
  avec des lignes allemandes en clair sur 009 ; 010 = fin de la lettre, Paris 2 juin 1807 ; signature lue Reube/Neube).
- Vue 009 regardée de près (recadrages) pour juger de la lisibilité : chiffre en lignes entières entre des phrases
  allemandes en clair (« … was die herrschaftliche Sache anlangt so [chiffre] werde ich Zeit zu gewinnen [chiffre] … »).
  Aucune transcription écrite, aucun décompte, aucun essai de valeur. Je déclare que 009 est donc « vue » : elle ne
  pourra PAS faire partie de H.
- Vues 008 et 010 : seulement en vignette (non lues).

## Inventaire (étape suivante, avant H)
Les 234 vues sont parcourues en vignettes/recadrages pour noter : vue, nature (clair / chiffre / mixte / table),
langue, date, signature, NOMBRE APPROXIMATIF de groupes chiffrés par passage. Pas de transcription des groupes à ce
stade (hors recherche d'une table ou d'un déchiffrement d'époque, qui se note en entier si trouvé).

## Partie tenue à l'écart H (règle fixée MAINTENANT, appliquée mécaniquement après l'inventaire)
- On prend les passages chiffrés dans l'ordre DÉCROISSANT des numéros de vue (fin du dossier d'abord), passage
  entier par passage entier, en excluant la vue 009, jusqu'à ce que H atteigne ≥ 25 % du total des groupes ET
  ≥ 40 groupes (estimation de l'inventaire).
- Si on ne peut pas former H ≥ 40 groupes en laissant ≥ 80 groupes au reste T → AUCUNE MESURE (plafonné, volume
  insuffisant) ; on le dit.
- H est désignée par écrit (HANDOFF + AVENANT haché) dès la fin de l'inventaire, puis transcrite brute et gelée
  (H-CHIFFRE.txt + sha256) AVANT toute attaque, sans chercher à la lire. Ensuite H n'est plus regardée.
- Si une feuille de clé ou un déchiffrement d'époque est trouvé : il est transcrit et gelé ; s'il couvre le passage
  de H, la route A s'applique ; un déchiffrement d'époque d'une lettre = EXISTING pour cette lettre.

## Clé K
- Table code (3 chiffres) → lettre, groupe de lettres, mot, ou nulle (« »). Code absent → « ? ». Gelée (KEY.json +
  scripts/decode.py, SHA-256 dans KEY.sha256) AVANT la mesure, sans aucun apport de H.
- Une clé d'époque K_ep éventuelle est mesurée sur la même H par le même calcul, rapportée à part.

## Mesure (une seule, scripts/measure.py, gelé avec K)
- Normalisation : minuscules ; ä→a, ö→o, ü→u, ß→ss, accents ôtés ; non-lettres ôtées.
- Route A (si un clair d'époque du passage de H existe) : alignement Smith-Waterman (+1/−1/−1) ; car = égalités /
  lettres décodées de H.
- Route B (par défaut) : car = part des lettres décodées de H (« ? » compris au dénominateur) couvertes par la
  meilleure segmentation en mots du lexique L (programmation dynamique, lettres non couvertes permises à coût 0).
  L = lexique cyphersolver lang/lexicons/<de|fr>.json.gz selon la langue du clair qui entoure H (décidée à la
  désignation de H ; les deux si la lettre est mixte), mots ≥ 2 lettres d'effectif ≥ 5, normalisés, + mots ≥ 2
  lettres des passages EN CLAIR du dossier transcrits avant le gel de K (CLAIRS.txt, gelé avec K). Aucun mot tiré de H.
- 200 témoins : permutation aléatoire des valeurs de K entre les codes (graine 1801) ; même calcul.
- VALIDÉ si car ≥ 0,85 ET car ≥ max(témoins) + 0,30 ; PARTIEL si seule la marge ≥ 0,30 ; sinon ÉCHEC.
  Accord en mots (part des mots ≥ 3 lettres de la segmentation présents dans L) rapporté, non décisif.
- Limites : route B mesure la plausibilité de la langue ; H courte (< 150 lettres) → je le dis. H mesurée = grillée.

## Ensuite
- VALIDÉ : lecture de tous les passages, fiche Daniel (sûrs / probables {x} / restitués [x] / irrésolus ‹…›) ;
  publication seulement si ≥ 95 % des mots lus par le sens ; images LWL sans licence → aucune image en ligne.
- Sinon : rien publié ; NOTE-DANIEL.md dit l'état exact.
