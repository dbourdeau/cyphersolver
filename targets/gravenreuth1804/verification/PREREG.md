# PREREG : BayHStA Gesandtschaft Wien 777, chiffre à groupes de 4 chiffres, 1804
Écrit le 22/12/2026 AVANT toute transcription de groupe, tout alignement et toute reconstruction de clé.
Vu avant : les 14 vues à 1500 px à l'écran (pour savoir ce qu'elles contiennent) ; quelques groupes fréquents
remarqués à l'oeil (2509, 3034, 3174). Table de 1805 (france-bayern.info) : signalée, NON ouverte ; CLES-BAVIERE-1800 : NON ouvert.

## Constat matériel préalable
La vue 250 n'est pas interlignée : page de droite = minute en clair (sénatus-consulte organique), de même la vue 246 droite.
Elles suivent matériellement les n° 6 et 5 et pourraient en être le clair. Hypothèse à tester (H2), pas un acquis.

## Matériel
- Construction (interligné) : vues 166-167 (n° 9), 253-254 (n° 10 ; 252 = même page que 253), 257-258 (n° 12).
- Tenue à l'écart : vue 255 (n° 11, 14/12/1804), page de droite. Non transcrite avant le gel de la clé.
- Cibles : vues 244, 245, 246 gauche (n° 5), 248, 249 (n° 6).

## Clé
Un groupe = un nombre de 4 chiffres (chaîne continue, sans égard aux barres et fins de ligne). Le trait sous un chiffre est noté mais ignoré.
Valeur = segment du clair attribué par alignement monotone sur les seules vues de construction. Clé gelée (SHA-256) avant transcription de la vue 255.

## Mesure unique (H1)
Vue 255 : chiffre et clair transcrits, gelés, puis UNE mesure.
Pour chaque occurrence dont le groupe est dans la clé : on cherche l'alignement monotone (programmation dynamique) des valeurs prédites
sur le clair normalisé (minuscules, sans accent ni espace), page entière, chaque valeur devant être trouvée exactement, dans l'ordre, sans chevauchement,
et à moins de 60 caractères de sa position attendue (proportionnelle au rang du groupe, ligne par ligne).
Score = caractères des valeurs placées / caractères des valeurs prédites.
Témoins : 200 clés où les valeurs sont permutées entre les groupes de la clé (graine 777).
Réussite : score >= 0,85 ET >= meilleur témoin + 0,30. Au moins 60 occurrences couvertes, sinon « non mesurable ».
Rapportés aussi : couverture (occurrences dans la clé / total), accord sur les valeurs d'au moins 3 lettres.

## Ensuite seulement
Application aux cibles. H2 (la minute voisine est le clair de la dépêche) : même score, valeurs de la clé contre la minute, mêmes 200 témoins, rapporté sans rejeu.
Si H2 tient, la lecture n'est pas inédite : clair d'époque dans le même volume, statut « clair contemporain + clé reconstruite ».
Écart connu : le gel ne quitte pas la machine (consigne : rien publier). À signaler dans tout livrable.
