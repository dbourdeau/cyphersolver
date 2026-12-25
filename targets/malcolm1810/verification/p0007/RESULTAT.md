# RESULTAT : réplication sur P0007 (f. 4r), clé K1' gelée, dictionnaire propre

Mesure faite une seule fois par `scripts/measure.py` (garde `sorties/MESURE_DONE`), après vérification de `GEL.sha256` (PREREG haché à 2026-12-21T23:23:15Z, GEL à 23:23:51Z). Sortie brute : `sorties/measure.out` ; détail par mot : `sorties/mesure_detail.json`.

## Verdict du protocole : **PAS ATTEINT** (critère vérifié pour B, manqué pour A)

| lecteur | mots chiffrés | mots notés (≥ 3 lettres) | dans le dictionnaire propre | **S_mots** | meilleur témoin (400) | seuil absolu 0,65 | seuil relatif (meilleur + 0,30) | critère |
|---|---|---|---|---|---|---|---|---|
| A | 150 | 108 | 63 | **0.583** | 0.083 | **non** (0,583 < 0,65) | oui (≥ 0,383) | **non** |
| B | 147 | 103 | 70 | **0.680** | 0.068 | oui | oui (≥ 0,368) | oui |

Le critère exigeait les DEUX lecteurs : la classe est « pas atteint ». Rien n'a été ajusté après coup (ni seuil, ni dictionnaire, ni clé).
Figure absente de K1' : lecteur B, 52 (1 occurrence, vue seulement sur P0007 ; mot en échec comme prévu au PREREG § 5). Aucune pour A.

## Témoins (200 + 200 par lecteur ; min / médiane / p95 / max de S_mots)

| lecteur | clés à table permutée | chaînes mélangées |
|---|---|---|
| A | 0.000 / 0.000 / 0.028 / 0.083 | 0.000 / 0.019 / 0.037 / 0.065 |
| B | 0.000 / 0.000 / 0.029 / 0.068 | 0.000 / 0.019 / 0.039 / 0.058 |

Log-vraisemblance 5-grammes par lettre (non décisif) : réel -2.26 (A) / -2.19 (B) ; clés permutées médiane -7.39 / -7.36 (max -6.35 / -6.40) ; chaînes mélangées médiane -6.28 / -6.29. La **discrimination du déchiffrement est très nette** (réel ≫ témoins : 0,58–0,68 contre ≤ 0,083 ; > 4 nats par lettre) ; ce qui manque est le seuil absolu 0,65 fixé d'avance, pour le seul lecteur A.

## Ce que le résultat dit, et ne dit pas

1. **La clé fonctionne sur une page jamais utilisée pour l'estimer** : 0,583 / 0,680 contre au plus 0,083 pour 400 témoins. La réplication confirme que la clé de Morier étendue déchiffre bien la lettre de Malcolm (écart au meilleur témoin : +0,50 et +0,61). Elle ne confirme **pas** le seuil de 0,65 pour les deux lecteurs avec un dictionnaire strict.
2. **Fragilité au dictionnaire confirmée** (premier agent : 0,729 / 0,734 avec le lexique de Daniel). Post hoc, non décisif (`scripts/posthoc.py`, `sorties/posthoc.out`), sur P0007 :

| clé | dictionnaire | A | B |
|---|---|---|---|
| K1' | propre (mesure) | 0,583 | 0,680 |
| K1' | ancien (lexique de Daniel) | 0,676 | 0,728 |
| K1 (apprise AVEC P0007, donc non indépendante) | propre | 0,593 | 0,689 |
| K1 | ancien | 0,685 | 0,738 |

   Le critère aurait été « atteint » avec l'ancien dictionnaire (comme pour P0010) et ne l'est pas avec le dictionnaire propre : **la décision tient donc au dictionnaire, pas à la clé** ; la différence K1/K1' (≤ 0,01) est négligeable.
3. **Échecs réels de P0007** (mots décodés absents du dictionnaire propre ; A : 45 sur 108) : coupures du copiste en fin de ligne (`chara cter`, `regar ding`, `inten tions`, `pers onal`, `gou ernment`, `thich`, `systemof`, `moneyto`) ; orthographe d'époque ou du copiste (`wil`×6, `litle`, `unsetled`, `dificulty`, `opresed`, `depraued`, `emualy`, `auaritious`, `cofers`, `roten`, `graft`) ; confusions de chiffre vraisemblables (`wsrk`, `raled`, `tot`, `dods`) ; mot réel rare (`venal`, `lax`). Le lecteur A a plus de coupures de mots (chara cter, regar ding, inten tions, pers onal) que B ; c'est l'essentiel de l'écart A/B (0,10).
4. **Aucune figure de K0 n'est mise en cause** par ces échecs ; les deux seules divergences de K2 (6 = k, 38 = q) ne sont couvertes ni par K1 ni par K1'.

## Écarts au protocole et incidents (déclarés)

- Avant le PREREG, j'ai lu le `head` de `mesure/sorties/phase0_check.out`, qui contient le score de P0007 avec K0 seule (0,657 / 0,709) publié par le premier agent : P0007 n'était donc pas « jamais regardée » du point de vue des chiffres globaux (déclaré au PREREG § 0).
- **Incident** : une première exécution de `phase0_check.py` (sed refusé, script non patché → ancienne `mlib` et ancien dictionnaire) a décodé P0007 avec K0 seule et imprimé les mêmes chiffres ; sortie conservée dans `sorties/INCIDENT_phase0_check_ancienne_mlib.out` ; aucun paramètre n'en dérive. Le contrôle d'atteignabilité valide (`sorties/phase0_check.out`) a ensuite été refait avec la bonne `mlib`, sur P0009 et P0010 uniquement.
- Atteignabilité du PREREG : plafond synthétique 0,80 [0,77 ; 0,82], K0 seule sur pages d'apprentissage 0,60–0,66 ; le PREREG annonçait déjà « marge faible » : le résultat A = 0,583 est sous le seuil ; il est proche de ce que K0 seule donnait sur les pages d'apprentissage avec ce dictionnaire (0,596–0,660).
- Le dictionnaire propre a été nettoyé à la main (liste d'exclusion de 3-4 lettres, avant la mesure) ; 2 entrées de 4 lettres (`shan`…) et le bruit de 5+ lettres n'ont pas été relus : le dictionnaire reste imparfait dans les deux sens (faux positifs possibles ; absence de certains mots courants d'époque, couverture des mots en clair 0,947).
- P0010 est apprentissage ici, bien que déjà mesurée par le premier agent ; K1' diffère de K1 sur 41 (d au lieu de e), 94 (g au lieu de d) et 52 (absente).
- Réseau : 6 téléchargements gutenberg.org (#1342, #158, #521, #5998, #1404, #15679), un dossier par livre, 9 s entre requêtes, SHA-256 dans `corpus-en-commun/SHA256SUMS-DL`. Aucun GitHub, aucun mail, aucune écriture hors `replication-P0007/` et le scratchpad. `LECTURE.md`/`K2` lus uniquement après la mesure.
