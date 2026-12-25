# PREREG 265 - mesure mot a mot des trois depeches de 1783 (table 3865, cle K4) contre le clair du Cabinet (AGAD, AKP 265)
Ecrit le 23/12/2026 19:32 CET, agent Claude Opus 5.6, AVANT toute ouverture d'AKP 265 (par cet agent ou par un autre a sa demande).
Deja connu : test A de K4 sur Z2-183 (0,7506) et test B (vraisemblance) sur ces trois pieces. Aucun score mot a mot sur 1783.

## Ce qui est gele
- Decodages K4 : ceux de GEL-3, inchanges. Aucune valeur de K4 ne change.
- Lecture par le sens (lecture/CHOIX.txt, B*.tsv, B*.txt), faite a partir des seuls decodages, de l'ordre alphabetique du code et du sens, sans image ni clair. Les noms propres et le contexte de 1783 viennent des connaissances generales de l'agent.
  Comptes par groupes, nuls exclus : B1 350/375 surs+probables (0,933), B2 454/518 (0,876), B3 397/528 (0,752) ; total 1201/1421 (0,845) : 1037 surs, 164 probables, 71 restitues, 149 irresolus. Pas d'intervalle promis sur l'exactitude.

## Clair
- Un sous-agent, qui ne recoit ni decodage, ni lecture, ni resume du contenu, cherche dans AKP 265 les depeches de Deboli datees des 12/8, 19/8 et 10/10/1783 (date en tete seule) et transcrit en entier ce qu'il trouve : un fichier par lettre (B1*.txt, B2*.txt, B3*.txt). Il ne rend que chemins, SHA-256, vues et etat des dates. Le clair est hache avant la mesure. Cet agent ne lit pas le clair avant la mesure.
- Si une date a plusieurs lettres : pour chaque cle (vraie ou temoin), la lettre dont le debut ressemble le plus au debut decode. Si aucune lettre n'a la date : piece « sans mesure », non remplacee.

## Mesure (une seule execution de tools2/mes265.py, 200 temoins)
- Debut du clair : position ou les 60 premieres lettres decodees s'alignent au mieux, meme regle pour la cle vraie et pour chaque temoin. Puis measure_r3.py inchangee (mots du clair recouverts exactement).
- Note principale : S(K4) = mots lus / mots alignes, les trois pieces reunies ; chaque piece est aussi donnee.
- Notes secondes : STRICT = lecture surs + probables seuls (restitues et irresolus comptes comme non lus) ; LARGE = avec les restitues, pour information.
- Temoins : K4 = 200 cles aux valeurs permutees entre groupes (graine 20261223*1000+i), avec le decodeur complet ; lecture = 200 permutations des valeurs entre les groupes de la piece.

## Verdict
- K4 VALIDEE sur 1783 : S(K4) reuni >= 0,85 et marge >= 0,30 sur le meilleur temoin ; PARTIELLE : marge >= 0,30 ; sinon ECHEC.
- Piece « read » : STRICT >= 0,95 ; « read in part » : STRICT >= 0,50 et marge >= 0,30 ; sinon « decoded, not read ».
- Piece vide (clair non correspondant) si S(K4) < 0,20 : dit comme tel, exclue du total avec les deux totaux donnes.
- Pronostic : S(K4) reuni 0,60-0,72 (PARTIELLE) ; STRICT : B1 0,85-0,93, B2 0,75-0,87, B3 0,55-0,72.
- Toute correction de la lecture, du clair ou du script faite apres vue du score ne donne pas une note validee : elle est rapportee a part, avec la mention « non valide » en premiere phrase.
