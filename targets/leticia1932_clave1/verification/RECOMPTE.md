# RECOMPTE strict — leticia1932_clave1 (16/12/2026)

Règle de Daniel : seuls les mots sûrs comptent ; sens seul ≠ preuve ; aucun arrondi vers le haut. Ni mot gagné ni mot déclassé sur le corpus déjà lu.

## 1. Corpus lu (118 mots) : avant / après

| Pièce | Mots | Sûrs avant | Sûrs après | Trous | Preuve nouvelle |
|---|---|---|---|---|---|
| No. 143 | 26 | 26 | 26 | 0 | — |
| Pasto No. 17 (F55) | 59 | 57 | 57 | {al}, {presentó} | aucune |
| Tunja No. 359 | 33 | 29 | 29 | {reglamentos}, {tanto}, {dirigido}, ‹f› | aucune ({dirigido} : indice, voir TROUS.md B) |
| **Total** | **118** | **112 (0,949)** | **112 (0,949)** | 6 | — |

Mots gagnés : 0. Mots déclassés : 0 (les 112 « sûrs » n'ont pas été re-vérifiés sur l'image, hors périmètre).
Le mot à gagner reste à gagner : il faut 113/118 = 0,958.

## 2. Extension de corpus — NON MESURÉE
Clé gelée appliquée telle quelle à deux pièces jamais tentées. Ce n'est pas une validation : l'ordre des opérations n'est pas démontré (hash de Of13 pris après décodage, voir GEL-TRANSCRIPTION.sha256), pas de portion à l'écart, pas de témoins. Elle montre seulement que la clé décode du texte espagnol suivi sur 679 + ~190 nombres (voir DECODAGE-EXTENSION.txt) et que le contenu recoupe les clairs voisins (f. 83 : mules, camions, vales sur le trésor départemental, Lara « estafador » dénoncé par Trujillo).

| Pièce | Mots | Sûrs | Probables | Non résolus |
|---|---|---|---|---|
| Of. No. 13 (2.3.2 ff. 75r-76r) | 109 | 102 | 7 | 0 |
| No. 358 (2.4.1 f. 46r) | 19 | 17 | 2 | 0 |
| Extension | 128 | 119 | 9 | 0 |

Détail mot à mot : `scripts/segmentation_of13.py` (liste S/P avec la cause de chaque écart ; noms Aquilino Bejarano, José María Trujillo, Rodríguez Moreno attestés en clair dans 2.4.1 f. 36r, ce qui les rend sûrs malgré un s pour q).
Les « sûrs » comprennent des mots à une lettre fautive (règle de Daniel : une faute de frappe évidente), par ex. camioes, exepcion, correstondientes, pesentacion, atentameñte, enriqueserse.

## 3. Taux
| Périmètre | Sûrs / mots | Taux |
|---|---|---|
| Publié (118 mots, mesuré) | 112/118 | 0,949 |
| Avec extension (non mesuré) | 231/246 | **0,939** |
| Avec extension, si {dirigido} et {cumplido} sont acceptés (01 = 91) | 233/246 | 0,947 |
| Seuil 95 % sur 246 mots | 234 | manque 3 mots (2 avec l'hypothèse 01 = 91) |

Conclusion : l'extension ne fait pas franchir 95 % ; elle abaisse le taux de 0,949 à 0,939 parce que ses 9 probables pèsent plus que son poids de 128 mots. Elle apporte 128 mots lus de plus (les « ~600 nombres » ne sont plus « non tentés »).

## 4. Contrôle par clés mélangées (17/12/2026, règle allégée pour textes courts)
Protocole haché avant calcul (PROTOCOLE-CLES-MELANGEES.sha256 : 47c4b211…c0). 803 lettres décodées sur Of. 13 + No. 358 avec la clé gelée ; modèle de lettres appris sur le corpus 1880-1926 (lm-es1900). Score réel −2,247 ; 2 000 clés mélangées : max −6,813, moyenne −8,029, min −9,220 ; 0/2 000 ≥ réel ; critère ≥ −2,40 atteint → SUCCÈS. Ce que cela établit : la clé décode de l'espagnol suivi sur ces deux pièces, hors hasard de la table. Ce que cela n'établit pas : la lecture mot à mot, le choix des probables, l'ordre des opérations (la transcription de Of. 13 a été hachée après décodage). Taux inchangé : 112/118 publié ; 231/246 avec extension (0,939), qui ne franchit pas 95 %. Étiquette : « lu en partie ».
