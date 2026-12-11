# Avenant — cadres de la planche hstad766-2511, 25/11/2026 (après le hachage de REGLE-SELECTION.md, avant tout envoi à Brice)

Cibles, contrôles, formes proposées et règle d'intégration : inchangés. Seuls les cadres ont bougé, après vérification visuelle sur crops/_v_qNN.jpg (montages signe + vignettes) : les premiers cadres avaient été lus sur des grilles trop grossières et coupaient des nombres ou visaient le voisin.
- Cibles recadrées : T1 (2825,5235,3045,5390), T2 (3415,5225,3600,5355), T3 (4005,6610,4200,6705), T4 (2935,6300,3100,6410), T6 (3470,2610,3670,2755). T5 inchangé.
- Contrôles recadrés : K1 (1595,2665,1770,2805), K2 (1110,4840,1295,4975), K3 (3415,4345,3570,4450).
- Exemples : tous recadrés (voir scripts/make_planche.py). Deux exemples prévus par la règle sont retirés : 12 de « Philippsburg » l. 2 (segmentation incertaine) et 34 de « zwantzigsten » l. 30 (3 trop pâle). Ce dernier est remplacé par le 34 de « zum » l. 16 (nombre sûr, qui n'est ni contrôle ni cible).
- Construction finale : planche.html sha256 e94f7f2b…, cle-PRIVEE.json c2b08b5f… (SPOF_2 …/planche-2511/SHA256SUMS). Ordre des questions et des formes : graines 20261125 / 766. Contrôles en q01 (K1), q02 (K2) et q04 (K3), formes de référence à des places équilibrées (vérifier_equilibre OK).
