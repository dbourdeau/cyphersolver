# Avenant 1, 2026-12-23 15:55:25 CET, avant tout déchiffrement et tout calcul (score inconnu)
- Images : captures des 5 vues dans Chrome, page par page (robots.txt « Disallow: / » pour tous ; consultation lente autorisée par Brice le 23/12). L'auteur de cet avenant a vu les pages en les capturant, après avoir haché le protocole.
- Écart : corpus = Merian, Topographia Hassiae, 1655 (Wikisource, copie locale, sha256 4ce9ab82...c5652), XVIIe s. et non XVIIIe s., faute de corpus XVIIIe s. local.
- Corpus : balises <...>, {{...}}, [[...]] et titres === ôtés ; ä ö ü ß -> a o u ss ; a-z seulement, sans espaces ; bigrammes, lissage +1.
- Score : moyenne de log P(b|a) sur les bigrammes internes à un passage dont les deux lettres sont notées.
- Signes : D (d bouclé) = f selon key.tsv ; S = s. Toute hésitation (a|b) ou tout désaccord dans une des deux copies = « ? ». L orné (124-16) = « ? » car hors conventions.
- 125-03 : le L final est hors chiffre, la rangée de clé d'époque s'arrête à la 7e lettre.
- 124-04 contient deux passages (8 + 7 lettres), séparés par un mot en clair.
- Passages : voir RUNS dans mesure.py. Règle de réussite inchangée.
