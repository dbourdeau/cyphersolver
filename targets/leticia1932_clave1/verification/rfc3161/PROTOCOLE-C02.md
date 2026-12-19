# Protocole C02 (GELÉ le 09/12/2026, avant tout décodage) — télégrammes numériques Leticia 1932

Remplace PROTOCOLE-C02-BROUILLON.md (haché 64548083… dans f151/GEL-F151.sha256, horodaté DigiCert 09/12/2026 06:49:42 GMT).
Ce fichier, la clé, les transcriptions et les scripts listés plus bas sont hachés (PREREG-C02.sha256) et horodatés
(PREREG-C02.tsr, DigiCert RFC 3161) AVANT la première application d'une clé au n° 143 (f. 151) ou à f. 55r.

## 1. Ce qui a changé depuis le brouillon (et pourquoi)
- Images AGN reçues le 09/12 (RECUS-ARCHIVES/agn-colombie-garv-leticia-2026-12-09, lecture seule).
- **Clé de la Présidence (GARV..2.2.1 ff. 6r, 6v, 8r, 9r, 10r, 7 juin 1932)** : c'est un chiffre **littéral** périodique à
  5 alphabets (« grupos de cinco letras »), **pas une table nombre → clair**. Étape 2 du brouillon : « la clé ne s'applique pas
  à f. 151 ». Transcrite quand même : cle/c02/clave_presidencia_1932_garv221.txt (sert aux télégrammes littéraux, hors C02).
- **Clé numérique trouvée ailleurs dans le fonds** : GARV..2.3.1 f. 5r « Clave N° 1 del Ministerio de Guerra para los Comandos
  superiores y demás Comandos de Unidades del Ejército » (1–99 = lettres, homophones, tables « Para transmitir » et
  « Para descifrar » recoupées sans un écart) + f. 6r « Clave número 1 – Palabras » (100–209 = mots) [+ f. 4r, même code des
  mots dans l'ordre alphabétique]. Elle correspond exactement à la statistique gelée de f. 151 (nombres 1–99 + 146, 159, 181).
  **Clé désignée pour C02 : cle/c02/clave1_minguerra_garv231.tsv.** Changement de clé décidé avant tout décodage.
- Déclaration d'exposition : en transcrivant la liste des mots (f. 6r) j'ai nécessairement vu les mots des numéros 100–209,
  dont 146, 159, 181 présents dans f. 151 et 122, 146, 153, 159, 167, 202 présents dans f. 55r. Aucun nombre 1–99 de ces deux
  pièces n'a été converti en lettre avant le gel. En repérant les pièces, j'ai lu par inadvertance quelques nombres d'un autre
  télégramme de la même clé (GARV..2.4.1 f. 46r, Tunja 18/11/1932, chiffres et clair mêlés) : **pour cette raison il est exclu de la portion**.

## 2. Portion désignée (fixée avant décodage)
c02/portion_C02.txt = concaténation mécanique de :
- f151/f151_transcription.txt — GARV..2.2.4 f. 151r, n° 143, Puerto Asís 25/9/1932 (144 nombres ; transcription gelée le 09/12 06:49 GMT, inchangée) ;
- c02/f231-055_nombres.txt — extrait mécaniquement (scripts/c02/extrait_nombres.py) de c02/f231-055_transcription.txt,
  GARV..2.3.1 f. 55r, « Oficial No 17, Defensa Nacional », Pasto 14/10/1932, Subteniente Alberto Lara → Ministro Guerra
  (360 nombres ; les mots tapés en clair dans le télégramme sont hors mesure).
Total : **504 nombres** (≥ 300 caractères). Aucune de ces deux pièces n'a de clair d'époque connu dans le fonds.
Hors portion (lus APRÈS la mesure, sans valeur de validation) : 2.3.2 ff. 75r–76r (Pasto 16/10/1932, numérique) et 2.4.1 f. 46r.

## 3. Ordre (jamais rétroactif)
1. Gel : ce fichier + clé + transcriptions + portion + scripts → sha256 (PREREG-C02.sha256) + horodatage DigiCert (PREREG-C02.tsr).
2. Décodage mécanique : `scripts/c02/decode_num.py cle/c02/clave1_minguerra_garv231.tsv c02/portion_C02.txt` → c02/decode_C02.txt ; haché.
3. Référence : c02/ref_C02.txt, un jeton par nombre (« | »), écrite d'après le décodage en lisant le sens en espagnol ;
   un jeton diffère du décodage seulement là où la lecture exige une autre lettre/un autre mot (faute de chiffrement, de
   transmission ou de ma transcription), chaque écart justifié dans c02/ref_C02-notes.md. Référence = lecture moderne,
   **plus faible qu'un clair d'époque** (déclaré). Hachée avant la mesure.
4. Mesure unique : `scripts/c02/mesure_num.py cle/c02/clave1_minguerra_garv231.tsv c02/portion_C02.txt c02/ref_C02.txt` → MESURE-C02.txt.
   S = part des nombres dont le clair décodé = jeton de référence ; 200 témoins = clairs de la clé permutés entre les nombres (graine 1932).
   **PASS si S ≥ 0,85 ET S ≥ meilleur témoin + 0,30.** Résultat consigné tel quel, sans nouvelle mesure.
5. Indicateur secondaire, descriptif (pas un critère) : part des mots de la lecture classés sûrs / {probables} / [restitués] / ‹irrésolus›.

## 4. Limites déclarées
- La référence est écrite après le décodage : le critère vérifie que la clé produit un texte lisible, pas l'exactitude
  historique du sens ; les témoins (même référence, clés permutées) mesurent le hasard.
- La clé est d'octobre 1932 dans le fonds (2.3.1) ; f. 151 est du 25/9/1932. Si f. 151 ne se lit pas, la clé n'était
  peut-être pas encore en service : l'échec sera consigné, sans essai d'autre clé dans C02.
