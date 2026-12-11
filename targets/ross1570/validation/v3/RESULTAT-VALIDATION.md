# RÉSULTAT — validation PREREG-v3, f. 474 (lecture Fable v3) contre la copie en clair Calig. C III f. 102r-v
Mesure UNIQUE faite le 04/12/2026, après le gel de PREREG-v3 : manifeste sha256 `4b6a714d…`, horodaté par freetsa à 20:49:23 GMT. Elle ne sera pas refaite.

## Verdict : **VALIDÉE**
| | valeur | seuil |
|---|---|---|
| M = mots SÛRS confirmés par le clair | **0,8615** (168 / 195) | ≥ 0,85 ✔ |
| max des 200 contrôles (alphabet permuté) | 0,0615 (moyenne 0,0056) | M ≥ 0,3615 ✔ |
| secondaire, non décisionnel : L01–L12 / L13–L23 | 0,858 (106 mots) / 0,865 (89 mots) | — |

- Brut : `MESURE-V3-RESULTAT.json` (sha256 `1236e57a…`).
- Entrées hachées AVANT la mesure : `AVANT-MESURE.sha256`.
- La marge sur le seuil absolu est **faible (+0,012)**. L'écart aux contrôles est très large (+0,80).

## Le clair (transcription, consensus)
- Passe A : le fil 🔓, sur les zooms privés BL, 52 lignes (41 au recto, 11 au verso). Biais déclaré.
- Passe B : sous-agent aveugle, gardée sous scellé jusqu'au gel (sha256 `459294e0…`, contrôlé).
- Accord brut A/B : **92,8 %** (389 mots sur 419).
- 30 litiges, tranchés par une 3ᵉ lecture ciblée faite par un agent aveugle (ARBITRAGE-C.tsv). Quand C ne confirmait ni A ni B, B prévalait (« subiectien » chez C, donc « subiection »).
- Les litiges sont surtout orthographiques (Cecill/Cicill, upon/vpon, etc.). Trois points de fond :
  - r23 « this thursday » : B et C, contre A qui lisait « this day », « thur » étant selon lui biffé ;
  - v03 « made to favour », contre A « labour » ;
  - « answe-|are ».
- Précision de format, décidée AVANT la mesure et sans toucher aux scripts : les étiquettes de ligne « r01 … v11 » ont été retirées des deux passes (CLAIR-A-corps.txt, CLAIR-B-corps.txt). Ce ne sont pas des mots de la lettre.

## Mots SÛRS non confirmés (27)
Ils relèvent de trois causes, sans retouche ni re-mesure :
1. **Écarts réels entre l'original chiffré et la copie anglaise.**
   - L09 « sould » / « shald » ;
   - L12 « hertly » / « hartie » ;
   - L18 « force » / « feare » (Fable l'avait signalé comme douteux) ;
   - L19 « labour » / « favour » (A lisait « labour ») ;
   - L06 « ue ar {in} conference » / « wheare in conference » ;
   - L16 « fear is » / « feares » ;
   - L20 « meanetyme » / « meane tyme » ;
   - « myself, himself, hirself » / « me selfe, him selfe, her self » ;
   - L07 « subiects » / « subiection ».
2. **Normalisation figée trop étroite** pour des mots courts ou écossais :
   - L02 et L15 « ueil » / « well » (3 lettres après normalisation, pas de tolérance) ;
   - « trauel » / « travaile » ;
   - « thareeftir » / « therafter » ;
   - « sayis » / « sayethe » ;
   - « gooders » / « Goodyears » ;
   - « auay » / « a waye ».
3. **Coupures de ligne** (« ar-|ticles ») et décalages d'alignement : L08 « that », L11 « that » / y[e], L15 « scotisman » / « Scottes man ».
Ces causes jouent contre la validation, jamais pour elle.

## Contamination (déclarée avant la mesure, rappelée ici)
- Le fil connaissait l'analyse de Boyd (n° 521), l'incipit et la fin de la copie (PROVENANCE.txt), et une dizaine de mots de la passe B (rapport du sous-agent).
- **Aucun effet sur la clé ni sur la lecture mesurées.** Elles viennent de Fable (API), adoptées mécaniquement, sauf 3 conflits où la planche de Brice prévaut. Fable n'a reçu ni f. 102, ni Boyd, ni PROVENANCE.
- La passe A du fil n'entre dans le consensus que là où elle s'accorde avec la passe aveugle B, ou là où C, aveugle, la confirme.

## Conséquences
- La **lecture v3 (Fable)** du f. 474 est validée contre une vérité terrain d'époque : environ 86 % des mots sûrs sont confirmés mot à mot, de façon non triviale (les contrôles sont proches de 0).
- **La règle de Daniel (95 % de sûr par le sens) n'est pas atteinte.** La lecture compte 76,8 % de caractères sûrs, et le nomenclateur reste {probable}.
- Le clair confirme plusieurs codes de Fable :
  - D = la reine d'Écosse et V = la reine d'Angleterre ;
  - K = le secrétaire Cecil ;
  - h = Norfolk (« the duke of Norff », « Norff do cause imploye him ») ;
  - S = me ; 5 = he ; l = but ; ⊧ = and ;
  - En revanche, « {k}eipar », que Fable lisait « Lord Keeper », est **Leicester** dans la copie (« the Earle Leicester ») : l'hypothèse de Fable est donc fausse sur ce point.
  Ces confirmations sont faites APRÈS la mesure et ne rétroagissent pas.
- Date : la copie porte en marge « xjᵐᵒ Octob. 1571 », mais le calendrier interne (« this tuisday », « thursday ») est cité par Fable pour 1570. La date n'est pas tranchée ici.
- Antériorité : le contenu était connu (Boyd 1903, d'après les copies). Ce qui est nouveau : l'identification du f. 474 comme original chiffré, la clé reconstituée, et cette validation.
