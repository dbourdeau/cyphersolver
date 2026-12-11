# Gerlach, *Occulta scripta chymica* (Wellcome MS.309), batch N (pp.161-170; p.163 has no cipher): German reading, second pass v1.0 (4 Dec 2026)

Second pass, not the figure of record. Malcolm McBratney's project (Code Breaking), working with Claude (Anthropic). Every step was done by an AI reader; no person has checked the signs, the German or the English.

- **Transcription**: the frozen `blind/p20-178/N/BLIND.tsv` (unchanged, md5 9dc05227...), with one image check applied: all 373 doubt-marked signs and every sign inside a judged slip (the N judge marks each word that is not wholly sense with per-letter `[SEN]` marks: 263 E and 146 N letters, the 2 `#` units among the N; 184 of these 409 signs not doubt-marked; N has no `=?` marks), 557 targets, on the full-size Wellcome images (scans 0164-0173, 3359-3450 x 5250 px, plain GET, `FETCH_LOG.txt`). The reader knew the labels, so the check was not blind. Result: `IMAGE_CHECK_N.tsv` (557 rows), `BLIND_N_pass2.tsv` (448 token edits), frozen before decoding (`FREEZE_pass2_N.txt`, stamp `freeze_pass2/stamps/`).
- **Key**: key_v3.1, unchanged. Its rule R5 (batch N reader only: FE not before an h or k sign = r) is in key_v3.1; it was built on batch N's own pages and never tested on fresh pages. It fires on 157 FE here and carries 126 of the read words (NOTES, Sensitivity). No other rule fires.
- **Shape calls in this hand** (each seen at native resolution beside reference signs of the same pages):
  - the reader's FE? (160 targets) is the EUR body (a stem with two bars, like a euro sign) with a pale ascender loop above: Kohn's r group. 157 kept as FE for R5; the true fe ligature (a tall f joined to e, before C) occurs at 170.01; two were the F-like FL2 (f): 'auf' 162.11, 162.13.
  - u = a closed printed 4 with a straight stem (4U); r = the kite 4 whose lower V ends in a point (4R); l = the open 4 (4L). The reader wrote u as 4R 72 times and as 4L 3 times among the targets.
  - de = an o with a steep tail (SIG) and a separate 7 (SEVEN), written ARW? 15 times; g (ARW) = an o joined by a level bar to a flat-topped 7.
  - k = an o with an arm rising to a peak and turning down (OAR), written ARW? or OL 12 times.
  - p = a 7 with a short bar across the stem (SEVENX), written SEVEN 3 times.
  - n = two posts with one bar (H); s = HB, a tall middle stem through a bar on three legs; m = HASH.
- **Count rule** (strict, by cipher words, first-pass word breaks): a word is read only if the key_v3.1 decode of the second-pass transcription gives it. A word the hand writes in another form, a word on a sign undecided on the image, and a word with a letter the hand left out are holes. 30 words are read on a manual read-as (the pass-2 decode gives the word the line wants where the first pass had `[?]` or no target; listed in `manual_N.json` and NOTES).

Marks: plain word = read; `<word>` = a hole (the hand writes another form, or leaves a letter out; the target is shown, the pass-2 decode is in the hole list); `word?` = a hole on a sign undecided on the image; `[?]` = a hole with no target word. Period spelling kept (u for v, i for j, -gck, uon, single consonants). Clear-script capitals (`{B A M D}`) are not words and are left out of the lines.

**Result: 852 of 893 words read = 95.41%; need ceil(0.95 x 893) = 849; passes, 3 over. Four of the nine cipher pages pass (161, 165, 168, 170).**


## p.161

`161.01` drein leget den golt kalck  
`161.02` schliset die kugel  
`161.03` zu und uerlutiret  
`161.04` sie wol das sie nichts  
`161.05` luft habe und setzet sie  
`161.06` in den ersten grad des  
`161.07` reuerberir ofens wie hernach  
`161.08` wirt beschriben  
`161.09` und gemalet stehen in  
`161.10` dem grad laset es acht  
`161.11` tage stehen die andern  
`161.12` acht tage setzet es in  
`161.13` den andern grad den reuerberir  
`161.14` ofens die driten  
`161.15` acht tage setzet es  
`161.16` in den dritten gradt  
`161.17` und die letzten achtt  
`161.18` tage in den uirten und  
`161.19` letzten grat des reuerberir  
`161.20` ofens und sehet  
`161.21` alle drei tage ein mol  
`161.22` dartzu das der goltt  

Holes: none


## p.162

`162.01` kalck nicht flise sondern  
`162.02` nur on unterlas glue  
`162.03` und letzlich uon solchem  
`162.04` reuerberiren fein  
`162.05` schwartz braun [?]  
`162.06` also ist der golt kalck  
`162.07` bereitet und fertigck  
`162.08` und wird dan das ingresum  
`162.09` genant nemet den kalck  
`162.10` aus dem gfes und hebet  
`162.11` in fleisig auf  
`162.12` den reuerberir ofen muset  
`162.13` ir auf dise weise machen  
`162.14` unten bauet eine rore eines  
`162.15` armes lang eines zigel  
`162.16` hoch und eines dachzigels  
`162.17` hoch breit sol es heise  
`162.18` hinden am ende der roren  
`162.19` <leget> eisen auf die  
`162.20` rore ein eisen <oder> zehen  
`162.21` dardurch [?] asche  
`162.22` fallen mag der rost aber  
`162.23` sol einer <kleinen>  

Holes:
- 162.05 [?]: pass-2 decode *werg*; the image shows the hand writing this form
- 162.19 <leget>: pass-2 decode *lelet*; the image shows the hand writing this form
- 162.20 <oder>: pass-2 decode *oler*; the image shows the hand writing this form
- 162.21 [?]: pass-2 decode *dor*; the image shows the hand writing this form
- 162.23 <kleinen>: pass-2 decode *lleinen*; the image shows the hand writing this form


## p.164

`164.01` <sanen> lang sein auf die  
`164.02` erste rore bauet noch eine  
`164.03` rore die <auch> eines zigels  
`164.04` lenge hoch sei und eines armes  
`164.05` lang [?] und hinten laset  
`164.06` uon der rost eines [?]  
`164.07` [?] ein loch <ofes> dadurch  
`164.08` die flamme uom feur  
`164.09` magck hinauf in die andern  
`164.10` roren steigen und dise tzwen  
`164.11` roren musen allewege  
`164.12` ofen stehen und gleiche  
`164.13` gros sein aus der untersten  
`164.14` nimpt man die asche und  
`164.15` zu der andern rore leget  
`164.16` man das holtz <hinein> nun  
`164.17` machet auf die tzwen roren  
`164.18` noch uir roren alle eines  
`164.19` zigels breit und hoch und an  
`164.20` <iedem> ende der roren machet  
`164.21` einen stopfel und also  
`164.22` das die roren aus einander  
`164.23` gehen <uerschmiret>  

Holes:
- 164.01 <sanen>: pass-2 decode *sanen*; the image shows the hand writing this form
- 164.03 <auch>: pass-2 decode *acch*; the image shows the hand writing this form
- 164.05 [?]: pass-2 decode *gck*; the image shows the hand writing this form
- 164.06 [?]: pass-2 decode *zirgeuhs*; sign undecided on the image, illegible at IIIF ceiling: 164 L06 t25 (a q-like loop at the ruling) not settled; the word is not read in any case
- 164.07 [?]: pass-2 decode *bret*; the image shows the hand writing this form
- 164.07 <ofes>: pass-2 decode *ofen*; the image shows the hand writing this form
- 164.16 <hinein>: pass-2 decode *hineoin*; the image shows the hand writing this form
- 164.20 <iedem>: pass-2 decode *iederm*; the image shows the hand writing this form
- 164.23 <uerschmiret>: pass-2 decode *uerschmiuet*; the image shows the hand writing this form


## p.165

`165.01` es alles mit fleis und oben  
`165.02` an den roren zu oberst machet  
`165.03` ein loch daraus die  
`165.04` flamme gehen magck auf  
`165.05` daselbe loch leget ein  
`165.06` dach zigel domit konnet ir  
`165.07` das feur stercken und dempfen  
`165.08` wie ir wollet und  
`165.09` oben in der ersten rore  
`165.10` ist der erste grad in der  
`165.11` andern der ander grat  
`165.12` und also fort wie es alles  
`165.13` fein gmalet ist die [?]  
`165.14` oder gfese drein ir  
`165.15` das golt [?] wollet  
`165.16` laset einen topfer  
`165.17` machen uon gutter erden  
`165.18` nicht dicke auch nicht  
`165.19` inwendig uerglasuret wie  
`165.20` tzwene flache schuselein  
`165.21` eines mit einem faltz das  
`165.22` es sich fein uber das andere  
`165.23` schuslein schlise  

Holes:
- 165.13 [?]: pass-2 decode *kugl*; strict rule: a letter the hand left out: 'kugl' for 'kugel' (4U on the image)
- 165.15 [?]: pass-2 decode *reurberiren*; strict rule: a letter the hand left out: 'reurberiren' for 'reuerberiren'


## p.166

`166.01` und das unterste schislein  
`166.02` mus auf dreien fuslein stehen  
`166.03` in daselbe leget fein  
`166.04` <drinne> euer golt decket es  
`166.05` zu uerlutiret nur die fuges  
`166.06` domit nur kein staub <hinein>  
`166.07` falle und nemet oben den  
`166.08` ersten stopfel aus der rore  
`166.09` und setzet das gfese uorn an  
`166.10` in die rore machet den stopfel  
`166.11` wider fein <guchte> zu und legt  
`166.12` klein holtz einer gutten spannen  
`166.13` langck <gehauen> unden  
`166.14` in die ander rore auf den rost  
`166.15` zundet es an laset es brennen  
`166.16` so lange ir reuerberiret  
`166.17` dis feur wil on unterlas  
`166.18` tagck und nacht gwartet sein  
`166.19` und muset on <aueoren> <allewege>  
`166.20` holtz <zulegen> daselbe  
`166.21` holttz mus nicht lenger  
`166.22` sein den eine spanne lang  
`166.23` und wie ein kleiner arm  

Holes:
- 166.04 <drinne>: pass-2 decode *drnne*; the image shows the hand writing this form
- 166.06 <hinein>: pass-2 decode *hineinnen*; the image shows the hand writing this form
- 166.11 <guchte>: pass-2 decode *deuchte*; the image shows the hand writing this form
- 166.13 <gehauen>: pass-2 decode *geharen*; the r sign (4R) of 'geharen' was not a target (the judge marked the a), so it was not checked: decode 'geharen'
- 166.19 <aueoren>: pass-2 decode *aueoren*; the image shows the hand writing this form
- 166.19 <allewege>: pass-2 decode *alnewege*; the image shows the hand writing this form
- 166.20 <zulegen>: pass-2 decode *zulegn*; strict rule: a letter the hand left out: 'zulegn' for 'zulegen' (ARW then H on the image)


## p.167

`167.01` dick und alle tage so setzet  
`167.02` das gfes weiter in hinder  
`167.03` in die erste rore und umb den  
`167.04` driten tagck allewege konnet  
`167.05` ir es ein mal besehen  
`167.06` wen acht tage umb seint so  
`167.07` setzet es in die ander rore  
`167.08` wie droben uormeldet ist und  
`167.09` mit dem obersten loch konnet  
`167.10` ir das feur <regieren> und  
`167.11` also habet ir einen kunstreichen  
`167.12` reuerberir ofen darein  
`167.13` konnet ir golt <silber>  
`167.14` antimonium und <schwefel>  
`167.15` und was ir wollet reuerberiren  
`167.17` mercurius lune  
`167.18` nemet kinder harn und esig  
`167.19` uermischet es unter einan  
`167.20` der giset es auf ungeles  
`167.21` <ten> kalck ruret es wol durch?  
`167.22` einander filtriret  

Holes:
- 167.10 <regieren>: pass-2 decode *regiren*; strict rule: a letter the hand left out: 'regiren' for 'regieren' (judge note)
- 167.13 <silber>: pass-2 decode *silbgr*; the image shows the hand writing this form
- 167.14 <schwefel>: pass-2 decode *schwewel*; the image shows the hand writing this form
- 167.21 <ten>: pass-2 decode *ten*; the image shows the hand writing this form
- 167.21 durch?: pass-2 decode *darrch*; sign undecided on the image, illegible at IIIF ceiling: 167 L22 t0, a 4 written over another stroke, not settled; with SIX (a) on the image the word is not 'durch' in any case


## p.168

`168.01` es den nemet <wedaschen> tut  
`168.02` sie in einen kolben und giset  
`168.03` den filtrirten esig  
`168.04` darauf uermachet oben  
`168.05` den kolben fein zu setzet  
`168.06` in auf eine linde werme laset  
`168.07` in ein tagck oder neun  
`168.08` <ne> stehen als den nemet si  
`168.09` <nbern> christallen so in einem  
`168.10` scheidwaser? gmachet  
`168.11` sein und halb so schwer sublimirtes  
`168.12` armoniack salz  
`168.13` als das silber wiget und  
`168.14` giset den esig uon der weidaschen  
`168.15` auf die silbern christallen  
`168.16` uermachet den  
`168.17` kolben feste setzet in neun  
`168.18` zehen tage auf eine warm asschen  
`168.19` den machet das glas  
`168.20` auf giset es in einen beschlagenen  
`168.21` kolben einen  
`168.22` helm darauf setzet den  

Holes:
- 168.01 <wedaschen>: pass-2 decode *wedaschen*; strict rule: a letter the hand left out: 'wedaschen' for 'weidaschen' (168.14)
- 168.08 <ne>: pass-2 decode *ne*; the image shows the hand writing this form
- 168.09 <nbern>: pass-2 decode *lbern*; the image shows the hand writing this form
- 168.10 scheidwaser?: pass-2 decode *schegwaser*; sign undecided on the image, illegible at IIIF ceiling: 168 L10 t8, ARW or SIG SEVEN not settled; the i of 'scheid' is not written in any case


## p.169

`169.01` kolben in sandt eine furlag  
`169.02` daran so bekommet ir in  
`169.03` der sublimation euer quecksilber  
`169.04` uon silber distilliret  
`169.05` erstlich? mit lindem  
`169.06` feur den esig daruon und  
`169.07` darnach mit grosem feur so  
`169.08` kommet das quecksilber <secarf>  
`169.09` dafur <dancket> got dem  
`169.10` almechtigen  
`169.11` spiritus  
`169.12` uitrioli  
`169.13` uitril das ist kupfer  
`169.14` waser der mit rothen und  
`169.15` gelben strichen umbgeben  
`169.16` ist oder etlichs teils  
`169.17` uberzogen und der zu der  
`169.18` weise an der luft gehet  
`169.19` deselben rohen uitrils  
`169.20` nemet souil ir wollet so  
`169.21` rohe nicht <calciniret>  
`169.22` tut den in ein [?]  

Holes:
- 169.05 erstlich?: pass-2 decode *erstlbch*; sign undecided on the image, illegible at IIIF ceiling: 169 L05 t12, an oval with a heavy blot (THE b or DOT i); DOT would give 'erstlich'
- 169.08 <secarf>: pass-2 decode *serarf*; the image shows the hand writing this form
- 169.09 <dancket>: pass-2 decode *dancget*; the image shows the hand writing this form
- 169.21 <calciniret>: pass-2 decode *ralciniret*; key rule: R5 reads the FE of 'calciniret' (an FE not before an h or k sign, not doubt-marked and not a target) as r: 'ralciniret'; first pass read it
- 169.22 [?]: pass-2 decode *walgnbrcgisch*; the image shows the hand writing this form


## p.170

`170.01` gfes das mit guttem  
`170.02` lem [?] ist und  
`170.03` das gfes mit dem uitrill  
`170.04` in den uitril ofen wie er in  
`170.05` grosen buch beschriben  
`170.06` wirt leget uorn an den schabel  
`170.07` einen gar grosen recipienten  
`170.08` daran und die fugen  
`170.09` wol <uermachet> <distilliret>  
`170.10` erstlich mit lindem feur  
`170.11` so lange bis ir sehet das  
`170.12` sich in der furlage anschlegt  
`170.13` und das es tropfen  
`170.14` weis in die furlage fallen  
`170.15` wil so nemet die furlage  
`170.16` behende abe machet sie <ogn>  
`170.17` fein feste zu und setzet einen  
`170.18` andern recipienten an den  
`170.19` schnabel des gfeses und  
`170.20` distilliret weiter und  
`170.21` schmecket ofte wen ir nun  
`170.22` an den tropfen schmecket  
`170.23` das gar saur kommet so  

Holes:
- 170.02 [?]: pass-2 decode *ub#r#ogen*; sign undecided on the image, illegible at IIIF ceiling: 170 L02 t9 (small z-shaped sign) and t11 (e-shaped loop with a tail) not settled; SEVEN and EPS would give 'uberzogen'
- 170.09 <uermachet>: pass-2 decode *uemachet*; strict rule: a letter the hand left out: 'uemachet' for 'uermachet'
- 170.09 <distilliret>: pass-2 decode *distillaret*; the image shows the hand writing this form
- 170.16 <ogn>: pass-2 decode *ogn*; the image shows the hand writing this form

