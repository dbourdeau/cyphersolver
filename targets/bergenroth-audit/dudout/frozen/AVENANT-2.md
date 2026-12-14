# AVENANT 2 au PREREG — réparation de K1 et mesure sur D4/D5 (29/11/2026 ≈ 12:30)

Rédigé APRÈS la comparaison de D1-D3 (empreinte #1023, commentaire 7254651574) et AVANT toute lecture de D4/D5.
Le PREREG.md, gelé, n'est pas modifié ; cet avenant le complète.

## Ce qui est déjà connu (déclaré)
- Les témoins de D1-D3 (copies Bergenroth, Ruiz de Alday, CSP) ont été vus par l'orchestrateur et par les agents de
  comparaison. **La réparation de K1 ne peut donc pas être validée sur D1-D3** : elle ne l'est que sur D4/D5,
  que personne n'a lues.
- Erreurs de notre décodage K1 établies par la comparaison (nature seulement) : préfixe ηV/ijV (MM) lu M ; ligatures des
  centaines CC/CCC/CCCC confondues ; entrées mal identifiées dans une image (l'ancien index ne donne que le premier et
  le dernier nombre de chaque image, le lecteur devait retrouver l'entrée lui-même).

## K1 v2 — réparation à partir de la clé seule
- Produit : `K1v2/K1-entrees.tsv`, une ligne par ENTRÉE de la clé (nombre, mot ou locution, image, forme du nombre vue,
  statut sûr/{probable}/‹irrésolu›), lu sur les seules images PARES 2207755 (original, copies de 1859-61 pour les
  feuillets troués, doubles des mains 2 et 3 en contrôle).
- Lecteurs interdits de : `pilote/temoins/`, `pilote/comparaison/`, `pilote/RESULTATS.md`, `BASE-ECARTS.tsv`, les
  lectures D1-D3, BHO/CSP, cyphersolver, Cryptiana (texte). Ils reçoivent K1-REGLES.md (paléographie, déjà gelée).
- Contrôle interne seulement : monotonie des nombres d'une image à l'autre, ordre alphabétique des mots, accord avec
  les doubles des mains 2 et 3 là où ils existent.
- K1v2 est gelé (SHA-256 dans GEL.md) avant l'ouverture de toute image de D4/D5.

## D4/D5
- D4 = PARES 2207855 (Isabelle → Puebla, 15/9/1496, CSP I pp. 125-128), D5 = PARES 2207840 (F. et I. → Puebla,
  10/1/1497, CSP I pp. 131-136) : réserves déjà choisies dans le PREREG. Priorité aux pièces avec copie « descifrada por
  Bergenroth » (point de Daniel) ; constaté par simple repérage des images (`PORTIONS-2.md`), sans lecture.
- Même protocole que D1-D3 : lecteur aveugle Opus, transcription.tsv / lecture.txt / doutes.tsv, décodage K1 par la
  seule table K1v2, K2 = table Tomokiyo ; seconde lecture aveugle des doutes ; FREEZE 2 → ✉️ → empreinte #1023 avant
  comparaison.
- Règle d'arbitrage changée (leçon de D1-D3, fixée avant lecture) : quand L1 et L2 divergent sur un NOMBRE et que
  la valeur de L2 donne l'entrée exacte de K1v2, on garde les deux options mais on retient la valeur qui correspond à
  une entrée existante de K1v2 ; sinon N.
- Les taux de D4/D5 seront rapportés SÉPARÉMENT de ceux de D1-D3 (outil différent), puis cumulés à titre indicatif.
