# PREREG 1 — Wien 1708 (1866) : la clé 1863-64 vaut-elle encore ? (22/12/2026)
Écrit AVANT d'ouvrir une image de 1708.
## Déjà vu
- La fiche TAMIS (dates, correspondants, quelques groupes ; en entier les 10 groupes et le clair de 372/374). 372/374 est donc déjà vu et concorde à l'œil avec la clé 1863-64 (1202 mais, 1304 pas, 1468 pour, 1928 l) : rapporté à part, jamais compté dans la mesure.
- Table 1863-64 : ../bayhsta-wien1705-1864/table.json, 148 valeurs, gelée (S + P), non modifiée.
## Test 1 (clé ancienne, avant toute construction)
- Pièces : 303, 304, 284, 379 (toutes celles déjà en 1800 px avec clair sur la vue, sauf 373 tenue à l'écart et 372/374 déjà vue). Aucune exclusion après lecture, sauf vue sans groupe ou sans clair lisible, dite.
- Transcriptions (groupes, clair) faites par des sous-agents qui ignorent la table ; gelées par SHA-256 avant calcul.
- Score = place()/couverts de mesure.py 1864 (placement monotone des valeurs dans le clair), sommé sur les pièces.
- Témoins : 2000 tables, valeurs permutées entre groupes, graine 17081.
- Critère : >= 10 couverts, score >= 0,85 ET >= meilleur témoin + 0,30 : « même code ». Sinon p rapportée ; p < 0,001 et score >= 0,60 : « même famille, valeurs en partie changées ou transcription fautive ». Sinon : code nouveau.
- Secondaire : même calcul avec les 23 valeurs de extension-apres-v602.json.
## Pièces entières tenues à l'écart (étape 3), choisies maintenant
- Mesure : première de la liste [373 ; 304 ; 342] qui porte >= 20 groupes avec clair ; si 304 est retenue, elle est exclue de la construction mais son passage dans le test 1 est dit.
- 339/360 et 325/324 : jamais dans la clé ; servent ensuite à tester l'appariement.
- Étape 3 : une mesure, 2000 tables permutées, graine 17083, même critère ; double transcription des groupes ; table et transcriptions gelées avant.
## Limite
- Gel local seulement : ne satisfait pas la convention de gel distant (PR #1014).
