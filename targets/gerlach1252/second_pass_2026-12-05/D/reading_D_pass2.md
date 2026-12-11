# Gerlach, *Occulta scripta chymica* (Wellcome MS.309), batch D (pp.20-29): German reading, second pass v1.0 (4 Dec 2026)

Second pass, not the figure of record. Malcolm McBratney's project (Code Breaking), working with Claude (Anthropic). Every step was done by an AI reader; no person has checked the signs, the German or the English.

- **Transcription**: the frozen `blind/p20-178/D/BLIND.tsv` (unchanged, md5 ce5a8847...), with one image check applied: all 89 doubt-marked signs, the 22 `=?` marks, every sign inside a judged slip (145 judged E/N letters; 59 of their signs not doubt-marked), the 3 `#` end marks and the one blotted sign, on the full-size Wellcome images (scans 0023-0032, 3099-3232 x 5250 px, plain GET, `FETCH_LOG.txt`). The reader knew the labels, so the check was not blind. Result: `IMAGE_CHECK_D.tsv` (174 rows), `BLIND_D_pass2.tsv` (141 token edits), frozen before decoding (`FREEZE_pass2_D.txt`, stamp `freeze_pass2/stamps/`).
- **Key**: key_v3.1, unchanged. Its rule R1 (QQ not before u = w) fires only on the two QQ? signs left undecided (28 L14, 29 L21); every other QQ? was the barred rhombus (RH, w) on the image. Otherwise the decode equals key_v2. Batch D supplied R1's build evidence (pages other than p.21); p.21 was one of the ten pages of the key_v3 test draw.
- **Shape calls in this hand** (each seen at native resolution, side by side on the same pages):
  - z = a stem with a crossbar that carries a small triangle on its left (Kohn's z, as batch L's ZH); the reader wrote it DQ (36 times) or VQ (2); the d (DQ) has a loop and no crossbar; the q (VQ, 'quartir' 20.03, 'quintum' 25.08) is a triangle centred on the stem.
  - w = the barred rhombus (59 QQ? signs, the reader's own alternative QQ/RH) or a plain 3 ('weiten' 20.15, with a barred rhombus written above it).
  - u = a closed printed 4 with a blunt foot ('dunne' 20.07, 'thue' 20.09, 'mercurium' 24.18; the reader never wrote 4U unprompted); l = an open 4 ('golt' 20.02, 'christallen' 21.05); r = a kite 4 closed to a point ('mercurium' 26.16, 'mercurius' 28.03).
  - n = two posts with one bar (H), written HASH ('dunne', 'einem' 20.08, 'winnen' 28.17); 'zusamen' (24.24, first pass no sense 'dunamen'); 'solches' (22.05, first pass 'solles': CC PLUS, not OL).
  - `=?` = a tick or dot at or just past the frame rule, the run-on mark (20 times); twice it is a stop after a finished word (21.20, 22.20). The 3 `#` are closing flourishes (hook over dots).
  - The hand itself leaves out letters ('allerhochsen', 'hinderselige', 'seiget', 'nichs', 'heunder', 'uiuiciret', 'hasu', 'durc', 'heaus', 'hindersellige', 'subile'), adds them ('uenedischnem', 'due', 'gradb', 'gradas') or writes others ('dal', 'uorrumpiren', 'nwturliche'); those words stay holes.
- **Words**: the first-pass word breaks of `blind/p20-178/D/reading.md` are kept (994 words); one first-pass `[?]` word (22.20) is a stop on the image and is not counted, so 993. Strict rule: a word is read only if the decode gives it; a word the hand writes in another form, a word standing on an undecided sign, and a word with a letter the hand left out are holes. Need = ceil(0.95 x words).

## Count (second pass v1.0)

| Page | Words | First pass: marked / read | Second pass: holes / read | Need | Passes |
|---|---|---|---|---|---|
| p.20 | 110 | 17 / 110-17 = 93 (84.5%) | 1 / 110-1 = 109 (99.1%) | 105 | yes |
| p.21 | 101 | 14 / 101-14 = 87 (86.1%) | 1 / 101-1 = 100 (99.0%) | 96 | yes |
| p.22 | 93 (94) | 12 / 94-12 = 82 (87.2%) | 2 / 93-2 = 91 (97.8%) | 89 | yes |
| p.23 | 105 | 8 / 105-8 = 97 (92.4%) | 1 / 105-1 = 104 (99.0%) | 100 | yes |
| p.24 | 100 | 13 / 100-13 = 87 (87.0%) | 3 / 100-3 = 97 (97.0%) | 95 | yes |
| p.25 | 96 | 19 / 96-19 = 77 (80.2%) | 5 / 96-5 = 91 (94.8%) | 92 | no, 1 short |
| p.26 | 77 | 15 / 77-15 = 62 (80.5%) | 1 / 77-1 = 76 (98.7%) | 74 | yes |
| p.27 | 105 | 11 / 105-11 = 94 (89.5%) | 3 / 105-3 = 102 (97.1%) | 100 | yes |
| p.28 | 101 | 25 / 101-25 = 76 (75.2%) | 3 / 101-3 = 98 (97.0%) | 96 | yes |
| p.29 | 105 | 13 / 105-13 = 92 (87.6%) | 2 / 105-2 = 103 (98.1%) | 100 | yes |
| **All** | **993 (994)** | **147 / 994-147 = 847 (85.21%)** | **22 / 993-22 = 971 (97.78%)** | **944** | **yes, 27 over** |

Marks below: plain word = read; `<word>` = hole, the hand writes another form (the sense is supplied, not read); `word?` = hole, stands on a sign undecided on the image; `[?]` = hole, no sense. Each page lists its holes. Line numbers are page.line of the decode; a word broken over a line end is given in full on the line where it starts.

## p.20

`20.01` zum uirten so nim fein  
`20.02` golt das durch den anthimonium  
`20.03` oder quartir zum  
`20.04` <allerhochsten> gereiniget  
`20.05` ist granalir es in einem  
`20.06` saubern geschir oder  
`20.07` schlage es dunne auf einem  
`20.08` reinen ampos als den  
`20.09` thue es in einen reinen  
`20.10` soluir kolben und geus das  
`20.11` obgemelte aqua regis  
`20.12` darauf und las soluiren  
`20.13` und wan es das golt gar auf  
`20.14` soluiret hot so thu  
`20.15` die solution in einen weiten  
`20.16` kolben der nicht hoch  
`20.17` sei mache ein helm darauf  
`20.18` setze es in ein balneum  
`20.19` und zeuch die aquositet  
`20.20` daruon bis auf die olitet  
`20.21` als den so setze die  
`20.22` olitet in ein keller oder  
`20.23` sonsten an eine kule  
`20.24` feuchte stadt so werden  
`20.25` dir schone gelbe durchsichtige  

Holes:
- 20.04 <allerhochsten>: first pass decoded *allerhochsen*; the image shows the hand writing this form


## p.21

`21.01` christallen  
`21.02` schisen das las als dan  
`21.03` also acht tage stehen als  
`21.04` den nach diesen acht tagen  
`21.05` so nim diese christallen  
`21.06` und setze sie in eine aschen  
`21.07` und treibe die spiritus  
`21.08` so hart du kanst in  
`21.09` acht stunden daruon under  
`21.10` den helm die spiritus in  
`21.11` die abgezogne flegma oder  
`21.12` in das neue aqua regis so  
`21.13` wirt das hinderstellige  
`21.14` gar schwartz braun auf  
`21.15` dis <hinderstellige> geus  
`21.16` wieder souiel neu aqua  
`21.17` regis wie mit ersten und  
`21.18` las es sich wider soluieren  
`21.19` auf einer werme und  
`21.20` wen es gar soluiret ist  
`21.21` so zeuch wieder die aquositet  
`21.22` daruon bis auf die  
`21.23` olitet las gleicher  
`21.24` gestalt christallen  

Holes:
- 21.15 <hinderstellige>: first pass decoded *hinderselige*; the image shows the hand writing this form


## p.22

`22.01` schisen und darnach acht  
`22.02` tage stehen und darnach  
`22.03` die spiritus in der  
`22.04` der aschen daruon getriben  
`22.05` und solches aufgiesen  
`22.06` christallen machen  
`22.07` und wider abzihen mus  
`22.08` drei mal geschehen als  
`22.09` dan zum uirten mal wen  
`22.10` die christallen fein  
`22.11` durchsichtigck und gros  
`22.12` geschosen seindt  
`22.13` soltu gemelte christallen  
`22.14` tun in eine uiola die uon  
`22.15` gutem <uenedischem> glase  
`22.16` gemachet sei und nich  
`22.17` zu klein ist thun <das> du  
`22.18` so thue den obgemelten  
`22.19` armoniack saltz der durch  
`22.20` das sal gemme ist  
`22.21` sublimiret worden halb  
`22.22` so schwer als das golt  
`22.23` ist das in den christallen  
`22.24` liget als dan geus  

Holes:
- 22.15 <uenedischem>: first pass decoded *uenedischnem*; the image shows the hand writing this form
- 22.17 <das>: first pass decoded *dal*; the image shows the hand writing this form


## p.23

`23.01` den spiritum uini auf  
`23.02` die christallen des goldes  
`23.03` und auf das sal armoniack  
`23.04` das der spiritus uini  
`23.05` ein tzwer quer finger  
`23.06` uber die materi gehet  
`23.07` als dan schleus die uiola  
`23.08` zu mit dem sigillo hermetis  
`23.09` und setze sie in ein  
`23.10` balneum roris oder beser  
`23.11` in pferde mist las also  
`23.12` putrificiren uirtzigck  
`23.13` tage als den thue es heraus  
`23.14` und geus es in einen  
`23.15` beschlagen kolben [?] mache  
`23.16` ein helm darauf und  
`23.17` setze es in ein capelen  
`23.18` mit sant fange mit linder  
`23.19` werme an und distirlir  
`23.20` die aquositet fein  
`23.21` langcksam daruon als den  
`23.22` stercke das feur uon grat  
`23.23` zu grat so fehet der  
`23.24` mercurius solis ahn und  

Holes:
- 23.15 [?]: first pass decoded *uol*; the image shows the hand writing this form


## p.24

`24.01` <steiget> lebendigck uon  
`24.02` seinem corpore auf und  
`24.03` was nicht lebendigck  
`24.04` ist das leget sich an den  
`24.05` kolben an wie ein ascherfarbe  
`24.06` feisten wen  
`24.07` du nue sihest das sich <nichts>  
`24.08` mehr sublimiret  
`24.09` und der kolben unden fein  
`24.10` licht wirt so las das feur  
`24.11` ausgehen und las das  
`24.12` glas uon im erkalten  
`24.13` und wen es kalt ist so hebe  
`24.14` es fein gemach <herunder>  
`24.15` als den nim eine reine  
`24.16` feder uon einem gans  
`24.17` flugel und kere den lebendigen  
`24.18` mercurium solis  
`24.19` in eine reine glas  
`24.20` schalen und was die feisten  
`24.21` belanget die wasche  
`24.22` mit einem gutten  
`24.23` wein esigck auch fein  
`24.24` zusamen in ein besonder  

Holes:
- 24.01 <steiget>: first pass decoded *seiget*; the image shows the hand writing this form
- 24.07 <nichts>: first pass decoded *n#ichs*; the image shows the hand writing this form
- 24.14 <herunder>: first pass decoded *heunder*; the image shows the hand writing this form


## p.25

`25.01` glas schalen und setze es  
`25.02` uber nacht auf eine linde  
`25.03` werme so <uiuificiret>  
`25.04` er sich alles was zum corpus  
`25.05` gehoret also <hastu>  
`25.06` das corpus solis zum ersten  
`25.07` mal <durch> die spagirei  
`25.08` gebrochen und sein quintum  
`25.09` ese zum ersten <heraus>  
`25.10` gebracht.  
`25.11` merck auch das du uon dem  
`25.12` golde so du ein gesatzet  
`25.13` hast zu <corrumpiren>  
`25.14` nicht mer als den  
`25.15` uirtentheil der zu mercurio  
`25.16` wirdt sublimirest  
`25.17` merck auch das du  
`25.18` nicht mer dan drei teil  
`25.19` zu mercurio machen kanst  
`25.20` und der uirteteil bleibet  
`25.21` ein schon weis klar  
`25.22` corpus dem dan kein  
`25.23` fein silber gleich sihet  
`25.24` auch greifet es  

Holes:
- 25.03 <uiuificiret>: first pass decoded *uiuiciret*; the image shows the hand writing this form
- 25.05 <hastu>: first pass decoded *hasu*; the image shows the hand writing this form
- 25.07 <durch>: first pass decoded *durc*; the image shows the hand writing this form
- 25.09 <heraus>: first pass decoded *heaus*; the image shows the hand writing this form
- 25.13 <corrumpiren>: first pass decoded *uorrumpiren*; the image shows the hand writing this form


## p.26

`26.01` kein aqua fort an sondern  
`26.02` ein aqua regis soluiret  
`26.03` es  
`26.04` weiter das <hinderstellige>  
`26.05` und golt so nun bei den  
`26.06` salibus ist bliben mustu  
`26.07` durch warm gemein  
`26.08` waser heraus soluiren  
`26.09` und widerumb im aqua regis  
`26.10` soluiren und zu christallen  
`26.11` machen wie im  
`26.12` anfangck bis du das obgemelte  
`26.13` weise und helle corpus  
`26.14` uberkommest als  
`26.15` dan so giebt es keinen  
`26.16` mercurium mehr  
`26.17` wortzu nun dieser  
`26.18` mercurius  
`26.19` solis erstlich  
`26.20` dinstlich.  
`26.21` ist  
`26.22` erstlich so nim obgemelten  
`26.23` mercurium solis  
`26.24` und treuge in auf  

Holes:
- 26.04 <hinderstellige>: first pass decoded *hindersellige*; the image shows the hand writing this form


## p.27

`27.01` einer warmen aschen das  
`27.02` er fein dorre und treuge  
`27.03` wirt als dan drucke in fein  
`27.04` sauber durch ein semisch  
`27.05` leder ein mal oder uiere  
`27.06` als dan thue in also  
`27.07` sauber in ein rundes  
`27.08` dickes gleselein  
`27.09` und merck das drei teil  
`27.10` am glase muesen ledig  
`27.11` sein domit der mercurius  
`27.12` solis sein spheram recht  
`27.13` durch laufen kan und sein  
`27.14` <naturliche> wirckung  
`27.15` uolbringen solches gemeltes  
`27.16` glas mit dem <mercurio>  
`27.17` solis schlise zu  
`27.18` cum sigillo hermetis  
`27.19` als dan setze es in ein  
`27.20` aschen und fange an mit  
`27.21` linder werme bies <du> sihest  
`27.22` was es fur ein grat  
`27.23` bedarf das der mercurius  
`27.24` solis steiget und mit  
`27.25` welchem gradt er steiget  

Holes:
- 27.14 <naturliche>: first pass decoded *nqturliche*; the image shows the hand writing this form
- 27.16 <mercurio>: first pass decoded *merculio*; sign undecided on the image: 4L? (small +-like 4 with a faint diagonal: neither clearly l nor r)
- 27.21 <du>: first pass decoded *due*; the image shows the hand writing this form


## p.28

`28.01` mit mit dem grat halte  
`28.02` es und wen es nun steiget  
`28.03` und sich gemelter mercurius  
`28.04` anleget oben  
`28.05` an die runde des glesleins  
`28.06` wie kleine <subtile> perlein  
`28.07` so wende das gleslein  
`28.08` in der warmen aschen  
`28.09` fein umb damit  
`28.10` was sich sublimiret hot  
`28.11` widerumb unden kommet und  
`28.12` wen nun solch umbwenden  
`28.13` etzlich mal geschicht  
`28.14` so wirt? gemelter mercurius  
`28.15` solis anfangen und  
`28.16` ein tunckel heutlein gewinnen  
`28.17` und aus solchem  
`28.18` heutlein wirt es sich  
`28.19` uon tage zu tage meren  
`28.20` und zu einem schonen rothen  
`28.21` puluer werden als dan  
`28.22` so hore nicht auf mit diesem  
`28.23` gleichen <grad> deines  
`28.24` feures bis es sich  
`28.25` alles zu einem schonen  

Holes:
- 28.06 <subtile>: first pass decoded *subile*; the image shows the hand writing this form
- 28.14 wirt?: first pass decoded *qirt*; sign undecided on the image: QQ? undecided on the image (upright box, a brown stain over its upper left: a or w); R1 of key_v3.1 gives w, but the sign is not settled
- 28.23 <grad>: first pass decoded *gradb*; the image shows the hand writing this form


## p.29

`29.01` rothen puluer wie ein schoner  
`29.02` scharlach precipitiret  
`29.03` hot wen nun solches  
`29.04` alles wie gemeldet zu einem  
`29.05` schonen rothen puluer worden  
`29.06` so nim des gleslein  
`29.07` heraus und die aschen aus  
`29.08` der capellen thue heraus  
`29.09` und thue ein kleinen geleichen  
`29.10` gerederten sandt  
`29.11` in die capellen setze das  
`29.12` glas mit dem precipitat  
`29.13` in den sandt und las feur  
`29.14` mit dem ersten gradt acht  
`29.15` tage gehen als dan uber  
`29.16` acht tage den andern und  
`29.17` also fort bis du die  
`29.18` uier <grad> des feures  
`29.19` obgemelten precipitat  
`29.20` solis gar mit geteilet  
`29.21` <hat> wen nun solches geschehen  
`29.22` so figiret sich  
`29.23` dieser rother precipitat  
`29.24` zu einem rothen braunen  
`29.25` puluer wen er nun also  

Holes:
- 29.18 <grad>: first pass decoded *gradas*; the image shows the hand writing this form
- 29.21 <hat>: first pass decoded *hq_t*; sign undecided on the image: QQ? (slanted box with no clear bar: a or w)

