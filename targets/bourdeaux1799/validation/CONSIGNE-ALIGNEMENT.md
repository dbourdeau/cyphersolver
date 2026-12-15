# Consigne d'alignement (lettres d'entraînement seulement)
But : pour une lettre dont on a (a) le chiffre transcrit et gelé (`transcriptions/fusion/<page>.txt`, NE PAS MODIFIER)
et (b) la copie d'époque en clair (images), produire :
1. `clairs/<LETTRE>-clair.txt` : transcription diplomatique du clair (orthographe du manuscrit, une ligne par ligne,
   en-tête `#` avec scans), puis une ligne `#FIN-ENTETE` avant le corps du texte (formules d'en-tête et signature
   exclues du corps si elles ne sont pas chiffrées). Les passages que le chiffre laisse en clair sont à noter.
2. `alignements/<LETTRE>-align.tsv` : colonnes `pos  page  ligne  code  valeur  confiance  note`, une ligne par
   groupe du chiffre dans l'ordre (pages dans l'ordre indiqué). `valeur` = mot, partie de mot (préfixer/suffixer
   d'un `-` : `ge-`, `-heid`), nom, ou `<nul>` (groupe nul/blanc) ou `?` si non attribuable. Un code peut valoir une
   syllabe ou plusieurs mots (« De Heer van »). `confiance` = HIGH (ancrage sûr : position verrouillée entre deux
   ancres et cohérente), MED, LOW.
Méthode : repérer d'abord les codes répétés et les mots répétés (de, van, het, en, dat, te…) et les noms propres ;
avancer de proche en proche ; si le clair et le chiffre divergent (copie abrégée, passage resté en clair, omission),
le noter. Un même code doit garder la même valeur dans toute la lettre : signaler toute contradiction dans `note`.
Notation des codes = exactement celle du fichier fusion (chiffres + marque ; `?` final = douteux, à garder tel quel).
Interdits : ouvrir des scans ou fichiers d'autres lettres que celle confiée ; ouvrir quoi que ce soit concernant le
N° 9 (6 août 1799) ou les scans 0097-0106 ; réseau ; navigateur ; modifier les fichiers gelés.
Outils : `/usr/bin/python3 -I` ; pour recadrer une image : `/usr/bin/python3 -I scripts/crop.py IMG OUT x0 y0 x1 y1 [largeur]`
(fractions 0-1), sorties dans le scratchpad.

## Ajout v3 (04/12/2026 soir, lot 4 — table syllabique)
- Valeurs : mot, préfixe `x-`, suffixe `-x`, infixe `-x-`, plusieurs mots, `<nul>`. Découpe un mot en morceaux quand
  plusieurs groupes le portent (ge- -hei- -me) : la table v3 apprend aussi les affixes.
- HIGH = ancrage positionnel sûr DANS cette lettre (entre deux ancres, nombre de groupes cohérent). Les alignements
  N01… existants peuvent être cités en `note` mais n'élèvent pas seuls la confiance.
- Contrôle de cohérence (pas une preuve) : la marque semble désigner une section alphabétique du répertoire
  (`+` A-C, sans marque D…, `=` G-M, `~` M-P, `v` R-V, `:` W-Z et noms de pays, `"` noms/locutions) ; les mots
  très fréquents (de, het, en, te, van, die, dat…) ont des homophones dans toutes les sections. Une valeur rare qui
  contredit sa section doit être au plus MED, avec une note.
- Interdit absolu : scans 0127-0131 et tout fichier L0127 (lettre tenue à l'écart).
