# Consigne d'alignement — inv. 319 (1808), répertoire FRANÇAIS — 05/12/2026
Entrées (gelées, NE PAS MODIFIER) : transcriptions/N05-chiffre.txt + clairs/N05-clair.txt ; transcriptions/N09-chiffre.txt +
clairs/N09-clair.txt. Chiffre : une ligne = `<page> Lnn groupes…` ; groupe = nombre + marque (`~ v ' " : = - + . ^`, ou
rien) ; `?` final = douteux (garder tel quel). Le CODE est le jeton entier sans `?` (ex. `592~` ≠ `592` ≠ `592v`).
Clair : corps après `#FIN-ENTETE` ; `=` en fin de ligne = mot coupé ; `{…}` = ajout interlinéaire (à sa place).
Sortie `alignements/<LETTRE>-align.tsv` : colonnes `pos	page	ligne	code	valeur	confiance	note`, une ligne par groupe
dans l'ordre. `valeur` = mot, morceau de mot (`pré-`, `-ment`, `-di-`), plusieurs mots (« de la »), nom, ponctuation
si un groupe en code une, `<nul>` (groupe nul) ou `?`. HIGH = ancrage positionnel sûr (entre deux ancres, nombre de groupes
cohérent, ou code répété avec la même valeur ailleurs) ; MED ; LOW.
Méthode : 1) repérer les codes répétés et les mots répétés (de, la, le, que, et, les, des, à, en, qui, l', d'…), les noms
(Suède, Angleterre, Romanzoff, Empereur, France…) ; 2) avancer de proche en proche entre ancres ; 3) le chiffre peut
omettre, abréger ou ajouter (formules) : le noter ; 4) un même code garde la même valeur partout : signaler toute
contradiction en note ; 5) on attend ≈ 1,5 groupe par mot : mots longs en syllabes, élisions (l', d', qu') possiblement à part.
IMPORTANT : n'utilise NI la marque NI l'ordre numérique des codes pour choisir une valeur (on vérifiera ensuite, à part,
si la structure du répertoire apparaît) : seulement la position et la répétition.
Tu peux consulter l'autre lettre (chiffre + clair) pour recouper les codes répétés.
Interdits : images, scans 0557-0560, tout autre dossier, réseau, navigateur. Outils : `/usr/bin/python3 -I`.
