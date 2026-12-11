# PREREG-313 — le chiffre de Buys (Stockholm, 1800) est-il le code de Berlin 1796-1800 ? (NA 2.01.08 inv. 313) — 08/12/2026

Écrit après le repérage (étape 1) et avant toute transcription. La table n'a pas été ouverte : copiée telle quelle, lue par le script seulement. Aucune lecture n'est visée : c'est un test d'identité du code. Antériorité propre au volume non cherchée.

## Ce que le repérage a montré (vues à 1000 px de large, soit 500 px par page)
- Vues regardées : v0029 entière ; moitiés gauches seules de v0252, v0477, v0524 ; quatre agrandissements d'essai (v0029, v0252, v0524).
- Clair aperçu : la page droite de v0029 (copie en clair, en-tête « N° 110 … Stockholm den 25 Nov 1800 … van den Minister Buys ») a été vue en entier à petite taille ; quelques mots sont lisibles à cette taille, je ne l'ai pas lue ni exploitée. Les autres pages ont été recadrées sur la moitié chiffrée.
- Présentation : rangées pleine page de groupes de 1 à 3 chiffres séparés par des points sur la ligne ; 12 à 16 lignes, 140 à 190 groupes par page ; « Heil & Achting / W. Buys » à la fin. Le 4 a la forme d'un « A », le 1 d'un « J » court.
- Marques au-dessus des groupes : un petit rond (anneau), un trait vertical court, une barre horizontale couvrant le groupe, des formes doubles (anneau + point, deux anneaux ou deux points). La marque est posée au-dessus d'un chiffre précis du groupe (premier, deuxième ou troisième).
- Lisibilité : chiffres lisibles à l'agrandissement × 5 avec des confusions possibles (1/5/3, 0/8, 7/1) ; les marques font 3 à 5 pixels : anneau, trait et barre se distinguent, les formes doubles mal.

## Pièces et table
- Unités (trois dépêches différentes, début / milieu / fin du volume) : **v0029 gauche**, **v0252 gauche**, **v0524 gauche**. Images 1000 px, les seules disponibles.
- Table : `TABLE-BERLIN-H.tsv` (436 codes, sha256 c6d91053…71d8), copie inchangée de celle de l'inv. 260.
- Script : `mesure_313.py` = `mesure_260.py` ; seule la ligne de commentaire d'usage (ligne 2 : nom du script et du pré-enregistrement) est changée. Gelé avec ce fichier.

## Règle de transcription (fixée)
- À l'aveugle : seule la moitié chiffrée est recadrée ; aucune page de clair, aucune table.
- Deux passes sur découpages décalés (bandes de lignes et coupures horizontales différentes) ; désaccord non levé → `?`.
- Un groupe = nombre + marque collée, notation de `CONSIGNE-PASSE-BERLIN-origine.md` (inv. 260) : `=` double barre, `-` barre simple horizontale, `~` onde, `v` crochet, `:` deux points, `+` croix, `.` point isolé, `^` chevron, `"` deux petits traits, rien si pas de marque.
- Extensions rendues nécessaires par le repérage, hors de la notation de Berlin : `o` petit rond (anneau) ; `'` trait vertical court unique ; `%` forme double (anneau accompagné d'un point ou d'un second anneau). Toute autre forme : `*`, décrite dans les notes.
- La position de la marque dans le groupe (au-dessus de quel chiffre) n'est PAS notée.
- Points séparateurs non transcrits ; tiret long sur la ligne : `--` ; clair : ligne `CLAIR:` ; doute sur un chiffre ou une marque : `?` après le groupe (le script retire le `?` et compte le groupe).

## Mesure (une seule, une exécution par unité)
Couverture = part des groupes de la page (nombre + marque) présents dans la table. Témoins : 998 tables décalées (numéro n → n+k modulo 999, marque gardée), 99ᵉ centile (q99). Étalonnage connu (inv. 260) : deux lettres de 1798 du même code, couverture 0,3774 et 0,2716, q99 des témoins 0,13 environ.

## Barres (reprises de PREREG-260, fixées)
- Par unité : MÊME CODE si couverture − q99 ≥ 0,08 ; AUTRE CODE si couverture ≤ q99 ; sinon INDÉTERMINÉ. Unité de moins de 60 groupes : rapportée, sans verdict.
- Verdict du volume : **MÊME CODE** si les trois unités le disent ; **AUTRE CODE** si les trois unités le disent ; **INDÉTERMINÉ** dans tous les autres cas.
- Les barres ne bougent pas ; pas de seconde exécution, pas de retranscription après la mesure.

## Ce qui ne sera pas fait
- Pas de mesure de langue (lecteur parmi cinq décodages, mesure 2 de PREREG-260) : pas de lecteur indépendant ici. Un MÊME CODE serait donc « par la couverture seule ».
- Pas de lecture, pas de décodage, pas de comparaison au clair en regard, pas de reconstitution de table.
- Pas de test « nombres seuls, marques ignorées », pas de test d'une table renumérotée.

## Limites dites d'avance
- **Marques** : le script compare nombre + marque. Les marques `o`, `'`, `%` n'existent pas dans la notation de Berlin : un groupe qui en porte une ne peut pas être dans la table. Si la plupart des groupes de l'inv. 313 portent ces marques, la couverture sera basse par construction et le verdict AUTRE CODE dira d'abord « autre système de marques, tel que je le note » ; il n'exclura pas un même dictionnaire numéroté pareil avec d'autres signes. À l'inverse, un MÊME CODE ne peut venir que des groupes sans marque ou à marque `-`, `:`, `.`, `"`.
- 1000 px : erreurs de chiffres et de marques probables, qui abaissent la couverture ; une seule IA, aucune relecture humaine.
- La table ne couvre qu'un tiers environ des groupes d'une lettre du même code.
- Un même dictionnaire renuméroté donnerait AUTRE CODE.
