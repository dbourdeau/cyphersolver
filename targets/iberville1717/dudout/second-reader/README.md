# Blind second reading of the doubtful groups (R8071, R8072)

A second AI reader (Claude Sonnet) was given only positions (no values) and the images. The files are frozen as made;
their column names and values are in French.

- `POSITIONS.tsv`: the 353 positions (fichier = record, page, ligne = line, rang = rank in the line).
- `LECTURE-B.tsv`: reading B per position; `confiance` sur = sure, probable, illisible = illegible; `alternatives`; `note`.
- `LIGNES-B.tsv`: reading B of the whole lines concerned.
- `COMPARAISON.tsv`: A against B. `lecteur_A/B` = reader A/B; `verdict` accord = agree, désaccord = disagree,
  A seul / B seul = read by A only / B only, illisible des deux = illegible for both; `zone` P10 = the blurred page
  R8071 P10, "hors P10" = elsewhere.
- `SHA256.txt`: hashes and local times (positions before reading B; reading B before the comparison).
- `PROPOSALS_en.md`: the proposals, in English. None has been applied to the transcriptions.
