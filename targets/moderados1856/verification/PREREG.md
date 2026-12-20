# PREREG v1 — moderados-1856-1859 (Baracaldo 1856-1858, Remisa 1857, Carriquiri 1859)
Écrit le 03/12/2026 par l'agent Opus 5.5 (fil 🔓), APRÈS le gel horodaté des transcriptions aveugles
(gel/MANIFEST-TRANSCRIPTIONS-v1.sha256, SHA-256 3a29ed6e…ab51, freetsa 03/12/2026 07:22:41 GMT) et de la feuille de
clé Remisa (gel/TRANSCRIPTION-CLE-REMISA-v1.txt, 8afe2f34…727f, freetsa 06:41:01 GMT), AVANT toute construction de
clé à partir des gloses et AVANT tout décodage des passages non glosés.

## Ce que je sais au moment d'écrire (honnêteté)
- J'ai lu à pleine résolution, avant le gel, les images d1353704_013, _017 (haut) et _022, et j'ai déchiffré de tête
  quelques mots de 017 (non glosé) et 022. Ces trois images sont EXCLUES de H.
- J'ai vu toutes les autres pages seulement en planches-contact (illisibles pour les nombres). Les transcriptions des
  autres pages ont été faites par trois sous-agents en aveugle (consigne écrite : ne rien déchiffrer).
- Indices vus avant le gel : chiffre de lettres à homophones (Baracaldo, ~1-110) ; feuille 047 (Remisa) = alphabet à
  une valeur par lettre (a=29 … z=76) ; 🔎 a signalé « 65 36 74 26 29 = viuda » chez Carriquiri.

## Clé mesurée (UNE), construite mécaniquement par tools/build_v1.py (gelé avec ce texte)
- B<code> : pour chaque passage G/P de Baracaldo de plus d'un nombre dont la glose a autant de cases-lettres que de
  nombres, on aligne case à case ; vote majoritaire par code (égalité → première occurrence) ; codes douteux ignorés.
- R<code> : la feuille 047 telle que transcrite et gelée (une seule valeur par nombre). Aucune glose Carriquiri ni
  Remisa n'entre dans la clé.
- Les noms de code isolés (un seul nombre) n'entrent ni dans la clé ni dans H.

## Passage tenu à l'écart H
- Tous les passages de statut N (non glosés) d'au moins 2 nombres : Baracaldo 1856-1858 (préfixe B, sauf images
  exclues ci-dessus) ; Carriquiri et Remisa (préfixe R ; chiffres liés de Remisa découpés en paires si longueur paire,
  sinon « ? » ; lectures doubles « a|b » → « ? »). Coupure « | » entre mots (Baracaldo) et entre passages.

## Mesure (une seule passe)
- Outil : tools/measure_v.py = tools/measure.py de cyphersolver (origin/main ea8775f5dc) avec UNE modification :
  `max_groups` lu dans le protocole (fixé à 20 au lieu de 8 codé en dur), parce qu'un groupe = une lettre ici et que
  la borne de 8 interdit les mots de plus de 8 lettres. Écart au protocole déclaré.
- Métrique « lex » : part des lettres décodées couvertes par des mots du lexique d'au moins 4 lettres
  (min_groups 2, max_groups 20). Lexique = es.json.gz de cyphersolver (mots ≥ 4 lettres) + noms propres tirés des
  seules gloses-mots d'entraînement + une liste fixe de contemporains écrite dans build_v1.py avant tout décodage.
- 200 témoins : permutation des valeurs de la clé entre les codes présents dans H (graine 1856).
- **Critère : lex ≥ 0,85 ET lex ≥ meilleur témoin + 0,30 → VALIDÉ ; marge seule → PARTIEL ; sinon ÉCHEC.**
- Couverture rapportée. Accord en mots non décisif. Résultat ventilé B / R calculé APRÈS, à titre descriptif.
- Gel : MANIFEST_v1.sha256 (protocole, clé, H, lexique) horodaté freetsa (RFC 3161), commité dans un dépôt git
  LOCAL (exigence de l'outil) — rien n'est poussé. H est ensuite grillé.

## Ensuite
Lecture par le sens des passages non glosés (sûr / {probable} / [restitué] / ‹irrésolu›), règle des 95 %.
