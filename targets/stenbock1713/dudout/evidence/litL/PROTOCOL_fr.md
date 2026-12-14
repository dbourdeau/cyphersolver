# C01 — protocole (écrit le 2026-10-27 04:36 CET, AVANT tout calcul de décodage)

Matériau : Erlund, *Geheime Nachrichten von dem Schwedischen Grafen M. Stenbock* (Sonderburg 1732),
Riksarkivet, Manuskriptsamlingen SE/RA/760004/42, IIIF R0000422 (marque « domaine public », PDM 1.0).
- Clé : « Lit. F », p. 160 (image 86) : alphabet de signes de Stenbock pour sa correspondance secrète en captivité.
- Chiffré témoin : « Lit. L », p. 377 (image 144, page droite) : lettre de Stenbock (non signée) à Malmberg à Lübeck,
  Copenhague 21 juillet 1714 ; Erlund écrit le chiffre au-dessus de son déchiffrement allemand (interligne).

Questions : (1) la clé Lit. F lit-elle le chiffre de Lit. L ? (2) le déchiffrement d'Erlund est-il fidèle au chiffre ?

Procédure, figée ici :
1. Transcrire la clé Lit. F en étiquettes de forme (key_litF.json), sans regarder Lit. L ; douteux marqués « ? ».
2. Transcrire le chiffre de 4 lignes entièrement chiffrées de Lit. L (lignes soulignées et suivantes, image 144 droite,
   bas de page) en étiquettes de forme, sans regarder la ligne allemande dessous (cache manuel : recadrage du seul chiffre).
3. Appliquer la clé (decode.py) → texte brut ; aligner mot à mot sur le texte d'Erlund ; mesurer : part des signes
   dont la valeur clé = la lettre d'Erlund.
4. Seuils fixés d'avance : ≥ 90 % d'accord = clé validée sur ce témoin ; 60–90 % = clé à corriger (écarts listés,
   formes douteuses envoyées en relecture aveugle ciblée) ; < 60 % = autre système.
5. Témoin négatif : la même mesure sur le chiffre décalé d'un mot (alignement faux) doit tomber < 30 %.
6. Statuts : fait / hypothèse / essai négatif / candidate / corroboré. Rien publié, rien envoyé.
