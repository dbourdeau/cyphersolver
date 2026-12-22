# MESURES — une seule par hypothèse (PREREG.md 55607a6b…, AVENANT-1.md), 21/12/2026

Ordre suivi : PREREG haché (06:42Z) → transcription A gelée → avenant 1 haché → clés gelées (keys/GEL-CLES.sha256, 06:46Z, + measure.py) → transcription H (vue 088) gelée (transcription/H.sha256) → trois mesures, rien modifié ensuite.
H (vue 088 entière) : 173 codes, 444 lettres de glose, 99 mots. Témoins : 200 tables permutées, graine 20261221. Sorties brutes : mesure_K_V5.txt, mesure_KA_key.txt, mesure_K_F5A_AB.txt.

| Hyp. | Clé | Couverture H | S (car.) | Meilleur témoin | Seuil S ≥ 0,85 et ≥ témoin + 0,30 | Mots (info) | Verdict |
|---|---|---|---|---|---|---|---|
| H1 | table V5 de C2 95 (pondichery1759, 48 entrées) | 0,023 (4 codes) | 0,027 | 0,083 | non / non | 0,000 | **ÉCHEC** (sous la médiane des témoins, 0,041) |
| H2 | K_A apprise sur A de C2 99 (EM sans graines, 171 entrées) | 0,642 | 0,338 | 0,367 | non / non | 0,081 | **ÉCHEC** (pas de signal : dans les témoins) |
| H3 | « chiffre de l'Inde 1766 », K_AB de F5A 45 (brouillon EM, 311 entrées) | 0,809 | 0,491 | 0,410 | non / non | 0,303 (témoins max 0,121) | **ÉCHEC formel**, mais signal net au-dessus des témoins |

## Lecture des résultats
- **H1 : la nomenclature de C2 95 (1759) ne sert pas pour C2 99.** 4 codes de H sur 173 seulement sont dans la table V5 ; aucun bigramme de codes commun entre C2 99 et la transcription de C2 95 (témoins max 2) ; plafond des codes 849 ici contre 995 dans C2 95.
- **H2** : A est trop petite (318 codes) pour qu'un EM sans graines apprenne un code syllabique ; échec attendu, rapporté tel quel.
- **H3** : c'est le bon code, ou un code très proche. Le score (0,49) est celui qu'avait déjà la même clé sur sa propre pièce tenue à l'écart dans F5A 45 (0,50). L'échec vient de la qualité du brouillon K_AB (EM bruité, part majoritaire 0,48), pas d'un désaccord. Indices concordants (exploratoires, hors critère) : 148 des 219 codes de C2 99 sont dans F5A 45 ; 46 bigrammes communs (témoins max 32) et 6 trigrammes (max 2) ; valeurs identiques sur les mots fréquents (779 les, 335 anglois, 308 dans, 845 pour, 774 leur, 14 que, 72 ils, 240 se, 832 un, 657 avec, 480 si, 794 de, 398 nous). La lettre de 1767 est donc très probablement écrite avec « le chiffre remis à M. Law en 1766 » (mention de la minute F5A 45, v113).
- Test technique sans valeur de mesure (avant lecture de H, pour vérifier le script) : K_AB sur A → 0,488 (5 témoins, max 0,348).

## Ce qu'on n'a pas fait
- Aucune seconde mesure, aucun réglage après coup.
- Pas de clé consolidée à la main F5A 45 + C2 99 A : c'est la suite logique (voir HANDOFF).
