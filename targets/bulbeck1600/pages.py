"""Line-by-line source of the eight pages: clear text as written, cipher words in {braces}.

{word}                 cipher word; its signs are the key's sign for each letter (w = ꝏ, two u-circles on one bar)
{word|signs}           cipher word whose signs are given as written (spelling or sign shape differs)
{word|signs|reading}   the same, with the reading as printed in reading.md ([..] hole, [?x] guess, x[y] supplied)
Clear text is copied as far as it was read; … marks clear text not copied. ☉ is a planet sign in the text.
"""
DOCS = [
 ('f105r', 'Kassel UB 4° Ms. chem. 60[8,1, f. 105r (ORKA 1549361605629, image 209)', [
  ('1', 'Aqua cinamomi … nim {pf?|ρʃ|[..]} auf linder wärme stehen …'),
  ('2', 'Oleum croci … geuß von dem allerreinsten {spiritu} {vini}, {putrificirs} auf ein {monat}, {in} {fimo} {equino},'),
  ('3', '… Thue in ihn {den} {helm}, Und geuß {s|8:|s:} {v|θ:|v:} in dem {t|⊏:|t:} distilirs …'),
 ]),
 ('f114r', 'Kassel UB 4° Ms. chem. 60[8,1, f. 114r (ORKA 1549361605629, image 227)', [
  ('1', 'Ein Gutten gerechten Warhafftigen Balsam zu machen … zu einem Volkommenen elixir gemacht werden, als aus {mirren}, {safran}, Und {aloepatico}.'),
  ('2', 'Und vonn {zimetrinden}, außerhalb … aus seinem anfang.'),
  ('3', 'R. {mirre}, {aloepatico}. {croci}, {cinamomi}. Ana j. quart. Thue es in ein {pellican}, in {arena}, Las … zwen monat.'),
 ]),
 ('f114v', 'Kassel UB 4° Ms. chem. 60[8,1, f. 114v (ORKA 1549361605629, image 228)', [
  ('1', 'Primum ens de Mineralibus. Das mineral Auri od Antimonij klein greiben, j lb. {salis} {circulati} iiij lb. welches sublimato'),
  ('2', '{salormoniack} ist, mische zusammen und'),
  ('3', 'Las also {diegeriren} in {fimo}. {equino}'),
  ('4', 'auf ein monat, so wirt ein {wasser} darauß, das …'),
  ('6', 'Separir purum ab Impuro. Dan nim R. purum, und {coaguliers}, {in} {lapidem}, dem selben'),
  ('7', '{soluir} mit {vino} {rectificato}. Darnach'),
  ('8', 'scheidt im widerumb … darvon, Und las {solviren}'),
  ('9', 'Super {marmor}, so wirst ein {liquor} darauß, In dem alle Zeichen geschehen …'),
  ('10', 'Primum ens Gemmarum, R. Smaragd klein greiben ʒ 1 calcinirt {in} {sale}'),
  ('11', '{soluto}, als lang bis es sich weisset. Und darnach'),
  ('12', '{soluirt}, setz in ein viol, versigilliert mit Sigillo hermetis, setz in das … Δ, mit {blossen} {glas}, thue …'),
  ('13', 'materia in den {hohe}. (struck by the writer:) {schdben|8ɛ⊙⟜†ɔ7} {schweben},'),
  ('14', '{und} {nicht} {den} {boden} brennen, also lang bis …'),
 ]),
 ('f115r', 'Kassel UB 4° Ms. chem. 60[8,1, f. 115r (ORKA 1549361605629, image 229), "Primum ens ex herbis"', [
  ('L1', 'R. Chelidonie od. melissa, {zerstos}. {zu}, {einem}'),
  ('L2', '{mus}, thue es in ein glas, {versigillire}. {es},'),
  ('L3', '{mit}, {sigillo} {hermetis}, setz in {rosmist}. {zu},'),
  ('L4', '{diegeriren}, {auf}, {ein}, {monat} {darnach} {mer}'),
  ('L5', '{arreng?|ħ99ɔ4♁|[..]}, {auch}, {ein} {monat}, {diegerirt}, {scheidt}'),
  ('L6', '{das}, {rein}, {vom} {unreinen}, {leg}. {das}. {rein}. {in}'),
  ('L7', '{ein} {glas} {mit}, {sale} {solluto}, {mach} {es} (one sign struck) {zu}'),
  ('L8', '{und}. {las}. {an} {der}. {sonnen}. {stehen}. {ein}. {monat}'),
  ('L9', '{so}. {finstu}, {am}. {boden} {ein} {liquor} {dm|⟜♀|[?dem]}, {spis|8ρƨ8|[..]}'),
  ('L10', '{suai|8θɥƨ|[..]}, {und} {das}, {saltz}, {darauf}, {schwben|8ɛ⊙ꝏ†ɔ7|schw[e]ben}'),
  ('L11', '{das}, {scheidt}. {von}, {einander}, So hastu …'),
 ]),
 ('f115v', 'Kassel UB 4° Ms. chem. 60[8,1, f. 115v (ORKA 1549361605629, image 230)', [
  ('1', 'De arcano primae materiae. Primam materiam In ein flasco, {las}, {digerir}en {in}'),
  ('2', '{digestione}, {resolute} auf ein monat, zu welcher …'),
  ('3', '… darnach setz die {addizion}. {monarchie}. {in} {equali}'),
  ('4', '{pondere}, las also diegeriren, In {einem} {auf}, {den}'),
  ('5', '{anderen} {monat}, nach disem nim die materiam distillir auß dem Vass herüber …'),
  ('6', 'Von dem Arcano Lapidis philosophorum. R. Im namen des herren iij, Und separier darvon, {purum}'),
  ('7', '{ab}, {impuro|ƨ♀ρθ9϶}, Denselbigen nach las. {reverberire}'),
  ('8', '{usque} {in} {albedinem}, {die}. {sublimier} dann'),
  ('9', '{salmiac}, so lang biß. {resolvirt} wirt,'),
  ('10', 'das {coagulir} und {resolvirs} wider, Darnach setz'),
  ('11', 'in ein {pellican}. Las {diegeriren} auf ein {monat|♀϶7ħ|mona[t]}'),
  ('12', 'das {coaguliers} in ein {corpus}, das brant nimmermer'),
 ]),
 ('f191r', 'Kassel UB 4° Ms. chem. 60[8,1, f. 191r (ORKA 1549361605629, image 381), "Vitriol Öl zu machen"', [
  ('1', 'Nim C: {vitriol}, geuß so darüber so viel'),
  ('2', '{gebrandten} {wein}, Vitriol, bis es …'),
  ('3', '… Darnach zeuch dz Oel von dem {gebranden} {wein}, Durch AB: Unnd distilier Das Oel noch ein mal …'),
  ('4', '… dz Oel {an} {die} {sonnen|8϶7̄ɔ7}, Voll zusammen vermacht …'),
 ]),
 ('f117r', 'Kassel UB 4° Ms. chem. 60[8,2, f. 117r (ORKA 1548932034848, image 233)', [
  ('1', 'Mj: Darauff geuß das {leimen} {wasser}. Welches'),
  ('2', 'Vor {aufgang} ☉ {der} {sonnen} {geschopfet|♁ɔ8ɛ⊙϶ρʃɔ⊏|geschöpfet} werden, Unnd sich …'),
  ('2a', '(above line 3, replacing the blotted words) {nicht} {gegen}'),
  ('3', 'Das ist (blotted out) {dem} {stram}. Sondern darvon. Und …'),
  ('4', 'Der {leimen} {l|ɋ:|[..]} Aber auch das angemachte Wasser, unnd'),
  ('4a', '(above line 5, replacing the struck words) {ihn} {dem?|⟜ɔ♀ɔ7|[..]}'),
  ('5', '(struck out, overwritten with loops) {zunemenden} {mon}. gesamlet werden. 3 Tage'),
  ('5a', '(above line 6, replacing the struck words) {zuvorn}. {oder}'),
  ('6', '(struck out, overwritten with loops) {voll} {geworden}. Vor {aufgang} ☉ {der}'),
  ('7', '{sonnen}. Und laß es verschloßen sieden. 3. Stunde. Dann …'),
 ]),
 ('f118r', 'Kassel UB 4° Ms. chem. 60[8,2, f. 118r (ORKA 1548932034848, image 235)', [
  ('1', '… Oder {drei} {tage}'),
  ('2', '{nach} {dem}'),
  ('3', '{vollen}'),
  ('4', '{mon} {gebrauchen} (the last five signs, -uchen, stand at the end of the main-text line)'),
  ('5', '… 3 {tage} {vor}'),
  ('6', '{dem} {neuen}'),
  ('7', '{monde}'),
 ]),
]
