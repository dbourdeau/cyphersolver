# PREREG BERLIN — ADDENDUM (07/12/2026, fil 🔓, agent Opus 5.5) — posé AVANT le gel de la table et AVANT toute ouverture de B256-0325

Base : PREREG-BERLIN.md sha256 ccb3d1ec7838c7afcad228e8533277f054cce51b1be57dab17762059fc44c5f2 (DigiCert 08:19:53 GMT ; freetsa a refusé).
Rien d'autre ne change : lettre tenue à l'écart, seuils (0,85 ; +0,30 ; ≥ 40 mots), script de mesure, graine 1800, 200 témoins,
règle de gel, une seule exécution.

## Changement unique : la table mesurée = classe HIGH seulement (règle plus stricte, pas un assouplissement)
- Motif (développement seulement, B256-0325 jamais ouverte) : en validation croisée « une lettre de côté » sur les 7 paires de
  développement (inv. 255 : N° 1, 4, 28, 30, 41 ; inv. 256 : N° 98, 60), la table HIGH+MED prévue donnait 0,69-0,82 (moyenne ≈ 0,75),
  sous le seuil ; la cause est la classe MED à une seule attestation (alignements d'inv. 363). HIGH seul : 0,84-0,92 (35-122 mots).
  Même choix que PREREG-R4 (HIGH seul), seule mesure validée de ce dossier.
- Table mesurée : `TABLE-BERLIN-H.tsv` = sortie de `scripts/extrait_h.py` (6e09446f…19de) sur TABLE-BERLIN.tsv.
  TABLE-BERLIN-HM.tsv reste produite et gelée (description) mais N'EST PAS mesurée.
- Commande unique de mesure (depuis na-20108-363-bourdeaux-1799) :
  `/usr/bin/python3 -I berlin/scripts/mesure_berlin.py berlin/TABLE-BERLIN-H.tsv berlin/transcriptions/B256-0325-chiffre.txt berlin/clairs/B256-0325-clair.txt 1800 200`
- Construction (inchangée dans ses classes) : `scripts/construit_table.py` (10e51c6a…afe7, importe ../scripts/table_v3.py
  f23ddc33…7c6b) ; alignements automatiques des paires de dev `scripts/aligne_auto.py` (61136382…cdca), 2ᵉ tour avec graine
  HIGH du 1ᵉʳ tour (1ᵉʳ tour gardé dans tmp/r1/).
- Les hachages de TABLE-BERLIN.tsv, -H et -HM seront écrits dans GELS-BERLIN.sha256 juste après l'horodatage de cet addendum,
  avant toute ouverture de B256-0325.
