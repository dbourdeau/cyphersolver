# Addendum 2 à PREREG-254c (07/12/2026) — écrit avant le gel de la table étendue ; la lettre tenue à l'écart n'a pas été ouverte

État : 8 lettres d'entraînement transcrites et alignées (N° 6, 7, 2, 3 début, 4, 71, 72, 74). Première extraction
(scripts/extrait_254.py, règle d'Opus) : 21 valeurs retenues seulement. Vu ce rendement, j'ajoute UNE seconde source de
candidats, déclarée ici avant tout gel et sans avoir regardé la lettre N° 76 :

**Confirmation des valeurs MED/LOW de la table complète d'Opus** (TABLE-BERLIN.tsv, 1 103 codes, copie
validation/TABLE-BERLIN-complete-Opus.tsv). Ces valeurs, attestées en 1799-1800 mais sous le seuil HIGH, servent
d'hypothèses : on décode les lettres d'entraînement avec base + retenues + hypothèses, et une hypothèse est
**retenue** si le code figure dans un mot décodé apparié au clair (ancre du LCS) ≥ 2 fois, dans ≥ 2 lettres de
l'inv. 254, et si ces ancres font ≥ 60 % des occurrences du code dans l'entraînement. Colonne « origine » = `MED-confirmé`.
Les hypothèses non confirmées ne vont nulle part.
Le reste de PREREG-254c et de son premier addendum est inchangé (lettre, commandes, critères, une seule mesure).
Ajout possible de lettres d'entraînement encore en transcription (N° 75 : v0304 d., v0305 g./d., et v0308 d./v0309 g.
si l'alignement montre qu'elles en font partie).
