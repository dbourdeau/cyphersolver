# thirtieth1915 : relecture des codes douteux de 0211, 0233b, 0243 (26/12/2026)

Base : origin/main 8c3eb5033e1. Fixé AVANT d'ouvrir les pages. La clé (`key.tsv`) ne change pas.

## Lecteurs
- Deux agents lecteurs (A : Opus, B : Sonnet), séparés. Ils ne reçoivent que des images recadrées des
  trois télégrammes et la forme des groupes (4 lettres = consonne, voyelle, consonne, voyelle).
  Ni clé, ni transcription existante, ni chinois, ni le nom du dossier du dépôt.
- Chaque lettre qu'un lecteur juge incertaine est suivie de `?`.

## Règle, appliquée aux seuls codes notés `douteux` (0211 : 3, 0233b : 7, 0243 : 6)
Un code passe à `ok` si les trois conditions sont réunies :
1. A et B donnent les mêmes 4 lettres, sans `?` ;
2. ces lettres donnent par la clé le caractère déjà retenu, ou un autre caractère ;
3. un juge de sens (agent séparé, qui ne voit ni images ni lettres ni le résultat des lecteurs) répond
   « se lit tel quel » pour ce caractère à cette place, sans correction ni substitution supposée.
Sinon le code reste un trou. Si A et B s'accordent sur d'autres lettres que les nôtres, la transcription
change même quand le nouveau caractère reste un trou.

## Recul
Un code noté `ok` où A et B s'accordent, sans `?`, sur d'autres lettres que les nôtres est signalé et
redevient `douteux` tant qu'il n'est pas départagé.

## Seuils (règle de Daniel, document par document)
0211 : au plus 2 trous (36 codes). 0233b et 0243 : au plus 2 trous (plancher des textes courts).
Limite déclarée : les lecteurs sont des modèles d'une même famille, leurs erreurs peuvent être corrélées.
