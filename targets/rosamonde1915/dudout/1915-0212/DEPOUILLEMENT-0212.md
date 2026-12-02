# Dépouillement des planches « mots entiers » Rosamonde 0212 (rosamonde-mots-0212a, -0212b)

Claude Opus 5.5 (sous-agent, fil 🔓), 02/12/2026. Règle appliquée telle quelle : `REGLE-MOTS-0212.md`, sha256 3b568e16d99310dbff16ffbd8784e9c3da5ffa01ccf0d7545e08caefb5e72481 (vérifié, identique au .sha256 et à `cle-PRIVEE-0212.json`).
Réponses : `_planches-reponses/reponses-rosamonde-mots-0212a.json` (02/12 11:00 UTC) et `-0212b.json` (02/12 09:52 UTC).
Références (copies archivées sur SPOF_2, `Archives-Veille-cyber/wenmi/cryptanalysis/c35/`, sha256 identiques à `wenmi/SHA256-cryptanalysis-archive.txt`) : `ns/key-rosamonde.json` (dadc33c2…5e28, clé réciproque **inchangée**), `ns/consensus-1915.json` (ac88cefb…eb518), `ns/m1916/transcription-r18.json` (4f0fe7cf…587b), `v877/r23_readings.json` (4513b2e4…fd04, sans objet : 6/3 et 7/3 non posés). Lecture établie : tableau de `_shared/cyphersolver/targets/rosamonde1915/texts/readings_dudout.md` ; segments par groupe et lectures A/B/B1 : `wenmi/rosamonde-histocrypt/histocrypt/texts/` (alignment.txt, transcription.txt). **Aucune source figée n'a été modifiée.**

## 1. Contrôles cachés (§ 3)

- Planche a : **6/7** — manqué : q44 (T1915_0311 G13) attendu `eaicosiolc`, lu `laicosiolc` → **validée** (≤ 1 manqué).
- Planche b : **7/7** → **validée** (≤ 1 manqué).

Les deux planches sont jugées séparément ; toutes deux au-dessus du seuil : le § 4 s'applique.

## 2. Bilan des issues § 4 (issue principale par cible)

| issue | planche a (59 cibles) | planche b (51 cibles) |
|---|---|---|
| R1 lu (crochet tombé) | 20 | 0 |
| R2 forme confirmée | 17 | 37 |
| R2b désaccord tranché (réf.) | 13 | 3 |
| R3 autre lettre → inchangé | 7 | 7 |
| R4 écart hors position douteuse | 2 | 4 |
| R5 longueur différente (traitée en R1/R3/R4, voir notes) | 5 (q10 +1, q35 +1, q45 −1, q50 +1, q65 −1) | 2 (q15 +1, q33 +1) |
| R6 illisible / pas un groupe / « ? » | 0 | 0 |
| R7 remarque | 0 | 1 (q38, sans effet) |

Légende : R1 = la réponse redonne la lecture établie, crochets tombés, lettres lues ; R2 = lettres du formulaire confirmées, crochets gardés (« confirmée en relecture aveugle 0212 ») ; R2b = désaccord de lecteurs (§ 2 b) : la variante choisie devient la transcription de référence ; R3 = autre lettre à une position douteuse, mot déchiffré non anglais → lecture inchangée, écart noté ; R4 = écart à une position non douteuse. « q pour p » : convention attestée, le p reste entre crochets comme ailleurs dans l'édition (Re[p]ly, ci[p]her).

Note : `cle-PRIVEE-0212.json` omet une variante de lecteur pour **b q47 (13/5 G1)** — B1 `hloucolat` / R18 `hloucolot` (r8) ; la position est traitée comme douteuse (§ 2 b).

## 3. Tableau par cible

Positions r1…r10 (1 = première lettre). « Réf. » = transcription de référence (USED) ; « v2 » = groupe retenu dans les fichiers versionnés.

| pl. | q | télégramme | G | issue | réf. | Brice | = | déchiffré réf. → réponse | lecture établie (segment) | v2 | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| a | q01 | T1915_0311 | 12 | R2b | `lyohsuvbol` | `lyohsuvbol` | = réf. | theycanget → theycanget | they can get | = | désaccord de lecteurs tranché pour la réf. (lecture déjà sans crochet, inchangée) |
| a | q02 | T1915_0220 | 1 | R1 | `wacluvemoi` | `wacluvcmoi` | autre | mustanower → mustanswer | Must an[s]wer | `wacluvcmoi` | r7 c (=s) : an[s]wer → answer |
| a | q03 | T1915_0225 | 14 | R1 | `uyeacouudu` | `uyeacouvdu` | autre | ahouseaada → ahouseanda | a house a[n]d | `uyeacouvdu` | r8 v (=n) : a[n]d → and ; r10 u (=a, lettre en trop) confirmé |
| a | q04 | T1915_0225 | 16 | R2 | `vemlyopaoc` | `vemlyopaoc` | = réf. | nowthepues → nowthepues | Now the [q]ues | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») ; désaccord tranché pour la réf. |
| a | q05 | T1915_0311 | 11 | R2b | `sedogeezce` | `sedogeezce` | = réf. | codebookso → codebookso | code book, so | = | désaccord de lecteurs tranché pour la réf. (lecture déjà sans crochet, inchangée) |
| a | q06 | T1915_0223 | 1 | R2b | `hocrttcuno` | `hocrttcuno` | = réf. | yesillsave → yesillsave | Yes, I'll save | = | désaccord de lecteurs tranché pour la réf. (lecture déjà sans crochet, inchangée) |
| a | q07 | T1915_0217 | 5 | R1 | `uburoryvno` | `uburvryvno` | autre | agaieihnve → againihnve | agai[n], I [ha]ve | `uburvryvno` | r5 v (=n) : agai[n] → again ; [ha]ve : y, v confirmés (R2), crochets gardés |
| a | q08 | T1915_0315 | 8 | contrôle | `celyulrwuh` | `celyulrwuh` | juste | | | | |
| a | q09 | T1915_0309 | 1 | R1 | `tehuvdyego` | `fehuvdyeqo` | = autre lecteur | loyandhobe → joyandhoxe | [J]oy and ho[p]e | `fehuvdyeqo` | variante A choisie (R2b) ; r1 f (=j) : [J]oy → Joy ; r9 q (=x) : q pour p, ho[p]e garde son crochet |
| a | q10 | T1915_0225 | 9 | R4 | `cusirjrsod` | `cusirjrsoel` | autre | sacrificed → sacrificeot | sacrificed | = | r9 o = réf. (désaccord tranché, R2b) ; r10 d lu « el » (11 signes, position non douteuse) → « sacrificeot » : sacrificed → {sacrificed} (R4/R5) ; d/el à poser lettre par lettre |
| a | q11 | T1915_0312 | 1 | R2b | `cyuttrlott` | `cyuttrlott` | = réf. | shallitell → shallitell | Shall I tell | = | désaccord de lecteurs tranché pour la réf. (lecture déjà sans crochet, inchangée) |
| a | q12 | T1915_0217 | 4 | R2 | `trjorceujo` | `trjorceujo` | = réf. | lifeisoafe → lifeisoafe | life is [s]afe | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») ; désaccord tranché pour la réf. |
| a | q13 | T1915_0225 | 11 | R3 | `havijeihea` | `haucjeihea` | = autre lecteur | yunrforyou → yuasforyou | yu[a]n for you | `haucjeihea` | variante A choisie (R2b) : r3 u (=a) donne le [a] de yuan, mais r4 c (=s) au lieu de n → « yuas » ; pas un mot → lecture inchangée yu[a]n ; avec la nouvelle réf. le crochet passe sur n (yua[n]) |
| a | q14 | T1915_0309 | 20 | R1 | `heaauboith` | `heaouboith` | autre | youuagerly → youeagerly | you [e]agerly | `heaouboith` | r4 o (=e) : [e]agerly → eagerly |
| a | q15 | T1915_0225 | 13 | R1 | `iiagloenoi` | `ieagtoenoi` | autre | rrubteover → roubleover | roubl[e] over | `ieagtoenoi` | r2 e (=o), r5 t (=l) : « roubleover » = lecture ; [t]roubl[e] : le [e] tombe |
| a | q16 | T1915_0312 | 4 | R3 | `hzeiouuvcm` | `hzeioauvcm` | autre | ykoreaansw → ykoreuansw | y Korea? Answ[er] | `hzeioauvcm` | r6 a (=u) : variante B (R17) choisie (R2b) → « koreu » ; pas un mot → lecture inchangée, mais Korea PERD L'APPUI de la réf. (seule la lecture A donne u=a) ; r9 c = réf. ; r10 m confirmé : Answ[er] garde ses crochets |
| a | q17 | T1915_0223 | 2 | R2b | `heaeidrowh` | `heaeidrowh` | = réf. | youordiemy → youordiemy | you or die my | = | désaccord de lecteurs tranché pour la réf. (lecture déjà sans crochet, inchangée) |
| a | q18 | T1915_0309 | 19 | R2 | `ulevsorgad` | `ulevsorgad` | = réf. | atonceibud → atonceibud | at once, I b[i]d | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| a | q19 | T1915_0226 | 7 | contrôle | `iouslevhea` | `iouslevhea` | juste | | | | |
| a | q20 | T1915_0226 | 9 | R2 | `jeieaiceat` | `jeieaiceat` | = réf. | foroursoul → foroursoul | for our soul[s] | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| a | q21 | T1915_0315 | 7 | R2 | `ioqthparsz` | `ioqthparsz` | = réf. | rexlypuick → rexlypuick | Re[p]ly [q]uick | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| a | q22 | S1915_0707 | 4 | contrôle | `sewoeijioo` | `sewoeijioo` | juste | | | | |
| a | q23 | T1915_0225 | 3 | R1 | `lelyiemeji` | `lelyiemejj` | = autre lecteur | tothrowofr → tothrowoff | to throw of[f] | `lelyiemejj` | variante A choisie (R2b) ; r10 j (=f) : of[f] → off |
| a | q24 | T1915_0226 | 11 | R2 | `roleevohea` | `roleevohea` | = réf. | ietooneyou → ietooneyou | i[n]to one. You | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| a | q25 | T1915_0309 | 23 | R1 | `ghusutehyr` | `ghusuttlyr` | autre | byacaloyhi → byacallthi | by a cal[l] t[h]i | `ghusuttlyr` | r7–r8 t l (=l t) : cal[l] t[h]is → call this |
| a | q26 | T1915_0226 | 8 | R1 | `weiorulovc` | `weiorvlovc` | autre | moreiatens → moreintens | more i[n]tens[e] | `weiorvlovc` | r6 v (=n) : i[n]tens[e] → intens[e] ; r10 c confirmé (R2), [e] gardé |
| a | q27 | T1915_0309 | 17 | R2 | `oxosacohea` | `oxosacohea` | = réf. | eqecuseyou → eqecuseyou | E[x]ecu[t]e you | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») ; désaccord tranché pour la réf. |
| a | q28 | T1915_0223 | 4 | R2b | `galheawacl` | `galheawacl` | = réf. | butyoumust → butyoumust | But you must | = | désaccord de lecteurs tranché pour la réf. (lecture déjà sans crochet, inchangée) |
| a | q29 | T1915_0315 | 5 | R2b | `uioheatuvd` | `uioheatuvd` | = réf. | areyouland → areyouland | Are you land | = | désaccord de lecteurs tranché pour la réf. (lecture déjà sans crochet, inchangée) |
| a | q30 | T1915_0217 | 6 | R2b | `lelyuvzhea` | `lelyuvzhea` | = réf. | tothankyou → tothankyou | to thank you | = | désaccord de lecteurs tranché pour la réf. (lecture déjà sans crochet, inchangée) |
| a | q31 | T1915_0226 | 4 | R3 | `laiougevwo` | `laiouqevwo` | = autre lecteur | tureabonme → tureaxonme | [t]ure [up]on me | `laiouqevwo` | variante B choisie (R2b) : r6 q (=x) au lieu de g (=b) — q pour p (convention attestée), le p reste non donné ; [u]pon inchangé ; r1, r5 confirmés |
| a | q32 | T1915_0225 | 18 | R1 | `ruolesalyu` | `rvblesalyw` | autre | iaetocutha → ingtocuthm | [i]ng to cut h[i]m | `rvblesalyw` | r2 v (=n), r3 b (=g), r10 w (=m) : go[i]ng → going ; h[i]m : m désormais lu, i toujours absent → h[i]m |
| a | q33 | T1915_0315 | 10 | R2b | `dejeiheait` | `dejeiheait` | = réf. | doforyourl → doforyourl | do for your l | = | désaccord de lecteurs tranché pour la réf. (lecture déjà sans crochet, inchangée) |
| a | q34 | T1915_0309 | 18 | R2b | `iubioowovl` | `iubioowovl` | = réf. | ragreement → ragreement | r agreement | = | désaccord de lecteurs tranché pour la réf. (lecture déjà sans crochet, inchangée) |
| a | q35 | T1915_0309 | 4 | R1 | `gtohocduh` | `gtohoclduh` | = autre lecteur | bleyesday → bleyestday | ble yes[ter]day | `gtohoclduh` | variante A choisie (R2b), 10 signes (R5) : t lu → yes[ter]day devient yest[er]day (le t tombe, [er] reste) |
| a | q36 | T1915_0217 | 3 | contrôle | `iosornodwh` | `iosornodwh` | juste | | | | |
| a | q37 | T1915_0309 | 22 | R3 | `cagircodwo` | `caqircodwo` | autre | subrisedme → suxrisedme | su[r]prised me | `caqircodwo` | r3 q (=x) : variante A choisie (R2b) — q pour p au lieu de g (=b) ; su[r]prised inchangé |
| a | q38 | T1915_0309 | 6 | R1 | `rfaclbervf` | `rfaclbervb` | autre | ijustgoinj → ijustgoing | I just goin[g] | `rfaclbervb` | r10 b (=g) : goin[g] → going |
| a | q39 | T1915_0303 | 1 | R2 | `lyriclyjei` | `lyriclyjei` | = réf. | thirsthfor → thirsthfor | Thirst[y] for | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| a | q40 | T1915_0225 | 4 | contrôle | `havbulevso` | `havbulevso` | juste | | | | |
| a | q41 | T1915_0225 | 15 | R2b | `ualewegrto` | `ualewegrto` | = réf. | automobile → automobile | automobile | = | désaccord de lecteurs tranché pour la réf. (lecture déjà sans crochet, inchangée) |
| a | q42 | T1915_0217 | 8 | R2 | `htaclsugto` | `htaclsugto` | = réf. | ylustcable → ylustcable | y l[a]st cable | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») ; désaccord tranché pour la réf. |
| a | q43 | S1915_0707 | 5 | R2 | `wojeionoip` | `wojeionoip` | = réf. | meforeverp → meforeverp | me forever | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| a | q44 | T1915_0311 | 13 | contrôle | `eaicosiolc` | `laicosiolc` | MANQUÉ | | | | |
| a | q45 | T1915_0610 | 3 | R4 | `mirlouvdco` | `milouvdco` | autre | writeandse → wrteandse | write and se | = | r6–r7 u v = réf. (désaccord tranché, R2b) ; r3 r omis (9 signes, position non douteuse) → « wrte » : write → {write} (R4/R5) ; probable lapsus, à poser lettre par lettre |
| a | q46 | T1915_0217 | 1 | R2b | `heaitolloi` | `heaitolloi` | = réf. | yourletter → yourletter | Your letter | = | désaccord de lecteurs tranché pour la réf. (lecture déjà sans crochet, inchangée) |
| a | q47 | T1915_0309 | 24 | R1 | `cweivruote` | `cweivrvbte` | autre | smorniaelo → smorninglo | s morni[ng] | `cweivrvbte` | r7–r8 v b (=n g) : morni[ng] → morning ; r9–r10 t e (« lo » en trop) confirmés |
| a | q48 | T1915_0226 | 5 | R2 | `uvdlyoqurv` | `uvdlyoqurv` | = réf. | andthexain → andthexain | and the [p]ain | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») ; désaccord tranché pour la réf. |
| a | q49 | T1915_0225 | 7 | R3 | `seatdlyiem` | `seatdhjiem` | = autre lecteur | couldthrow → couldyfrow | could throw | `seatdhjiem` | variante B (R17) choisie de nouveau (R2b) : r6–r7 h j (=y f) → « yfrow » ; pas un mot → lecture inchangée, mais throw (« could throw ») PERD L'APPUI de la réf. |
| a | q50 | T1915_0225 | 12 | R1 | `myhuiohea` | `myhuioheal` | = autre lecteur | whyareyou → whyareyout | Why are you [t] | `myhuioheal` | variante B choisie (R2b), 10 signes : l (=t) : [t]rouble → trouble |
| a | q51 | S1915_0707 | 2 | R2 | `rvcleilaio` | `rvcleilaio` | = réf. | instorture → instorture | in torture | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| a | q52 | T1915_0309 | 5 | R1 | `wuvhlyuize` | `wuvhlyuvze` | autre | manytharko → manythanko | Many tha[n]k[s] | `wuvhlyuvze` | r8 v (=n) : tha[n]k[s] → thank[s] ; r10 e confirmé (R2), [s] gardé |
| a | q53 | T1915_0610 | 1 | contrôle | `uioheajeib` | `uioheajeib` | juste | | | | |
| a | q54 | T1915_0311 | 3 | R2 | `aibovlhocl` | `aibovlhocl` | = réf. | urgentyest → urgentyest | urgent yester | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| a | q55 | T1915_0226 | 12 | R3 | `suvlocsugo` | `suvlocsuqo` | = autre lecteur | cantescabe → cantescaxe | can't esca[p]e | `suvlocsuqo` | variante B choisie (R2b) : r9 q (=x) — q pour p au lieu de g (=b) ; esca[p]e inchangé |
| a | q56 | T1915_0309 | 16 | R2b | `ceavdacaut` | `ceavdacaut` | = réf. | soundusual → soundusual | sound usual | = | désaccord de lecteurs tranché pour la réf. (lecture déjà sans crochet, inchangée) |
| a | q57 | T1915_0311 | 9 | R2 | `jeihyohcoo` | `jeihyohcoo` | = réf. | foryheysee → foryheysee | for [t]hey see | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| a | q58 | T1915_0311 | 4 | R3 | `duhiogthgh` | `duhioqthgh` | = autre lecteur | dayreblyby → dayrexlyby | day? Re[p]ly by | `duhioqthgh` | variante B choisie (R2b) : r6 q (=x) — q pour p au lieu de g (=b) ; Re[p]ly inchangé |
| a | q59 | T1915_0226 | 3 | R2 | `rvjtrsller` | `rvjtrsller` | = réf. | inflicttoi → inflicttoi | inflict tor | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») ; désaccord tranché pour la réf. |
| a | q60 | T1915_0221 | 2 | R1 | `lyuwzolehea` | `lyuvzclehea` | autre | thamketoyou → thankstoyou | tha[n]k[s] to you | `lyuvzclehea` | r4 v (=n), r6 c (=s) : tha[n]k[s] → thanks |
| a | q61 | T1915_0303 | 3 | R1 | `wheauvemoi` | `wheauvcmoi` | autre | myouanower → myouanswer | m you. An[s]wer | `wheauvcmoi` | r7 c (=s) : An[s]wer → Answer |
| a | q62 | T1915_0226 | 10 | R2 | `uiowrvbtod` | `uiowrvbtod` | = réf. | aremingled → aremingled | are mingled | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| a | q63 | T1915_0223 | 5 | R2 | `gclievblee` | `gclievblee` | = réf. | bstrongtoo → bstrongtoo | b[e] strong too | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| a | q64 | T1915_0217 | 2 | R1 | `ojlyoorbyl` | `ejlyoorbyl` | autre | eftheeight → oftheeight | [o]f the eight | `ejlyoorbyl` | r1 e (=o) : [o]f → of |
| a | q65 | T1915_0610 | 4 | R1 | `vellyoqyele` | `vdlyoqyele` | autre | notthexhoto → ndthexhoto | [n]d the [p]hoto | `vdlyoqyele` | 10 signes au lieu de 11 (R5) : « nd » → se[n]d → send ; r6 q confirmé, [p]hoto gardé (q pour p) |
| a | q66 | T1915_0309 | 15 | R1 | `ruumottuvd` | `ruwmottuvd` | autre | iaawelland → iamwelland | I a[m] well and | `ruwmottuvd` | r3 w (=m) : a[m] → am |
| b | q01 | ros05 | 9 | R2 | `rinuzukale` | `rinuzukale` | = réf. | irvakazuto → irvakazuto | Inuzuka to | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q02 | ros06 | 19 | R4 | `ilheaicotj` | `ilheaicvtj` | autre | rtyourself → rtyoursnlf | [i]t yourself | = | r8 v (=n) au lieu de o (=e), position non douteuse → « yoursnlf » : yourself → {yourself} ; r1 i confirmé, [i]t gardé |
| b | q03 | ros02 | 6 | contrôle | `tenojiewdo` | `tenojiewdo` | juste | | | | |
| b | q04 | ros05 | 8 | R2 | `gobinonlew` | `gobinonlew` | = réf. | begrvevtom → begrvevtom | be g[i]ve[n] to M[r] | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q05 | ros06 | 21 | R2 | `staurmguli` | `staurmguli` | = réf. | cluaiwbatr → cluaiwbatr | cl[e]a[r] w[h]at [I] | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q06 | ros06 | 9 | R2 | `rienlianzt` | `rienlianzt` | = réf. | irovtruvkl → irovtruvkl | iro[n] tru[n]k [t | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q07 | ros02 | 1 | R2 | `cujotytund` | `cujotytund` | = réf. | safelhlavd → safelhlavd | Safel[y] la[n]d | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q08 | ros06 | 2 | R2 | `ainlezieic` | `ainlezieic` | = réf. | urvtokrors → urvtokrors | ur[n] Tok[i]o [i]s | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q09 | ros05 | 4 | R2b | `ealesewoyo` | `ealesewoyo` | = réf. | outocomehe → outocomehe | ou to come he | = | désaccord de lecteurs tranché pour la réf. (lecture déjà sans crochet, inchangée) |
| b | q10 | ros06 | 11 | R3 | `scuioyunoh` | `seuioyunoh` | = autre lecteur | csarehavey → coarehavey | [c]are? Have y[o | `seuioyunoh` | variante B1 choisie (R2b) : r2 e (=o) au lieu de c (=s) → « oare » ; pas un mot → [c]are inchangé (le formulaire donne e, pas c) |
| b | q11 | ros06 | 18 | R2 | `ryealeluzo` | `ryealeluzo` | = réf. | ihoutotake → ihoutotake | [r] [y]ou to take | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») ; désaccord tranché pour la réf. |
| b | q12 | ros01 | 3 | R2 | `wunhzicoc` | `wunhzicoc` | = réf. | mavykrses → mavykrses | ma[n]y k[is]ses | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q13 | ros06 | 20 | R2 | `deyeuparlo` | `deyeuparlo` | = réf. | dohoapuite → dohoapuite | Do [y]o[u] [q]uite | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q14 | ros04 | 7 | R2 | `luzoirov` | `luzoirov` | = réf. | takerien → takerien | take iro[n] | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q15 | ros04 | 1 | R3 | `lvelbele` | `ilvelbele` | autre | tnotgoto → rtnotgoto | [I] not go to | = | i ajouté en tête (9 signes, R5) à la position douteuse → « r t not go to » ; pas un mot → [I] not inchangé ; référence gardée |
| b | q16 | ros04 | 6 | R2 | `gtldent` | `gtldent` | = réf. | bltdovl → bltdovl | b[u]t do[n]'[t] | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q17 | ros05 | 11 | R2 | `noundzicoc` | `noundzicoc` | = réf. | veavdkrses → veavdkrses | ve a[n]d k[is]ses | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q18 | ros06 | 14 | R2 | `xieacugeal` | `xieacugeal` | = réf. | qrousabout → qrousabout | xi]ous about | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») ; désaccord tranché pour la réf. |
| b | q19 | ros06 | 13 | R2 | `riawnoihan` | `riawnoihan` | = réf. | irumveryuv → irumveryuv | [I] [a]m very [an | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q20 | ros06 | 23 | R3 | `ulevsoyacg` | `uleusoyacg` | = autre lecteur | atoncehusb → atoacehusb | at once. Husb | `uleusoyacg` | variante B1 choisie (R2b) : r4 u (=a) → « atoace » ; pas un mot → lecture inchangée, mais once PERD L'APPUI de la réf. (seule R18, non aveugle, donne v) |
| b | q21 | ros02 | 2 | R2 | `jionsysevs` | `jionsysevs` | = réf. | frevchconc → frevchconc | Fre[n]ch conc | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q22 | ros06 | 16 | R2 | `rilicnoryd` | `rilicnoryd` | = réf. | irtrsveihd → irtrsveihd | [i]t [i]s ve[ry] d | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q23 | ros06 | 8 | R2 | `undbinolyo` | `undbinolyo` | = réf. | avdgrvethe → avdgrvethe | a[n]d g[i]ve the | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q24 | ros05 | 5 | R2 | `rounddehea` | `rounddehea` | = réf. | ieavddoyou → ieavddoyou | [r]e a[n]d do you | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q25 | ros04 | 9 | R2 | `tounoille` | `tounoille` | = réf. | leavertto → leavertto | leave [i]t to | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q26 | ros04 | 3 | contrôle | `heasuv` | `heasuv` | juste | | | | |
| b | q27 | ros06 | 10 | R2 | `owrinuzuka` | `owrinuzuka` | = réf. | emirvakazu → emirvakazu | o] M[r] Inuzuka's | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q28 | ros04 | 4 | contrôle | `sewoyoio` | `sewoyoio` | juste | | | | |
| b | q29 | ros06 | 15 | R2 | `lyotiunkje` | `lyotiunkje` | = réf. | thelravzfo → thelravzfo | the t[r]unk, fo[r] | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q30 | ros05 | 7 | R2 | `ontrunkwac` | `ontrunkwac` | = réf. | evliavzmus → evliavzmus | n trunk mus[t] | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q31 | ros04 | 11 | contrôle | `suiodehea` | `suiodehea` | juste | | | | |
| b | q32 | ros02 | 4 | R2 | `oiduhvenn` | `oiduhvenn` | = réf. | erdaynovv → erdaynovv | erday, no[w] v | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q33 | ros05 | 6 | R3 | `knowlyulir` | `knoiolyulir` | autre | zvemthatri → zverethatri | know that iro | = | r4 « io » au lieu de w (11 signes, R5), ni B1 (ro) ni R18 (w) → « knoio » ; know (en clair) inchangé, référence gardée ; les deux lectures aveugles de Brice (B1, 0212) ne donnent pas w |
| b | q34 | ros03 | 3 | contrôle | `suvlevceev` | `suvlevceev` | juste | | | | |
| b | q35 | ros03 | 2 | R2b | `uiobervble` | `uiobervble` | = réf. | aregoingto → aregoingto | are going to | = | désaccord de lecteurs tranché pour la réf. (lecture déjà sans crochet, inchangée) |
| b | q36 | ros06 | 17 | R2 | `anboreasje` | `anboreasje` | = réf. | uvgeioucfo → uvgeioucfo | [an]ge[r]ou[s] fo | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q37 | ros05 | 10 | R2b | `luzosuiote` | `luzosuiote` | = réf. | takecarelo → takecarelo | take care. Lo | = | désaccord de lecteurs tranché pour la réf. (lecture déjà sans crochet, inchangée) |
| b | q38 | ros01 | 1 | R2 | `inloncs` | `inloncs` | = réf. | rvtevsc → rvtevsc | [In]te[n]s[e] | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») ; désaccord tranché pour la réf. ; remarque (rapportée, sans effet, règle 7) : « la premiere lettre est en majuscule donc je ne suis pas sûr » |
| b | q39 | ros08 | 3 | R2 | `sewinbutce` | `sewinbutce` | = réf. | comrvgalso → comrvgalso | com[in]g also | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q40 | ros05 | 3 | R4 | `osugtousky` | `osugtausky` | autre | ecableaczh → ecabluaczh | e cable a[sk] [y] | = | r1 o = R18 (désaccord tranché pour la réf.) ; r6 a au lieu de o, position non douteuse → « cablu » : cable → {cable} |
| b | q41 | ros06 | 22 | R4 | `woununsmoi` | `waununsmoi` | autre | meavavcwer → muavavcwer | mea[n]? A[ns]wer | = | r2 a (=u) au lieu de o (=e), position non douteuse → « mua[n] » ; mea[n] est déjà restitué : catégorie inchangée, le e perd l'appui |
| b | q42 | ros03 | 1 | R2 | `lcilliaoha` | `lcilliaoha` | = réf. | tsrttrueyu → tsrttrueyu | [I]s [i]t true y[o]u | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») ; désaccord tranché pour la réf. |
| b | q43 | ros05 | 12 | R2 | `lewyownmij` | `lewyownmij` | = réf. | tomhemvwrf → tomhemvwrf | to m[y] own w[i]f[e] | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q44 | ros06 | 3 | R2 | `velliaodid` | `velliaodid` | = réf. | nottruedrd → nottruedrd | not true. D[i]d | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») ; désaccord tranché pour la réf. |
| b | q45 | ros01 | 2 | R2 | `tenound` | `tenound` | = réf. | loveavd → loveavd | love a[n]d | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q46 | ros06 | 12 | R3 | `audevoceje` | `audevaceje` | = autre lecteur | uadonesofo → uadonusofo | u] done so? Fo[r] | `audevaceje` | variante B1 choisie (R2b) : r6 a (=u) → « donu » ; pas un mot → lecture inchangée, mais done PERD L'APPUI de la réf. |
| b | q47 | ros08 | 1 | R4 | `hloucolot` | `hlaucolat` | autre | yteasetel → ytuasetul | [Pl]ease tel | `hloucolat` | r3 a (=u), position non douteuse → « [Pl]uase » : déjà restitué, catégorie inchangée ; r8 a (=u) = variante B1 (désaccord B1/R18 omis dans cle-PRIVEE alt) choisie (R2b) → « tul » : tell PERD L'APPUI (R3) ; r1–r2 confirmés |
| b | q48 | ros08 | 2 | R2 | `turyicmijo` | `turyicmijo` | = réf. | laihrswrfe → laihrswrfe | l [T]ai h[i]s w[i]fe | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q49 | ros05 | 1 | R3 | `daitingyun` | `daitingyim` | = autre lecteur | durlrvbhav → durlrvbhrw | D[a]rl[ing], hav | `daitingyim` | variante B1 choisie (R2b) : r9–r10 i m (=r w) → « hrw » ; pas un mot → lecture inchangée, mais have PERD L'APPUI de la réf. |
| b | q50 | ros06 | 4 | R2 | `harasornol` | `harasornol` | = réf. | yuiuceivet → yuiuceivet | y[o]u [re]ceive t | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q51 | ros05 | 2 | R2 | `ohearosorn` | `ohearosorn` | = réf. | eyouieceiv → eyouieceiv | e you [r]eceiv | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q52 | ros02 | 7 | R3 | `nelodyacgu` | `neladyaegu` | = autre lecteur | votedhusba → votudhuoba | voted husba[nd] | `neladyaegu` | variante B1 choisie (R2b) : r4 a (=u), r8 e (=o) → « votudhuoba » ; pas un mot → lecture inchangée, mais (de)voted et husba[nd] PERDENT L'APPUI de la réf. |
| b | q53 | ros04 | 5 | R2 | `uvyliwo` | `uvyliwo` | = réf. | anhtrme → anhtrme | an[y] t[i]me | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q54 | ros06 | 6 | R2 | `blocuczhea` | `blocuczhea` | = réf. | gtesaskyou → gtesaskyou | [bl]es ask you | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q55 | ros06 | 1 | R2 | `syungzirol` | `syungzirol` | = réf. | chavbkriet → chavbkriet | Cha[ng] K[i] [r]et | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |
| b | q56 | ros06 | 5 | contrôle | `mejeiwoisu` | `mejeiwoisu` | juste | | | | |
| b | q57 | ros04 | 12 | contrôle | `avdoicluvd` | `avdoicluvd` | juste | | | | |
| b | q58 | ros02 | 3 | R2 | `occievhocl` | `occievhocl` | = réf. | essronyest → essronyest | ess[i]on yest | = | forme confirmée (crochets gardés, « confirmée en relecture aveugle 0212 ») |

## 4. Lectures qui changent de statut

**Crochets tombés (R1, mots devenus sûrs)** — 1915 seulement : 17/2 of, again ; 20/2 answer ; 21/2 thanks ; 25/2 off (G3), trouble, and, going ; 3/3 Answer ; 9/3 Joy, going, am, eagerly, call, this, morning ; 10/6 send. Crochets réduits : 26/2 intens[e] ; 9/3 yest[er]day, thank[s] ; 25/2 h[i]m (m lu).

**Deviennent {probables} (R4, écart à une position non douteuse ; transcription gardée, à poser lettre par lettre)** : 25/2 {sacrificed} (d lu « el », 11 signes) ; 10/6 {write} (r omis, 9 signes) ; 11/5/1916 {cable} (a pour o) ; 12/5/1916 {yourself} (v pour o).

**Perdent l'appui de la transcription de référence (R2b + R3 : la variante choisie par Brice ne redonne pas la lecture ; lecture inchangée selon la règle, écart noté)** : 12/3 Korea (r6 a, comme en R17) ; 25/2 throw dans « could throw » (G7, h j comme en R17) ; 11/5/1916 have (G1 i m = B1) ; 4/5/1916 devoted et husba[nd] (G7 = B1) ; 12/5/1916 once (G23 u = B1), done (G12 a = B1) ; 13/5/1916 tell (G1 r8 a = B1). Lettres touchées sans changement de catégorie : 25/2 yu[a]n (le crochet passe sur n avec la nouvelle référence), 12/5 [c]are (forme e), mea[n] (e non appuyé), 13/5 [Pl]ease (e non appuyé), 11/5 know en clair (Brice lit « knoio », référence R18 gardée), 10/5 [I] (i en plus en tête).

q pour p désormais lu à la place de g (=b) : 26/2 [u]pon (G4), esca[p]e (G12), 9/3 su[r]prised (G22), 11/3 Re[p]ly (G4) ; 9/3 ho[p]e (G1). Crochets inchangés (convention).

Remarque rapportée (règle 7, sans effet) : planche b q38 (1/5/1916 G1 `inloncs`, réponse identique à la réf.) : « la premiere lettre est en majuscule donc je ne suis pas sûr ».

## 5. Fichiers versionnés (les sources restent figées)
- `consensus-1915-v2-0212.json` (1915, 27 groupes changés) ; `transcription-r18-v2-0212.json` (mai 1916, 6 groupes changés) ; `lecture-rosamonde-v2-0212.md` (lecture établie après 0212, avec décomptes). Rien publié, aucun mail, aucun push, aucun navigateur.

