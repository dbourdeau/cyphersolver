# PREREG-1294 — la table de signes de Hébreu 881/882 lit-elle Hébreu 1294 ?

Écrit le 08/12/2026 avant toute transcription de Hébreu 1294. La session qui écrit ceci n'a vu de 1294 qu'une planche de vignettes (vues 8, 10, 12, 14, 20, 40, 60, 80, 500 px de large), pour choisir la page ; aucune lecture.

## Données
- Page d'essai, fixée ici : **vue f012 (page numérotée 7)** de BnF Hébreu 1294, entière. Si elle compte moins de 40 mots, on ajoute la vue f014 (p. 9) entière, et rien d'autre.
- Table : `key.tsv` de la PR dbourdeau/cyphersolver#1463 (22 signes avec valeur), copiée telle quelle dans `outils/key.tsv`. Aucune valeur ajoutée ni changée.
- Transcription : un agent qui ne reçoit que la liste des signes sous codes neutres Z01…, avec leur description de forme, SANS les valeurs, et l'image. Il note les mots (espaces) tels qu'il les voit. Gelée (sha256 + RFC 3161) avant la mesure.

## Mesure (une seule passe, `outils/mesure_1294.py`, graine 1294, 200 contrôles)
- Décodage signe à signe (u/v → u, i/j → i ; signe inconnu → ?).
- part = mots décodés présents dans la liste fermée ci-dessous / tous les mots.
- Liste (latin, 46 formes) : et in ad de per cum est non qui quae que quod ex sed ut siue uel liber libri libro lib eius eiusdem a ab e si hoc item id sunt esse nec aut pro contra super sine ac atque etiam omnia dei deus.
- Contrôles : les mêmes valeurs redistribuées au hasard entre les signes, 200 fois ; on retient le meilleur.

## Barres (non modifiables)
- TABLE VALIDE SUR 1294 : mots ≥ 40, part ≥ 0,20 et part ≥ meilleur contrôle + 0,10.
- ÉCHEC : part < meilleur contrôle + 0,03.
- Sinon INDÉTERMINÉ.

## Limites connues d'avance
- La liste ne contient que des mots-outils : une page de titres ou de noms propres peut rester sous 0,20 avec une table juste. Le découpage en mots dépend du transcripteur ; un mot coupé ou collé ne compte pas.
- Zotenberg (1866) dit ce texte latin ; si la page est en français, le test échoue sans rien dire de la table.
- Le test ne valide pas les signes rares (h, y, x, z) et ne constitue pas une lecture. Zotenberg a lu cette écriture avant nous : aucune première lecture n'est en jeu.
