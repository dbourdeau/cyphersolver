# Règle — page d'élimination « rosamonde-elim-0112 », 01/12/2026

Écrite et hachée (REGLE-ELIM-0112.sha256) AVANT la construction des images et de la page. Claude Opus 5.5 (sous-agent, fil 🔓).
Décision de Brice (01/12) : faire une page d'élimination des {probables} et une planche aveugle à contrôles sur les signes décisifs de la l. 6.

## Principe
Page **non aveugle** : pour chaque unité {probable} actuelle, on montre le groupe (ou les deux groupes) encadré en contexte + agrandi, et
**on affiche l'attendu** : le caractère et sa fenêtre de 4 lettres (f. 1), ou le mot et l'orthographe chiffrée que la clé demande (anglais).
Réponses : « possible » / « impossible » / « je ne sais pas » + remarque. Export `reponses-rosamonde-elim-0112.json`
{planche, date, reponses{qNN:{choix, remarque}}, remarque_generale} (même mécanisme d'export que les planches).

## Effets (fixés ici)
1. « impossible » → l'unité **redescend** : en [restitué] si un candidat reste par le sens, sinon en ‹irrésolu›.
2. « possible » → l'unité **reste {probable}, jamais promue** (biais de suggestion assumé : l'attendu est affiché).
3. « je ne sais pas » → inchangé.
4. **Pièges** : 3 unités **sûres** présentées avec un attendu **faux mais plausible** (réponse attendue « impossible »). Si un piège reçoit
   « possible », tous les « possible » de la page sont notés **peu informatifs** ; les « impossible » restent valables. Les pièges eux-mêmes
   ne changent rien (unités sûres).
5. Les remarques sont des informations. Clé et table inchangées. Rien sur juin 1917. Rien publié (RESULTAT.md + signal à l'agent de publication).

## Unités posées (24 {probables} + 3 pièges, ordre tiré au sort, graine 20261201)
f. 1 (table laisaosang1915, fenêtres de 4 lettres) : 之 `bixa` (G2 r3–6) · 妹 `poli` (G2 r7–10) · 迫 `juqo` (G4 r3–6) · 秘 `gesa` (G9 r9–G10 r2)
· 兄 `foya` (G13 r9–G14 r2) · 設 `bebu` (G14 r3–6) · 法 `paka` (G14 r7–10) · 同 `joci` (G15 r1–4) · 來 `copu` (G15 r5–8)
· 下 `biko` (G15 r9–G16 r2) · 宋 `rohe` (G16 r3–6) · 電 `puri` (G16 r7–10).
f. 2 (clé réciproque) : G1 « go with the » `bemrlylyo` · G5 « that your » `lyulheai` · G11 « don't like » `devltrzo` · G12 « you asked me »
`heauczodwo` · G14 « I ask him to » `ruczyrwle`.
f. 3 : G3 « for I want » `jeirmuvl` · G4 « you to cable » `healesugto` · G5 « me result of » `woiocatlej`.
9/3/1915 : G10 « (you)rs came in at » `icsuworvul` · G11 « once one for » `evsoevojei` · G14 « (h)ad happened » `udyuqqovod` (q pour p).
7/7/1915 : G1 « lovesick pa(ins) » `tenocrszqu` (q pour p).
Pièges (sûrs, attendu faux) : f. 2 G8 « forming you » `jeiwrvbhea` (lu : forcing) · f. 1 G6 r3–6 汝 `naku` (lu : 求 `nacu`) ·
9/3 G9 « let two of our » `tolmeejeai` (lu : let two of you).
