# PREREG terlon-1670 v1 — 01/12/2026, AVANT toute application de la clé à B ou C
Objet : dépêches chiffrées de Hugues de Terlon à Christine, Copenhague (Daniel n° 1171), H 258 t. 4 ff. 372-378.
- Entraînement : A (13 déc. 1670) aligné sur sa mise en clair d'époque CLAIR-233 (H 258 t. 5 ff. 289-290) → KEY-terlon-v1.json (sous-agent ; aucune autre pièce vue).
- Test : C (10 mars 1671), relevé aveugle RELEVE-C ; référence = mise en clair d'époque de C (t. 4 f. 379, vue 397 d), transcrite et découpée en 32 unités par un sous-agent sans clé (CLAIR-C, REF-C-unites.tsv). Ni l'agent principal ni le constructeur de clé n'ont lu la référence ni décodé C.
- B (24 janv. 1671) : non glosée, lecture seulement après validation.
Métrique (tools/mesure.py) : accord en caractères = Σ max(0, |ref| − Levenshtein(décodé, ref)) / Σ |ref| sur les unités ; normalisation minuscules, sans accents ni ponctuation, u=v, i=j=y ; codes doubles « s/y » → s ; nombres ≥ 3 chiffres → nomenclateur sur les 3 premiers chiffres (nulle finale) ; inconnu → « # ».
Témoins : 200 clés, valeurs permutées entre codes à 2 chiffres et entre codes du nomenclateur (graine 1671).
Critère : RÉUSSITE si accord ≥ 0,85 ET ≥ meilleur témoin + 0,30. UNE mesure : python3 -I tools/mesure.py KEY-terlon-v1.json REF-C-unites.tsv --mesure
Note : C a une mise en clair d'époque → C est EXISTING ; la mesure ne sert qu'à valider la clé pour lire B.
