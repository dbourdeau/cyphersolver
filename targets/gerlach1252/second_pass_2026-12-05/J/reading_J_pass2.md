# Gerlach, *Occulta scripta chymica* (Wellcome MS.309), batch J (pp.90-99): German reading, second pass v1.0 (4 Dec 2026)

Second pass, not the figure of record. Malcolm McBratney's project, working with Claude (Anthropic). Every step was done by an AI reader; no person has checked the signs, the German or the English.

- **Transcription**: the frozen `blind/p20-178/J/BLIND.tsv`, with one image check applied (`IMAGE_CHECK_J.tsv`, 292 rows: all 210 doubt-marked signs and all 128 signs inside judged slips, 46 of them both; the reader knew the labels, so the check is not blind). The result is `BLIND_J_pass2.tsv`, frozen and stamped before any decode (`FREEZE_pass2_J.txt`, `stamp_J2_pass2/`). Images: full-size Wellcome IIIF scans 0083-0092 (3207-3360 x 5250 px, the native size and the ceiling of the public service).
- **Key**: key_v3.1, unchanged; no rule fires on batch J (every QQ stands before a u sign, so R1 keeps it q; R3-R5 are for other batches).
- **Words**: the first-pass word breaks of `blind/p20-178/J/reading.md` are kept (a word broken at a line end is printed once, on the line where it begins). Need = ceil(0.95 x words).
- **Display fix v1.0a (after the count freeze, count unchanged)**: 92.01 is printed *werde*, the second-pass decode (SIG SEVEN settled on the image); the frozen `reading_J_pass2_body.md` prints the first pass's target *werd*. Both are read; no figure changes.
- **Marks**: plain word = read (period spelling kept: u for v, i for j, ck, cg for ck, hot, iha, di). `<word>` = hole: the decode gives another form, or the hand leaves out a letter (strict rule), and the sense is supplied. `word?` = hole: the word stands on a sign still undecided on the image. `[?]` = hole with no sense found. Clear-script text is not counted.
- **Strict rule** (README, 19 Nov 2026; as batch L's main figure since 4 Dec 2026): a letter supplied inside a word makes the word a hole. Ten words are holes for this alone (gewich, einzugehe, c=ra, penetran, uollentem, unulkomenen, sclagen, leisigste, dmit, ingres).
- p.93 and p.98 were 2 of the 10 pages of the key_v3 fresh-page test draw (`test/TEST_PAGES.tsv`); that test used the first-pass rows and judges, and this second pass does not change it.

## Count (second pass v1.0, strict)

| Page | Words | First pass: marked / read | Second pass: holes / read | Need | Passes |
|---|---|---|---|---|---|
| p.90 | 87 | 9 / 87 - 9 = 78 (89.7%) | 4 / 87 - 4 = 83 (95.4%) | 83 | yes |
| p.91 | 135 | 12 / 135 - 12 = 123 (91.1%) | 10 / 135 - 10 = 125 (92.6%) | 129 | no, 4 short |
| p.92 | 126 | 15 / 126 - 15 = 111 (88.1%) | 9 / 126 - 9 = 117 (92.9%) | 120 | no, 3 short |
| p.93 | 88 | 4 / 88 - 4 = 84 (95.5%) | 4 / 88 - 4 = 84 (95.5%) | 84 | yes |
| p.94 | 102 | 8 / 102 - 8 = 94 (92.2%) | 5 / 102 - 5 = 97 (95.1%) | 97 | yes |
| p.95 | 132 | 7 / 132 - 7 = 125 (94.7%) | 4 / 132 - 4 = 128 (97.0%) | 126 | yes |
| p.96 | 141 | 16 / 141 - 16 = 125 (88.7%) | 11 / 141 - 11 = 130 (92.2%) | 134 | no, 4 short |
| p.97 | 149 | 10 / 149 - 10 = 139 (93.3%) | 6 / 149 - 6 = 143 (96.0%) | 142 | yes |
| p.98 | 159 | 12 / 159 - 12 = 147 (92.5%) | 8 / 159 - 8 = 151 (95.0%) | 152 | no, 1 short |
| p.99 | 87 | 5 / 87 - 5 = 82 (94.3%) | 3 / 87 - 3 = 84 (96.6%) | 83 | yes |
| All | 1206 | 98 / 1206 - 98 = 1108 (91.87%) | 64 / 1206 - 64 = 1142 (94.69%) | 1146 | no, 4 short |

Words 87 + 135 + 126 + 88 + 102 + 132 + 141 + 149 + 159 + 87 = 1,206. Holes 4 + 10 + 9 + 4 + 5 + 4 + 11 + 6 + 8 + 3 = 64. Read 1,206 - 64 = 1,142. 1,142 / 1,206 = 0.94693 = 94.69%. p.98 is 151/159 = 94.97%, shown as 95.0% but 1 short of its need of 152. Need ceil(0.95 x 1,206) = ceil(1,145.7) = 1,146; 1,146 - 1,142 = 4 short. The batch does not pass. First pass on its own marks (not strict, an upper figure): 9 + 12 + 15 + 4 + 8 + 7 + 16 + 10 + 12 + 5 = 98 marked; 1,206 - 98 = 1,108 = 91.87%.

## Reading

## p.90

`90.01` tenebre sunt et nigredo alas  
`90.02` suas commedens et diuersos  
`90.03` emitit colores <multos> siquidem  
`90.04` modis mouebitur de colore  
`90.05` in colorem donec ad firmam  
`90.06` <deuenit> albedinem item  
`90.07` alibi dealbatio enim est <operis>  
`90.08` initium et totius corporis  
`90.09` fundamentum fermentumque  
`90.10` nec deinde in diuersos  
`90.11` colores uariatur preterquam  
`90.12` in rubeum in quo ulterius  
`90.13` est finis wen du nun solche  
`90.14` farben sihest so bedarf es  
`90.15` keiner muhe weiter als das  
`90.16` mans stetig in obgemelter  
`90.17` putrefaction halte bis die  
`90.18` weise uolkomlich erscheine  
`90.19` so hastu gewis das rechte  
`90.20` <elixir> zum weisen quo  
`90.21` transformat omnia corpora  

Holes:
- 90.03 <multos>: first pass decoded *multas*, unchanged in the second pass
- 90.06 <deuenit>: first pass decoded *deuenidt*, unchanged in the second pass
- 90.07 <operis>: first pass decoded *oeeris*, unchanged in the second pass
- 90.20 <elixir>: first pass decoded *elilbr*, second pass *elixbr* (4X settled on the image); sign undecided on the image: THE? (faded, blotched circle; i wanted)


## p.91

`91.01` imperfecta in <purisimum>  
`91.02` argentum melius quam ab <minera>  
`91.03` dealbate ergo latonem et  
`91.04` <libros> <rumpite> ne rumpantur  
`91.05` corda uestra quia ars nostra  
`91.06` leuis est et leui indiget <subsidio>  
`91.07` welches die andern unuolkomen  
`91.08` metallen in ein fein rein  
`91.09` bestendigck silber uerwandelt  
`91.10` und itzt gemelt silber der quantitet  
`91.11` nach des goldes <gewicht>  
`91.12` hot auch in allen proben bestendig  
`91.13` als das feine golt <derhalben>  
`91.14` es uon den <philosophis> luna  
`91.15` fixa und durch den uerstendigen  
`91.16` spagyrum dahin bracht worden  
`91.17` ist weil aber die kunst leicht  
`91.18` ist und eine leichte hulfe bedarf  
`91.19` sol doch fleisig hir gemercget  
`91.20` werden den dise leichte  
`91.21` hilfe und leichte kunst gut  
`91.22` in acht zuhaben sein den ob gleichwol  
`91.23` die weise tinctur  
`91.24` oder medicin fertigck ist  
`91.25` kan sie doch nicht gebraucht  
`91.26` werden es sei dan das sie zuuor  
`91.27` durch bequeme wege und mittell  
`91.28` in die <corpora> <einzugehen>  

Holes:
- 91.01 <purisimum>: first pass decoded *purnsimum*, unchanged in the second pass
- 91.02 <minera>: first pass decoded *mbnera*, unchanged in the second pass
- 91.04 <libros>: first pass decoded *lbbros*, unchanged in the second pass
- 91.04 <rumpite>: first pass decoded *rumpitp*, unchanged in the second pass
- 91.06 <subsidio>: first pass decoded *subsbdio*, unchanged in the second pass
- 91.11 <gewicht>: the hand leaves out a letter (decoded *gewich*, signs confirmed); strict rule
- 91.13 <derhalben>: first pass decoded *derhalcen*, unchanged in the second pass; sign undecided on the image: CC? (circle filled with ink)
- 91.14 <philosophis>: first pass decoded *philosophas*, unchanged in the second pass
- 91.28 <corpora>: first pass decoded *corelra*, unchanged in the second pass
- 91.28 <einzugehen>: the hand leaves out a letter (decoded *einzugehe*); strict rule


## p.92

`92.01` gebracht werde dieweil sie uon  
`92.02` allen uberflusigkeiten unreinigkeiten  
`92.03` geseubert und clarificiret  
`92.04` ist drumb dan einer <uil>  
`92.05` hoheren natur den andere metall  
`92.06` welches eine ursach ist das sie  
`92.07` gar nicht one bereitung des  
`92.08` arcani in die metall eingehet oder  
`92.09` sich uereiniget wie du dan  
`92.10` in der rothen medicin geleret  
`92.11` wirst werden es were aber gar unratsam  
`92.12` die weise tinctur also  
`92.13` zugebrauchen weil die rote leichtlich  
`92.14` hernach uolget so  
`92.15` mag <ein> ieder ferner <domit> <procediren>  
`92.16` quia album et rubeum  
`92.17` ex una radice procedunt? ut inquit  
`92.18` arnoldus dorfet aber keines  
`92.19` besondern weges dartzu  
`92.20` sondern alleine die zeit und di  
`92.21` stete kochunge <kanst> nit dem  
`92.22` <feur> nicht <mer> dran uerterben  
`92.23` post albedinem nam in illa albedine  
`92.24` rubor est occultatus  
`92.25` igne igitur sicco et calcinatione  
`92.26` sicca decoquatur  
`92.27` donec rubeat ut <cinabrium>  

Holes:
- 92.04 <uil>: first pass decoded *uig*, unchanged in the second pass; sign undecided on the image: ARW? (arm hidden by the frame)
- 92.15 <ein>: first pass decoded *eon*, unchanged in the second pass
- 92.15 <domit>: first pass decoded *donit*, unchanged in the second pass; sign undecided on the image: H? (H or #, faded)
- 92.15 <procediren>: first pass decoded *probediren*, unchanged in the second pass; sign undecided on the image: THE? (blotted at the frame)
- 92.17 procedunt?: stands on CC? (circle filled with ink), undecided on the image
- 92.21 <kanst>: first pass decoded *lanst*, unchanged in the second pass; sign undecided on the image: OL? (faded; l or k)
- 92.22 <feur>: first pass decoded *teur*, unchanged in the second pass; sign undecided on the image: LAM? (LAM or FL)
- 92.22 <mer>: first pass decoded *mei*, unchanged in the second pass
- 92.27 <cinabrium>: first pass decoded *cinabriun*, unchanged in the second pass; sign undecided on the image: H? (on the lower frame line)


## p.93

`93.01` cui decoctioni nequaquam imponas  
`93.02` aquam neque aliam rem quousque  
`93.03` ad complementum coquatur  
`93.04` rubeum et si per decoctionem  
`93.05` <ampliorem> factum fuerit rubeum  
`93.06` dabit colorem auri perpetuum ut  
`93.07` ait turba [?] uersus ut non candescat  
`93.08` rosa sed luce lucescat  
`93.09` totum feruescat iugiter  
`93.10` feruore quiescat donec splendorem  
`93.11` tribuat tollatque  
`93.12` nitorem? candida candorem generat  
`93.13` rubicunda ruborem procedir  
`93.14` derhalben? weiter mitt  
`93.15` stetem philosophischen feur  
`93.16` bis die weise uorgehet und nach  
`93.17` etzlichen citrin gelben  
`93.18` farben  
`93.19` eine rothe als ein hoher scharlach  
`93.20` folge und mercke ob  
`93.21` schon solche farben auch  
`93.22` erscheinen so lase es ge  

Holes:
- 93.05 <ampliorem>: first pass decoded *amplworem*, unchanged in the second pass; sign undecided on the image: THREE? (3 or open 8)
- 93.07 [?]: first pass decoded *ung*, unchanged in the second pass; ARW confirmed on the image, the hand writes ung; no sense found
- 93.12 nitorem?: stands on H? (H or #, faded at the frame), undecided on the image
- 93.14 derhalben?: stands on THE? (oval filled with ink), undecided on the image


## p.94

`94.01` geleichwol ein monat stehen so  
`94.02` wirstu dich der rothe uerwunderen  
`94.03` und bist auch der fixation  
`94.04` als dan gewiser wen du es nun  
`94.05` heraus nimpst so lase es auf  
`94.06` einem gluenden silber blech  
`94.07` flisen fleust es one rauch  
`94.08` so lobe got fur die gotliche  
`94.09` gabe den auf die zeit hastu die  
`94.10` warhaftige tinctur auf die menschliche  
`94.11` corper und auf <all>  
`94.12` unuolkommene metall diselbe  
`94.13` zuuorwandlen und zu melioriren  
`94.14` und ire sordes zu <occultiren>  
`94.15` nam ibi generatus est rex triplici  
`94.16` diademate coronatus  
`94.17` fulgens ut sol clarius quam  
`94.18` carbunculus et fluens ut <cera>  
`94.19` perseuerans in igne <penetrans>  
`94.20` et retinens argentum uiuum [?]  
`94.21` in fuluum leonem conuerte  

Holes:
- 94.11 <all>: first pass decoded *alg*, unchanged in the second pass; sign undecided on the image: ARW? (arm turns into the frame)
- 94.14 <occultiren>: first pass decoded *occhltiren*, unchanged in the second pass; sign undecided on the image: PLUS? (cross or open 4)
- 94.18 <cera>: the hand leaves out a letter (decoded *c=ra*); strict rule
- 94.19 <penetrans>: the hand leaves out a letter (decoded *penetran*); strict rule
- 94.20 [?]: first pass decoded *iesunque*, unchanged in the second pass


## p.95

`95.01` so du nun die metallen tingiren  
`95.02` wilt so ist nach <uollendetem> <werck>  
`95.03` uon nothen der ingresus das  
`95.04` hoheste und groseste so gleich  
`95.05` woll uill philosophi die rechte  
`95.06` kunst den lapidem philosophorum  
`95.07` zubereiten gewust haben aber  
`95.08` doch wenigcg den ingresum erkennet  
`95.09` derhalben nicht zu einem  
`95.10` fruchtbaren ende kommen seindt  
`95.11` solches <ungluck> aber zuuorhuten  
`95.12` ist das mitell den ingresum  
`95.13` zuuolbringen woll zuerkennen  
`95.14` und in geheim zuhalten nemlich  
`95.15` das man neme der rothen bereiten  
`95.16` medicin wie gemeldet ein teil  
`95.17` auf tausent teil calcem soli  
`95.18` welcher dem spagyro bewust und  
`95.19` reibe disen mit <fleis> unter einander  
`95.20` auf einem glaten subtilreibstein  
`95.21` oder porphir tue dan  
`95.22` alles solches zusamen in einen  
`95.23` wol uerlutirten tigel so  
`95.24` dartzu gehorig und setze es in  
`95.25` ein windtofen der darzu bequem  
`95.26` und nicht zu gros sei und geb  
`95.27` im gemachlich feur so lange  

Holes:
- 95.02 <uollendetem>: the hand leaves out letters (decoded *uollentem*); strict rule
- 95.02 <werck>: first pass decoded *wergcl*, second pass *wergck* (k settled on the image); the hand writes werg=ck, the g is extra
- 95.11 <ungluck>: first pass decoded *unglucl*, unchanged in the second pass; sign undecided on the image: OL? (l or k)
- 95.19 <fleis>: first pass decoded *uleis*, unchanged in the second pass


## p.96

`96.01` bis alles uereiniget werde wen alles  
`96.02` dan dises geschehen so ist es  
`96.03` zu tingiren bereittet und ist <alhir>  
`96.04` woll zumercgen das rechte zeit nicht  
`96.05` ubersehen werde wie dan dem philosopho  
`96.06` <bewust> und das also das <mitel>  
`96.07` den ingresum zubereiten nicht  
`96.08` uerlesig gehandelt werde  
`96.09` dan ob schon die medicin zu irer  
`96.10` kraft und uolkommenheit [?] perfection  
`96.11` gebracht ist noch dennoch  
`96.12` gehet sie one das gemelte mitel  
`96.13` nicht ein in kein metall <wedr> in  
`96.14` die perfecten <noch> unperfecten corper  
`96.15` sondern wen man sie auf die geschmeltzten  
`96.16` metalla wurfe und  
`96.17` lis gleich hundert <iar> schmeltzen  
`96.18` so ginge sie doch one das  
`96.19` gemelte mitel nicht ein so uon wegen  
`96.20` irer grosen reinigcgeit [?]  
`96.21` oben wurde <schwimmen> wie ein oleum  
`96.22` auf einem waser iha wen dise <geheimnus>  
`96.23` des ingresus nicht solte  
`96.24` gebraucht werden wirde wenigcg?  
`96.25` uon der medicin da bleiben so sie  
`96.26` also penetralisch und durch  

Holes:
- 96.03 <alhir>: first pass decoded *alhr*, unchanged in the second pass; sign undecided on the image: EUR? (two shapes written over each other at the frame)
- 96.06 <bewust>: first pass decoded *bewist*, unchanged in the second pass
- 96.06 <mitel>: first pass decoded *matel*, unchanged in the second pass
- 96.10 [?]: first pass decoded *lr*, unchanged in the second pass; sign undecided on the image: OL? (SIG+7, OAR or OL); no sense
- 96.13 <wedr>: first pass decoded *wegr*, unchanged in the second pass; sign undecided on the image: ARW? (g or de)
- 96.14 <noch>: first pass decoded *nach*, unchanged in the second pass
- 96.17 <iar>: first pass decoded *ihar*, unchanged in the second pass
- 96.20 [?]: first pass decoded *mie*, unchanged in the second pass; HASH and 7 confirmed on the image; no sense found (nie or nur?)
- 96.21 <schwimmen>: first pass decoded *schwbmmen*, unchanged in the second pass; sign undecided on the image: THE? (pale, perhaps rubbed out)
- 96.22 <geheimnus>: first pass decoded *gehnimnus*, unchanged in the second pass
- 96.24 wenigcg?: stands on ARW? (flat 7 or rising k hook), undecided on the image


## p.97

`97.01` dringende ist dan sie durch die  
`97.02` tigel und alle instrument gehen  
`97.03` und dringen wirt drumb den der ingresus  
`97.04` wol in acht zuhaben welche  
`97.05` wen er recht bekant und domit recht  
`97.06` procediret wirt so wirt diser philosophischer  
`97.07` stein wie ein glas  
`97.08` bruchich und ungeschmeidigck  
`97.09` wen nun dis alles also geschehen  
`97.10` die uoreinigung der medicin <mit>  
`97.11` dem calce solis uolbracht und  
`97.12` alles recht bereitet ist sol dieser  
`97.13` bereiten medicin genomen <werdn>  
`97.14` ein teil welches man werfen soll  
`97.15` auf tausent teil anderer <unuolkomenen>  
`97.16` metall so wirdt aus den gemelten  
`97.17` metallen in allen probenn  
`97.18` gut bestendigcg golt im fal aber  
`97.19` das solches golt noch bruchich  
`97.20` were so soll man ime mer [?]  
`97.21` metall so man eingesetzet hot zue  
`97.22` tingiren zusetzen so lange bis  
`97.23` sich die tinctur mit den metallen  
`97.24` recht uoreiniget und die rechte  
`97.25` geschmeidigkeit getrofen ist  
`97.26` darumb dan wen die hinein geworfene  
`97.27` medicin mit den metallen eine  
`97.28` halbe stund? geflosen <hot> sol  

Holes:
- 97.10 <mit>: first pass decoded *mbt*, unchanged in the second pass
- 97.13 <werdn>: first pass decoded *wergn*, unchanged in the second pass; sign undecided on the image: ARW? (g or de)
- 97.15 <unuolkomenen>: second pass decodes *unulkomenen* (k settled on the image), but the hand leaves out the o of uol; strict rule
- 97.20 [?]: first pass decoded *de#*, unchanged in the second pass
- 97.28 stund?: stands on SIG? (SIG or ARW), undecided on the image
- 97.28 <hot>: first pass decoded *uot*, unchanged in the second pass; sign undecided on the image: 4U? (cross under a blot)


## p.98

`98.01` man mit einem eisern drot in den tigel  
`98.02` hinein <greifen> und was dan dran  
`98.03` hangen bleibet auf einem reinen <anbos>  
`98.04` fein dunne <schlagen> so sihet  
`98.05` man balde ob es noch ungeschmeidigcg  
`98.06` sei oder geschmeidig darbei  
`98.07` man den auch abnemen kan ob mer  
`98.08` metall zuzusetzen sei und im fal  
`98.09` iha <wieuill> ist auch zumercgenn  
`98.10` das in der proiection das feur oben  
`98.11` groser dan unten sein mues welchs  
`98.12` dem philosopho woll bekant und  
`98.13` dis ist der proces der rothen und  
`98.14` weisen medicin so allein in golt  
`98.15` gelegen und durch den <spagirum>  
`98.16` herfur bracht ist worden neben allen  
`98.17` zugehorenden hantgrifen <souil>  
`98.18` es sich hot leiden wollen aufs  
`98.19` <fleisigste> beschriben uon einem  
`98.20` dinge so in einem uase in einem ofen  
`98.21` und in einem regiment das feurs  
`98.22` das gebenedeite werck uolbracht  
`98.23` wirt der almechtige got gebe allen  
`98.24` filys dignis huius doctrine  
`98.25` gelucg heil und segen <domit>  
`98.26` es zu gottes lob und des negesten beserung  
`98.27` mag gebraucht werden und  
`98.28` got allein die ehre gegeben werde  

Holes:
- 98.02 <greifen>: first pass decoded *grenfen*, unchanged in the second pass; sign undecided on the image: H? (blotted; H or 8)
- 98.03 <anbos>: first pass decoded *anpus*, unchanged in the second pass
- 98.04 <schlagen>: the hand leaves out a letter (decoded *sclagen*, signs confirmed); strict rule
- 98.09 <wieuill>: first pass decoded *wieunll*, unchanged in the second pass; sign undecided on the image: H? (H or angular 8)
- 98.15 <spagirum>: first pass decoded *spargirum*, unchanged in the second pass
- 98.17 <souil>: first pass decoded *souin*, unchanged in the second pass; sign undecided on the image: H? (across the frame; OL or H)
- 98.19 <fleisigste>: the hand leaves out a letter (decoded *leisigste*); strict rule
- 98.25 <domit>: the hand leaves out a letter (decoded *dmit*, HASH confirmed on the image); strict rule


## p.99

`99.01` multiplicatio  
`99.02` philosophica?  
`99.03` erstlich soltu wisen das gar wenigcg  
`99.04` unter den philosophis  
`99.05` gewesen die da die multiplication  
`99.06` gewist haben nemlichen aus  
`99.07` der ursachen willen des gewichts  
`99.08` dan im anfange dises <werck>  
`99.09` bedarf es keines gewichts  
`99.10` aber nach der uollendung mues  
`99.11` erstlich uon wegen des <ingressus>  
`99.12` ein gewicht gebraucht werden  
`99.13` welches dan auch wenig philosophis  
`99.14` ist bekant gewesen derhalben  
`99.15` ist diser lapis philosophorum  
`99.16` auf das corpus humanum  
`99.17` gebrauchet worden wie dan uil daruon  
`99.18` zuschreiben were  
`99.19` was aber belanget das gewicht  
`99.20` auf die multiplication philosophica  
`99.21` ist dises nach dem dise  

Holes:
- 99.02 philosophica?: stands on SIX? (6 crossed by a tail, or theta), undecided on the image
- 99.08 <werck>: first pass decoded *wergcg*, unchanged in the second pass
- 99.11 <ingressus>: the word ends short (decoded *ingres*); letters supplied; strict rule

