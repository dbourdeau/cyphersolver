# Gerlach, *Occulta scripta chymica* (Wellcome MS.309), batch H (pp.70-79): German reading, second pass v1.1 (4 Dec 2026)

Second pass, not the figure of record. Malcolm McBratney's project (Code Breaking), working with Claude (Anthropic). Every step was done by an AI reader; no person has checked the signs, the German or the English.

- **Transcription**: the frozen `blind/p20-178/H/BLIND.tsv` (unchanged, md5 c1e2485d...), with one image check applied: all 91 doubt-marked signs, every sign tied to a judged slip (115 notes of the first-pass reading, 123 signs; 74 of them not doubt-marked; H has no `=?` and no `#`; the 3 `[...]` unknown units are among the slip signs), and one SEVEN found not on the page beside a target, on the full-size Wellcome images (scans 0063-0072, 3088-3343 x 5250 px, plain GET, `FETCH_LOG.txt`). The reader knew the labels, so the check was not blind. Result: `IMAGE_CHECK_H.tsv` (166 rows), `BLIND_H_pass2.tsv` (95 token edits), frozen before decoding (`FREEZE_pass2_H.txt`, stamp `freeze_pass2/stamps/`).
- **Key**: key_v3.1, unchanged. Its rule R4 (batch H MM = s, the S3 shape) fires on all 39 MM; R1 does not fire (every QQ stands before a u). p.76 was one of the ten pages of the key_v3 fresh-page test draw (`test/TEST_PAGES.tsv`); R4's build evidence came from the other H pages ("H: 31 of 32 MM are s").
- **Shape calls in this hand** (each seen at native resolution beside the same pages):
  - q = a reversed 3 with a curved top, a lower bowl and a middle bar (Kohn's QQ), written SEVENX? 21 times; p = a 7 with a flat top, a straight stem and a crossbar through it (SEVENX; 72.01 'philosophi', 76.01 'putrefaction', 74.07 'lapidem').
  - x = the Jupiter-like sign (a 2-curve crossed by a stem; key_v3's 4X), written 4C? 7 times: 'ex' x4, 'dixerunt', 'extractio', 'auxilio'.
  - SIG + 7 written close = de, written ARW? ('den' 75.03, 75.14; 'werden' 75.17, 78.17; 'unde' 78.09; 'der' 79.17); ARW proper is the o joined by a level bar to a flat 7.
  - k = an o with a stroke rising to a peak (OAR), written OL ('kosten' 70.09, 'kan' 71.01, 'feuchtikeit' 78.08) or ARW ('mercken' 75.07, 'zirckel' 75.03, 'uorkere' 76.20).
  - n = an upright H with one bar, written HASH 6 times; m (HASH) is the slanted double-barred #.
  - MM = the S3 shape (pi with a flat overhanging top) on every slip MM checked (38); R4 reads it s.
  - The first-pass reader doubled one pair: 70.11 has one sign (ARW) before the run-on mark, not ARW SEVEN ('gradibus').
- **Words**: the first-pass word breaks of `blind/p20-178/H/reading.md` are kept (928 words; editorial notes and `{clear}` text are not words). Strict rule: a word is read only if the key_v3.1 decode gives it; a word the hand writes in another form, a word standing on an undecided sign, and a word with a letter the hand left out are holes. Need = ceil(0.95 x words).

Marks: plain word = read; `<word>` = hole, the image shows the hand writing another form (the sense is supplied, not read); `word?` = hole on a sign undecided on the image; `[?]` = hole, no sense. Each page lists its holes with the pass-2 decode.

## Count (second pass v1.1; frozen `count_H_pass2.md` in `freeze_count_v1_1/`; v1.1 makes 78.23 'der' a hole: it stands on a sign undecided under the ink blot)

| Page | Words | Holes | Read | Share | Need (ceil 0.95 x words) | Passes |
|---|---|---|---|---|---|---|
| p.70 | 93 | 3 | 93 - 3 = 90 | 96.8% | 89 | yes |
| p.71 | 22 | 2 | 22 - 2 = 20 | 90.9% | 21 | no, 1 short |
| p.72 | 94 | 0 | 94 - 0 = 94 | 100.0% | 90 | yes |
| p.73 | 75 | 1 | 75 - 1 = 74 | 98.7% | 72 | yes |
| p.74 | 79 | 2 | 79 - 2 = 77 | 97.5% | 76 | yes |
| p.75 | 115 | 3 | 115 - 3 = 112 | 97.4% | 110 | yes |
| p.76 | 101 | 5 | 101 - 5 = 96 | 95.0% | 96 | yes |
| p.77 | 121 | 3 | 121 - 3 = 118 | 97.5% | 115 | yes |
| p.78 | 129 | 5 | 129 - 5 = 124 | 96.1% | 123 | yes |
| p.79 | 99 | 6 | 99 - 6 = 93 | 93.9% | 95 | no, 2 short |
| All | 928 | 30 | 928 - 30 = 898 | 96.77% | 882 | yes |

Holes by kind: hand form 21, key rule R4 1, undecided: illegible at IIIF ceiling 1, undecided: needs-physical-access 7

## Reading

## p.70

`70.01` bracht und bereitet werden  
`70.02` muesen als dan so hastu den  
`70.03` rechten lebendigen mercurium  
`70.04` philosophorum mit  
`70.05` welchem alle dein operation  
`70.06` soll angefangen und geendet  
`70.07` werden den auserhalb  
`70.08` dises <mercurs> ist alle muhe  
`70.09` kosten und arbeit uorgblich  
`70.10` wen du nun dise ueram  
`70.11` materiam zu weittern gradibus  
`70.12` der perfection bringen  
`70.13` wilst so tue solchen  
`70.14` mercurium solis ohne  
`70.15` einigen zusatz per se in  
`70.16` ein starck christallin  
`70.17` glas welches dartzu formiret  
`70.18` sein soll als du <s>  
`70.19` weist sonderlich aber <bstrachte>  
`70.20` die grose des glases  
`70.21` woll noch astrologischer  
`70.22` art domit die materia  
`70.23` darinnen sein speram  
`70.24` durchlaufen kan und sich  

Holes:
- 70.08 <mercurs>: pass-2 decode *mercurf*; the image shows the hand writing this form
- 70.18 <s>: pass-2 decode *s*; the image shows the hand writing this form
- 70.19 <bstrachte>: pass-2 decode *bstrachte*; the image shows the hand writing this form


## p.71

`71.01` geburlich bewegen kan  
`71.02` sigillir es fleisig  
`71.03` cum sigillo hermetis? hernachmals  
`71.04` setze dis glas  
`71.05` <mit> dem instrument welches  
`71.06` nach dartzu gehoret in sein  

Holes:
- 71.03 hermetis?: pass-2 decode *hermetws*; sign undecided on the image, illegible at IIIF ceiling: 8 with a faded left half or 3 (71 L03)
- 71.05 <mit>: pass-2 decode *mat*; the image shows the hand writing this form


## p.72

`72.01` gburlich philosophisch  
`72.02` feur und regir solch feur  
`72.03` ordentlicher und bequemer  
`72.04` weise so wirt solcher mercurius  
`72.05` solis innerthalb  
`72.06` acht oder zehen tagen anfangen  
`72.07` sich zu soluiren und  
`72.08` wirt uon mittels solcher  
`72.09` uaporosischer und steter  
`72.10` werme allentzlich in ein  
`72.11` philosophisch waser zu  
`72.12` gehen derohalben so merck  
`72.13` das das instrument darin  
`72.14` das glas stehet mit fleis  
`72.15` zugerichtet sei auf  
`72.16` das auch das uaporosische  
`72.17` feur recht der natur  
`72.18` nach mag operiren und eines  
`72.19` das ander bewegen kan  
`72.20` wise auch das der dreifus  
`72.21` so in dem instrument  
`72.22` ist mit baumwolle mues  
`72.23` umbleget sein domit das  
`72.24` glas fein sanfte drauf  

Holes: none


## p.73

`73.01` ruhen kan als dan procidir  
`73.02` mit dem uaporosischen  
`73.03` feur one unterlas so wirdt  
`73.04` mit solchem steten kochen  
`73.05` der mercurius solis zue  
`73.06` einem schonen herlichenn  
`73.07` durchsichtigen waser gleich  
`73.08` einer christallen also  
`73.09` sicht unser philosophisch  
`73.10` waser wie dan die philosophi  
`73.11` sagen  
`73.12` unica per totum aqua quot  
`73.13` fit coquendo recoquendo  
`73.14` et iterum coquendo du darfst  
`73.15` aber das glas gar nicht  
`73.16` ofnen wider uor oder nach  
`73.17` der solution den du uerterbest  
`73.18` das <werck> solt  
`73.19` es derhalben fur und fur  

Holes:
- 73.18 <werck>: pass-2 decode *wergck*; the image shows the hand writing this form


## p.74

`74.01` in solchem <instrument> stehen  
`74.02` lasen desgleichen in  
`74.03` solchem regimine ignis bis  
`74.04` ich weitter daruon schreibe  
`74.05` wie den die philosophi sagen  
`74.06` suficit tibi semel lapidem  
`74.07` in nostro uase ponere  
`74.08` et claudere quousque  
`74.09` totum compleatur magisterium  
`74.10` item alibi super omne  
`74.11` mirum est quod uno igne uno  
`74.12` uase <fit> distillatio sublimatio  
`74.13` mortificatio calcinatio  
`74.14` dealbatio rubificatio  
`74.15` fusio cum solutionibus  
`74.16` so nun die materiam  
`74.17` in solchem philosophischen  
`74.18` und uaporosischen feur  
`74.19` gehalten wirt eruolget  
`74.20` eigentlich uera solutio  
`74.21` und was soluiret das  
`74.22` wirt luftig und steiget  

Holes:
- 74.01 <instrument>: pass-2 decode *instrumet*; the image shows the hand writing this form
- 74.12 <fit>: pass-2 decode *fot*; the image shows the hand writing this form


## p.75

`75.01` in sein speram algmachsam  
`75.02` sich erhebende und legt  
`75.03` sich oben in den zirckel  
`75.04` des glases an wie ein taue  
`75.05` doch nicht alles auf ein mal  
`75.06` sondern allentzlich das  
`75.07` man es auch kaum mercken  
`75.08` kan den es steiget allein  
`75.09` durch [?] in die hohe wie ein  
`75.10` taue den es fleust nicht am  
`75.11` glase wie ein gemein waser  
`75.12` und in solcher solution welche  
`75.13` dan solutio remota  
`75.14` uon den philosophis genent  
`75.15` wirt derhalben mus der corper  
`75.16` in <sich> selber gebrochen  
`75.17` werden <wie> die turba saget er  
`75.18` soluiret sich selber er sublimiret  
`75.19` sich selber totet  
`75.20` sich selber und machet sich  
`75.21` wider lebendig nostra contritio  
`75.22` non fit manibus sed  
`75.23` decoctione id est putrefactione  
`75.24` und also wirt allein  
`75.25` die solutio durch  

Holes:
- 75.09 [?]: pass-2 decode *an*; the image shows the hand writing this form
- 75.16 <sich>: pass-2 decode *soch*; the image shows the hand writing this form
- 75.17 <wie>: pass-2 decode *woe*; the image shows the hand writing this form


## p.76

`76.01` die putrefaction nam opere  
`76.02` nostro putrefactio est necesaria  
`76.03` quia nunquam fit aliquid  
`76.04` natum uel crescens  
`76.05` nec animatum nisi post putrfactionem  
`76.06` et si putridum non  
`76.07` fuerit non poterit solui et  
`76.08` si solutum non fuerit ad nihilum  
`76.09` redigitur was aber  
`76.10` in disem <werck> die putrefaction  
`76.11` ausrichtet ist nicht?  
`76.12` genugcksam zuerzelen  
`76.13` den es mus auch die scheidunge?  
`76.14` der elementen dardurch  
`76.15` uerbracht werden welches  
`76.16` sonst keines weges geschehen  
`76.17` kan den die naturliche  
`76.18` werme treibet die element for?  
`76.19` auf das sich eines in das ander  
`76.20` uorkere und ist solche  
`76.21` scheidunge nichts anders  
`76.22` als ein uerenderung irer  
`76.23` natur also das aus waser  
`76.24` luft? aus luft feur aus  

Holes:
- 76.10 <werck>: pass-2 decode *wergck*; the sign before the CC is a small o with a level bar (undecided ARW/SIG); no reading of it gives 'werck': 'wergck' (as 73.18, where the ARW is clear) or 'werdck'
- 76.11 nicht?: pass-2 decode *nibht*; sign undecided on the image, needs-physical-access: the frame rule runs over the circle; c (cross) or b (bar only) (76 L11)
- 76.13 scheidunge?: pass-2 decode *schemunge*; sign undecided on the image, needs-physical-access: smudged, overwritten sign (76 L13)
- 76.18 for?: pass-2 decode *for_*; sign undecided on the image, needs-physical-access: looped sign crossing the frame rule (76 L18)
- 76.24 luft?: pass-2 decode *lut*; sign undecided on the image, needs-physical-access: the scribe's heavy correction over the sign (76 L24)


## p.77

`77.01` feur widerumb erden generiret  
`77.02` wirt unde aristoteles cum  
`77.03` habueris aquam ex aere et aerem  
`77.04` ex igne et ignem ex terra  
`77.05` tunc habebis plenam artem  
`77.06` darumb auch die elementa nur  
`77.07` uerandert und keines weges uon  
`77.08` einander geschiden werden aber  
`77.09` umb irer enderung halben nennet  
`77.10` man es eine scheidunge welche  
`77.11` doch die natur on allen  
`77.12` tzwitracht widerumb einigett  
`77.13` den ein ieders dominiret zue  
`77.14` seiner zeit und eilet zuuolbringen  
`77.15` sein operation auf das  
`77.16` was herlichers draus werde  
`77.17` das also in disem <werck> corper  
`77.18` seele und geist geschiden  
`77.19` werden den der geist furet  
`77.20` die seele <auf> den corper  
`77.21` und ist der geist der selen  
`77.22` stuel darein sie ruet ideo  
`77.23` dixerunt philosophi lapis  
`77.24` noster est ex corpore  
`77.25` anima et <spiritu> weil dan  
`77.26` durch solche stete unaufhorende  

Holes:
- 77.17 <werck>: pass-2 decode *wergck*; as 76.10
- 77.20 <auf>: pass-2 decode *aus*; key_v3.1 R4 reads this MM as s, giving 'aus'; the line wants 'auf' ('der geist furet die seele auf den corper'); the one MM of batch H that R4's build note counts as not s (31 of 32). The sign was not a target of the image check
- 77.25 <spiritu>: pass-2 decode *spiratu*; the image shows the hand writing this form


## p.78

`78.01` werme oder putrefaction  
`78.02` die philosophica solutio gschicht  
`78.03` und sich der corper zu  
`78.04` waser geben haben die philosophi  
`78.05` gesaget unica tantum aqua  
`78.06` per totum den die feuchtigeit  
`78.07` uom geist ist alles waser  
`78.08` und die feuchtikeit uon der seelen  
`78.09` ist alles ein oleum unde  
`78.10` dicunt uapor unctuosus est lapis  
`78.11` noster darumb ist die sel  
`78.12` ein bandt des geistes <gleich>  
`78.13` wie der geist ein bant der selen  
`78.14` ist nach dennest so ist das  
`78.15` bandt nichts ggen dem bant  
`78.16` der natur merck das es alles  
`78.17` zue waser werden mues  
`78.18` so du anderst recht procediren  
`78.19` wilt unde philosophi soluite  
`78.20` corpora in argentum uiuum  
`78.21` nostrum quod est aqua  
`78.22` magistery et fit aqua permauens  
`78.23` dan gleich wie in der? erschafunge  
`78.24` der welt alls? waser  
`78.25` gewesen und der geist gottes  
`78.26` drauf geschwebet <also>  
`78.27` ist es auch <anfengllich>  

Holes:
- 78.12 <gleich>: pass-2 decode *dleich*; the image shows the hand writing this form
- 78.23 der?: pass-2 decode *der*; sign undecided on the image, needs-physical-access: the SIG? sits under the large ink blot (78 L23); added in v1.1
- 78.24 alls?: pass-2 decode *all_s*; sign undecided on the image, needs-physical-access: ink blot (78 L24)
- 78.26 <also>: pass-2 decode *alo*; the image shows the hand writing this form
- 78.27 <anfengllich>: pass-2 decode *anfengcllich*; the CC and the double OL are confirmed on the image ('anfengcllich'); the undecided small o before the CC cannot make the word read


## p.79

`79.01` dises <wercks> in der solution  
`79.02` den es steiget auf und abe wertz  
`79.03` bis so lange es seinen corper gar  
`79.04` soluiret hat in ein schon  
`79.05` durchsichtig christallisch  
`79.06` waser und? dicunt tota operatio  
`79.07` nostra <non> est aliud nisi extractio  
`79.08` aque <de> terra et huius aque  
`79.09` super terram dimisio donec terra  
`79.10` putrescat hec enim terra  
`79.11` cum aqua putrescit mundificatur  
`79.12` que cum mundata fuerit  
`79.13` auxilio diuinitatis totum  
`79.14` magisterium dirigetur auch  
`79.15` ist unser stein nichts anders  
`79.16` als ein uapor oder tunst welcher  
`79.17` der luft genennet wirt  
`79.18` der den allentzlich in die hohe  
`79.19` uon dem corporalischen  
`79.20` mercurio gestigen sich in  
`79.21` die <rund> der <spera> gehalten  

Holes:
- 79.01 <wercks>: pass-2 decode *wergcks*; as 76.10
- 79.06 und?: pass-2 decode *und_*; sign undecided on the image, needs-physical-access: ink blot after 'und'; whether a sign is under it (79 L06)
- 79.07 <non>: pass-2 decode *ton*; the first sign is an A-like lambda with a crossbar (LAM or DEL, undecided); neither gives 'non'
- 79.08 <de>: pass-2 decode *d*; the image shows the hand writing this form
- 79.21 <rund>: pass-2 decode *runk*; the image shows the hand writing this form
- 79.21 <spera>: pass-2 decode *sera*; no p sign stands between the PI and the overwritten sign; the hand leaves out the p whatever the overwritten sign is

