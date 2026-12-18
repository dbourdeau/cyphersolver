# PROTOCOLE — lewenhaupt1707 — passe « duplicata glosé » du 17/12/2026

Écrit et haché (SHA-256, voir `PROTOCOLE.sha256`) AVANT tout téléchargement ou ouverture des images R0000913_00184, 00186, 00187, 00188, 00189, 00190. Le gel de la clé et des transcriptions est dans `GEL-2026-12-17.md`. Commit lu : `origin/main` `6d4b904317afc6d2cebb52afa666aa87b75bb660`.

## 1. Question
La glose d'époque du duplicata (R0000913_00187R-00190, chancellerie suédoise, 1707) confirme-t-elle la clé gelée `key_v1.tsv` (319 codes) sur un passage jamais lu par nous ni par Kvant, et donne-t-elle exactement la lecture de mots aujourd'hui troués ? But : passer de 442/467 à ≥ 444/467 mots sûrs (règle de Daniel : mots sûrs seuls ; les probables sont donnés à part, jamais dans le taux).

## 2. Matériau, et ce qui reste fermé jusqu'au hachage
- Images Riksarkivet (IIIF public, PDM attendu, à vérifier) : `R0000913_00184`, `_00186`, `_00187`, `_00188`, `_00189`, `_00190`. Téléchargées une à une, ≥ 6 s d'écart, dans un dossier NEUF sur SPOF_2 ; aucun compte ; arrêt à tout CAPTCHA/anti-robot ; lecture avec `python3 -I` ou `sips` ; jamais d'exécutable.
- Lecture à l'aveugle de la glose : un sous-agent (modèle Opus) qui ne reçoit NI la clé, NI les lectures, NI les traductions, NI NOTES.md. Consigne : transcrire, dans l'ordre, chaque groupe chiffré du duplicata 00188-00190 (et 00187R pour la continuité) et la glose écrite au-dessus, au format `seq<TAB>code<TAB>glose` ; glose vide si rien n'est écrit, `ILLEG` si illisible, code `?` si le nombre est illisible ; une ligne `# image/page/ligne` à chaque changement de ligne. Je (agent qui connaît la clé) ne corrige pas sa sortie pour la portion mesurée.

## 3. Portion mesurée M (fixée avant)
- M = la partie du duplicata qui recopie le texte chiffré de l'original **00184** (L et R), jamais transcrit ni lu par personne du projet.
- Délimitation mécanique sur la sortie du lecteur aveugle : début = premier groupe après la fenêtre de 10 groupes consécutifs qui reproduit le mieux (positions égales) les 10 derniers groupes de `transcription_00183.txt` (« | » exclus) ; fin = dernier groupe avant la fenêtre qui reproduit le mieux les 10 premiers groupes de `transcription_00185.txt` (« | » et « ? » exclus). Chaque fenêtre doit avoir ≥ 6/10 positions égales.
- Repli (dit comme écart) : si une fenêtre a < 6/10, ou si M compte < 100 groupes notés (00184 en clair ou absent du duplicata), M = la partie du duplicata qui recopie 00184 ET 00186L si elle peut être délimitée, sinon tout 00188-00190 sauf la partie qui recopie 00185 ; l'écart est dit et l'indépendance réduite (clé ajustée sur 00182-00183) est signalée.

## 4. Mesure (une seule)
- Script `scripts/mesure_glose.py` (haché ci-dessous), `python3 -I`, entrée = clé gelée + `M.tsv` (sortie du lecteur aveugle restreinte à M, sans retouche).
- Par groupe : déchiffrement par la clé gelée (code absent de la clé = chaîne vide) contre glose lue ; normalisation (minuscules ; ä ö ü å → a o u a ; ß → ss ; v → u ; j, y → i ; ii → i ; lettres a-z seules). Accord de caractères A = 1 − Σ Levenshtein / Σ max(longueurs). Groupes `ILLEG` ou code `?` exclus (nombre rapporté).
- 200 témoins : la même clé dont les 319 valeurs sont permutées au hasard entre codes (graine 20261217).
- **Critère : A ≥ 0,85 ET A ≥ meilleur témoin + 0,30.** Accord exact par groupe rapporté, non décisif. Pas de seconde mesure ; jamais rétroactif ; M est grillée après.

## 5. Ce qui compte pour +1 mot sûr
Seulement si la mesure passe. Un mot aujourd'hui troué de `reading_00185.md` (22 mots) ou de `reading_00183.md` (2 mots) devient **sûr** si, dans le passage parallèle du duplicata (repéré par l'égalité des groupes voisins) :
1. les groupes du mot dans le duplicata sont les mêmes que dans l'original, sauf aux positions trouées (code `?` de l'original ou code absent de la clé) ;
2. la glose lue À L'AVEUGLE sur le ou les groupes troués, jointe à la clé gelée sur les autres groupes, donne **exactement** (normalisation du §4) la lecture probable fixée ici avant ouverture ;
3. pour la tache de 00183 (`Pfer[?]`) : le code du duplicata est lisible, sa valeur dans la clé gelée est `de` et la glose lit `de`.

Valeurs probables fixées d'avance (NOTES §4 de Kvant) — 00185 : `682` = werde | wird (×2 : « reussiren [682] », « verschla[ge]n [682] ») ; `442` = auch ; `498` = credit ; `197` = mo (×2 : dis[197]ndirten, Ar[197]uth) ; `128` = du ; `561` = herr ; `170` = pi (×2) ; `632` = printz | prinz (×2) ; `86` = ce (Subsisten[86]) ; `469` = brief | ordre | diplom ; `609` = mir (×3) ; `172`+`86` = pu+ce (publice, 1 mot) ; `104` = gu ; `250` = so (×2 : [250]lte, al[250]) ; `607` (clé : mehr, lu trou) : aucune valeur fixée. 00183 : tache = de ; `290` : aucune valeur fixée.
- Un mot dont la glose donne une autre valeur, ou un mot sans valeur fixée (`607`, `290`), est rapporté à part (« lu par la glose, valeur non prévue ») et **ne compte pas** dans le +N principal.
- Le dénominateur reste 467 (00182 : 153, 00183 : 167, 00185 : 147). Le texte de 00184 n'entre pas dans le taux.
- Rien n'est écrit dans `key.tsv` : les codes attestés vont dans un fichier séparé.

## 6. Indépendance (à dire dans la fiche)
La glose est un déchiffrement de 1707, indépendant de notre clé ; mais Kvant a vu 00187R avant le gel et en a tiré des codes : 00187R est exclu de M et de la promotion des mots. La clé mère (lewenhaupt1706) vient d'autres lettres (Uppsala F 470). Les deux lecteurs du chiffre de 00185 et le lecteur de la glose sont des IA.

## 7. Empreintes
- `scripts/mesure_glose.py` : SHA-256 recopié dans `PROTOCOLE.sha256` avec celle de ce fichier.
