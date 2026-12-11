# PREREG-1294b — second test de la table de Hébreu 881/882 sur Hébreu 1294, autre page, autre mesure

Écrit le 08/12/2026 après l'échec formel de PREREG-1294 (page 7) et sa lecture après coup, avant toute transcription de la page 9. PREREG-1294 et son verdict restent tels quels ; ceci est un test nouveau, sur une page non transcrite.

## Données
- Page : **vue f014 (page numérotée 9)**, entière, image à 1 500 px (`h1294-hd/f014.jpg`, récolte TAMIS). C'était la page de réserve de PREREG-1294 ; elle n'a pas été transcrite. La session qui écrit ceci l'a vue en vignette de 425 px, sans lecture.
- Table : `outils/key.tsv`, INCHANGÉE (aucune des valeurs suggérées par la page 7 n'est ajoutée ; Z06 reste « l »). Codes neutres et consignes du transcripteur identiques à PREREG-1294, plus cette phrase, tirée de la forme seule : « Z06 et Z17 sont deux signes distincts : compare leurs descriptions avec soin ».
- Transcription à l'aveugle (codes neutres, pas de valeurs), gelée avant la mesure.

## Mesure (une passe, `outils/mesure_1294b.py`, graine 12942, 1000 contrôles)
- Mots de 4 signes ou plus. part = mots décodés finissant par l'une des 13 finales latines : us um is am em ae nt it ur os as es ia.
- Contrôles : valeurs redistribuées au hasard entre les signes, 1000 fois ; on retient le 95e centile (et l'on rapporte moyenne et maximum).

## Barres (non modifiables)
- TABLE VALIDE SUR 1294 : au moins 30 mots de 4 signes, part ≥ 0,35 et part ≥ 95e centile des contrôles + 0,15.
- ÉCHEC : part < 95e centile + 0,05.
- Sinon INDÉTERMINÉ.

## Limites connues d'avance
- Une finale tient à deux signes : une confusion de formes sur la dernière lettre fait perdre le mot. Les mots coupés en fin de ligne perdent ou gagnent une finale au hasard. Le latin abrégé (finales suspendues) abaisse la part.
- Le test dit si la table rend du latin ; il ne valide ni les signes rares ni une lecture. Zotenberg (1866) a lu cette écriture avant nous.
