# Fourquevaux memorandum, January 1568: reading of the held-out test portion (p. 1 L31-L39 and p. 2)

The plaintext of this memorandum is already known (Douais 1897, no. LXXIII, pp. 139-143, from the BnF minute; and the
period transcription kept with the piece). This file shows how far the validated key (`dudout/KEY-v2.json`) reads the
cipher **by itself**, on the portion that was held out and measured once.

## Raw decode
`dudout/DECODE-TEST-v2.txt`: the unedited output of the frozen key on the 1,852 test signs (first value of each
sign; "#" = sign not in the key; lower case, no spaces, u = v, i = j = y, double letters reduced).

## Words of Douais's text, marked by the decode (`dudout/tools/mots_posthoc_v2.py`, after the measure)
Plain word = every letter right; {word} = half or more of the letters right; ‹word› = under half right (missed).
Normalised spelling (u = v, i = y, double letters reduced). Counts: 417 words, 277 exact, 117 {half or more},
23 ‹missed› → **394/417 = 94.5 % by sense** on the pre-registered portion, but only the 277 exact words are sure: **277/417 = 66.4 % sure** (68.1 % with the plate's u/v labels, 284/417). The 19 Nov rule counts sure words only, so the share read is 66.4 %.
Count corrected on 3 Dec 2026: `mots_posthoc_v2.py` splits the reference on spaces and counted two isolated semicolons ("entreprins ; en quoy", "tourmenté ; s'asseurant": the two empty `‹›` tokens in the line below) as missed words. Without them: 417 words, 23 missed. The script and `MOTS-POSTHOC-v2.txt` are left as frozen.

> et pour ceste cause se tenoit desarme {auecques} toute sa court {quand} il {fust} aduerti come {les} conspirateurs uenoient armez droit au lieu ou {estoit} {sad} maieste pour executer leur entreprinse pour a quoi obuier {sad} maieste {fust} contraincte de se {rendre} en sa uile de paris afin dauoir meileur moien de doner {ordre} et auecques plus de {seurete} a ce que lon entreprenoit {contre} ele ou {led} seigneur ne fut si tost ariue {quil} se troua {enferme} et {asiege} de tous lesd conspirateurs naiant autre moien de {leur} resister que de ce qui estoit de sa court ordinaire qui ne peult estre si tost {arme} et de son peuple de paris qui ueritablement feit lors bien congnoistre lafection {quil} porte a son roi et prince lon sceut incontinant que par tout ce roiaume ceulx qui estoient de la ligue {desd} conspirateurs auoient prins les armes en ung mesme iour bref tout {ced} roiaume fut incontinant et en ung {mesmes} temps {en} {armes} de ceste part ‹la› pour courir sus ‹aux› {catholicques} qui deuelopez de toute mauaise intention ‹en› leurs maisons la pluspart desarmez {nauoient} autre souci que de uiure soubz ‹les› {edicts} {de} sa {maieste} en paix {et} tranquilite telement que pour arester le cours dune tele {impetuosite} et {empescher} lexecution des desaings {malheureux} ‹desd› {conspirateurs} sa {maieste} estant ainsi {desarme} et ses bons et {fideles} subgectz pareilement ele ne {sceust} trouer meileur ‹expedient› que de {mectre} en auant et de ‹faire› {publier} sa pure intention enuers ceulx qui tienent autre religion ‹que› la {siene} {les} {admonestant} par {la} de se {recongnoistre} et ne prendre {les} armes bref {les} {induisant} ‹a› {nexecuter} ce {quilz} {auoient} entreprins ‹› en {quoi} {ils} {auoient} {si} {beau} {ieu} faisant {publier} {lenuie} ‹que› ‹sa› ‹maieste› {auoit} {de} {fere} {la} paix leur acorder ‹ce› {quilz} {demandoient} et enfin ‹uze› de {tout} ‹ce› {quil} pensoit {que} {pouoit} {seruir} pour temporiser et {gaigner} {autant} de temps {afin} de {doner} moien cependant ‹aux› bons et {loiaulx} {subgectz} de sarmer et {sasembler} {pour} resister ‹aux› entreprinses de {ceulx} de {lad} {conspiration} et {uenir} {trouer} {sad} maieste {pour} ‹faire› teste a {ceulx} {que} estoient {asemblez} es {enuirons} de {lad} {uile} de {paris} ainsi ‹que› sad {maieste} ‹a› {sceu} {fere} {gaignant} le temps qui a este la {chose} qui {la} {autant} {tourmente} ‹› {saseurant} bien ‹que› {auecques} cela il {pouroit} {aisement} {refrener} ‹les› {malheureux} desaings {desd} rebeles et ‹fere› {une} {bele} et {puisante} {arme} {auecques} {laide} de ses bons {uoisins} parens et amis {amateurs} de la {conseruation} de son {auctorite}

After "tranquilite" the transcription notes u/v as `Zh` (decoded *ff*: "pfblier" for "publier"). A blind sign plate
(3/3 controls) confirmed that drift at 16 of 17 places; corrected, it gives 284 exact words instead of 277 but leaves
the 23 misses (94.5 % by sense; 284/417 = 68.1 % sure). The 19 misses after "tranquilite" come from nomenclator codes unseen in training, not from the
drift. See NOTES.md.

## English translation of the test portion (from the printed text)
"…and for that reason he was unarmed with all his court, when he was warned that the conspirators were coming in arms
straight to the place where His Majesty was, to carry out their enterprise. To forestall it, His Majesty was forced to
withdraw to his city of Paris, so as to have better means to give orders, and with more safety, against what was being
attempted against him. The said lord had no sooner arrived there than he found himself shut in and besieged by all the
said conspirators, with no other means of resisting them than his ordinary court, which could not be armed so soon,
and his people of Paris, who truly showed then the affection they bear to their King and Prince. It was learned at once
that throughout this kingdom those of the conspirators' league had taken up arms on one and the same day. In short,
the whole kingdom was at once and at the same time in arms on that side, to fall upon the Catholics, who, free of any
ill intent, at home and mostly unarmed, had no other care than to live under His Majesty's edicts in peace and quiet.
So, to stop the course of such violence and prevent the wretched designs of the said conspirators, His Majesty, being
thus unarmed, and his good and loyal subjects likewise, could find no better expedient than to put forward and publish
his pure intention towards those of another religion, admonishing them thereby to come to their senses and not take
up arms, in short leading them not to carry out what they had undertaken, in which they had so fine a game; making
known the wish His Majesty had to make peace, to grant them what they asked, and in the end using everything he
thought could serve to temporise and gain as much time as possible, so as to give the good and loyal subjects the
means, meanwhile, to arm and assemble to resist the enterprises of those of the said conspiracy, and to come to His
Majesty to face those assembled around the said city of Paris; as His Majesty has managed to do by gaining time, which
which is the thing that has so troubled him; being well assured that with this he could easily curb the wretched designs of the
said rebels and raise a fine and powerful army with the help of his good neighbours, kinsmen and friends, lovers of the
preservation of his authority…"

The memorandum goes on (p. 3, not transcribed, kept as a reserve): the show of peace was also meant to keep the German
Protestant princes from helping the rebels; the Spanish ambassador was always told the truth; the King sends all the
papers of the peace talks up to the dismissal of the Cardinal de Châtillon, to be shown to Philip II by Fourquevaux, and calls the
Christian princes to help him punish the rebels.
