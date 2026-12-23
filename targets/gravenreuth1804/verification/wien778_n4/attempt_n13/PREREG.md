# PREREG : la clé gelée de 1804 (Wien 777) s'applique-t-elle aux dépêches de 1805 (Wien 778) ?
Écrit le 22/12/2026 AVANT toute transcription de groupe et tout recadrage de Wien 778.
Vu avant : le tamis ; une feuille de six vues réduites (182, 189, 205, 212, 216, 222) pour choisir une page lisible ;
le début de la clé (deux ou trois lignes : 1005, 1023, 1024, 1026) et, dans les notes, quelques groupes fréquents (2509 que, 3034 et 1807 à, 1339/1286/3646 de, 3174 s, 1179 t).

## Clé
targets/gravenreuth1804/verification/data/key.tsv (commit ce4c851), SHA-256 8944108a76fc8c8262953b4639fd265b6f3a08e1167db6cf54878a83e1135f08.
C'est la clé mesurée sur le n° 11 (149 groupes A). NI key_v2.tsv NI key.tsv racine (étendues après test). Aucune modification.

## Portion
N° 13, Munich, 31/05/1805, vue 216, page de droite, toutes les lignes chiffrées. Images 900 px (page d'environ 380 px).

## Transcription
1. Lignes de chiffres recadrées seules, agrandies ; lecture sans ouvrir la clé. « ? » pour un chiffre douteux. Les barres obliques ne sont pas des chiffres.
2. Lisibilité : si moins de 70 % des groupes n'ont aucun « ? », ou si une relecture de 3 lignes (n° 2, 8, 14) sur un autre
   agrandissement donne moins de 70 % de groupes identiques : ARRÊT, « non concluant », pas de mesure.
3. Gel SHA-256 des chiffres, PUIS transcription du clair interligné, gel, PUIS une seule mesure.

## Mesure
Fonction score de measure.py inchangée (tolérance 60 lettres, graine 777, 200 clés permutées), groupes A, remplissages exclus.
- MÊME CODE : score >= 0,85 ET >= meilleur témoin + 0,30, avec au moins 60 occurrences couvertes.
- CODE DIFFÉRENT : lisibilité acquise, score sous le critère, ET couverture A inférieure à 15 % des groupes
  (attendu par hasard : environ 5 % ; sur les pages de 1804 : 32 à 43 %).
- NON CONCLUANT : tout autre cas.
Limite : gel local, sans horodatage extérieur ; un seul lecteur.
