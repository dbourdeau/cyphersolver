# Critère, écrit avant tout calcul (28/12/2026)
Objet : 3.01.17 inv. 1532, vues 11 d-12 g. Transcription figée : `transcription.tsv` (SHA-256 dans `SHA256.txt`).

**Mesure principale.** Occurrences de nombres 1-99 alignées sur une lettre de glose. Tirage au hasard (python `random.Random(1656)`) : moitié apprentissage, moitié test. Clé = lettre majoritaire par nombre dans l'apprentissage. Accord = part des lettres du test correctement prédites, parmi les nombres présents à l'apprentissage. Nombres absents : comptés à part. Normalisation unique : v=u, y=j=i.
**Témoins.** 200 clés obtenues en permutant au hasard les valeurs entre les nombres de la clé apprise (graine 1657).
**Validée si** accord ≥ 0,85 ET accord ≥ meilleur témoin + 0,30. Mesure faite UNE fois.
**Codes ≥ 100** : hors mesure ; on note seulement la concordance des gloses répétées.

**Mesure secondaire** (une fois) : la table publiée `targets/beuningen1656/key.tsv`, faite sur d'autres lettres (inv. 1536-1537), appliquée à toutes les occurrences 1-99 ; même normalisation, mêmes 200 témoins, mêmes seuils ; g/c dans « oorloch » reste compté comme écart.

**Réserves connues d'avance.** Le transcripteur avait vu la table du dépôt et les gloses avant de transcrire : transcription non aveugle. Les gloses de mots répétés peuvent tomber des deux côtés du tirage. Un seul lecteur (IA).
**Lu** seulement si clé validée ET ≥ 95 % des mots chiffrés lus par le sens ; sinon « lu en partie » ou « clé seule ».
