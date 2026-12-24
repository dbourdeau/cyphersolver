# Consigne de lecture

Tu compares des formes dessinées. Tu n'as rien à déchiffrer.

**N'ouvre que le dossier où se trouve cette consigne.** N'ouvre pas le dossier parent ni aucun autre fichier, ne fais aucune recherche, n'exécute aucun script d'analyse d'image. Si tu connais déjà ce document ou ses signes, dis-le dans ton rapport et arrête-toi.

## Contenu
- `A_LIRE.tsv` : une ligne par vignette : `id`, `planche`, `lettres_permises`.
- `vignettes/<id>.png` : le signe à lire.
- `planches/Q01.png` à `Q10.png` : les exemplaires de référence. Chaque ligne d'une planche porte une lettre (A, B, C…). Les dessins d'une même ligne sont des variantes admises de la même lettre.

La lettre n'a de sens que dans sa planche : le A de Q01 n'a aucun rapport avec le A de Q02.

## Lire une vignette
1. Le signe à lire se trouve **entre les deux traits noirs horizontaux** (en haut et en bas), à mi-hauteur environ. Les signes voisins sont en gris clair.
2. Un bout de trait noir collé au bord gauche ou droit de cette zone appartient souvent au voisin gris : ignore-le. Ignore aussi ce qui vient des lignes du dessus ou du dessous, et les traits d'écriture courante qui traversent.
3. Regarde la planche indiquée et choisis la lettre dont la forme est la plus proche, parmi `lettres_permises`. Juge sur la forme seule.
4. Si aucune forme ne l'emporte vraiment, écris `ILLISIBLE`. C'est une réponse normale ; ne devine pas.

Lis chaque vignette pour elle-même, dans l'ordre du fichier. Ne cherche ni suite, ni répartition, ni équilibre entre les lettres. Regarde les images une à une ou en petits groupes, à une taille où les détails se voient. Ne reviens pas sur une réponse pour l'accorder à une autre.

## Réponse
Écris `REPONSES.tsv` dans ce dossier, séparé par des tabulations, avec cet en-tête exact :

```
id	reponse	remarque
```

Une ligne pour **chacune des 198 vignettes** : `reponse` est une seule lettre permise ou `ILLISIBLE` ; `remarque` est facultative (courte, sans tabulation). Ne modifie aucun autre fichier et n'en supprime aucun.

Quand tout est écrit, termine. Tu n'auras pas les solutions avant la fin.
