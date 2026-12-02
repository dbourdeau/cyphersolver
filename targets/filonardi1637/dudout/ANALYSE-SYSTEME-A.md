# Ms 437, système A (mars-mai 1637) — état de l'analyse au 02/12/2026

## Paire retenue
- **Chiffré** : lettre de Castel Gandolfo, 16 mai 1637, f. 92r (20 lignes) + f. 92v (11 lignes), 2 670 chiffres.
- **Déchiffrement d'époque** : feuillet collé f. 93r (38 lignes), même contenu. Trois points d'ancrage le confirment :
  - « come avvisai con le passate con la » est en clair dans le chiffré (92r.13) et sur le feuillet (l. 16) ;
  - « del 1572 » est en clair dans le chiffré (92v.05) ; le feuillet a « un Breve del 1572 di Gregorio XIII » (l. 31) ;
  - « 1591 » en clair dans le chiffré (92r.06) ; le feuillet a « Card. Radziuil del 1592 » (l. 6), donc 1592 à vérifier dans le chiffré.
- **Seconde paire disponible** : f. 87r-87v (12 mai 1637) avec le feuillet f. 88r.

## Gel (fait AVANT toute recherche de clé)
- Chiffré : relevé à l'aveugle par deux sous-agents (A : 92r l. 1-11 ; B : 92r l. 12-20 + 92v), qui n'avaient ni le feuillet ni aucune clé. Fichiers `transcription/A_f92r_01-11.txt` et `transcription/B_f92r12-21_f92v.txt`, manifeste `MANIFEST-CHIFFRE-v1.sha256` horodaté freetsa le **02/12/2026 à 17:51:52 GMT** (.tsq/.tsr).
- Clair du feuillet : `transcription/CLAIR-f93r-v1.txt` (sha256 03d0abb7…), manifeste `MANIFEST-CLAIR-v1.sha256` (2ef9b99d…) horodaté freetsa le **02/12/2026 à 18:09:40 GMT**.
- Remarque : la page f. 92r n'a que 20 lignes chiffrées, pas 21. La ligne « 92r.21 » du fichier B est vide.

## Découpage prévu
- **Portion de construction de la clé** : du début de 92r jusqu'à « del 1572 » (2 187 chiffres) ↔ feuillet l. 1-31 jusqu'à « Breve ».
- **Portion tenue à l'écart (holdout)** : de « del 1572 » à la fin de 92v (≈ 480 chiffres) ↔ feuillet de « di Gregorio XIII » à « Deputatione. » (291 lettres).

## Écart à déclarer avant toute mesure
Une statistique de répétitions a d'abord été lancée sur **tout** le flux, holdout compris. Elle a fait voir qu'une suite de 16 chiffres (`…8044525054928056…`) revient dans le holdout (92v.08), là où le feuillet a « Sigismondo », et en 92r.06 (« del Re Sigismondo Terzo »). Aucune valeur n'a été tirée du holdout. Depuis, les outils (`tools/segs.py`, `rep.py`, `fb.py`) ne lisent que la portion de construction. **Il faut déclarer cet écart dans le PREREG.**

## Ce qu'on sait du système (portion de construction seulement)
- Il y a environ **1,65 chiffre par lettre** du clair (476/285, 622/457, 1 089/667). Un chiffre à 2 chiffres par lettre donnerait au moins 2,0 : il y a donc des codes de syllabes ou de mots.
- Aucun séparateur visible : 6 ne sépare pas les mots (6,6 % des chiffres seulement).
- Aucune parité dominante : l'indice de coïncidence des paires est le même aux décalages 0 et 1 (1,31 / 1,35). Il y a donc soit des codes de longueur variable, soit des chiffres isolés (nuls ou erreurs) qui décalent la lecture.
- Répétitions fiables, alignées sur le feuillet :
  - « benedi- » ≈ `4403897` (4 fois : benedire ×2, benedittione, benedirle). Suite habituelle : `…6 4403897 4 [3403|2430|3429] 6 2932…`.
  - « Deputationi » ≈ `327[3|0]748023892494|0` (cinque Deputationi / per dette Deputationi).
  - « -tione / -tioni » ≈ `023892` (avec « recusatione »).
  - « Nozze » ≈ `9008(3)2` (3 fois).
  - « assiste(re) » ≈ `29793[3]22403(1)` (per assistere ×2, non assiste).
  - « Sigismondo » ≈ `8044525054928056` (dans la portion de construction, 92r.06 ; la seconde occurrence, dans le holdout, n'est pas utilisée).
- L'EM monotone (`tools/em.py` en Viterbi, `tools/fb.py` en forward-backward, avec des jetons de 2 chiffres et des morceaux de 0 à 2 lettres) **ne converge vers aucune clé cohérente**. Avec des jetons de 3 chiffres, il « apprend par cœur » (log-vraisemblance −426) et ne prouve rien. Le système n'est donc ni un homophonique simple à 2 chiffres ni un syllabaire pur à 3 chiffres.
- La clé de Lasry pour Barberini → Ceva, Paris 1632 (`targets/ceva1632/cipher.py` chez Daniel : 6 = séparateur, 2x = nuls, homophones à 2 chiffres, nomenclateur à 3 chiffres) **ne s'applique pas** telle quelle : par exemple « benedi » donnerait « che s qu da ». La structure pourrait être parente (nuls 2x, nomenclateur), avec une autre table.

## Prochaine étape proposée
1. Relire à fort agrandissement les 4 occurrences de « benedi » et de « Deputationi » : un chiffre mal lu ou un nul décale toute la lecture.
2. Tester l'hypothèse Ceva « 2x = nuls + nomenclateur pXY » sans 6 séparateur. Pour cela, aligner à la main 3 ou 4 lignes (92r.01-03 ↔ « Scrissi con l'antecedente spaccio… ») en retirant les 2x.
3. Ajouter la seconde paire f. 87/88, après une transcription aveugle par sous-agents, pour doubler le matériau de construction.
4. Seulement ensuite : figer la clé, écrire le PREREG (seuil 0,85, marge +0,30 sur 200 témoins, accord en caractères par alignement global sur la portion « di Gregorio XIII … Deputatione »), le hacher, l'horodater, puis faire UNE mesure.

## Mise à jour 2026-12-02 (soir)
Les conclusions ci-dessus « 6 pas séparateur / EM échoue » sont dépassées.
- Le **6 est nul**. Une fois les 6 retirés, le texte se découpe en jetons de 2 chiffres (IC des paires 1,31 → 1,63 ; 81 paires distinctes).
- Clé v1 : `cle/KEY-SYSA-v1.json`.
- Mesure f. 87/88 : voir `mesure-f87/RESULTAT-f87-v1.md`.

## Mise à jour 2026-12-02 (nuit) — v2
- Le système A a un **nomenclateur à 3 chiffres** mêlé aux jetons de 2 chiffres (6 toujours nul) : 337 cardinal, 529 legato, 294 arcivescovo, 853 Sua Maestà, 934 Vostra Signoria, 339 card. Antonio. Le découpage pair/impair se fait par programmation dynamique.
- Clé v2 : `cle/KEY-SYSA-v2.json` ; mesure f. 188 : `mesure-f188/RESULTAT-f188-v2.md` (0,693, échec).
