# Règle de sélection et de dépouillement — planches « mots entiers » Rosamonde, 02/12/2026 (rosamonde-mots-0212a, -0212b)

Écrite et hachée (sha256, fichier REGLE-MOTS-0212.sha256) AVANT la construction des pages. Claude Opus 5.5 (sous-agent, fil 🔓), 01/12/2026.
Cadre : règle de Brice du 01/12 (télégrammes seulement) : planches « mots entiers à compléter ». Brice voit le groupe chiffré entier encadré en
rouge sur sa ligne (voisins visibles) et agrandi ; il le retape tel qu'il le lit. Aucune glose, aucun clair, aucune valeur proposée.

## 1. Corpus
Télégrammes Rosamonde en anglais (clé réciproque `key-rosamonde.json`, inchangée) : 1915 (JACAR B03050087600/087700 : 17/2, 20/2, 21/2,
23/2, 25/2, 26/2, 3/3, 6/3, 7/3, 9/3 (2 formulaires), 11/3, 12/3, 15/3, 10/6, 7/7) et mai 1916 (B03050089000, ros01–ros08).
Transcriptions de référence : 1915 = consensus Claude + relecture aveugle R17 de Brice (`ns/consensus-1915.json`) ; 6/3 et 7/3 = Claude
(`v877/r23_readings.json`) ; 1916 = B1 + R18 de Brice (`ns/m1916/transcription-r18.json`). Lecture établie = tableau de
`targets/rosamonde1915/texts/readings_dudout.md`. Exclus d'office : rien de 1917 ; le 3/3/1916 (autre système, non lu) ; le n° 00304
(1/1/1915, les trois feuillets) : toutes ses unités ouvertes ont déjà été posées (planches 2911, 3011, mots-0112, elim-0112, l6-0112).

## 2. Groupe douteux (cible)
Un groupe chiffré est douteux si au moins une condition est vraie :
(a) déchiffré par la clé inchangée, il ne redonne pas la lecture établie (alignement difflib du flux déchiffré sur la lecture établie :
    lettre entre crochets, lettre en plus ou en moins, passage « … ») ;
(b) les deux lecteurs (Claude / Brice R17 en 1915 ; B1 / R18 en 1916) ont transcrit ce groupe différemment.
Ne sont PAS posés : les groupes en clair (happy, hata, 100000, rosamonde, porthos) ; les groupes dont le seul écart est un q chiffré
là où le clair a p (convention « q pour p », attestée), sans désaccord de lecteurs ; les groupes sans image repérée (6/3, 7/3) ;
les groupes déjà posés dans une planche dont les réponses sont dans `_planches-reponses/` (groupe entier ou lettre : 25/2 G1, G8 ;
9/3 G7–G14 ; 7/7 G1) — une réponse déjà donnée n'est jamais redemandée.

## 3. Contrôles cachés
Au moins 10 % des questions de chaque planche. Groupes certains : non douteux au sens du § 2, transcrits à l'identique par les deux lecteurs
(1915) ou par B1 et R18 (1916), et redonnant la lecture établie sans crochet. Présentés exactement comme les cibles, mêlés à elles
(ordre tiré au sort, graine fixe). L'attendu est la transcription de référence du groupe.
- Un contrôle est **juste** si la réponse, majuscules retirées et espaces supprimés, est identique lettre pour lettre à l'attendu.
  « illisible », « pas un groupe » ou champ vide = manqué.
- **Seuil** : au plus UN contrôle manqué par planche. Planche au-dessus du seuil : ses réponses sont validées (§ 4). Sinon : rien n'est
  intégré de cette planche, les réponses restent informatives. Les deux planches (a, b) sont jugées séparément et ne s'additionnent pas.

## 4. Effet d'une réponse sur la lecture (planche validée)
R = réponse de Brice en minuscules, espaces retirés ; « ? » = lettre non lue. On aligne R sur la transcription de référence (difflib).
1. R redonne, déchiffrée par la clé inchangée, la lecture établie du groupe (les lettres entre crochets deviennent celles du formulaire) :
   les crochets du groupe tombent, les lettres sont **lues** (sûres).
2. R confirme les lettres de la transcription aux positions douteuses : la forme du formulaire est confirmée ; la lecture établie garde ses
   crochets (faute du formulaire, « confirmée en relecture aveugle 0212 »). Pour un désaccord de lecteurs (§ 2 b), la variante choisie par R
   devient la transcription de référence.
3. R donne une autre lettre à une position douteuse : si le mot déchiffré est un mot anglais qui convient à la phrase, il devient au plus
   {probable} (jamais sûr sans nouvelle planche) ; sinon la lecture établie reste inchangée et l'écart est noté.
4. R s'écarte de la transcription à une position non douteuse : écart signalé ; si le mot établi ne tient plus, il passe en {probable}
   en attendant une planche lettre par lettre ; sinon inchangé.
5. Longueur différente (lettre en plus ou en moins) : traité comme 3 ou 4 après alignement ; signalé.
6. « illisible » : inchangé. « pas un groupe » : inchangé, découpage à vérifier. « ? » sur une position douteuse : cette position reste douteuse.
7. Une remarque n'ajoute ni ne change jamais une lettre ; elle est rapportée telle quelle.
8. Planche sous le seuil : aucune modification ; les réponses sont consignées comme lecture du relecteur (information).
9. Rien n'est publié ni envoyé à partir de ce dépouillement sans décision de Brice ; les décomptes sont refaits par pièce et consignés dans
   `rosamonde-grande-3011.RESULTAT.md` (section 0212).

## 5. Pages
Une question = un groupe : image de la ligne (ligne au-dessus et au-dessous visibles, groupe en cadre rouge) + agrandissement du groupe seul ;
champ texte (majuscules imposées par la page, sans autre correction), cases « illisible » et « pas un groupe », remarque libre.
Export : téléchargement du .json + copie dans le presse-papiers. Images JACAR : planche locale seulement (serveur LAN), jamais publiées.
Au-delà de 80 questions : plusieurs planches. a = 1915, b = mai 1916.
La liste des cibles et des contrôles (avec les attendus) est dans `cle-PRIVEE-0212.json`, à côté de cette règle, hors du dossier servi.
