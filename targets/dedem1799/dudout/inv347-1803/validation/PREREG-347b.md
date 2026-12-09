# PREREG-347b — la table 1799 complétée par les N° 30 et N° 26 (table v2) lit-elle le N° 29 de 1803 (inv. 347) ? — 09/12/2026

Fil 🔓 Déchiffrement, Claude (Opus). Écrit et gelé AVANT toute ouverture de la copie en clair du N° 29 (aucune vue v0038-v0045 ouverte par la session principale ; seul le sous-agent de transcription aveugle a vu v0042 et la moitié gauche de v0043).

## Pourquoi un 347b
PREREG-347 (table 1799 seule sur le N° 30) : S = 0,696, témoins max 0,207 → ÉCHEC par la barre. Post hoc : même codebook avec valeurs-mots longues rendues autrement par le copiste de 1803 et quelques codes révisés/ajoutés. Le N° 30 et le N° 26 (chiffre + clair d'époque) servent maintenant d'APPRENTISSAGE ; le N° 29 est l'unité NEUVE.

## Table v2 (fixée, non modifiable après gel)
- `validation/TABLE-V2-1803-mesure.tsv` (754 codes) = colonnes code + valeur de `table/v2/TABLE-V2-1803.tsv`, construite ainsi :
  - `key_constantinople_1799.tsv` (dbourdeau/cyphersolver origin/main e3ce0322), lignes HIGH + PROB, CTRL exclus (= `TABLE-DEDEM1799-mesure.tsv` de PREREG-347) ;
  - moins 387~ (« rijk », PROB) et 412 (« de Fransche natie ») : contredits par les paires de 1803 ;
  - plus/à la place : `table/v2/APPRENTISSAGE-N30.tsv` (44 valeurs, N° 30 complet) et `table/v2/APPRENTISSAGE-N26.tsv` (96 valeurs, N° 26 L01-L28 = 353 groupes ; la fin du chiffre en v0053 n'a pas servi), chaque valeur relue à la main sur le contexte et la place alphabétique de la série ; brouillons `table/v2/ALIGN-N30.tsv`, `ALIGN-N26-brut.tsv` (`table/v2/aligne.py`).
- Ajustement d'apprentissage (en échantillon, SANS valeur de test) : N° 30 S = 1,000 (11 plages), N° 26 S = 0,931 (29 plages, avant la règle de cadre).

## Chiffre (gelé avec ce PREREG)
- `chiffre/CHIFFRE-N29.txt` : N° 29 « Duplicaat », Belgrade près Constantinople, 14 juillet 1803, v0042 d (L01-L13) + v0043 g (L14-L30), 427 groupes, transcription à l'aveugle par un sous-agent Opus neuf (aucune table, aucun clair ; moitié droite de v0043 jamais ouverte) ; notes `chiffre/NOTES-CHIFFRE-N29.md`. Utilisé tel quel : pour les groupes douteux, la première lecture est retenue (`836=`, `808x`).

## Règle de comparaison (fixée avant la mesure) — `validation/mesure_plages_v2.py`
Identique à `mesure_plages.py` (PREREG-347) sauf :
1. normalisation des variantes orthographiques du copiste, appliquée identiquement à la table, au clair et aux témoins : minuscules sans accents, lettres seules ; j,y→i ; v→u ; z→s ; ph→f ; ck→k ; c devant e/i→s ; c devant autre chose que h→k ; dt→t ; lettres doublées réduites à une ;
2. conversion `+`→`x` (allographes, NOTES de la cible) faite dans le script ;
3. cadre : un contrôle <begin> (432= 578~ 900~ 410x) parmi les 10 premiers groupes est retiré avec ce qui le précède ; un <end> (257x 734= 996x) parmi les 10 derniers est retiré avec ce qui le suit.
- S = part des plages décodées (suites de groupes connus, ≥ 5 lettres normalisées) retrouvées dans le clair à ≤ ⌊n/5⌋ éditions ; 200 témoins (valeurs permutées), graine 29.

## Juge : copie en clair d'époque du N° 29
- Sera transcrite APRÈS le gel et l'horodatage, par un sous-agent neuf qui ne voit ni la table ni le chiffre transcrit : copie en clair du Département portant « N° 29 » (attendue v0043 page droite, avec début/suite possibles dans v0038-v0045), une passe + relecture des mots douteux, `clair/CLAIR-N29.txt` ; gelée (sha256 + DigiCert) avant la mesure. Si la copie trouvée fait moins de 300 lettres : NON CONCLUANT.

## Mesure (une seule exécution)
`/usr/bin/python3 -I validation/mesure_plages_v2.py validation/TABLE-V2-1803-mesure.tsv chiffre/CHIFFRE-N29.txt clair/CLAIR-N29.txt 29 > validation/RESULTAT-347b.txt`
- **PASS** si S ≥ 0,85 ET S ≥ max(témoins) + 0,30 ; **NON CONCLUANT** si moins de 8 plages ; sinon **ÉCHEC**. Résultat horodaté aussitôt ; aucune seconde mesure ; aucune correction de table, de chiffre ou de règle après ouverture du clair.

## Suite selon le verdict
- PASS : le codebook de 1799 (Croiset, Constantinople), étendu, est celui de 1803 ; extension de la cible dedem1799 (sous-dossier `dudout/inv347-1803/`), classe « already solved in archive / key recovered from adjacent plaintext » ; recherche des dépêches sans copie en clair.
- ÉCHEC / NON CONCLUANT : rien de publié ; analyse post hoc déclarée comme telle.
