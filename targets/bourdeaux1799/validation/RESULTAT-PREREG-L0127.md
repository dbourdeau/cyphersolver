# RÉSULTAT PREREG L0127 (+ ADDENDUM) — N° 15, Berlyn 31 Augustus 1799 — mesure unique, 04/12/2026 ~22 h 30 (heure locale)

Règle : PREREG-L0127.md (43e2eb8d…, freetsa 20:16:29 GMT) + PREREG-L0127-ADDENDUM.md (sha256 e267ed9a…, freetsa 21:17:38 GMT,
posé AVANT l'ouverture de la copie). Clé : TABLE-fusion-v3-opus.tsv (1e1b3a4d…, v3 gelée + Opus HIGH/MED, Opus prévaut).
Chiffre : transcriptions/L0127-chiffre.txt (c7ce17a8…). Clair : clairs/L0127-clair.txt (corps 597 mots ; transcrit après
l'addendum ; hash dans GEL-L0127-clair.sha256 ; 3 lignes finales partiellement masquées par un rabat, mots incomplets omis).

Commande (une seule exécution) : /usr/bin/python3 -I scripts/mesure_v3.py TABLE-fusion-v3-opus.tsv transcriptions/L0127-chiffre.txt clairs/L0127-clair.txt 1799 200
Sortie : score=0.7297 mots_decodes=259 groupes=561 mots_clair=597 ctrl_max=0.2000 ctrl_moy=0.1698 ecart=0.5297

| critère | seuil | obtenu | |
|---|---|---|---|
| score | ≥ 0,85 | **0,730** | non |
| écart au meilleur des 200 témoins | ≥ +0,30 | +0,530 (meilleur témoin 0,200) | oui |
| mots décodés | ≥ 40 | 259 (sur 561 groupes lus) | oui |

**Verdict : ÉCHEC** (score < 0,85). Non refait, non assoupli. L0127 est BRÛLÉE.
Lecture : signal très net du même code (écart +0,53, meilleur témoin 0,20), 259 mots décodés (couverture 46 %), mais
27 % de mots décodés faux ou hors ordre. Cohérent avec l'avertissement d'Opus : HIGH+MED (moy. 0,766 en validation croisée)
est en dessous du seuil ; seul HIGH (0,875) en approchait. La lecture de 0224R n'est PAS validée.
