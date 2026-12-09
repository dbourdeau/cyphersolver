# PREREG-VH-5 — décodage par la v3 des dépêches sans clair de l'inv. 241 — 08/12/2026
Suite de PREREG-VH-4 (TABLE VALIDÉE, 14:18:25 GMT). Écrit avant d'ouvrir les vues sans clair.
## Pièces (vues du crible sans clair d'époque en regard, non utilisées pour la table)
- Lot A : v0021 (volet N° 179, 27 déc. 1797), v0039, v0041, v0042 (3 janv. 1798).
- Lot B : v0093 (N° 190, 3 févr. 1798), v0277-v0278 (N° 229, 16 mai), v0484 (N° 282).
- Lot C : v0310-v0311 (suite du N° 31 ou autre dépêche, à trancher sur l'image), v0497 (volet du 23 nov. 1798 ; son clair sur v0498 n'est PAS ouvert ici).
- Lot D (exploratoire, autres expéditeurs, code probablement différent) : v0155-v0157 (Bourdeaux, Berlin 20 mars 1798) et v0520-v0521 (Blaauw, Paris 4 mars 1798).
## Procédure
1. Un agent Sonnet par lot transcrit le chiffre à l'aveugle (même consigne de marques : `-` `"` `°` `+`), sans table ni clair ; gel sha256 + DigiCert de TOUTES les transcriptions avant tout décodage.
2. Décodage par script, UNE seule exécution : valeurs « sûr » de `table-v3/TABLE-VH-v3.tsv` ; jeton absent ou non sûr → `·` ; nul → omis ; aucune correction après coup. Couverture (groupes à valeur sûre / groupes) rapportée par pièce.
3. Un lecteur indépendant (Sonnet) ne voit que les chaînes décodées (pas les images, pas la table, pas les clairs) ; il propose une segmentation et une lecture en néerlandais avec trous déclarés.
## Statut et barres
- Une pièce n'est dite « décodée en partie » que si sa couverture sûre est ≥ 0,40 ; sinon : « non lue : autre code ou transcription à reprendre », sans lecture.
- « lu » seulement au-dessus de 95 % de lecture sûre : non attendu. Les lots D, hors Van Haeften, valent comme test d'un autre expéditeur ; rien n'est affirmé sans couverture ≥ 0,40.
- Pas de PR, pas de message à Daniel sans mot de Brice dans cette session.
