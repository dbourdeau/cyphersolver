# RESULTAT — la table apprise sur P109+P111 prédit-elle les gloses de P112 ?
Vol. 289 (A0040370), lettre de Karl XI du 21/10/1674. Mesure contre une vérité extérieure partielle (gloses d'époque, main non identifiée, peut-être celle du déchiffreur : non établi), pas contre un clair.

**Classe : NON CONCLUANT** (critère fixé d'avance non atteint). Ni « lu » ni « déchiffré ». La table n'est ni validée ni infirmée.

## Table apprise (FAIT, sortie/table_apprise.json)
21 groupes d'accord A/B (même suite de nombres, même glose sûre) : 14 en P109, 7 en P111. 4 mots à nombre unique (777 Alliance, 1495 den, 1281 Efter, 2291 kraft) ; 43 nombres↔lettres issus de 11 groupes lettre à lettre (ex. 32 e, 88 e, 224 a, 11 a, 364 t, 55 n) ; 6 groupes mixtes restent inexpliqués.

## Validation croisée (étape 1, avant P112)
109→111 : 11/17 corrects (0,647 ; témoin max 0,471). 111→109 : 10/18 (0,556 ; témoin max 0,278). Poolé 21/35 = 0,600, couverture 0,38 ; 200 témoins (valeurs permutées, graine 20261221) : max 0,257, moyenne 0,074. Faisable (0,600 > 0,257 + 0,15). Seulement 35 nombres connus.

## Critère (fixé avant P112, PREREG.sha256)
Accord ≥ 0,45 ET ≥ max(témoins) + 0,15 ET ≥ 10 nombres connus.

## Mesure unique sur P112 (sortie/mesure_P112_brut.txt)
Portion : 4 groupes (sur 28), 20 nombres, 14 connus (couverture 0,70) ; seul 1 groupe est lettre à lettre. **Accord 2/14 = 0,143** ; témoins : max 0,143, moyenne 0,013, 2 témoins sur 200 ≥ réel. Critère : **non atteint** (0,143 < 0,45 ; pas au-dessus des témoins).
Détail (rapporté tel quel) : « à couvert » (5 nombres, 8 lettres) 0/4 connus ; « därewid » (6 nombres, 7 lettres) 0/5 ; « det » (4 nombres, 3 lettres) 0/2 ; « samma » (5/5) 2/3 (m, a justes ; 187→t au lieu de a).
Les 2 points corrects viennent d'un seul groupe.

## Analyse (post hoc, hypothèse, non mesurée)
3 des 4 groupes de la portion ont un nombre de nombres ≠ nombre de lettres : la notation stricte les compte faux. La table porte pourtant plusieurs valeurs cohérentes dans ces groupes (« därewid » : 28 d, 107 r, 202 i, 28 d ; « det » : 32 e, 364 t, voir le brut), ce qui suggère des groupes mixtes (lettres + signes à plusieurs lettres) plutôt qu'une table fausse. Ce n'est pas une mesure : P112 est maintenant grillée et la règle n'a pas été fixée d'avance.

## Limites
Portion minuscule (4 groupes) car le filtre d'accord glose/découpe est sévère ; gloses douteuses (42 chez A, 50 sur 99 chez B) ; découpes en groupes différentes (A 162, B 144) ; table apprise sur 21 groupes ; P112 est maintenant grillée pour toute mesure sur ces gloses ; main de la glose non identifiée. Divulgation : quelques mots de gloses de P112 vus en prose dans TRIAGE/NOTES avant l'étape 1 (voir LOG.md) ; ils n'ont servi ni à la table ni au critère.

## Pour aller plus loin
Images 115-136 (gloses non vues, vraie portion tenue à l'écart) ; relecture des 23 nombres en désaccord ; relecture des gloses à 2000 px pour élargir les groupes d'accord ; règle pré-enregistrée tolérante aux groupes mixtes (test sur nouvelles pages).
