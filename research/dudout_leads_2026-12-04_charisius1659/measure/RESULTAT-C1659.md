# RÉSULTAT-C1659 — mesure unique du 02/12/2026 (après horodatage freetsa « Granted » 19:56:05 GMT)

Commande : python3 -I tools/groupmesure.py ../cle/CLE-CHARISIUS-v2.tsv R1-chiffre.txt R1-reference.txt --controls=200 --seed=20261202 --show
Fichiers vérifiés contre GEL-C1659.sha256 (13/13 OK) avant et après. Sortie complète : MESURE-C1659.out.

- **S = 0,682** (poids 110 : 73 lettres + 37 codes) ; témoins (200) max **0,109**, moy. 0,039 ; **marge +0,573**.
- Accord en mots 24/54 = 0,444 (non décisif).
- **VERDICT : FAIL** (seuil 0,85 non atteint ; la marge, elle, dépasse largement +0,30). R1 (v247g + v250d) est GRILLÉE.

## Diagnostic (post hoc, informatif, ne change rien au verdict)
- Lettres : 58/73 = 0,795. Les pertes viennent surtout de la référence et de la transcription, pas du modèle :
  aligneur qui donne une lettre à l'indicateur (« n.e.g.o.t » sur 1.17.9.11.18 → clé « nego » + « tio ») ; glose
  « Offitier » là où le chiffre dit « officier » ; nombres douteux (2.6.4.17 « Beun- » : 4 n'existe pas en série A ;
  22.5.14 « -ang » lu « sak » ; 35.10 glosé « af »).
- Codes : 17/37 ; 15 unités sont des codes ABSENTS de la clé (464, 1788, 438, 547, 57, 62, 230, 1137, 726, 430, 1629, 99) ;
  parmi les codes présents, 17/22 justes ; les 5 erreurs : 775 ×3 (clé « Land », glose R1 « Hand » — cf. l'écart déclaré :
  lecture « Hand ? » vue en construction et écartée), 431 (« det » / « Dette »), 798 (« der » / « Her »).
- Conclusion : le système (indicateur + 3 séries) est confirmé très au-dessus du hasard (marge +0,57), mais la clé v2 n'est
  PAS validée au sens du protocole : le répertoire de codes est trop incomplet pour une portion où les codes pèsent 1/3.
