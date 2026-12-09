# NOTES — répertoire Bourdeaux (Berlin 1799-1800), 2ᵉ passage — PROPOSITION, rien n'est validé

## 1. Méthode (scripts dans `scripts.zip`)
Changement par rapport à Opus : je ne vote plus sur les étiquettes des agents, je **ré-aligne tout** au niveau du caractère.
1. `core.py` — pour chaque lettre (19 : les 17 alignées + **L0127** + **N10**), programmation dynamique monotone
   groupes → caractères du clair normalisé (`outil.norm`) : chaque groupe consomme une sous-chaîne (0 = nul, jusqu'à 12 caractères,
   au plus une frontière de mot), les mots du clair absents du chiffre peuvent être sautés (copies plus longues/abrégées).
   Une valeur déjà attestée rapporte, une valeur contredite coûte ; flexion tolérée (-e/-n/-en/-s/-t).
2. `run.py` — 4 itérations (EM dur) : amorce = valeurs des agents (HIGH 1,5 / MED 0,5 / LOW 0,2), puis les valeurs
   **ancrées** (groupe dont les deux voisins sont eux-mêmes des valeurs attestées, sans saut) renforcent la table.
   Résultat : 4 567 groupes conformes sur 6 601, 3 245 occurrences ancrées. Les décalages d'un groupe se corrigent d'eux-mêmes
   (une valeur décalée n'est pas reproductible d'une lettre à l'autre).
3. `key.py` — valeur = sous-chaîne majoritaire des occurrences ancrées ; tirets selon la position dans le mot (≥ 65 % hors
   frontière ⇒ tiret). **HIGH** = (≥ 3 occurrences ancrées, ou ≥ 1 ancrée + valeur HIGH des agents identique) ET ≥ 85 % des
   occurrences ancrées d'accord ET ≥ 80 % de toutes les occurrences conformes ET pas d'emploi mêlé mot/syllabe du côté sans
   tiret ET non rétrogradé (≥ 2 erreurs et ≥ 25 % d'erreurs à l'emploi en validation croisée) ; nul : ≥ 3 ancrages.
   **MED** = ≥ 1 ancrage sans concurrent, ou HIGH rétrogradé ; **LOW** = le reste (dont valeurs d'agents jamais ancrées).
4. Révisions manuelles (9 codes, toutes MED ou LOW, marquées RÉVISÉ / CONJECTURE / DÉDUIT DE L'ORDRE dans la note) : 5, 648v, 136:, 488, 843v,
   195v, 511=, 525=, 648=. **Aucun HIGH n'a été posé à la main.**
5. Livrés en plus : `L0127-align-propose.tsv` (564 groupes) et `N10-align-propose.tsv` (1 145 groupes), alignements automatiques
   (HIGH = ancré et attesté ; à relire avant tout emploi comme vérité).

## 2. Validation croisée (clé reconstruite SANS la lettre X — amorce, alignement et rétrogradations compris — puis `mesure_v3` sur X)
| classe | précision pondérée | mots décodés (19 lettres) |
|---|---|---|
| **HIGH** | **0,904** (moyenne 0,907 ; min 0,824) | 1 568 (≈ 83 par lettre) |
| MED | 0,715 | 1 370 |
| LOW | 0,318 | 767 |
| témoin : valeurs HIGH permutées (20 tirages/lettre) | max moyen 0,276 ; max absolu 0,340 | — |

Par lettre (HIGH ; score, mots décodés) : L0109 0,926 (54) · **L0127 0,866 (127)** · N01 0,921 (164) · N02 0,846 (39) · N04 0,904 (52) ·
N07 0,824 (34) · N09 0,895 (57) · N10 0,885 (269) · T0113 0,915 (153) · T0118 0,896 (67) · T0122 0,891 (46) · T0122b 0,890 (118) ·
T0135 0,923 (52) · T0139 0,941 (51) · T0143 0,953 (64) · T0147 0,956 (45) · T0156 0,918 (110) · T0167 0,935 (31) · T0174 0,943 (35).
Repère : sur L0127 la clé d'Opus (HIGH+MED) avait obtenu 0,730 ; la mienne, reconstruite sans L0127, y donne 0,866 (HIGH seul).

Réglage des critères (même validation croisée) : majorité simple des tirets, ≥ 2 ancrages : 0,832 · tiret seulement si ≥ 80 % : 0,809 (pire :
les fragments sortent comme mots) · + exclusion des emplois mêlés : 0,872 · + rétrogradation empirique : 0,889 · + ≥ 3 ancrages,
accord ≥ 85 % : 0,904 (retenu).
**Limites à dire** : (a) ces ~10 réglages ont été comparés sur les mêmes 19 lettres : estimation optimiste d'environ 0,01–0,02 ;
(b) 2 lettres sur 19 passent sous 0,85 (N07, N02 : 34–39 mots, écart-type binomial ≈ 0,05) : sur une lettre courte, le risque d'échec
au seuil reste de l'ordre de 10–15 % ; (c) plancher d'erreur ≈ 8–10 % non réductible par la clé (copies au net divergentes, mots-outils
homophones polysémiques, mot HIGH suivi d'un suffixe inconnu : « post » + ‹dag›). Pronostic : 0,87–0,92, écart aux témoins ≈ +0,55.
Le score 0,933 de la clé finale sur L0127 est un simple contrôle de format (lettre dans l'entraînement), pas une mesure.

## 3. Structure du répertoire
- 1 544 codes dans la clé : **355 HIGH** (264 mots, 35 préfixes, 26 suffixes, 19 infixes, 11 nuls ; 281 attestés dans ≥ 2 lettres), 687 MED, 502 LOW.
- **Section × ordre alphabétique** (Spearman numéro / rang alphabétique, mots pleins HIGH+MED ; seuil 95 % et max de 300 permutations) :
  sans marque 0,73 (n = 81 ; 0,17 ; 0,31) · `+` 0,75 (31 ; 0,28 ; 0,48) · `=` 0,71 (120 ; 0,16 ; 0,24) · `~` 0,78 (78 ; 0,18 ; 0,35) ·
  `v` 0,79 (67 ; 0,18 ; 0,34) · `:` −0,59 brut (82), mais c'est un artefact vérifié : la normalisation z→s classe les mots en Z avant W et les
  numéros 700–999 portent des noms de lieux ; avec Z rétabli et numéros < 700 : **+0,53** (n = 66 ; 0,19 ; 0,32).
  (Opus trouvait 0,31–0,56 : la clé nettoyée rend la structure beaucoup plus nette.)
- **Plages** (initiales dominantes par centaine) : sans marque 0–199 B/C · 200–599 D · 600–899 E · 900–999 ge-/G ;
  `+` 400–799 A · 800–999 B/C ; `=` 0–299 G · 300–699 H/I/K(/L) · 700–999 L/M ; `~` 0–99 M · 100–399 N/O · 400–799 O/P · 800–999 R/S ;
  `v` 0–199 R/S · 200–599 S/T · 600–999 T/V ; `:` U/V/W/Z en plusieurs séries (67–82 wanneer…werk, 210–227 waarlyk…weinig, 299–302 wet/weg,
  498–506 zeggen/zig, 611–631 heb/heeft/wezen/worden, 644–669 zeer/zig/zorgvuldig/zouden) puis **700–999 noms de lieux et titres**
  (734 Den Haag, 747 et 820 Frankryk, 888 Pruissen, 889 Rusland, 922 de Koning, 949 Engeland, 957 Parys) ; `"` noms propres/locutions (trop peu d'ancrages : 4).
- **Fiabilité de l'interpolation locale** : pour un code HIGH encadré à ± 10 par deux voisins HIGH eux-mêmes ordonnés, la valeur tombe
  entre les deux dans 15/16 cas (témoin permuté dans la section : moyenne 0,34, max 0,67). n petit ; l'ordre donne une **fourchette**, pas un mot.
- **Homophones HIGH** : te 10, van 8, dat 7, heeft 6, aan 6, met 6, ge- 6, het 5, om 5, is 5, de 5, ver- 4, ik 4, die 4, des 4 (davantage en MED :
  « de » et « en » sont souvent rétrogradés parce qu'ils servent aussi de syllabes).
- **Nuls / ponctuation chiffrée** : HIGH 239:, 761~, 845, 987:, 26=, 955, 609~, 844:, 171=, 98=, 457~ ; MED 245=, 533~, 271v, 347v, 932, 556=… ;
  271v et 347v se placent entre deux phrases. Fins de lettres : groupes de remplissage.
- **Épellation** de noms propres par lettres/syllabes (Zas-tro-w, K-o-ck-e-r-i-tz, B-ou-rd-ea-ux) : zone la moins sûre de la clé.

## 4. Contradictions non résolues (`CONTRADICTIONS.tsv` : 140 codes avec valeur concurrente, dont 8 HIGH)
583~ my / aan (T0113 HIGH agents « aan », 7 autres contextes « my ») ; 334 my / myn ; 958~ ge- avec 2 emplois aberrants ; 323 drie / d- ;
622= houden avec 1 emploi aberrant (T0139) ; 739= -seren / nul / autre ; 195v het / autre ; 271v nul / « ik » ; 724v troupes / « des » (T0122) ;
27v algemeen (mot en A dans la série S/T de `v`) ; 295=, 486v « de », 481v « en », 273~ « ge- » : justes le plus souvent mais polysémiques
(mot et syllabe) → MED. 37 codes rétrogradés au total (liste dans la colonne note : « RÉTROGRADÉ »).

## 5. 0224R — voir `LECTURE-PROPOSEE-0224R.md`
- Lecture partielle : 12 groupes HIGH sur 81 ; première partie ≈ 23 % de mots sûrs, 69 % sûrs + probables (95 caractères). **Règle des 95 % / 300 caractères non atteinte.**
- Hypothèse nouvelle, chiffrée : le texte utile s'arrête vers le groupe 36 (« …{de volgende} [chiffres] {zyn} [van] {geen waarde} ») et
  **les groupes 37–81 sont un remplissage** : 25/45 codes jamais vus ailleurs (témoins : max 13 sur 393 fenêtres ; Fisher p ≈ 10⁻⁴ contre la 1ʳᵉ partie)
  et 7 familles « même numéro, marques différentes » (témoins : max 3). Cela explique l'anomalie relevée par Opus (§ 8 de ses notes)
  et le faible taux de couverture : ce n'est probablement pas un manque de données pour cette partie.
- Systèmes écartés pour la 2ᵉ partie : texte ordinaire dans le même répertoire (statistiques ci-dessus). Non testés : second répertoire, surchiffrement.

## 6. Transcriptions suspectes
- 0224R : voir § 5 de la lecture (633+?, tirets de fin de L02/L03, 275", 27", L09 hors image).
- Marques rares, probablement fautives : `10.`, `310-`, `84-`.
- `outil.py` (regex `GR`) ignore la marque `"` : les codes `"` sont inertes à la mesure (0224R : 81 → 78 groupes) ; signalé, outils non modifiés.
- L0127 : mon lecteur compte 564 groupes (annoncé 565) ; début « Ik heb de eer » = 407= seul (locution probable « Ik heb de eer », LOW).

## 7. Ce qui manquerait pour conclure
- La mesure sur la lettre tenue à l'écart (seuls les HIGH), puis d'autres paires chiffre/clair pour faire passer les 687 MED en HIGH
  (un seul nouvel ancrage concordant suffit pour beaucoup d'entre eux).
- Pour 0224R : examen matériel du bifeuillet (écriture au citron sur les faces intérieures ?), réponse de van der Goes accusant réception,
  relecture des marques de 633, 275", 27" ; occurrences nouvelles de 135=, 371=, 843v, 927+, 511=, 525= dans d'autres dépêches de 1800.
