# Gerlach, *Occulta scripta chymica* (Wellcome MS.309), batch E (pp.30-39): German reading, second pass v1.0 (4 Dec 2026)

Second pass, not the figure of record. Malcolm McBratney's project, working with Claude (Anthropic). Every step was done by an AI reader; no person has checked the signs, the German or the English.

- **Transcription**: the frozen `blind/p20-178/E/BLIND.tsv`, with one image check applied (`IMAGE_CHECK_E.tsv`, 112 rows: all 72 doubt-marked signs and all 97 signs inside judged slips, 57 of them both; the reader knew the labels, so the check is not blind). The result is `BLIND_E_pass2.tsv`, frozen and stamped before any decode (`FREEZE_pass2_E.txt`, `stamp_E2_pass2/`). Images: full-size Wellcome IIIF scans 0033-0042 (3107-3241 x 5250 px, the native size and the ceiling of the public service).
- **The seven `#` signs** (judged N in the first pass, no lettered token) were viewed on the images after the decode (`IMAGE_CHECK_E_hash.tsv`, logged late in `RUN_RECORD.tsv`): six are section-end flourishes and are not counted as words; one (34.21) is an ampersand and stays a hole.
- **Key**: key_v3.1, unchanged; no rule fires on batch E (no QQ; R3-R5 are for other batches). The letters equal key_v2.
- **Words**: the first-pass word breaks of `blind/p20-178/E/reading.md` are kept (a word broken at a line end is printed once, on the line where it begins). Need = ceil(0.95 x words).
- **Marks**: plain word = read (period spelling kept: u for v, ck, tz, z for tz, y for i in Latin). `<word>` = hole: the decode gives another form, or the hand leaves out a letter (strict rule), and the sense is supplied. `[?]` = hole with no sense found. `(end mark)` = a section-end flourish, not a word. Clear-script text is not counted.
- **Strict rule** (README, 19 Nov 2026; batch L's main figure since 4 Dec 2026): a letter supplied inside a word makes the word a hole. Seven words are holes for this alone (spizen, tzwenzick, darfsu, philosophisce, gebrauhen, nac, margaritarm).
- p.30 and p.32 were 2 of the 10 pages of the key_v3 fresh-page test draw (`test/TEST_PAGES.tsv`); that test used the first-pass rows and judges, and this second pass does not change it. No key_v3.1 rule fires on E, so the test result is not touched by anything here.

## Count (second pass v1.0, strict)

| Page | Words | First pass: marked / read | Second pass: holes / read | Need | Passes |
|---|---|---|---|---|---|
| p.30 | 101 | 4 / 101 - 4 = 97 (96.0%) | 2 / 101 - 2 = 99 (98.0%) | 96 | yes |
| p.31 | 99 | 4 / 99 - 4 = 95 (96.0%) | 2 / 99 - 2 = 97 (98.0%) | 95 | yes |
| p.32 | 95 | 12 / 95 - 12 = 83 (87.4%) | 5 / 95 - 5 = 90 (94.7%) | 91 | no, 1 short |
| p.33 | 85 | 10 / 85 - 10 = 75 (88.2%) | 0 / 85 - 0 = 85 (100.0%) | 81 | yes |
| p.34 | 88 | 7 / 88 - 7 = 81 (92.0%) | 2 / 88 - 2 = 86 (97.7%) | 84 | yes |
| p.35 | 93 | 9 / 93 - 9 = 84 (90.3%) | 2 / 93 - 2 = 91 (97.8%) | 89 | yes |
| p.36 | 71 | 11 / 71 - 11 = 60 (84.5%) | 2 / 71 - 2 = 69 (97.2%) | 68 | yes |
| p.37 | 68 | 12 / 68 - 12 = 56 (82.4%) | 6 / 68 - 6 = 62 (91.2%) | 65 | no, 3 short |
| p.38 | 47 | 8 / 47 - 8 = 39 (83.0%) | 2 / 47 - 2 = 45 (95.7%) | 45 | yes |
| p.39 | 0 | no cipher | no cipher | - | - |
| All | 747 | 77 / 747 - 77 = 670 (89.69%) | 23 / 747 - 23 = 724 (96.92%) | 710 | **yes, 14 over** |

Words 101 + 99 + 95 + 85 + 88 + 93 + 71 + 68 + 47 = 747. Holes 2 + 2 + 5 + 0 + 2 + 2 + 2 + 6 + 2 = 23. Read 747 - 23 = 724. 724 / 747 = 0.96921 = 96.92%. Need ceil(0.95 x 747) = ceil(709.65) = 710; 724 - 710 = 14 over. The batch passes. First pass on its own marks (not strict, an upper figure; the six end marks left out of both): 4 + 4 + 12 + 10 + 7 + 9 + 11 + 12 + 8 = 77 marked; 747 - 77 = 670 = 89.69%.


## p.30

`30.01` braun roth ist so mache  
`30.02` dein glas auf und nim daruon  
`30.03` auf einer meser <spitzen>  
`30.04` und wirf es auf ein  
`30.05` gluendes silbern blech  
`30.06` wen es fleust wie ein  
`30.07` wachs und gehet in das silber  
`30.08` one rauch so hastu  
`30.09` das rechte aurum potabile  
`30.10` auf alle kranckheit  
`30.11` des menschen wie sie imer  
`30.12` mogen genandt werden  
`30.13` merck das du uon diesem  
`30.14` precipitat auf keine  
`30.15` kranckheit uber tzwen  
`30.16` gran eingibest do der  
`30.17` morbus nun nicht nachlasen  
`30.18` wolte so folge uber  
`30.19` ein zehen tage mit einem  
`30.20` andern mol mit drei gersten  
`30.21` korner schwer do  
`30.22` nun der morbus auch nicht  
`30.23` gar weichen wolt so  
`30.24` folge uber <tzwentzick>  

Holes:
- 30.03 <spitzen>: the hand leaves out a letter: decoded *spizen* (z confirmed on the image); strict rule
- 30.24 <tzwentzick>: the hand leaves out a letter: decoded *tzwenzick* (both z confirmed); strict rule


## p.31

`31.01` tage mit funf grann  
`31.02` und daruber <darfstu> nicht  
`31.03` schreiten dan es sei der  
`31.04` morbus so heftigck er  
`31.05` immer muglich sein kan  
`31.06` so wirt er durch diesen  
`31.07` precipitat auf diese  
`31.08` drei mal curiret (end mark)  
`31.09` item so du uon oberzeltem  
`31.10` mercurio solis precipitati  
`31.11` ein gran schwer  
`31.12` nimpst und schutest in  
`31.13` in ein mas weines so ferbet  
`31.14` sich diser wein in  
`31.15` eine rohte geleich einem  
`31.16` rubin und so du nu uon  
`31.17` diesem rothen wein trinckest  
`31.18` oder wem du daruon  
`31.19` zu trincken gibest dem  
`31.20` kan wider gift noch anders  
`31.21` in sein leib sich erhalten  
`31.22` nach uiel weniger <ubel>  
`31.23` ein kranckheit anstosen  
`31.24` darfest es nur  

Holes:
- 31.02 <darfstu>: the hand leaves out a letter: decoded *darfsu* (signs confirmed); strict rule
- 31.22 <ubel>: the hand writes *udel*: a d-type sign (circle with dot and rising tail) for b, confirmed (moderate)


## p.32

`32.01` auch in einem monat ein  
`32.02` mal gebrauchen dan es das  
`32.03` rechte <philosophische> aurum  
`32.04` potabile ist und im kein  
`32.05` anders kan <verglichen>  
`32.06` werden (end mark)  
`32.07` weiter so du disen precipitat  
`32.08` solis auf die metallen  
`32.09` <gebrauchen> wilt so  
`32.10` wise das ein teil dises precipitati  
`32.11` solis zehen  
`32.12` teil lunam oder <mercurium>  
`32.13` crudum der domit blei  
`32.14` coaguliret ist zu feinem  
`32.15` golde tingiret (end mark)  
`32.16` zum andern so du es zu einem  
`32.17` augment <gebrauchen>  
`32.18` wilt so procedir der gestalt  
`32.19` nim uon obgemelten  
`32.20` precipitat wie uiel  
`32.21` du wilt wige in wieuiel  
`32.22` er wiget setze im zu seines  
`32.23` mercurii solis auf  
`32.24` ein teil zehen teil das  

Holes:
- 32.03 <philosophische>: the hand leaves out a letter: decoded *philosophisce* (no h sign, confirmed); strict rule
- 32.05 <verglichen>: the hand writes *uorglichen*: vor- for ver-, the leo o confirmed
- 32.09 <gebrauchen>: the hand writes *gebracchen*: CC for the u sign, confirmed (no stem)
- 32.12 <mercurium>: the hand writes *merccrium*: CC for the u sign, confirmed (moderate)
- 32.17 <gebrauchen>: the hand leaves out a letter: decoded *gebrauhen* (no c sign, confirmed); strict rule


## p.33

`33.01` ist auf ein teil precipitati  
`33.02` zehen teil mercurii  
`33.03` solis thue in wieder  
`33.04` in ein rundes glas und fange  
`33.05` an zu precipitiren  
`33.06` wie im anfangck mit aller  
`33.07` gestalt so precipitiret  
`33.08` sichs alles zugleich  
`33.09` miteinander in uirzigck  
`33.10` tagen diser precipitat  
`33.11` tingiret auch ein teil  
`33.12` zehen teil unuolkomner metall  
`33.13` mer als im anfangck  
`33.14` solches multipliciren  
`33.15` kanstu so oft du wilst  
`33.16` mit dem mercurio solis uolpringen  
`33.17` und allemal mit  
`33.18` tzehen teilen uber setz  
`33.19` derhalben tingiret  
`33.20` es auch alle mal souiel  
`33.21` teil mer als du in der multiplication  
`33.22` hast zugesetzet  
`33.23` (end mark)  

Holes: none


## p.34

`34.01` wen du aber mit dem mercurio  
`34.02` solis nicht zufolgen  
`34.03` hetest dein augment  
`34.04` in eine quantite zu  
`34.05` bringen so wise das du den  
`34.06` mercurium crudum erstlich  
`34.07` fein purgirest  
`34.08` als dan so du <den> precipitat  
`34.09` solis domit augmentiren  
`34.10` wilt so nim halb so  
`34.11` schwer des mercurii crudi  
`34.12` auf den precipitat  
`34.13` solis und precipitir es  
`34.14` gleicher gestalt wie im  
`34.15` anfang geleret so precipitiret  
`34.16` sich dieser  
`34.17` mercurius crudus auch  
`34.18` in uirtzigck tagen und  
`34.19` so du es nun zum andern driten  
`34.20` uirten funften  
`34.21` sechsten sibenden [?] mal  
`34.22` mit dem mercurio crudo  
`34.23` augmentiren wilt  

Holes:
- 34.08 <den>: the hand writes *dan*: a clear square (a)
- 34.21 [?]: an ampersand (&) before 'mal', a sign not in Kohn's key (IMAGE_CHECK_E_hash.tsv); stays unread


## p.35

`35.01` so wise das du allemal  
`35.02` so so schwer der gantze  
`35.03` precipitat wiget das du  
`35.04` allemal so schwer mercurii  
`35.05` crudi magest zusetzen  
`35.06` alleine im anfangck  
`35.07` so du mit dem mercurio  
`35.08` crudo anfangest  
`35.09` das du nur den halben teil  
`35.10` mercurii crudi zusetzest  
`35.11` so du nun <nach> deinem  
`35.12` gefallen ein quantitet  
`35.13` des augments beisamen  
`35.14` hettest und etwas daruon  
`35.15` reduciren wilt so reducir  
`35.16` es mit <borras> den  
`35.17` es sich gar gerne lest  
`35.18` schmeltzen und wen du uon  
`35.19` dem werck nehemen wilt  
`35.20` es sei uiel oder wenigck  
`35.21` so setze allemal so  
`35.22` schwer mercurii crudi  
`35.23` purgati wider zu so  

Holes:
- 35.11 <nach>: the hand leaves out a letter: decoded *nac* (confirmed); strict rule
- 35.16 <borras>: the hand writes *borros*: leo o, confirmed


## p.36

`36.01` schwer der figirte precipitat  
`36.02` wiget und also  
`36.03` kanstu ein ewigck unaufhorendes  
`36.04` <augment> haben  
`36.05` welches du allemal in  
`36.06` uirzigck tagen daruon nemen  
`36.07` kanst und widerumb  
`36.08` wie obstehet augmentiren  
`36.09` (end mark) und wise auch sobalde  
`36.10` du es anfahest mit  
`36.11` dem mercurio crudo  
`36.12` zu augmentiren so tingiret  
`36.13` es nicht mer und  
`36.14` ist auch nichts mer in  
`36.15` der erznei zugebrauchen  
`36.16` (end mark)  
`36.17` <elixir> histericum  
`36.18` phedronis  
`36.19` {℞}{clear} florum leucoy uel  
`36.20` cheyri gelbe uiolen  
`36.21` roris marini lauendule  
`36.22` ana drachmas quinque  
`36.23` herbarum ocymi  

Holes:
- 36.04 <augment>: the hand writes *augmemt*: a clear asterisk (m) for n
- 36.17 <elixir>: the hand writes *eyixir* (heading): the Roman II (y) for l, confirmed


## p.37

`37.01` chariophyllati klein  
`37.02` basiligen [?]  
`37.03` saluie cuiusque untziam  
`37.04` semis radicum [?]  
`37.05` siue doronici alexandrini  
`37.06` untziam unam  
`37.07` et semis macis nucis <muscate>  
`37.08` cinamomi ana drachmas  
`37.09` duas charyophillorum  
`37.10` cubebarum uulgarium  
`37.11` ana drachmam unam  
`37.12` mastiches thuris  
`37.13` <myrrhe> ana drachmam semis  
`37.14` esentie uini tantum  
`37.15` ut palmam superemineat  
`37.16` hec mixta septies  
`37.17` e balneo prolicias  
`37.18` post sumas liquorem stillaticum  
`37.19` et temperes  
`37.20` cum puluere foliorum  
`37.21` <ophirici> auri numero  
`37.22` uiginti <margaritarum>  
`37.23` corallorum rubeorum  
`37.24` ana unziam unam granati  

Holes:
- 37.02 [?]: decoded *amoraty* (pass 1 *amoratm*; the last sign is the Roman II, y); no sense (perhaps amaraci, not credited)
- 37.04 [?]: decoded *tarnabady* (pass 1 *tarnabadm*; last sign Roman II); drug name not identified
- 37.07 <muscate>: the hand writes *muscwte*: a slanted box (w), confirmed (moderate)
- 37.13 <myrrhe>: the hand writes *myrxhe*: the looped L (x) for the second r, confirmed
- 37.21 <ophirici>: the hand writes *ophirizi*: the z sign (ZH) for c
- 37.22 <margaritarum>: the hand leaves out a letter: decoded *margaritarm* (confirmed); strict rule


## p.38

`38.01` rubini carniole ana  
`38.02` unziam semis maceres  
`38.03` per mensem in balneo  
`38.04` et <postea> more chimico  
`38.05` oleum a flegmate separes  
`38.06` dosis drei oder uier  
`38.07` tropflein in maluasier  
`38.08` es temperiret alle  
`38.09` grobheit in [?] leibes bringet  
`38.10` die mutter an allen  
`38.11` nachtheil in ir naturlich  
`38.12` wesen nichts  
`38.13` auf der welt ausgenomen  

Holes:
- 38.04 <postea>: the hand writes *posteo*: leo o for a, confirmed
- 38.09 [?]: decoded *m*: a lone asterisk between commas, on the page (confirmed); a word left short by the scribe


## p.39

No cipher on this page (no decoded text).

