# Règle de transcription, de segmentation et d'arbitrage — BayHStA KÄA 2451 ff. 83–84 (Menzel, 1633)

Figée le 2026-12-04, AVANT toute passe de transcription (passe A = agent principal, passe B = sous-agent Opus à l'aveugle).

## 1. Unité de transcription
- Un « groupe » = une suite de chiffres écrite d'un seul tenant entre deux séparateurs (virgule, point, mot en clair, fin de ligne sans tiret de continuation).
- On transcrit les CHIFFRES tels qu'écrits, sans jamais les couper en unités de code. Aucune segmentation interne dans la transcription : la segmentation en unités est une étape d'ANALYSE séparée (§4).
- Un groupe coupé en fin de ligne et poursuivi à la ligne suivante (souligné continu ou absence de virgule) est noté avec « = » à la coupure (ex. 1014=2017) ; l'analyse décidera de la jonction.
- Mots en clair : transcrits entre « « » », orthographe diplomatique approximative ; abréviations non résolues (« E.Ch.Dhl. »).
- Lettres isolées associées aux groupes (« B. », « D. », « E. », « Z. ») : transcrites comme jetons séparés « B. ».
- Ratures : chiffres barrés notés ~~…~~ ; ajouts interlinéaires notés ^…^ à leur place.

## 2. Notation d'incertitude (par chiffre ou par groupe)
- sûr : chiffre écrit sans ambiguïté ;
- {x} probable ; {x|y} deux lectures, la première préférée ;
- [x] restitué (perte matérielle, reliure, tache) ;
- ‹?› irrésolu (un ‹?› par chiffre illisible ; ‹??…› si nombre inconnu).

## 3. Arbitrage entre les passes A et B (mécanique)
- Les deux passes sont alignées groupe par groupe (par vue, ligne, rang dans la ligne).
- Accord exact sur un groupe → texte retenu, marqué sûr si aucune des deux passes ne l'a marqué incertain.
- Désaccord sur un chiffre → retour à l'image en résolution maximale (agrandissement ×2) par l'agent principal, lecture du seul chiffre en cause ; la décision et sa raison sont écrites dans ARBITRAGE.tsv. Le chiffre arbitré est au mieux {probable}, jamais sûr, sauf si la relecture montre une forme non ambiguë ET que l'erreur d'une passe s'explique (saut de ligne, confusion 1/7, 4/9, 3/5, 0/6).
- Désaccord sur le NOMBRE de chiffres d'un groupe → le groupe entier est au mieux {probable}.
- Ni la clé ni le contexte ne servent à arbitrer la transcription avant le gel de TRANSCRIPTION.txt (hachée).

## 4. Segmentation (analyse, après gel de la transcription)
- Hypothèses testées dans cet ordre : (H1) unités fixes de 2 chiffres ; (H2) unités de 2 chiffres + nulles / unités de 1 ou 3 chiffres ; (H3) code variable (nomenclateur) à préfixes.
- La segmentation retenue est celle qui, sur la partie de CONSTRUCTION seulement, minimise le nombre de types et rend les cribs internes cohérents ; elle est écrite dans un fichier haché AVANT toute mesure de validation.
- Partition construction / validation : la mesure (si clé) porte sur un passage H tiré AVANT la construction de la clé et jamais décodé avant le gel (cf. PREREG).
