# ADDENDUM à PREREG-L0127 — clé fusionnée v3 + Opus API — 04/12/2026

Écrit, haché et horodaté AVANT toute transcription de la copie de L0127 (0129R-0131), qui reste fermée.
Décision de principe consignée dans HANDOFF.md (« décision fixée AVANT le retour d'Opus API »).

## Clé mesurée
**TABLE-fusion-v3-opus.tsv** — sha256 `1e1b3a4d395cedc7f86e9d620f05ff56997c1594fa082a9a7bdb82437186887e`
(1013 codes ; construite par scripts/fusion_v3_opus.py sha256 `5d2c692c…249cdcd`, sans aucun accès à L0127 ni à sa copie).

## Règle de fusion (mécanique, fixée d'avance)
1. Base : TABLE-entrainement-v3.tsv gelée (sha256 c44a843d…cff829, 417 codes), intégralement conservée.
2. Ajout de la clé KEY-PROPOSAL d'Opus API (opus-api-0412/out/20261204-220407/conteneur/045-KEY-PROPOSAL.tsv,
   sha256 `9a6d054f622207e1494c0839cf4580daaa369cebfb551a0a64e9356004484c56`) : pour un code présent dans les deux,
   **la valeur Opus prévaut**.
3. **Règle de confiance (PREREG-L0127 est muet sur ce point, donc déclarée ici)** : seuls les codes que la clé source
   classe **HIGH ou MED** sont utilisés ; les codes **LOW** d'Opus sont ignorés. Résultat : 596 codes nouveaux,
   3 valeurs v3 remplacées.
4. Déclaré : le rapport d'Opus (045-NOTES.md) recommande HIGH seul (validation croisée : HIGH+MED moy. 0,766 contre
   0,875). Ce conseil n'est PAS suivi : la règle HIGH+MED était la règle par défaut fixée avant de voir ce conseil
   au titre de la consigne de mesure ; aucun choix n'est refait après coup.
5. Les entrées de marque `"` restent inertes (regex GR d'outil.py, outils gelés, non modifiés).

## Métrique et seuils (INCHANGÉS)
`/usr/bin/python3 -I scripts/mesure_v3.py TABLE-fusion-v3-opus.tsv transcriptions/L0127-chiffre.txt clairs/L0127-clair.txt 1799 200`
(scripts mesure_v3.py 7f2816ee…, outil.py cc4659d9…, identiques au PREREG ; seuls changent le chemin de la table).
Score = LCS(mots décodés, mots du clair)/nb de mots décodés ; 200 permutations des valeurs, graine 1799.
**Validé seulement si score ≥ 0,85 ET score − max(contrôles) ≥ 0,30, avec ≥ 40 mots décodés** ; sinon échec
(ou « non concluant » si < 40 mots décodés ou copie < 300 caractères / non correspondante). Une seule exécution.
Jamais assoupli ni refait ; en cas d'échec L0127 est brûlée.

## Clair
Copie 0129R-0131, corps sans en-tête ni « (get.) Bourdeaux », transcrite après horodatage de cet addendum, par la
même procédure que L0109 (en-tête en commentaires, « #FIN-ENTETE », césures « - » conservées).
