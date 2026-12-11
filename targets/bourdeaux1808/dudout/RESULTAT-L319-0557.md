# RÉSULTAT — mesure unique PREREG-L319-0557 (répertoire français 1808, table TABLE-FR-v1-HIGH) — 07/12/2026

## Verdict : **VALIDÉ**
| | valeur | seuil |
|---|---|---|
| score (LCS / mots décodés) | **0,8889** | ≥ 0,85 |
| meilleur témoin (max de 200 permutations, graine 1808) | 0,3934 (moyenne 0,2717) | — |
| écart score − meilleur témoin | **+0,4954** | ≥ 0,30 |
| mots décodés | **72** | ≥ 40 |
| groupes lus par mesure_fr.py | 383 | — |
| mots du clair (corps) | 282 (1 677 caractères) | copie ≥ 300 car. |

Sortie brute : RESULTAT-L319-0557.txt (exécution unique, 2026-12-07 00:17:26 UTC), commande exacte du PREREG :
`/usr/bin/python3 -I inv319-fr/scripts/mesure_fr.py inv319-fr/TABLE-FR-v1-HIGH.tsv inv319-fr/transcriptions/L319-0557-chiffre.txt inv319-fr/clairs/L319-0557-clair.txt 1808 200`
Interprétation fixée d'avance : la table française de 1808 (classe HIGH, 170 codes) lit une lettre neuve du même poste.
L319-0557 est désormais **brûlée** (aucune re-mesure).

## Vérifications préalables (toutes conformes)
- PREREG-L319-0557.md 4f788ce0… ; .tsr freetsa : empreinte du message = 4f788ce0…, horodatage 05/12/2026 10:05:36 GMT
  (signature non revérifiée contre la chaîne CA : `openssl ts -verify` lancé sans CA, échec attendu ; seule l'empreinte a été contrôlée).
- inv319-fr/TABLE-FR-v1-HIGH.tsv 018384e2… ; inv319-fr/scripts/mesure_fr.py db6bff3f… ; CONSIGNE-PASSE-319 9bc614c1…,
  REGLE-ARBITRAGE-319 e879b8a3…, CONSIGNE-CLAIR-319 4c0ac925… ; images HD 0557-0560 conformes à SHA256SUMS.txt.

## Lettre
N° 10, St-Pétersbourg, 11 mars 1808 (Ent. 1 April 1808, cote 850). Chiffre : 0557R (16 lignes, 194 gr.) + 0558L (16 lignes, 193 gr.).
Copie au net : 0558R (23 lignes de corps) + 0559L (4 lignes) ; 0559R et 0560 blancs. Contenu : prise de Helsingfors, Finlande,
expédition contre la Suède, disette en Livonie, départ du baron de Lützow (Mecklembourg) pour Paris, entrevue des deux Empereurs.

## Déroulé (ordre du PREREG respecté)
1. Bandes HD : scripts/bandes319_L557.py (copie de bandes319.py, seule la garde change : n'autorise que 0557R et 0558L).
2. Passes aveugles A et B (2 sous-agents Opus, consigne CONSIGNE-PASSE-319 + adaptations de pages) → accord 181/194 (0557R),
   183/193 (0558L) ; 20 désaccords → arbitre C (3ᵉ sous-agent Opus, aveugle au clair) : 8 A, 9 B, 3 tierces lectures
   (transcriptions/arbitrage-L557.tsv). Fusion par scripts/fusion319.py non modifié.
3. Gel du chiffre : transcriptions/L319-0557-chiffre.txt **88be9c25…** dans GELS-L319-0557.sha256 (2026-12-07 00:15:22 UTC),
   AVANT toute ouverture de 0558R/0559/0560.
4. Copie au net : 2 passes indépendantes (sous-agents Opus) selon CONSIGNE-CLAIR-319 ; identiques au mot près après normalisation
   (écarts de casse/accents seulement) → passe 1 retenue, aucun arbitrage de mot ; clairs/L319-0557-clair.txt **436aaff8…** gelé
   (00:17:22 UTC) avant la mesure.
5. Mesure lancée UNE fois (00:17:26 UTC).

## Écarts et lectures strictes (déclarés)
- **Interruption** : le 05/12 les deux premières passes A/B ont été coupées par la limite d'usage avant d'écrire une transcription
  (recadrages seuls, mis de côté dans le scratchpad, `*-crops-interrompu-0512`) ; passes relancées à neuf le 07/12 par deux nouveaux
  sous-agents. Aucune transcription n'avait été produite ni lue.
- **Recadrage** : crop319.py refuse ≥ 557 et le PREREG ne prévoit qu'une copie de bandes319.py. Lecture stricte : copies gardées
  scripts/crop319_L557.py (seulement 0557 x ≥ 0,49 et 0558 x ≤ 0,50) pour le chiffre, puis, après gel, scripts/crop319_clair_L557.py
  (seulement 0558R, 0559, 0560) pour la copie. Hachés dans GELS-L319-0557.sha256. L'arbitre C a ajouté un agrandissement (z.sh)
  par-dessus crop319_L557.py, sans élargir le champ.
- **Fichier d'arbitrage** : arbitrage-319.tsv est gelé (GELS-319) ; plutôt que de le modifier, fusion319.py (inchangé, chemins relatifs)
  a été exécuté depuis inv319-fr/L557-fusion/ avec les arbitrages de L557 seuls ; copie dans transcriptions/arbitrage-L557.tsv.
- **Marques `*`** : 4 groupes lus `*` à l'identique par A et B (867*, 48* en 0557R ; 162* en 0557R L15 ; 454* en 0558L) sont retenus
  tels quels (règle 3) ; mesure_fr.py ne reconnaît pas `*` et les ignore → 383 groupes mesurés sur 387 transcrits.
  Les corrections `[n]` (259[5]) et les `--` sont retirés par fusion319.py, conformément à la règle.
- Le chiffre n'a pas d'en-tête en clair transcrit (lignes CLAIR: absentes ; ignorées de toute façon par la mesure).
- L'agent orchestrateur a vu les moitiés chiffre (aperçus 900 px) pour placer les bandes avant le gel, et les pages de copie seulement après le gel.
- Rien d'autre : pas d'appel API payant, ni mail, ni PR, ni push, ni navigateur.

## Réserve
Marge confortable sur l'écart (+0,50) et le nombre de mots (72), plus mince sur le score (0,889 pour 0,85). Validation de la classe
HIGH seulement (72 mots décodés sur 282 : couverture partielle). Non relu par une personne.
