# RESULTAT : mesure unique sur P0010 (f. 5r), clé K1 gelée

Mesure faite le 22/12/2026 par `scripts/measure.py` (un seul passage, garde `sorties/MESURE_DONE`), après vérification de `GEL.sha256`. Détail par mot : `sorties/mesure_detail.json` ; sortie brute : `sorties/measure.out`.

## Verdict du protocole : **ATTEINT** (les deux lecteurs)

| lecteur | mots chiffrés | mots notés (≥ 3 lettres) | dans le dictionnaire | **S_mots** | loglik 5-grammes / lettre | meilleur témoin (400) | seuil absolu 0,65 | seuil relatif (meilleur + 0,30) |
|---|---|---|---|---|---|---|---|---|
| A | 132 | 96 | 70 | **0,729** | −2,121 | 0,125 | oui | oui (0,425) |
| B | 133 | 94 | 69 | **0,734** | −2,023 | 0,128 | oui | oui (0,428) |

Aucune figure de P0010 n'est absente de K1. Aucun mot de P0010 n'est un nomenclateur.

## Témoins (200 + 200 par lecteur, S_mots)

| lecteur | type | min | médiane | p95 | max |
|---|---|---|---|---|---|
| A | clés à table permutée | 0,000 | 0,010 | 0,094 | 0,125 |
| A | chaînes mélangées | 0,010 | 0,062 | 0,094 | 0,115 |
| B | clés à table permutée | 0,000 | 0,011 | 0,085 | 0,128 |
| B | chaînes mélangées | 0,000 | 0,053 | 0,096 | 0,117 |

Sous-score de secours (loglik par lettre) : réel −2,12 (A) / −2,02 (B) ; clés permutées médiane −7,38 / −7,41 (max −6,43 / −6,50) ; chaînes mélangées médiane −6,27 / −6,28 (max −6,03 / −5,98). Séparation nette (> 4 nats par lettre).

## K1 (estimée sur l'apprentissage seul, 40 redémarrages tous convergés vers le même optimum, `sorties/K1.json`, `sorties/learn_k1.log`)

17 figures nouvelles par rapport à K0 (clé de Morier) : 10→t (2 occ.), 11→∅ (nulle, 48 occ.), 12→∅ (14), 13→m (2), 14→m (4), 15→h (28), 18→e (22), 19→a (10), 20→∅ (10), 22→∅ (6), 27→i (1), 41→e (4), 52→t (1), 71→∅ (2), 81→e (22), 88→z (6), 94→d (2) (occurrences A+B). Les valeurs à ≤ 4 occurrences sont des estimations faibles.

## Lecture critique du résultat (honnêteté)

1. **Sensibilité au dictionnaire.** Le dictionnaire (24 135 entrées) contient des entrées du lexique de Daniel absentes du corpus et qui sont en réalité des fragments ou du bruit : `ure`, `tould`, `hould`, `dis`, `disc`, `ily`, `prin`, `ful`, `tothe`. Elles comptent comme hits : 8 hits du lecteur A et 12 du lecteur B n'ont aucune occurrence dans le corpus anglais (dont quelques mots authentiques : `paternal`, `unite`, `discretion`). En retirant tous ces hits (borne basse, a posteriori, non décisive) S passe à 0,646 (A) et 0,606 (B) ; en y remettant les trois mots authentiques, à ≈ 0,667 (A) et ≈ 0,638 (B). **Le critère fixé est atteint, mais la marge sur 0,65 est étroite et dépend de la permissivité du dictionnaire.** Le critère relatif (> 0,40 au-dessus du meilleur témoin) est très large.
2. **Échecs réels** (A, 26 mots) : coupures/jonctions du copiste ou séparateurs douteux (`adeath`, `theseif`, `toend`, `ofa`, `inits`, `peledby`, `fulasent`), orthographe de l'époque ou du copiste (`arangement`, `strugle`, `comon`, `horor`, `unles`, `felings`, `iealouhy`), noms propres (`abas`, `merza` = Abbas Meerza), et lectures de figures incertaines (`ocahion`, `neareht`, `wishid`). Aucune figure de K0 n'est mise en cause avec certitude par ces échecs (voir `LECTURE.md` pour les points à vérifier).
3. **Écarts au protocole** : voir § ci-dessous.

## Écarts au protocole et incidents

- Avant le PREREG, le texte de P0010 (L01-L30 des deux lecteurs) a été affiché une fois à l'écran lors de la prise de connaissance du format, et une lecture mentale de L02-L03 avec K0 a été faite (déclarée dans le PREREG § 0). Elle n'a servi à aucune estimation de figure.
- La figure 15 est estimée h (28 occurrences) par le modèle de langue ; la lecture `LECTURE.md` en discute (will/would ?).
- Un premier lot de commandes a été refusé par le classificateur d'autorisation (écriture + exécution combinées) ; refait en deux temps, sans effet sur les données.
- Aucune modification des fichiers de lecture ; aucune écriture hors `mesure/` et du scratchpad ; réseau : deux téléchargements Gutenberg (#52189, #51819) et cinq requêtes de recherche gutenberg.org espacées de ≥ 8 s.
- `PREREG.md` : SHA-256 `be54cd06ab47e7cbf5242fa76bf2e6db3741076447d4f53bd9f1d16d06b182f1`, horodaté 2026-12-21T23:10:46Z ; GEL à 23:11:19Z ; mesure ensuite.
