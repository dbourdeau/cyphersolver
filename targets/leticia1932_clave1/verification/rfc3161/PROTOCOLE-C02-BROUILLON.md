# Protocole C02 (BROUILLON, NON GELÉ) — f. 151r, n° 143 numérique — clé de la Présidence 1932 (GARV..2.2.1 ff. 6v, 8, 10)

Statut au 09/12/2026 : **en attente de la clé**. Les images de GARV..2.2.1 n'ont pas pu être récupérées (certificat TLS de
dataviva.archivogeneral.gov.co expiré le 8/12/2026 14:45 GMT ; contournement refusé). Ce brouillon deviendra PROTOCOLE-C02.md
(haché + horodaté) UNE FOIS la clé transcrite, AVANT tout décodage de f. 151.

## Déjà gelé (09/12/2026, avant d'avoir vu la clé)
- Transcription du chiffré : f151/f151_transcription.txt — 144 nombres (71 distincts, 1–99 sauf 31 absents, plus 146, 159, 181),
  relue ligne à ligne sur recadrages de l'image 2500 px. Haché et horodaté : f151/GEL-F151.sha256 + f151/GEL-F151.tsr (DigiCert RFC 3161).
- Scripts : scripts/c02/decode_num.py, scripts/c02/mesure_num.py (hachés dans le même gel).

## Ce qui reste à faire, dans l'ordre (jamais rétroactif)
1. Récupérer GARV..2.2.1 (DataViva 68e57156a1660dc4d1aa35ea, 48 images ; ff. 6v, 8, 10 = clé ; vetting de Daniel : « table de lettres
   à 5 colonnes expliquée par le télégraphiste José Rafael Ramírez », juin 1932).
2. Transcrire la clé telle qu'écrite (cle/clave_presidencia_1932_garv221.tsv, format « nombre<TAB>clair »), avec la règle d'emploi
   lue sur la page (comment une case devient un nombre). Si la clé n'est PAS une table nombre -> clair (ex. table de lettres sans
   numérotation exploitable), le noter : la clé ne s'applique pas à f. 151, aucune mesure, fin de C02.
3. Geler : clé + règle + ce protocole + scripts + transcription -> sha256 + horodatage DigiCert, AVANT tout décodage.
4. Décodage mécanique (decode_num.py), gelé.
5. Référence = lecture du sens en espagnol, un jeton par nombre, écrite d'après le décodage (déclarée plus faible qu'un clair d'époque),
   chaque écart justifié ; gelée.
6. Mesure unique (mesure_num.py) : S = part des nombres dont le clair décodé = jeton de référence ; 200 témoins = clairs de la clé
   permutés entre les nombres (graine 1932). **PASS si S ≥ 0,85 ET S ≥ meilleur témoin + 0,30.**

## Portion désignée
Le télégramme entier (144 nombres ; seule pièce numérique connue du dossier). ⚠ En dessous des 150 caractères demandés si chaque
nombre vaut une lettre : écart au protocole déclaré d'avance ; si d'autres télégrammes numériques de la même clé apparaissent dans
GARV..2.2.1 / 2.3.x / 2.4.1 SANS traduction jointe, ils seront ajoutés à la portion AVANT le gel (et non après). La règle « lu »
(≥ 95 % sur ≥ 300 caractères) n'est pas atteignable sur f. 151 seul : classe au mieux « read in part » pour cette pièce.

## Statistiques (descriptives, sans clé)
Distribution plate (max 4 occurrences, 71 valeurs sur 144) : compatible avec une substitution homophonique ~100 cases (table à
5 colonnes × ~20 lignes ?) ou un petit code ; 146/159/181 hors plage = mots de code probables. Bigrammes répétés : 13-21 (×2),
70-6 (×2). Aucune tentative de cryptanalyse sans clé (144 nombres pour ~100 homophones : sous la distance d'unicité).
