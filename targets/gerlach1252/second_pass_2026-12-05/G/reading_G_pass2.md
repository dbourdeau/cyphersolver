# Gerlach, *Occulta scripta chymica* (Wellcome MS.309), batch G (pp.50-57, 68, 69): German reading, second pass v1.0 (4 Dec 2026)

Second pass, not the figure of record. Malcolm McBratney's project (Code Breaking), working with Claude (Anthropic). Every step was done by an AI reader; no person has checked the signs, the German or the English.

- **Transcription**: the frozen `blind/p20-178/G/BLIND.tsv` (unchanged, md5 96c5e809...), with one image check applied: all 135 doubt-marked signs and every sign inside a judged slip (96 judged E/N letters, 60 rows), on the full-size Wellcome images (scans 0053-0062, 3113-3326 x 5250 px, plain GET, `FETCH_LOG.txt`). The reader knew the labels, so the check was not blind. Result: `IMAGE_CHECK_G.tsv` (195 rows), `BLIND_G_pass2.tsv` (138 token edits), frozen before decoding (`FREEZE_pass2_G.txt`, stamp `freeze_pass2/stamps/`).
- **Key**: key_v3.1, unchanged; no rule fires on batch G (the decode equals key_v2).
- **Shape calls in this hand** (each seen at native resolution, side by side on the same pages):
  - k = an o whose arm rises to a peak and comes down to the line, no stroke crossing it ('kan' 53 L05, 'bekennen' 54 L08, 'komme' 69 L07); l = an o whose arm is crossed by a stroke (OL; 'lichen' 50 L05, 'melaus' 54 L08).
  - g = an o with a rounded arch, often with a long descender ('ergo' 50 L01, 'gedencg' 54 L22).
  - 'de' = an o with a rising tail joined to a zigzag 7 ('ander' 53 L23); the reader wrote it OAR 7 times ('kr' for 'der', 'balk', 'erkn', 'enk', 'okr', 'keschwink').
  - x = a 2-like curve crossed by a stem (Kohn's x, 4X), written 4L 8 times ('radix', 'ex', 'fixen', 'fixum'), as in batch K.
  - The hand itself writes k for g ('rekis', 'krosen', 'wekes', 'uulki'), -gck/-cg clusters ('wergck', 'dingck', 'gnugck', 'dencgen'), a 3 for i ('wn'), and other forms; those words stay holes.
- **Words**: the first-pass word breaks of `blind/p20-178/G/reading.md` are kept. Strict rule: a word is read only if the decode gives it; a word the hand writes in another form, a word standing on an undecided sign, and a word with a letter the hand left out are holes. Need = ceil(0.95 x words).

## Count (second pass v1.0)

| Page | Words | First pass: marked / read | Second pass: holes / read | Need | Passes |
|---|---|---|---|---|---|
| p.50 | 85 | 12 / 85-12 = 73 (85.9%) | 6 / 85-6 = 79 (92.9%) | 81 | no, 2 short |
| p.51 | 70 | 6 / 70-6 = 64 (91.4%) | 4 / 70-4 = 66 (94.3%) | 67 | no, 1 short |
| p.52 | 82 | 6 / 82-6 = 76 (92.7%) | 6 / 82-6 = 76 (92.7%) | 78 | no, 2 short |
| p.53 | 94 | 6 / 94-6 = 88 (93.6%) | 2 / 94-2 = 92 (97.9%) | 90 | yes |
| p.54 | 93 | 13 / 93-13 = 80 (86.0%) | 13 / 93-13 = 80 (86.0%) | 89 | no, 9 short |
| p.55 | 107 | 11 / 107-11 = 96 (89.7%) | 5 / 107-5 = 102 (95.3%) | 102 | yes |
| p.56 | 97 | 3 / 97-3 = 94 (96.9%) | 2 / 97-2 = 95 (97.9%) | 93 | yes |
| p.57 | 96 | 5 / 96-5 = 91 (94.8%) | 0 / 96-0 = 96 (100.0%) | 92 | yes |
| p.68 | 86 | 5 / 86-5 = 81 (94.2%) | 3 / 86-3 = 83 (96.5%) | 82 | yes |
| p.69 | 47 | 2 / 47-2 = 45 (95.7%) | 3 / 47-3 = 44 (93.6%) | 45 | no, 1 short |
| All | 857 | 69 / 857-69 = 788 (91.95%) | 44 / 857-44 = 813 (94.87%) | 815 | no, 2 short |

Words 85 + 70 + 82 + 94 + 93 + 107 + 97 + 96 + 86 + 47 = 857. Holes 6 + 4 + 6 + 2 + 13 + 5 + 2 + 0 + 3 + 3 = 44; read 857 - 44 = 813; 813 / 857 = 0.94866 = 94.87%; need ceil(0.95 x 857) = ceil(814.15) = 815; 815 - 813 = 2 short. First pass on its own marks: 12 + 6 + 6 + 6 + 13 + 11 + 3 + 5 + 5 + 2 = 69 marked; 857 - 69 = 788; 788 / 857 = 91.95%.

Marks: plain word = read; `<word>` = hole, the hand writes another form (the reading's sense supplied); `word?` = hole, the word stands on a sign undecided on the image; `[?]` = hole, no sense; `word!` = hole, the hand leaves out a letter. Line numbers are page.line; a word broken at a line end is printed whole where it starts. {clear} text and [illustration] notes are not counted.

## p.50

`50.01` ergo cinerem <regis> <in> spiratum  
`50.02` ut fiat mercurius  
`50.03` currens so hastu den warhaftigen  
`50.04` anfank diser gotlichen  
`50.05` kunst den diser  
`50.06` mercurius ist eine wurtzell  
`50.07` und mutter und <haupt>  
`50.08` quel aller uolkomenen  
`50.09` und unuolkomnen metal und  
`50.10` wise das allein in im und  
`50.11` in keinem andern frembden  
`50.12` die <grosen> secreta bede die  
`50.13` menschlichen corpora  
`50.14` domit zu curiren und auch  
`50.15` die metalla zuuorkeren  
`50.16` und zureinigen haften und  
`50.17` stehen wie dan die philosophi  
`50.18` schreiben und sagen  
`50.19` est in mercurio quidquid  
`50.20` querunt sapientes doch soltu  
`50.21` keines <weges> den  
`50.22` mercurium <uulgi> uorstehen  

Holes:
- 50.01 <regis>: first pass decoded *rekis*; the image shows the hand writing this form
- 50.01 <in>: first pass decoded *wn*; the image shows the hand writing this form
- 50.07 <haupt>: first pass decoded *hault*; sign undecided on the image: OL? (cramped at the frame)
- 50.12 <grosen>: first pass decoded *krosen*; the image shows the hand writing this form
- 50.21 <weges>: first pass decoded *wekes*; the image shows the hand writing this form
- 50.22 <uulgi>: first pass decoded *uulki*; the image shows the hand writing this form


## p.51

`51.01` sondern auf das corpus  
`51.02` perfectum metallorum sehen  
`51.03` und unsern mercurium  
`51.04` herauser zihen noster enim  
`51.05` mercurius est radix in  
`51.06` arte chymie cum <ab> eo sunt  
`51.07` omnia metalla dan so balde  
`51.08` du solchen mercurium  
`51.09` solis hast und precipitiret  
`51.10` wirt fur sich selbst  
`51.11` in einem bequemen glase   [illustration below this line: flask with serpent]  
`51.12` so glaube <festicklich>   {clear, right margin beside the illustration: fol: 154 et 148}  
`51.13` das du in kurtzer <zeit>  
`51.14` und mit wenik medicin den  
`51.15` menschlichen corper zu  
`51.16` erneuren und restituiren  
`51.17` daraus machen kanst das  
`51.18` auch keine <kranckheit>  

Holes:
- 51.06 <ab>: first pass decoded *an*; the image shows the hand writing this form
- 51.12 <festicklich>: first pass decoded *festigckli=ch*; the image shows the hand writing this form
- 51.13 <zeit>: first pass decoded *zeih*; sign undecided on the image: PLUS? (on the frame rule)
- 51.18 <kranckheit>: first pass decoded *lrdnckheit*; sign undecided on the image: OL? (arm runs into EUR)


## p.52

`52.01` sie sei auch wie si <wolle (uncertain)>  
`52.02` auserhalb derer die einem   {clear, left margin: (}  
`52.03` menschen durch uersehung  
`52.04` gottes et quasi pena peccati  
`52.05` auferleget derselben   {clear: )}  
`52.06` medicin widerstehen  
`52.07` kan dan dieweil sol ein  
`52.08` solches edel qualificirt  
`52.09` und temperirt corpus  
`52.10` ist welches auch seines  
`52.11` <temperirten> wesens halben  
`52.12` uon etzlichen medicis  
`52.13` <nur> rohe in die ertznei genomen?  
`52.14` wirt und sonderlich  
`52.15` in morbis <cronicis>  
`52.16` als lepra das gebluete  
`52.17` domit zureinigen dan solche  
`52.18` medici uorstehen zum  
`52.19` teil [?] goldes natur  
`52.20` das aber also rohe etwas  
`52.21` tun soll ist einem uorstendigen  
`52.22` leicht abzunemen  

Holes:
- 52.01 <wolle (uncertain)>: first pass decoded *wolk*; the image shows the hand writing this form
- 52.11 <temperirten>: first pass decoded *temperirtens*; the image shows the hand writing this form
- 52.13 <nur>: first pass decoded *mur*; sign undecided on the image: HASH? (struck through)
- 52.13 genomen?: stands on ARW? at the frame (g or k cannot be told), undecided on the image
- 52.15 <cronicis>: first pass decoded *cronibis*; the image shows the hand writing this form
- 52.19 [?]: first pass decoded *ks*; sign undecided on the image: OAR? (k or SIG SEVEN)


## p.53

`53.01` darumb mues es zu einem  
`53.02` spiritual? corpus gebracht  
`53.03` werden welches penetriren  
`53.04` den morbum suchen und  
`53.05` das geblute reinigen kan  
`53.06` dan so balde der mensch rein  
`53.07` gesundes blut bekommett  
`53.08` musen die accidentia morbi  
`53.09` weichen und konnen die  
`53.10` fili morbi welcher auch  
`53.11` metallischer art seint  
`53.12` dardurch recuperirt werden  
`53.13` dan solche medicin bekompt  
`53.14` dem menschen woll  
`53.15` dieweil er auch uon erden  
`53.16` gemachet dorinnen die metallen  
`53.17` und doraus generiret  
`53.18` werden und wachsen und  
`53.19` ist auch solche cura die  
`53.20` durch die <mineral[?]a> geschicht  
`53.21` ein appropriatum  
`53.22` specificum derhalben sie  
`53.23` zutreglicher als ander  
`53.24` dinge die der metallen  
`53.25` eigenschaft in sich nicht  

Holes:
- 53.02 spiritual?: stands on EIGHT? (closed loop with a short tail, neither 8 nor 9), undecided on the image
- 53.20 <mineral[?]a>: first pass decoded *minerdl_a*; sign undecided on the image: SIG and a sign under an ink blot


## p.54

`54.01` in sich haben doch ist <solc[?]s>  
`54.02` einem [?] hoch <gnugk>  
`54.03` cui destructionem auri ignorant?  
`54.04` nam <sciunt> quod sit  
`54.05` dificilis sed quam dificilis  
`54.06` hoc ignorant wie dan auch  
`54.07` die philosophi selber  
`54.08` bekennen und sagen <melius>  
`54.09` est aurum construere <quam>  
`54.10` destruere und solches habe?  
`54.11` ich dir an dem ort auch  
`54.12` uermelden wollen domit du  
`54.13` den mercurium philosophorum  
`54.14` und sein eficatiam <bedencken>  
`54.15` mogest und solch  
`54.16` herlich donum dei seinem  
`54.17` wert nach haltest das aber  
`54.18` solcher mercurius so gar  
`54.19` geschwinde one dartzu  
`54.20` geburende mitell und <uorgehendm>  
`54.21` fleis solle bereitet  
`54.22` <werden> das <gedenck>  
`54.23` nicht <will> uon des wegen  

Holes:
- 54.01 <solc[?]s>: first pass decoded *solc=___s*; sign undecided on the image: two or three rubbed signs
- 54.02 [?]: first pass decoded *beano*; sign undecided on the image: SEVEN? (reversed-c shape)
- 54.02 <gnugk>: first pass decoded *gnugck*; the image shows the hand writing this form
- 54.03 ignorant?: stands on ARW? at the frame (peaked like k), undecided on the image
- 54.04 <sciunt>: first pass decoded *schiunt*; the image shows the hand writing this form
- 54.08 <melius>: first pass decoded *melaus*; the image shows the hand writing this form
- 54.09 <quam>: first pass decoded *quan*; the image shows the hand writing this form
- 54.10 habe?: stands on THE? (solid ink blot), undecided on the image
- 54.14 <bedencken>: first pass decoded *be=dencgen*; the image shows the hand writing this form
- 54.20 <uorgehendm>: first pass decoded *uor=gehengm*; sign undecided on the image: ARW? (joined o and 7)
- 54.22 <werden>: first pass decoded *wergen*; sign undecided on the image: ARW? (joined o and flat 7)
- 54.22 <gedenck>: first pass decoded *gedencg*; the image shows the hand writing this form
- 54.23 <will>: first pass decoded *wiil*; the image shows the hand writing this form


## p.55

`55.01` eine zeit und einen sanfmutigen  
`55.02` willen haben sonderlich  
`55.03` weill das gantze <werck>  
`55.04` soll zu ende gebracht werden  
`55.05` quia festinatio ex parte  
`55.06` diaboli est wolte aber  
`55.07` einer umb der zeit willen  
`55.08` im selber schaden thun der  
`55.09` gebe ime und nicht diser  
`55.10` gotlichen kunst die schult  
`55.11` wie <du> aber mit  
`55.12` solchem <werck> uon <anfanck>  
`55.13` bis zu ende umbgehen  
`55.14` solt will ich weiter  
`55.15` schreiben domit du dich  
`55.16` in allen deinem uornemen  
`55.17` weist zuhalten weil ich  
`55.18` mich nun wie erzelet der  
`55.19` kurtze befleisige mues  
`55.20` ich uormellden und anzeige  
`55.21` wie die philosophi in <betrachtunge>  
`55.22` solcher medicin  
`55.23` procedirt haben und  
`55.24` was sie fur einen weg hirin  
`55.25` gebraucht haben ist  
`55.26` derhalben das die erste  

Holes:
- 55.03 <werck>: first pass decoded *wergck*; the image shows the hand writing this form
- 55.11 <du>: first pass decoded *due*; the image shows the hand writing this form
- 55.12 <werck>: first pass decoded *wergck*; the image shows the hand writing this form
- 55.12 <anfanck>: first pass decoded *anf=angck*; the image shows the hand writing this form
- 55.21 <betrachtunge>: first pass decoded *ietrachtunge*; the image shows the hand writing this form


## p.56

`56.01` operation diser kunst nemlich  
`56.02` die sublimation das  
`56.03` ist die destructio welche  
`56.04` per putrefactionem geschicht  
`56.05` uon einem corrumpirten und  
`56.06` unansenlichem dinge das ist  
`56.07` uon einem corper oder <aschen>  
`56.08` das sich itzt nicht bewegen  
`56.09` kan sondern gleich als fur  
`56.10` nichten und fur tot ligt  
`56.11` ein herlicher wesen und ding  
`56.12` machen welches dan bequemen  
`56.13` zur tinctur ist als sein  
`56.14` corpus so es unzurstoret  
`56.15` in seiner grobheit blibe und  
`56.16` solches heist dan ein mercurius  
`56.17` philosophorum ein  
`56.18` spiritual terra die eingehen  
`56.19` und zur tinctur bracht  
`56.20` werden kan  
`56.21` den unser sublimiren ist   {clear, left margin: x}  
`56.22` nichts anders als subtiliren  
`56.23` das ist ein <dinck>  
`56.24` subtiler machen dieweil  

Holes:
- 56.07 <aschen>: first pass decoded *aschem*; the image shows the hand writing this form
- 56.23 <dinck>: first pass decoded *dingck*; the image shows the hand writing this form


## p.57

`57.01` aller wust uon einem dinge  
`57.02` hindan geschiden wirt den  
`57.03` die sublimatio philosophorum  
`57.04` dinet nur zu dem das die  
`57.05` unfixen teill uon den fixen  
`57.06` geschiden und aufgetriben  
`57.07` werden et sic uolumus quod  
`57.08` non separentur ab inuicem  
`57.09` sed mutuo figantur et remaneant  
`57.10` simul wie dan hermes  
`57.11` saget fac fixum uolatile  
`57.12` et uolatile fixum item nisi  
`57.13` fiant corpora incorpora  
`57.14` et econuerso nihil operamini  
`57.15` solches geschicht  
`57.16` alles in der erzelten philosophischen  
`57.17` sublimation  
`57.18` das bewert auch geber  
`57.19` do er saget tota perfectio  
`57.20` artis consistit in sublimatione  
`57.21` et in uase ac ignis  
`57.22` regimine quoniam in  
`57.23` ipsa sublimatione sunt  
`57.24` et habentur isti modi  

Holes: none


## p.68

`68.01` ut patet scilicet non modo   {clear, left margin: . .}  
`68.02` sublimatio sed et distillatio  
`68.03` ascensio et <descensio>  
`68.04` congelatio putrefactio  
`68.05` calcinatio inceratio  
`68.06` et tinctura alba et rubea  
`68.07` uno furno uno uase una uia  
`68.08` [?] usque ad eius finalem   {clear, left margin: m-}  
`68.09` conseruationem de quibus  
`68.10` philosophi ut sensus  
`68.11` obscurior fieret multa  
`68.12` scripserunt postquam autem  
`68.13` materia fuerit putrefacta  
`68.14` ad faciendum corpus  
`68.15` spirituale id est mercurium  
`68.16` quod tamen imposibile  
`68.17` est nisi in aere id est  
`68.18` per sublimationem philosophicam  
`68.19` et per putrefactionem  
`68.20` (word continued above)  
`68.21` nim nun [?] ermelten mercurium  
`68.22` solis und truckene  
`68.23` den auf einem warmen  
`68.24` sande in einer saubern glasschalen  

Holes:
- 68.03 <descensio>: first pass decoded *desb=ensio*; sign undecided on the image: THE? (blotted circle at the frame)
- 68.08 [?]: first pass decoded *linari*; the image shows the hand writing this form
- 68.21 [?]: first pass decoded *uill*; the image shows the hand writing this form


## p.69

`69.01` domit <keine> <feuchtigkeit>  
`69.02` darbei bleibe  
`69.03` als dan druck in durch  
`69.04` ein semisch leder dreimal  
`69.05` auf das allerrenigste! auf  
`69.06` das nichts frembdes dartzu  
`69.07` komme als den sublimir in  
`69.08` ubersich ein und tzwantzig  
`69.09` mall durch die arcana philosophorum  
`69.10` welche im wein  
`69.11` uerborgen ligen und uon dem  
`69.12` uleisigen spagyro heraus   [illustration fills the rest of the page: flask on a stand over fire, serpent inside; {clear, right margin: N: 11:}]  

Holes:
- 69.01 <keine>: first pass decoded *leine*; the image shows the hand writing this form
- 69.01 <feuchtigkeit>: first pass decoded *feuch=tigcleit*; the image shows the hand writing this form
- 69.05 allerrenigste!: the hand leaves out a letter (allerreinigste); the first-pass judge let it stand as S, but under the strict rule a word lacking a letter is a hole

