# Résultat PREREG-N09 (mesure unique, 04/12/2026)
PREREG : PREREG-N09.md, sha256 278bb0a5…, horodatage freetsa 04/12/2026 18:30:32 GMT (PREREG-N09.tsr).
Gels : chiffre N09 (GELS-N09-chiffre.sha256 : 0097R 76119f68…, 0098L d77e6af7…) ; table (GEL-TABLE-v1.sha256 :
TABLE-entrainement-v1.tsv 909427b2…, 247 entrées, mots entiers HIGH/MED de N01+N02+N04+N07) ; clair N09 (a71883e0…,
ouvert seulement après le gel de la table).
Commande : outil.py mesure TABLE-entrainement-v1.tsv transcriptions/N09-chiffre.txt clairs/N09-clair.txt 1799 200
Sortie : score=0.6140 decodes=57 groupes=192 ctrl_max=0.3509 ctrl_moy=0.2511 ecart=0.2632
**Verdict : ÉCHEC** (seuil 0,85 non atteint ; écart 0,263 < 0,30). Non refait, seuil non assoupli.
Écart déclaré : la ligne « (get.) Bourdeaux » est restée dans le corps du clair (2 mots) ; sans effet favorable possible
au-delà d'un mot.

## Lecture hors mesure (diagnostic, ne vaut pas validation)
Décodage à la table v1 (57 groupes) : « U den te en U van my is om U te het getragt van te de my te geen omtrent gedaan
hebben en in dispositien van van londen het hy deze dan schulemburg aan dat de de van het te declareeren my te en om
zelve door te doen dan kunnen de de hier omtrent te zullen ». La suite épouse le clair (« U den ontvang … van Uwe …
my … om … U te … het geen hieromtrent zal gedaan hebben … dispositien van … het zelve door te zetten … te doen …
kunnen … hieromtrent te Parys zullen ») : **même code que N01-N07** (signal net : 35/57 contre ≤ 20/57 pour 200 clés
permutées), mais ~40 % des valeurs MED de la table sont fausses ou morphologiquement décalées (londen, schulemburg,
declareeren, dan, is ; « hier omtrent » scindé ; getragt ≠ tragten). Cause : homophonie forte (1,3 groupe/mot,
nomenclateur à syllabes) et alignements MED trop permissifs.
