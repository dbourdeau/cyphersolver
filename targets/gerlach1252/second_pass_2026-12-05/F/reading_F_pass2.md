# Gerlach, *Occulta scripta chymica* (Wellcome MS.309), batch F (pp.40-49): German reading, second pass v1.0 (4 Dec 2026)

Second pass, not the figure of record. Malcolm McBratney's project, working with Claude (Anthropic). Every step was done by an AI reader; no person has checked the signs, the German or the English.

- **Transcription**: the frozen `blind/p20-178/F/BLIND.tsv`, with one image check applied (`IMAGE_CHECK_F.tsv`, 549 rows: all 145 doubt-marked signs and all 495 signs inside judged slips, 99 of them both, = 541 targets, plus 8 signs changed outside the target list; and `IMAGE_CHECK_F_unknown.tsv`, the 4 judged-N units with no lettered token, checked before the freeze). The reader knew the labels, so the check is not blind. The result is `BLIND_F_pass2.tsv`, frozen and stamped before any decode (`FREEZE_pass2_F.txt`, `stamp_F2_pass2/`). Images: full-size Wellcome IIIF scans 0043-0052 (3138-3296 x 5250 px, the native size and the ceiling of the public service).
- **Key**: key_v3.1, unchanged. Two of its rules fire on batch F: R3 (every 4R of the F reader = u) and R4 (every MM of the F reader = s).
- **Words**: the first-pass word breaks of `blind/p20-178/F/reading.md` are kept (a word broken at a line end is printed once, on the line where it begins; '⟨zu entdecken⟩' and '⟨zu verendern⟩' are one cipher word each). Need = ceil(0.95 x words).
- **Marks**: plain word = read (period spelling kept: u for v, ck and gck, dt, single and double consonants). `<word>` = hole: the decode gives another form, or the hand leaves out a letter (strict rule); the sense is supplied. `[?]` = hole: no sense found, or a sign undecided on the image. Clear-script text is not counted.
- **Strict rule** (README, 19 Nov 2026; batch L's main figure since 4 Dec 2026): a letter supplied inside a word makes the word a hole. Four words are holes for this alone (unnatu=lichen, doc, qualificr=ter, tintura).
- p.43 and p.47 were 2 of the 10 pages of the key_v3 fresh-page test draw (`test/TEST_PAGES.tsv`; 41 of the test's 56 fixes were on these two pages). That test used the first-pass rows and judges; this second pass re-reads both pages on the images and does not change the test or its figures.

## Count (second pass v1.0, strict)

| Page | Words | First pass: marked / read | Second pass: holes / read | Need | Passes |
|---|---|---|---|---|---|
| p.40 | 101 | 39 / 101 - 39 = 62 (61.4%) | 5 / 101 - 5 = 96 (95.0%) | 96 | yes |
| p.41 | 105 | 51 / 105 - 51 = 54 (51.4%) | 4 / 105 - 4 = 101 (96.2%) | 100 | yes |
| p.42 | 97 | 42 / 97 - 42 = 55 (56.7%) | 3 / 97 - 3 = 94 (96.9%) | 93 | yes |
| p.43 | 100 | 40 / 100 - 40 = 60 (60.0%) | 2 / 100 - 2 = 98 (98.0%) | 95 | yes |
| p.44 | 82 | 34 / 82 - 34 = 48 (58.5%) | 5 / 82 - 5 = 77 (93.9%) | 78 | no, 1 short |
| p.45 | 99 | 44 / 99 - 44 = 55 (55.6%) | 3 / 99 - 3 = 96 (97.0%) | 95 | yes |
| p.46 | 86 | 42 / 86 - 42 = 44 (51.2%) | 4 / 86 - 4 = 82 (95.3%) | 82 | yes |
| p.47 | 28 | 8 / 28 - 8 = 20 (71.4%) | 0 / 28 - 0 = 28 (100.0%) | 27 | yes |
| p.48 | 88 | 40 / 88 - 40 = 48 (54.5%) | 5 / 88 - 5 = 83 (94.3%) | 84 | no, 1 short |
| p.49 | 44 | 19 / 44 - 19 = 25 (56.8%) | 3 / 44 - 3 = 41 (93.2%) | 42 | no, 1 short |
| All | 830 | 359 / 830 - 359 = 471 (56.75%) | 34 / 830 - 34 = 796 (95.90%) | 789 | **yes, 7 over** |

Words 101 + 105 + 97 + 100 + 82 + 99 + 86 + 28 + 88 + 44 = 830. Holes 5 + 4 + 3 + 2 + 5 + 3 + 4 + 0 + 5 + 3 = 34. Read 830 - 34 = 796. 796 / 830 = 0.95904 = 95.90%. Need ceil(0.95 x 830) = ceil(788.5) = 789; 796 - 789 = 7 over. The batch passes. First pass on its own marks (every corrected, [?] and kept-as-decoded word): 39 + 51 + 42 + 40 + 34 + 44 + 42 + 8 + 40 + 19 = 359 marked; 830 - 359 = 471 = 56.75%.

## Reading

## p.40

`40.01` dieweill ich mir furgenomen  
`40.02` {Practicam}{clear} habe die de lapide bne  
`40.03` dicto philosophorum sovil  
`40.04` sichs leiden will und <verantwort>  
`40.05` werden magck zubeschreiben  
`40.06` und zu entdecken domit  
`40.07` ire <parabolen> und figurliche  
`40.08` wort mogen verstanden  
`40.09` werden wirt im ein ieder zur  
`40.10` warnunge befolen sein lasen  
`40.11` das er irre weg <vermeide> bei  
`40.12` dem grunde der warheit bleibe  
`40.13` und more philosophico in  
`40.14` der kunnst handele  
`40.15` es haben aber alle ware philosophi  
`40.16` nur einen weg zue  
`40.17` dem gewunschten ende der  
`40.18` edlen und teuren kunst zukommen  
`40.19` beschriben demselben  
`40.20` auch selber geuolgett  
`40.21` und solches ist der wegck  
`40.22` der natur als dan bezeugt  
`40.23` in der turba [?]  
`40.24` [?] da er also sagt  

Holes:
- 40.04 <verantwort>: the hand writes *uoran=twort*: vor- for ver-, the 9 (o) confirmed
- 40.07 <parabolen>: the hand writes *parobolen*: o for the second a
- 40.11 <vermeide>: the hand writes *uormeide*: vor- for ver-
- 40.23 [?]: decoded *phwlosophorum*: the third sign (THREE?, a 3 with a closed lower bowl) undecided on the strip; illegible at strip scale, a zoom or better capture wanted
- 40.24 [?]: decoded *yximidrius* (UPA? y, curled 4 x): a Turba speaker's name, not identified (judge's iximidrus unverified)


## p.41

`41.01` dico omnium initium ese naturam  
`41.02` quandam et eam ese perpetuam  
`41.03` ac omnia coequantem [?]  
`41.04` diomedes saget also venerabili  
`41.05` utimini natura quoniam  
`41.06` non emendatur natura nisi in  
`41.07` sua natura cui nolite introducere  
`41.08` <aliquod> extraneum  
`41.09` vel alienum nec pulverem  
`41.10` nec aquam nec ullam aliam  
`41.11` rem quia diverse res lapidem  
`41.12` nostrum non emendant  
`41.13` darfst derhalben auf vill  
`41.14` dinge nicht gafen oder [?]  
`41.15` dis itzt ein anders fur die  
`41.16` materia lapidis nemen vil  
`41.17` weniger wider aller philosophen  
`41.18` meinunge in <unnaturlichen>  
`41.19` sachen oder stucken  
`41.20` und also die zeit unkosten  
`41.21` und arbeit umb sonst zubringen  
`41.22` quia in rerum multitudine  
`41.23` ars nostra non consistit  
`41.24` ut inquit geber est  
`41.25` enim res una lapis  

Holes:
- 41.03 [?]: decoded *asm*: no sense (sign group after a full stop, merged signs)
- 41.08 <aliquod>: the hand writes *aliquot*: t for d (lambda confirmed)
- 41.14 [?]: decoded *itzr*: the last sign runs over the margin rule (EUR?, undecided; o wanted)
- 41.18 <unnaturlichen>: the hand leaves out a letter: decoded *unnatu=lichen* (no r sign); strict rule


## p.42

`42.01` unus medicina una in quo  
`42.02` totum magisterium consistit  
`42.03` et pendet cui non addimus  
`42.04` rem extraneam nisi <quod> in  
`42.05` eius preparatione superflua  
`42.06` removemus nam per eum et  
`42.07` in eo sunt omnia artis necesaria  
`42.08` ob nun wol in denn  
`42.09` philosophischen buchern  
`42.10` vilerlei wege beschriben  
`42.11` solstu aber als ein verstendiger  
`42.12` hierin das beste  
`42.13` und was der warheit gemes  
`42.14` bedencken nicht auf den blosen  
`42.15` buchstaben sondern  
`42.16` auf die concordantiam sehen  
`42.17` so wirt dir solches studium  
`42.18` <verstendig> <gnug>  
`42.19` werden dieweil solche umb  
`42.20` schweif den unwurdigen zum  
`42.21` abscheu von innen gebraucht  
`42.22` worden wirstu nun embsig  
`42.23` und fleisigck in iren schriften  
`42.24` verharren und mit  

Holes:
- 42.04 <quod>: the hand writes *quot*: t for d ('nisi quod')
- 42.18 <verstendig>: the hand writes *uorstendigck*: vor- for ver-
- 42.18 <gnug>: the hand writes *gnuck*: ck for g (gnug)


## p.43

`43.01` der [?] dich uben so wirt  
`43.02` sich der nutz nicht erweren  
`43.03` mogen und wirst klerlich  
`43.04` befinden das ir schreiben  
`43.05` zusamen stimmen und alle  
`43.06` nomina der sie sich gar vil  
`43.07` gebrauchen im grunde ein dingck  
`43.08` sint dan diselben  
`43.09` nomina komen nicht aus der  
`43.10` materia lapidis sondern aus  
`43.11` der variation und <verenderunge>  
`43.12` welche sich in bereitunge  
`43.13` des steines wunderbarlicher  
`43.14` weise zutregt  
`43.15` den dis wergck wirt im anfange  
`43.16` mitel und ende heftig  
`43.17` geandert darumb sich auch  
`43.18` die namen endern  
`43.19` was aber die vera materia  
`43.20` lapidis sei und wie die  
`43.21` bekommen werde stehen aller  
`43.22` philosophen bucher  
`43.23` voll ob es schon von  
`43.24` vilen nicht verstandenn  

Holes:
- 43.01 [?]: decoded *faust*: no sense in 'der faust dich uben'
- 43.11 <verenderunge>: the hand writes *uorende=runge*: vor- for ver-


## p.44

`44.01` wirt so wollestu du derhalben  
`44.02` die generation hominis  
`44.03` bedencken und mit dem  
`44.04` philosopho sagen omne generans  
`44.05` naturaliter generat  
`44.06` suum simile <quodque> seminaveris  
`44.07` <illud> et metes  
`44.08` non enim generatur ex homine  
`44.09` nisi homo sol auch ein  
`44.10` medium die metallen zu reinigen  
`44.11` oder <zu verendern> gemachet  
`44.12` werden so wirstu wisen  
`44.13` was du tun solt <doch>  
`44.14` sage ich das sol die drei  
`44.15` buchstaben umb sonst nicht  
`44.16` {Sol}{clear} <hat>  
`44.17` heist derhalben super  
`44.18` omnia lucens magst das  
`44.19` corpus perfectum gegen dem  
`44.20` plusquam perfecto so  
`44.21` draus werden dan wol in  

Holes:
- 44.06 <quodque>: the hand writes *quotque*: t for d (quodque)
- 44.07 <illud>: the hand writes *illut*: t for d
- 44.11 <zu verendern>: the hand writes *zuuorendern*: vor- for ver-
- 44.13 <doch>: the hand leaves out a letter: decoded *doc* (no h sign); strict rule
- 44.16 <hat>: the hand writes *hott*: o for a (hat)


## p.45

`45.01` acht haben und demselben  
`45.02` weiter nach dencken und dich  
`45.03` darnach zurichten wisen  
`45.04` nam parvus error in principio  
`45.05` maximus in fine  
`45.06` de natura solis aber wirt  
`45.07` eigentlich in dem libello  
`45.08` de masa solis gemeldet da  
`45.09` also stehet sol est corpus  
`45.10` perfectum dominus lapidum  
`45.11` rex et caput omnium aliorum  
`45.12` quod nec terra corrumpit  
`45.13` nec res comburentes  
`45.14` comburunt nec in igne minuitur  
`45.15` sed in eo melioratur  
`45.16` qui in ea humiditate quadam  
`45.17` humectatur nec etiam  
`45.18` aqua alteratur complexio  
`45.19` eius est temperata et  
`45.20` natura [?] in [?]  
`45.21` frigiditate humiditate  
`45.22` et siccitate nec in eo  
`45.23` <aliquid> superfluum nec  
`45.24` diminutum invenietur est  
`45.25` enim creatum ex substantia  

Holes:
- 45.20 [?]: decoded *direbta*: THE? (blotted circle, bar or cross) undecided
- 45.20 [?]: decoded *c[...]liditate*: the sign over the blot undecided (struck out, or a)
- 45.23 <aliquid>: the hand writes *aliquit*: t for d


## p.46

`46.01` subtilisima et clarisima  
`46.02` argenti vivi et pauca sulphuris  
`46.03` puri et mundi rubedinis  
`46.04` fixe et clare tingens  
`46.05` ipsam argenti vivi substantiam  
`46.06`   
`46.07` nun solches der solis natur  
`46.08` nachzureden wil der lapis  
`46.09` philosophorum durch  
`46.10` sein temperamentum und perfection  
`46.11` alle sordes bede  
`46.12` an menschlichen corpern und  
`46.13` metallen hinnimpt und diselbigen  
`46.14` reiniget und <verendert>  
`46.15` und kein <qualificirter>  
`46.16` temperirter perfecter  
`46.17` corpus gefunden wirt als  
`46.18` das golt mus auch nodthalben  
`46.19` folgen das der lapis  
`46.20` benedictus philosophorum  
`46.21` materialischer und  
`46.22` [?] weise  
`46.23` aus dem corpore solis gemachet  
`46.24` werden mues quia omnis  
`46.25` <tinctura> a suo simili  

Holes:
- 46.14 <verendert>: the hand writes *uorendert*: vor- for ver-
- 46.15 <qualificirter>: the hand leaves out a letter: decoded *qualificr=ter* (no i sign); strict rule
- 46.22 [?]: decoded *surstantialischer*: the third sign (EUR?, loop over a cross) undecided; b wanted
- 46.25 <tinctura>: the hand leaves out a letter: decoded *tintura* (no c sign); strict rule


## p.47

`47.01` procedere debet iedoch kan  
`47.02` solches on geburende mitel  
`47.03` nicht sein sondern mues ir  
`47.04` corpus gebrochen werdenn  
`47.05` domit man ir tinctur herfur  
`47.06` bringen mag solches geschicht  
`47.07` auf volgende weise  
`47.08` {Leo}{clear}  

Holes: none


## p.48

`48.01` nim fein golt durch die  
`48.02` quartir oder antimonium zum  
`48.03` allerhohesten <gereiniget>  
`48.04` solch gemelt golt solvir  
`48.05` in einem aqua regis so dar  
`48.06` zu gehorigck als dan zeuch  
`48.07` die aquositet darvon  
`48.08` bis auf die oleitet als  
`48.09` dan mache dise oleitet  
`48.10` in einem feuchten kulen  
`48.11` keller durch gebirende  
`48.12` mittel zu gelben durchsichtigen  
`48.13` christallen die  
`48.14` selbigen christallen  
`48.15` mache durch geburliche  
`48.16` putrefaction und zugetane  
`48.17` mittel der [?]  
`48.18` zu einen schonen [?]  
`48.19` herlichen und lebendigen  
`48.20` weisen mercurio ut  
`48.21` scis so hastu das corpus  
`48.22` solis das erste mal  
`48.23` gebrochen und in die materiam  
`48.24` <primam> [?]  

Holes:
- 48.03 <gereiniget>: decoded *geueiniget*: the 4 is a kite 4 with a pointed foot (r by shape, seen on the strip), but key_v3.1 R3 reads every batch F 4R as u and the key is frozen
- 48.17 [?]: decoded *sublimataon*: SIX? (6 or open 8) undecided
- 48.18 [?]: decoded *glantr=igen*: the last sign of the line on the margin rule (EUR or epsilon) undecided
- 48.24 <primam>: the hand writes *pramam*: a 6 (a) for i, confirmed
- 48.24 [?]: decoded *propinquan*: the last sign blotted on the margin rule (H or #) undecided


## p.49

`49.01` gebracht nam certum est  
`49.02` <quod> <omnis> res est de eo  
`49.03` et ex eo in quod resolvitur  
`49.04` sed et omnia metalla  
`49.05` posunt <reduci> in mercurium  
`49.06` ergo in primis fuerunt  
`49.07` mercurius conversio  
`49.08` autem cineris metallorum  
`49.09` in spiritum est  
`49.10` fixum volatile facere  
`49.11` id est mercurium philosophorum  
`49.12` converte  

Holes:
- 49.02 <quod>: the hand writes *quot*: t for d (quod)
- 49.02 <omnis>: the hand writes *omnas*: a 6 (a) for i, confirmed (moderate)
- 49.05 <reduci>: the hand writes *reduca*: a 6 (a) for i, confirmed

