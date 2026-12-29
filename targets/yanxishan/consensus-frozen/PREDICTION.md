# Prédiction, écrite et hachée AVANT la mesure (28/12/2026)
**Passe.** Quatrième passe, après la seconde lecture, critère inchangé. CRITERION.md SHA-256 e6ca43ea45a205bbc14e5bc1bfd57acd9661c0359cfb8de16dfe68c3b5f1ffc8. Script mesure.py SHA-256 5aff26ac24ca77fe04a6c9f9bf89f12e1cc60a0327298d2afc8e72e178fce259, exécuté tel quel ; seul le chemin du dossier d'entrée change (lancer_mesure.py). Mêmes 20 groupes, même graine 2812, 200 tables aléatoires, seuils inchangés : couverture >= 0,85, >= meilleur témoin aléatoire + 0,30, phrase plausible.

**Entrées.** (a) niveau 1 seul ; (b) niveaux 1 + 2, groupes complets seulement (certitude « lu »), comme le veut le critère.

**Attendu.**
1. Niveau 1 : c'est un sous-ensemble strict des tables v3. Couverture <= v3, donc 今密 0/20, 平密 0/20, 備密 au plus 1/20, réunion au plus 1/20. ÉCHEC certain par construction. 1731 = 辦 est lu pareil par les deux lecteurs : 備密 et réunion devraient donner 1/20.
2. Niveaux 1 + 2 : la consigne attendait aussi « <= v3 ». Ce n'est PAS garanti : 32 groupes complétés (7 + 10 + 15) n'étaient pas complets dans v3 et peuvent ajouter une présence. Attendu : 0 ou 1 présence de plus, au hasard ; échec attendu, très loin de 17/20.

**Ce que l'échec dira.** Rien contre les tables. La mesure ne valide pas non plus le consensus.
**Non-aveugle.** Les groupes de la cible et les résultats v1 à v3 étaient connus avant cette passe. L'intersection du niveau 2 avec la cible n'a pas été calculée avant ce gel.
