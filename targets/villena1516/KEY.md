# Key of the García-Villena code, 1516 (rebuilt from the letter)

A word-for-word code: every word of the letter is replaced by an ordinary Castilian word (`vadillo` = que, `gracioso` = de,
`torcato` = por). The common words have two or three covers. One cover carries every form of its word: `hornazo` is escribe,
escriba and escribir, `querido` is mucho and mucha. The reading chooses the form from the sentence; `forms.tsv` lists the words
where it differs from this table. Small signs after the cover add the ending (`SR` -n, `x` -s, `mr` -r; at 1.45, 1.47 and 4R.64
`mr` stands where the word needs -s). Words that were not in the code are written in clear, or built from a stem in clear and a cover
used as a syllable. Names, and some words that would give the matter away, are in graphic signs (SIGNS.md).

The same table in a form for programs is `key.json`; `decode.py` applies it to `transcription.txt`.

## The list was made in the order of the alphabet

The first letter of a cover tells the first letter of the plain word. The covers were dealt out in alphabetical order:
the words in **a-** got covers in b-, those in **b-** covers in e-, those in **c-** covers in f-, and so on. The initials
c-, d- and p- were kept for other things.

| plain word begins with | a | b, v | c | d | e | f | g | h | i, y | l | m | n | o | p | q | r | s | t | v |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cover begins with | b (v) | e | f | g | h | j | l | m | n | o | q | r | s | t | v (b) | z | x | a | l |

| cover begins with | used for |
|---|---|
| c | persons and lands only (carnero, cordero, cabrito, cordon ...) |
| d | numbers and time (delarca, delpor, din ...); also `deudo` and `dura`, two persons |
| p | a few covers outside the order (`pessillo` = Castilla) |

Some persons and lands have covers in a-, outside the order: `alinde` cardenal, `alualate` embaxador, `albanega` Aragón, `astorga` Nápoles,
`alicante` Papa.

This was noticed when 207 covers had a value. 162 of them (78 %) had the commonest initial of their class; the same values
dealt out at random give 47 ± 3 (20,000 trials, best 59). The table above was made from those values. Another 97 values were only
probable at that hour and had no part in it: 54 of them fit it, 7 ± 3 at random (best 20). From then on the order was used to choose
among the words for a rare cover. In the finished key 310 of 324 word covers follow the table, but this is no test, because the order
helped to choose the rare ones. `gallina` = alguno, `honbre` = luego and the other exceptions are kept because their sentences leave no
doubt. Covers in el- stand for forms of *bueno* and *bien* (`elnecio`, `elcuchillo`, `elbeber`, `el_abad`).
All these figures come from `scripts/rule_test.py`.

Places are counted without the passage that the writer copied twice.

## Persons and lands (sure)

| plain | cover, places |
|---|---|
| Aragón | `albanega` 2 |
| cardenal | `alinde` 18 |
| Castilla | `pessillo` 12, `canastilla` 2 |
| embaxador | `alualate` 36 |
| Emperador | `cordero` 15 |
| Francia | `cordon` 8 |
| Infante | `noeꝭfalta` 3 |
| la Reina | `cabrito` 6 |
| Nápoles | `astorga` 5 |
| Papa | `alicante` 1 |
| reina | `zaffa` 2 |
| rey Felipe | `cadroneꝭ` 6 |
| rey Fernando | `carnero` 20 |
| vuestra señoría | `cinta` 42 |
| Xevres | `quartago` 26 |

## Endings and syllables (sure)

Written after a word to give its form, or inside a word that has no cover of its own.

| plain | cover, places |
|---|---|
| -ba | `ba` 2 |
| con | `fui` 52, `fua` 1 |
| do | `p~d` 3 |
| -do | `8d` 1 |
| e | `ħ` 5, `hi` 2 |
| -er | `pur` 1 |
| ía | `z` 3, `tz` 2, `z9` 1 |
| -l | `R` 1 |
| -n | `SR` 64, `S9` 1 |
| qui | `val` 5 |
| -r | `mr` 23 |
| -s | `x` 32 |
| ta | `x4` 1 |
| -to | `xbd` 7 |
| -ve | `≠p` 1, `≠ħ` 1 |
| vi | `lentulo` 9 |

## Words (sure), by plain word

| plain | cover, places |
|---|---|
| a | `4` 138 |
| abril | `diapalma` 3 |
| acá | `biꝭ` 39 |
| agora | `bin` 20 |
| agravio | `bunsan` 1 |
| al | `bota` 67 |
| algún | `vailui` 5 |
| alguna | `beni` 8 |
| alguno | `gallina` 3, `belfa` 2 |
| allá | `boꝭ` 43 |
| amigo | `bernabe` 3 |
| amistad | `bur` 4 |
| anda | `vuitre` 3 |
| antes | `bil` 6, `virote` 1 |
| aquí | `biny` 24 |
| aun | `bum` 8 |
| avía | `bersane` 4 |
| aviso | `botihuela` 11 |
| ay | `ay` 11 |
| bien | `elnecio` 48 |
| bienes | `el_abad` 1 |
| buena | `elcuchillo` 6, `elbeber` 1 |
| cada | `for` 2 |
| cámara | `fosado` 2 |
| carta | `francia` 2 |
| cartas | `fruta` 4 |
| casamiento | `frutera` 2 |
| castellano | `falsete` 3 |
| causa | `fare` 7, `falda` 1 |
| cierto | `fuente` 13 |
| como | `falsa` 32 |
| con él | `fan` 14 |
| concierto | `fumo` 2 |
| conde | `fur` 3 |
| consejo | `familiar` 4 |
| contento | `fol` 4 |
| contra | `frei` 3 |
| contrario | `frai` 3 |
| conviene | `furtado` 10 |
| correo | `fruto` 6 |
| cosa | `faisaneꝭ` 35 |
| cosas | `francisco` 23 |
| crédito | `foꝭ` 2 |
| cree | `fulano` 10 |
| creo | `familia` 19 |
| daño | `gon` 3 |
| de | `gracioso` 257 |
| del | `galuan` 54 |
| delante | `garcia` 12 |
| dellos | `gordo` 4 |
| despacho | `golosaꝭ` 4 |
| después | `guzman` 6 |
| deve | `gra` 22 |
| dezir | `galuano` 3 |
| día | `delfa` 2 |
| días | `delpor` 7 |
| dicho | `guante` 7 |
| diese | `gro` 2 |
| diferencia | `gul` 2 |
| diga | `gace` 1 |
| digo | `gan` 13 |
| dilación | `gin` 1 |
| dinero | `guivarica` 3 |
| dize | `gri` 13, `guanteꝭ` 6, `graciosa` 6, `giraldina` 3 |
| dizen | `gri~` 1 |
| don | `gaipo` 4 |
| donde | `gaꝭ` 4 |
| dos | `delicado` 5 |
| ducados | `galaneꝭ` 1 |
| el | `hotalua` 113 |
| ella | `hex` 6 |
| ello | `hum` 21 |
| ellos | `hotineda` 5 |
| embió | `honffubia` 6 |
| en | `hiꝭ` 120, `hur` 6, `hra` 1 |
| en ello | `hol` 4 |
| es | `huꝭ` 53, `hurtado` 1 |
| escriba | `hornilla` 2 |
| escribe | `hornazo` 5 |
| escribir | `hal` 16, `hornizes` 1 |
| escribo | `hox` 2 |
| escrito | `hiessa` 3 |
| esperança | `hormiguilla` 1 |
| está | `hul` 41, `hin` 5, `ha` 3, `hachero` 1 |
| están | `haꝭ` 2 |
| estar | `hon` 4 |
| esto | `han` 50, `hiñ` 2, `hax` 1 |
| fasta | `jun9` 2 |
| favor | `juan_ao` 3 |
| fue | `jugando` 4 |
| fueron | `juro` 4 |
| fuese | `juan_ss` 3 |
| gana | `librazo` 3 |
| ganar | `leuꝭ` 3 |
| gente | `libra` 3 |
| governar | `longbardo` 3 |
| govierna | `lonbardia` 3 |
| gran | `liꝭ` 13 |
| grandes | `loꝭ` 12 |
| habla | `marina` 5, `mor` 4 |
| hablo | `mirico` 7 |
| habló | `mirazon` 3 |
| haga | `mil` 1 |
| hallar | `mur` 4 |
| hará | `milmanda` 2 |
| haría | `molio` 3 |
| haze | `mincheto` 13, `mollar` 4, `malbabisca` 1, `molinico` 1, `moluyo` 1 |
| hazer | `malbabisco` 8, `mquolicto` 1 |
| hazía | `mote` 2 |
| hecha | `maꝭ` 1 |
| hecho | `maluenda` 13 |
| hizo | `media` 1, `millero` 1 |
| junta | `natura` 3 |
| justicia | `nigaldo` 3 |
| la | `obo` 71 |
| largo | `onbrecico` 5 |
| las | `oydo` 30, `oboꝭ` 1 |
| le | `ogi` 76 |
| lexos | `ogal` 1 |
| licencia | `onebli` 1 |
| llegando | `obe` 1 |
| lleva | `osazo` 3 |
| lo | `ogil` 112 |
| los | `oyo` 61 |
| luego | `honbre` 7, `obre` 1 |
| mal | `quinon` 24 |
| mandado | `qua` 3 |
| mandó | `que_cebada` 4 |
| manera | `quepo` 4, `quer` 3, `quinꝭ` 2 |
| mano | `qued` 7, `quad` 1 |
| março | `diaquilon` 1 |
| más | `quinonero` 21 |
| me | `quor` 19 |
| mejor | `quiquin` 9 |
| mejoría | `quiquintz` 1 |
| memoria | `quipo` 7 |
| merced | `quinoneꝭ` 2 |
| mes | `querer` 1 |
| mi | `quadernillo` 6 |
| mire | `quir` 6 |
| muchas | `quistion` 7, `quinaꝭ` 1 |
| mucho | `querido` 43 |
| muchos | `quina` 3 |
| mudança | `quid` 2 |
| muerto | `quilar` 1 |
| muestra | `quon` 2 |
| muger | `quesilloꝭ` 1 |
| mundo | `queritaꝭ` 1 |
| murió | `quiꝭ` 1 |
| muy | `quan` 4 |
| negociar | `revecario` 2 |
| negocio | `reneꝭ` 2 |
| negocios | `ranquo` 14 |
| ni | `m` 22 |
| ninguna | `retora` 12 |
| ninguno | `Rubio` 2 |
| no | `ribera` 95 |
| nombre | `Reta` 1 |
| nuestro | `renegon` 2 |
| o | `O` 17, `d` 2 |
| otra | `siꝭ` 2 |
| otra vez | `sanson` 2 |
| otro | `salamanca` 11 |
| otros | `salero` 19 |
| oy | `din` 2 |
| oye | `serenose` 5 |
| palabras | `tap` 11 |
| para | `torcon` 49 |
| parece | `tol` 26, `tef` 1 |
| parecer | `tar` 5, `tari` 1 |
| parte | `tir` 9 |
| pasa | `tabel` 7 |
| passa | `tabol` 1 |
| pena | `tieꝭ` 1 |
| pero | `tacendi` 19 |
| persona | `tuꝭ` 10 |
| pesa | `templaron` 3 |
| pide | `tenpero` 2 |
| piensa | `tiba` 3 |
| plazer | `tapial` 3 |
| poco | `talantejo` 4 |
| podría | `toribio` 4 |
| pone | `ton` 3 |
| poner | `tor` 6 |
| por | `torcato` 111 |
| preguntó | `tabox` 1 |
| presente | `tenaza` 5 |
| primero | `tul` 2, `tarun` 1, `tararium` 1 |
| privados | `tinaja` 4 |
| provea | `tax` 1 |
| provechoso | `talante` 6 |
| proveer | `tex` 12 |
| proveydo | `tur` 6 |
| pueblo | `taren` 1 |
| pueda | `tox` 5 |
| puede | `tabax` 9, `tif` 1 |
| pues | `tinterico` 3 |
| puesto | `tacendo` 2 |
| qual | `vado` 4 |
| quales | `voleo` 2 |
| quando | `vallejo` 3 |
| quanto | `bolmo` 3 |
| que | `vadillo` 416, `vadi` 1 |
| queda | `velde` 2 |
| quien | `valverde` 4 |
| quiere | `bal` 7, `bancazo` 7, `buꝭ` 6, `vanesto` 4 |
| quiso | `vale` 3 |
| razón | `zin` 6 |
| recibió | `zorrillo` 3 |
| remedio | `zaꝭ` 3 |
| respondió | `zarzon` 2 |
| rey | `zol` 77 |
| reyno | `ziꝭ` 8, `zil` 1 |
| rogó | `zenpa` 3 |
| sabe | `xon` 4 |
| saber | `xirel` 10, `xan` 8 |
| se | `xpobalico` 114 |
| sé | `xin` 3 |
| según | `xedraqueꝭ` 3 |
| señor | `xeme` 6 |
| señores | `xema` 8 |
| sepa | `xaro` 2 |
| ser | `xpobalazo` 6 |
| será | `xpobal` 9 |
| servicio | `xertoreꝭ` 8 |
| servidores | `xifo` 8 |
| si | `xaffo` 80 |
| siempre | `xpobalejo` 4 |
| siente | `xacobe` 3 |
| sigue | `xaralejo` 1 |
| sobre | `xemiꝭ` 20 |
| son | `xacaco` 9 |
| sospecha | `xaluegar` 2 |
| su | `xef` 38 |
| sus | `xaf` 25 |
| tan | `arope` 14, `assope` 12 |
| tanto | `artoꝭ` 1, `arte` 1 |
| tener | `azebo` 9 |
| tenga | `ableꝭ` 5 |
| tengo | `abeꝭ` 12 |
| tenía | `almjf` 4 |
| teniendo | `azredo` 1 |
| términos | `ayxo` 2 |
| tiempo | `acerca` 6, `alfarazo` 1, `alfarazos` 1 |
| tiene | `amargo` 29, `adelfa` 1, `azedo` 1 |
| tierra | `abuꝭ` 2 |
| toca | `aycarne` 1 |
| toda | `amargura` 1 |
| todas | `alfarico` 8 |
| todo | `alfaro` 33, `aba` 2, `ada` 1 |
| toma | `ayxlea` 2 |
| tomó | `almof` 2 |
| tuvo | `amarillo` 5 |
| un | `lagarejo` 5 |
| una | `vna` 6 |
| unos | `leoneꝭ` 1 |
| va | `lebreleꝭ` 7 |
| vale | `lozanico` 2 |
| vea | `lebrel` 5 |
| veinte | `delarca` 1 |
| venir | `labor` 2, `lem` 1 |
| veo | `ligose` 2 |
| vezes | `labar` 5 |
| vino | `lacendmu` 5, `lanprencz` 1 |
| viso | `biso` 2 |
| visto | `lagunaꝭ` 2 |
| voluntad | `latrra` 8, `liencoꝭ` 2 |
| y | `S` 248, `2` 2 |
| ya | `naꝭ` 4 |
| yda | `mo` 3 |
| yo | `noguera` 13 |
| yr | `nonbralde` 10 |

## Sure values that stand on one place

What each of them rests on. "Blind test" is `scripts/blind_test.tsv`: the cover was hidden and two language models ranked 16,664 words in the gap.

| cover | value | place | rests on |
|---|---|---|---|
| `8d` | -do | 2L.8 | completes a word: `hul 8d` *esta-do* |
| `≠p` | -ve | 2L.11 | completes a word: `gracioso ≠p` *de-ve* |
| `≠ħ` | -ve | 2R.5 | completes a word: `lentulo ≠ħ` *vi-ve* |
| `ada` | todo | 4L.57 | blind test: best of all words |
| `adelfa` | tiene | 4R.47 | blind test: best of all words |
| `alfarazo` | tiempo | 4R.47 | blind test: best of all words |
| `alfarazos` | tiempo | 1.24 | blind test: best of all words |
| `alicante` | Papa | 3L.41 | the king asks him for *el* CAPELO *de cardenal* |
| `amargura` | toda | 2L.4 | blind test: best of all words |
| `arte` | tanto | 1.12 | blind test: best of all words |
| `artoꝭ` | tanto | 3L.23 | blind test: best of all words |
| `aycarne` | toca | 2R.48 | blind test: best of all words |
| `azedo` | tiene | 2L.27 | blind test: best word its initial allows, p 0.98 |
| `azredo` | teniendo | 1.5 | the other covers in az- are forms of the same verb: `azebo` *tener*, `azedo` *tiene* |
| `bunsan` | agravio | 3L.23 | blind test: best of all words |
| `delarca` | veinte | 4R.65 | date: `delarca` *y dos de abril*, and "primera de xx" in clear on the outside (A.5) |
| `diaquilon` | março | 1.1 | date: *postrero de* `diaquilon`, and the next date is *dos días de abril* (3L.17) |
| `el_abad` | bienes | 4L.56 | blind test: best word its initial allows, p 1.0 |
| `elbeber` | buena | 4R.36 | blind test: best of all words |
| `falda` | causa | 1.14 | blind test: best of all words |
| `fua` | con | 2L.34 | completes a word: `fua xaffo hiꝭ` *con-si-en[te]*; look-alike of `fui` *con* |
| `gace` | diga | 1.41 | blind test: best word its initial allows, p 1.0 |
| `galaneꝭ` | ducados | 4R.35 | blind test: best word its initial allows, p 0.95 |
| `gin` | dilación | 4R.17 | blind test: best of all words |
| `gri~` | dizen | 4L.47 | the cover `gri` *dize* with *-n* |
| `hachero` | está | 2L.15 | blind test: best of all words |
| `hax` | esto | 2L.8 | blind test: best of all words |
| `hormiguilla` | esperança | 1.4 | blind test: best word its initial allows, p 1.0 |
| `hornizes` | escribir | 3L.7 | blind test: best word its initial allows, p 1.0 |
| `hra` | en | 2R.3 | blind test: best word its initial allows, p 1.0 |
| `hurtado` | es | 4R.44 | blind test: best of all words |
| `lanprencz` | vino | 3R.20 | blind test: best of all words |
| `lem` | venir | 2R.23 | blind test: best of all words |
| `leoneꝭ` | unos | 2L.36 | blind test: best of all words |
| `malbabisca` | haze | 2L.37 | blind test: best word its initial allows, p 1.0 |
| `maꝭ` | hecha | 4R.65 | formula of the date: `maꝭ` *a veinte y dos de abril* |
| `media` | hizo | 3L.40 | blind test: best of all words |
| `mil` | haga | 2R.32 | blind test: best of all words |
| `millero` | hizo | 4L.55 | blind test: best of all words |
| `molinico` | haze | 4R.29 | blind test: best of all words |
| `moluyo` | haze | 1.34 | blind test: best of all words |
| `mquolicto` | hazer | 3L.34 | blind test: best of all words |
| `obe` | llegando | 3R.15 | blind test: best of all words |
| `oboꝭ` | las | 4L.41 | blind test: best of all words |
| `obre` | luego | 1.31 | blind test: best word its initial allows, p 1.0 |
| `ogal` | lexos | 2L.37 | blind test: best of all words |
| `onebli` | licencia | 1.21 | blind test: best of all words |
| `pur` | -er | 4R.12 | completes a word: `vado bal pur` *qual-quier* |
| `quad` | mano | 2L.19 | blind test: best of all words |
| `querer` | mes | 3L.51 | blind test: best word its initial allows, p 0.99 |
| `queritaꝭ` | mundo | 4L.48 | blind test: best of all words |
| `quesilloꝭ` | muger | 3R.7 | blind test: best of all words |
| `quilar` | muerto | 3L.27 | blind test: best of all words |
| `quinaꝭ` | muchas | 4R.50 | look-alike of `quina` *muchos* (3 places) |
| `quiquintz` | mejoría | 1.3 | blind test: best word its initial allows, p 1.0 |
| `quiꝭ` | murió | 2R.34 | blind test: best of all words |
| `R` | -l | 2R.56 | completes a word: `4 vadillo R` *a-que-l reyno*; the same in the second copy (4L.7) |
| `Reta` | nombre | 4R.6 | blind test: best of all words |
| `S9` | -n | 3L.56 | completes a word: `velde S9 p~d` *queda-n-do* |
| `tabol` | passa | 2L.6 | blind test: best word its initial allows, p 1.0 |
| `tabox` | preguntó | 3L.18 | blind test: best of all words |
| `tararium` | primero | 3L.12 | the second copy writes `tarun` *primero* here (4L.18) |
| `taren` | pueblo | 3R.16 | blind test: best of all words |
| `tari` | parecer | 2L.1 | blind test: best of all words |
| `tarun` | primero | 3R.32 | blind test: best of all words |
| `tax` | provea | 3L.46 | blind test: best of all words |
| `tef` | parece | 2R.31 | blind test: best of all words |
| `tieꝭ` | pena | 3R.27 | blind test: best of all words |
| `tif` | puede | 4R.43 | blind test: best of all words |
| `vadi` | que | 2R.6 | blind test: best of all words |
| `virote` | antes | 2L.30 | blind test: best of all words |
| `x4` | ta | 3R.36 | completes a word: `arope x4` *tan-ta*, like `arope xbd` *tan-to* |
| `xaralejo` | sigue | 3L.6 | blind test: best of all words |
| `z9` | ía | 2L.9 | completes a word: `nombralde z9` *yr-ía*, like `nombralde z` (2R.1) |
| `zil` | reyno | 2R.17 | blind test: best of all words |

## Probable values

The best value from the context, not good enough to count as read: `[?word]` in the reading.

| cover | value | where |
|---|---|---|
| `9z` | ía | 3R.28 |
| `?ateꝭ` | gracia | 3R.13 |
| `abectiꝭ` | tuvieron | 4L.56 |
| `abo` | tanto | 2L.34 |
| `abol` | trata | 3L.34 |
| `abul` | traerá | 2R.9 |
| `acepto` | tener | 2R.14 |
| `agro` | trata | 2R.55 |
| `aj` | a | 4L.37 |
| `alhonca` | aragoneses | 2R.19, 4R.20 |
| `antorcha` | tiempo | 2R.26 |
| `aprado` | torna | 4L.43 |
| `arabigo` | Portugal | 3L.59 |
| `atalejo` | Gueldres | 3L.13, 3L.15 |
| `azebuche` | tener | 4R.64 |
| `baldouado` | aprovecha | 1.49 |
| `bel` | alguna | 4R.43 |
| `ben` | avisado | 2R.54 |
| `bol` | amor | 2L.30, 2L.32 |
| `boliente` | amigos | 4L.54 |
| `boraco` | avisa | 4R.19 |
| `borrachon` | acordado | 4R.32 |
| `botisa` | avisa | 2R.5 |
| `bri` | qualesquier | 4R.64 |
| `datuu` | meses | 3L.11 |
| `dela_mesa` | quinze | 1.15, 1.30, 3R.19 |
| `delacapilla` | mil | 4R.35 |
| `elcahimo` | basta | 1.38 |
| `fal` | cumple | 2R.7 |
| `falsoe` | cavalleros | 3R.26 |
| `faro` | claro | 4L.39 |
| `faꝭ` | ciertas | 2R.6 |
| `fen` | contradicción | 3R.33 |
| `feneꝭ` | corte | 1.46 |
| `ffernal` | carta | 3R.20 |
| `fi` | cumple | 3R.29 |
| `fo` | cumple | 3R.5 |
| `fortuna` | cavalleros | 2R.56 |
| `fran` | con él | 3R.10 |
| `fuco` | cure | 1.43 |
| `fuidor` | concertar | 3R.31, 4R.34 |
| `gadus` | dignos | 1.37 |
| `galga` | diga | 1.19 |
| `gar` | de lo | 4R.15 |
| `gordete` | descontento | 2L.45 |
| `gre` | desta | 4L.39 |
| `guzmanico` | deshonra | 3L.24 |
| `guzputaro` | Diego | 2L.8 |
| `gꝭ` | dezir | 2R.48 |
| `hase` | este | 3L.7 |
| `hata` | embiado | 1.32 |
| `hato` | eso | 2R.48 |
| `haza` | embíe | 4L.38 |
| `hazo` | escándalo | 2R.47 |
| `hel` | es | 4R.20 |
| `ho` | en tanto | 2L.17 |
| `jaculo` | fasta | 1.35 |
| `jatura` | fama | 3R.30, 4L.40 |
| `jenila` | fuera | 3R.38 |
| `josepe` | hazen | 4R.1 |
| `juan_gꝭ` | favorecen | 3L.10 |
| `labradoreꝭ` | vale | 2R.52 |
| `lacrenda` | grave | 4L.43 |
| `leonorina` | governado | 2R.10 |
| `man` | hazienda | 2R.31 |
| `marmoleꝭ` | hijos | 2L.47 |
| `martino` | hablé | 4L.34 |
| `mato` | yerro | 3L.54 |
| `meꝭ` | hiziese | 3L.23 |
| `mi` | ya | 4R.36 |
| `mirandilla` | honra | 1.6 |
| `mos` | hazienda | 2L.49 |
| `nuncio` | juntos | 4R.15 |
| `obolp?ꝭ` | liviana | 2L.6 |
| `onbrazo` | lugar | 3R.25 |
| `pero_sanchez` | fuere | 4R.48 |
| `qmiezeꝭ` | mudar | 2L.51 |
| `qo` | manda | 1.24 |
| `quartillo` | Madama | 3L.48 |
| `que_centeno` | maravilla | 1.44 |
| `queperaꝭ` | mirado | 4R.29 |
| `quesoꝭ` | mente | 2L.11 |
| `quica` | mayor | 2L.5, 3R.3 |
| `quijritoꝭ` | mayordomo | 2L.9 |
| `quiny` | mas | 4R.20 |
| `quo` | menos | 3L.53 |
| `Ranco` | negocian | 1.12 |
| `Recial` | nuevo | 2R.23 |
| `Reptoꝭ` | negocio | 3L.2 |
| `Retoꝭ` | ninguna | 3L.37 |
| `salto` | obra | 1.48, 3L.37, 4R.43 |
| `tabla` | passó | 2R.8 |
| `talbina` | poder | 4R.15 |
| `tan` | personas | 4L.56 |
| `tanꝭ` | provisión | 3R.15 |
| `tasquo` | pensó | 4R.58 |
| `tema` | pone | 3R.14 |
| `tilla` | pequeña | 3L.48 |
| `tiro` | por esto | 2R.12 |
| `tramanazo` | puerto | 3L.17 |
| `trapaꝭ` | pensamiento | 2L.52 |
| `trapo` | pide | 3R.27 |
| `vando` | agravió | 3L.40 |
| `vasso` | quisiere | 3R.36 |
| `vicioso` | avise | 3L.37 |
| `vor` | abraça | 3L.48 |
| `xafo` | servidor | 3L.37 |
| `xea` | suele | 1.4 |
| `xpocatia` | secreto | 3R.31 |
| `xposane` | sea | 3R.25 |
| `xuu` | suya | 2L.45 |
| `zelus` | rezio | 4L.40 |
| `zentoque` | respuesta | 3R.27 |

## Open covers

| cover | places | where |
|---|---|---|
| `deudo` | 7 | 1.43, 2L.13, 3L.18, 3L.26, 4L.40, 4L.47, 4R.19 |
| `aldabon` | 5 | 1.44, 2L.13, 3R.9, 3R.12, 3R.13 |
| `dura` | 2 | 4R.19, 4R.19 |
| `?coꝭ` | 1 | 4R.8 |
| `alua` | 1 | 2L.43 |
| `azina` | 1 | 3L.16 |
| `bocaran` | 1 | 4L.40 |
| `caballero` | 1 | 3L.27 |
| `carnicero` | 1 | 2L.15 |
| `catal` | 1 | 4R.32 |
| `corduero` | 1 | 2L.24 |
| `dela_pendola` | 1 | 3L.15 |
| `delacaperuza` | 1 | 4R.35 |
| `delgado` | 1 | 4R.58 |
| `delpapel` | 1 | 3L.51 |
| `delportug` | 1 | 3L.16 |
| `delqui` | 1 | 3L.17 |
| `deltintero` | 1 | 4R.35 |
| `deltoro` | 1 | 3R.10 |
| `dore` | 1 | 4R.59 |
| `eltrabuto` | 1 | 4R.23 |
| `faz_quija` | 1 | 2L.49 |
| `ffiban` | 1 | 2L.50 |
| `g` | 1 | 3R.1 |
| `gacalleꝭ` | 1 | 1.38 |
| `galuezar` | 1 | 2R.26 |
| `gentiꝭ` | 1 | 4L.49 |
| `gi` | 1 | 4R.43 |
| `giso` | 1 | 3L.35 |
| `gozete` | 1 | 1.34 |
| `hitze` | 1 | 4R.2 |
| `juanico` | 1 | 3R.27 |
| `ox` | 1 | 2L.1 |
| `pordequien` | 1 | 3R.11 |
| `tiber` | 1 | 2R.15 |
| `tu` | 1 | 1.40 |
| `xard` | 1 | 4L.35 |
| `xb²uja` | 1 | 4L.48 |
| `xi` | 1 | 2L.24 |
| `xim` | 1 | 2R.24 |
| `xposabe` | 1 | 3R.30 |
| `zetos` | 1 | 2L.1 |
| `haro` | 0 | second copy only |

## Null

`9` alone means nothing; it fills the end of a word or line.
