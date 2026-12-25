# Lecture du sens (lecteur aveugle)
Une lettre en espagnol de l'ambassadeur Alonso Sánchez, Venise, octobre-novembre 1522, décodée mécaniquement : BRUT.txt. Les coupes de mots y sont fausses, quelques lettres peuvent l'être. `«mot»` = écrit en clair ;
`<abc>` = mot codé sans valeur ; `<x?>` ou `…` = signe douteux ou perdu ; `|` = signe nul ; valeur de code suivie de `?` = peu sûre. Codes : la terminaison suit souvent (« dezir » + « r »).
u/v, i/y/j, c/ç/z, lettres simples ou doubles varient. Tu rétablis les mots ; tu ne corriges que ce que la phrase impose.

Interdits : ouvrir autre chose que ce dossier-ci ; dépôt, web, édition, autre transcription ou traduction de la lettre ; sous-agent ; rm, mv.

## Fichiers à écrire, dans ce dossier
1. `LECTURE.txt` : une ligne par ligne du brut, même référence (`208r.01 mot mot ...`), toutes les lignes, dans l'ordre. Orthographe du brut, minuscules, mots recoupés.
   - mot tel que le brut l'épelle : le mot nu ;
   - mot où tu changes, ôtes ou ajoutes une lettre ou une valeur de code : `{mot†}` ;
   - lettres ou mots perdus que tu restitues : `mo[t]` ;
   - code sans valeur ou suite non comprise : `<abc>` tel quel, parties liées par `·` et sans espace (`<abc·s>`) ;
   - mot épelé mais qui te paraît étrange, ou incertain : `mot[?]` ;
   - mot en clair : `«mot»`, plusieurs mots clairs de suite dans les mêmes guillemets ;
   - mot coupé en fin de ligne : `mo-` puis le reste au début de la ligne suivante. Une expression codée d'un seul bloc (Rey de Francia) s'écrit en mots séparés.
2. `NOMS.txt` : `référence nom` pour chaque nom propre de personne ou de lieu lu en chiffre (un par ligne).
3. `SENS.md` : traduction anglaise suivie, page par page, `[...]` pour les trous ; puis la liste des passages qui ne se construisent pas.
N'invente rien : un trou est une réponse normale. Rends seulement : nombre de lignes, de `†`, de `[?]`, et si tu as suivi la consigne.
