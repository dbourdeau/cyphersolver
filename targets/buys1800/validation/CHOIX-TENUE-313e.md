# Choix de la paire tenue à l'écart pour PREREG-313e — 09/12/2026, fil 🔓 (Claude Opus, sous-agent)

Fait AVANT toute transcription d'un clair du lot 3, AVANT la construction de la table v4, AVANT tout envoi à Fable.
Gelé (sha256 + horodatage DigiCert) avant la suite.

## Repérage (lot 3, 29 vues HD : `na-20108-313-hd-lot3/`)
Sept paires chiffre / copie en clair repérées sur vignettes 400 px (illisibles) puis en HD pour les seules pages chiffrées :
| id | dépêche | chiffre | copie en clair |
|---|---|---|---|
| U086 | N° 94, Stockholm 28 octobre 1800 | v0086 d, v0087 g, v0089 d | v0087 d, v0088 g |
| U096 | (à lire sur l'en-tête) | v0096 d, v0097 g, v0098 d | v0097 d |
| U300 | (id.) | v0300 d, v0301 g, v0303 d | v0301 d, v0302 g |
| U308 | (id.) | v0308 d, v0309 g | v0309 d |
| **U341** | **N° 46, Stockholm 16 mai 1800** | **v0341 d, v0342 g, v0344 d** | **v0342 d, v0343 g** |
| U363 | (id.) | v0363 d, v0364 g, v0366 d, v0367 d, v0368 g | v0364 d, v0365 g-d |
| U427 | N° 34 (en-tête) | v0427 d, v0428 g-d, v0429 g, v0431 d, v0432 g-d | v0429 d, v0430 g-d, v0431 g |
(Répartition exacte des pages à confirmer par les transcripteurs.)

## CONTRÔLE OBLIGATOIRE longueur du clair / nombre de groupes (sans lire le clair)
Méthode mécanique : `lot3/notes/compte_lignes_clair.py` (profil d'encre horizontal sur la demi-page réduite ×¼, lignes
comptées et largeur d'encre cumulée ; aucune image du clair regardée à une taille lisible). Étalonnage sur des paires connues :
U500 1 814 lettres / 17 762 px = 0,102 ; N° 17 1 817 / 17 662 = 0,103 ; U248 2 335 / 29 732 = 0,079.
Groupes : comptés à l'œil sur l'image du chiffre (lignes × groupes par ligne), réclames vérifiées.

| candidat | groupes (≈) | lignes clair (profil, en-tête compris) | lettres estimées | lettres/groupe | réclames |
|---|---|---|---|---|---|
| U086 (N° 94) | 9×11 + 18×11,5 + 17×11,5 ≈ 500 | 29 + 15 | 1 650-2 170 | 3,3-4,3 | 666/600 ? → 600 ; 105° → 105° |
| **U341 (N° 46)** | 11×12 + 20×12 + 15×11,7 ≈ 545 | 28 + 13 | 1 480-1 950 | **2,7-3,6 (centre ≈ 3,2)** | 240 → 240 ✓ ; 430 → 430 ✓ |

## Choix : U341 = N° 46, Stockholm 16 mai 1800
- Chiffre : v0341 droite (en-tête daté, 11 lignes), v0342 gauche (20 lignes), v0344 droite (15 lignes, fin signée
  « Heil & Achting / W. Buys »). Réclames concordantes aux deux changements de page : AUCUNE page manquante, AUCUN bouche-trou.
- Clair : copie d'époque v0342 droite + v0343 gauche (v0343 droite et v0344 gauche blanches). Non lu.
- ≥ 250 groupes, ≈ 1 500-1 900 lettres : rapport ≈ 3,2 lettres/groupe, dans la plage des autres dépêches (3,25-3,56).
- U086 (rapport moins net, réclame de v0086 à confirmer) va à l'apprentissage.
- Mois de mai : aucune dépêche de mai dans l'apprentissage (janv., févr., juin, juil., oct., nov.) ; même main de chiffre.

## Règle fixée ici pour la mesure (contre l'erreur de 313d)
- Le fichier mesuré sera la transcription du chiffre telle quelle : **aucun bouche-trou**, sauf preuve matérielle (page
  manquante attestée par réclame non suivie ET rapport lettres/groupe hors 2,8-4,2) ; ici les deux réclames sont suivies.
- Si le transcripteur du chiffre trouve un nombre de groupes hors 400-650, ou le transcripteur du clair une copie
  incomplète : NON CONCLUANT, pas de mesure.

## Expositions déclarées (avant gel)
- J'ai vu le chiffre U341 en entier à ~600 px de large (en-tête lu : N° 46, 16 mai 1800, « Ontf. 31 mai 1800 ») pour compter
  les groupes ; ce n'est pas le secret mesuré. La transcription du chiffre sera refaite à l'aveugle par un sous-agent neuf.
- Clair U341 : vu seulement en vignettes de 400 px pour une double page et en bandes de 240 px (illisibles) ; profil d'encre
  calculé par script. Aucun mot lu.
- U341 ne sera envoyé à aucun modèle (Fable compris) et n'entre dans aucune table, aucune validation croisée.
