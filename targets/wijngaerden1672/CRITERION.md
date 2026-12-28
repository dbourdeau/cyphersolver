# Critère, écrit avant tout calcul par programme (28/12/2026)
**Déclaration.** Ce n'est pas un essai à l'aveugle. Pendant la transcription, avant ce fichier, l'agent avait vu la clé publiée `wijngaerden1673` et l'avait appliquée de tête à presque tous les mots glosés, et au passage sans clair de la vue 15 g (avec 22, puis 11, comme indicateur). Il s'attend donc à un succès. Les nombres et gloses ont été écrits d'après l'image ; les écarts entre glose et chiffre ont été gardés.

- Données : `transcription.tsv`, mots glosés sans drapeau. Hors mesure : codes à trois chiffres, mots abrégés (A), mots sans glose (N).
- Normalisation des gloses : minuscules, v = u, j = i, ÿ/ij = y. Rien d'autre.
- K1 (clé apprise) : les mots sont tirés au hasard en deux moitiés, graine 1566. Table (indicateur, nombre) -> lettre, à la majorité, sur les mots de la première moitié où nombre de chiffres = nombre de lettres. Mesure sur l'autre moitié.
- K2 (candidate) : règle de `wijngaerden1673` telle que publiée, sans rien apprendre ; mesurée sur la même moitié, puis sur tout à titre descriptif.
- Accord = lettres identiques / colonnes de l'alignement d'édition mot à mot. Nombres absents de la table : jokers, retirés du dénominateur et comptés à part.
- Témoins : 200 tirages. K1 : lettres de la table permutées. K2 : 24 lettres permutées, blocs de trois gardés.
- Succès : accord >= 0,85 ET >= meilleur témoin + 0,30. Une seule mesure ; `mesure.py` refuse d'écraser `resultats.json`.
- Vue 15 g : lue seulement si K1 ou K2 passe. K1 ne contient pas l'indicateur 11 : la lecture dépend de la règle K2.
