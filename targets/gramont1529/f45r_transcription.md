# BnF fr. 3091 no. 23, f. 45r -- Gramont to Montmorency, Rome, 11 October [1529]: transcription of the cipher

Source image: `full/btv1b9060253s_c049.jpg`, right page. Line crops in `work_45r/` (`M01.png`..`M33.png`, three
pieces per line, 1.6x). Aliases as in AGENT_BRIEF.md; decoded with `decode.py` (Lasry key, fr. 3040).
Full alias list, one line per cipher line: `work_45r/aliases_fixed.txt`.

Clear opening (line 0 and start of L01): *Monseigneur, je voy que tant par mes lettres du treziesme et du septiesme
de septembre* -- then cipher on the same line after "de septembre". So the page has **33 cipher lines** (L01 is the
short cipher stretch after "de septembre"; the line starting `d r R + W C 4 # L` is L02).

In the alias column the vertical-stroke separator `|` is shown as `/` (it is a null). Alias `f` = the null
"triangle/ring on a stem with a foot bar" (see key notes); `~` = the null "-o-"/"-●-"; `)` = the null "ɔ"; `?` = an
unidentified sign (L18).

Marks added 1 Dec 2026: in the reading column, [x] is a letter or word the reading gives where the key gives other
letters or none (`no[s]tre` where the key gives *novstre*, `[f]antasie` for *iantasie*), or the letter beside one the
key gives and the reading leaves out (`qu[e] avecques` for *qvee avecqves*). `python docs/_replay.py gramont1529`
lists each against the key. No letter of the reading was changed.

| Line | Aliases | Decoded | Word-divided reading | Notes |
|---|---|---|---|---|
| L01 | `+fW~vRsC)7L+fRl)ABn=W+Lsb~nH` | depeschedelabvlledesqva | [de septembre] depesche de la bulle des qua- | `f` (triangle-on-stem null, twice) and `~`, `)` nulls; last glyph ǂǂ=A |
| L02 | `drR+WC4#LsTAkltrRs~C7gsLsbeLkqnsHvXrt` | tredecimes&avltreschosesqvevovsaport | tre decimes & aultres choses que vous aport- | first glyph σ-bar (t); `#`=M in decimes; final spring (t) hangs into L3 |
| L03 | `LlW#AJsdrR+7qstRl+nrXY+L8HnAURokrRy` | elemaistredhosteldvroidenavarreavrez | e le maistre d'hostel du roi de Navarre, aurez | final glyph ɱ (Z) confirmed: aurez |
| L04 | `vr48s~f/sWkrLdR/bnL/s4JHYv/ArCi+Wno8t` | prinssevreteqvesiiaiparcidevant | prins seurete que si j'ai par ci devant | `~f|` nulls; `#` here is ǂǂ (A) in 'j'ai'; overlap v counted once |
| L05 | `WsCr4vd/Hk&TAkqes/lHBXNW/nql~n8dR)` | escriptav<P>&avovslabonnevolvnte | escript au <P> & a vous la bonne volunte | heart = <P> (the King, by context) |
| L06 | `+L8gnsdrR/so48CdvLrR/~4LlHYvlnsFHJCd` | denovstresainctpereielaiplvsfaict | de no[s]tre sainct pere, je l'ai plus faict |  |
| L07 | `onWCbeRsClo4rRcG8XiSH8CL+4CW=R` | avecqvesclairecongnoissancedicelle | avecques claire congnoissance d'icelle | `c` (L° with dots) = con in congnoissance |
| L08 | `vorRF~FRCdy/bnRvHrlLG4RrWCrRH8CL/8Y` | pareffectzqveparlegierecreanceni | par effectz que par legiere creance ni | `-●-` null between the two F (effectz); ǂǂ=A in legiere creance |
| L09 | `AnldrWkqle8tW/RzdrHgr+48o4rR/be4#W` | avltrevolvnteextraordinaireqvime | aultre volunte extraordinaire qui me |  |
| L10 | `#Lesd/HCR/~Tkgnsv/e4s/+JrR/bnW/beH8dvln` | mevstace&vovspvisdireqveqvantplv | meust a ce, & vous puis dire que quant plu- | 'meust' = me meut |
| L11 | `s4LkXis/okH8d/tH8d/vles4W/cFWr#R/#g8` | sievoisavanttantplvsieconfermemon | s je vois avant, tant plus je conferme mon |  |
| L12 | `qP48iX8/+Hnldo8t/bnW4RCgG8q4s/qr+J` | oppiniondavltantqveiecognoisordi | oppinion, d'aultant que je cognois ordi- |  |
| L13 | `8oJrW#R8dTHClA4r/beLlAvlnsGrH8+L` | nairement&aclairqvelaplvsgrande | nairement & a clair que la plus grande | `#` read as M (ordinairement) and A ('a clair', 'grande') |
| L14 | `W8kiLbeR/8gnsdrW/4iCt/sH48Cd/vLrRHYt` | envieqvenovstreiictsainctpereait | envie que no[s]tre [d]ict (?) sainct pere ait | glyph read as plain 4 (I) where 'dict' is expected -> [d]ict (?) |
| L15 | `Lst+L~+Rf#XkrRr/W8nrHY/RA#4dJR/Tn` | estdedemovrerenvraieamitie&v | est de demourer en vraie amitie & u- | `R`-like glyph in demourer must be K (V); `f` null |
| L16 | `8iq8/HeRCbnRslW&~TbeWlbeLBqNW` | nionavecqvesle<P>&qvelqvebonne | nion avecques le <P>, & [que] quelque bonne |  |
| L17 | `vHrg=R84+L#X8sdrHt4q8/be4l/vnJSW/` | parollenidemonstrationqvilpvisse | parolle ni demonstration qu'il puisse |  |
| L18 | `okXir+L~?CWlHlnYCrq4sdk8W/+4F` | avoirde?celalvicroistvnedif | avoir de [X = code sign, prob. l'Empereur], cela lui croist une dif- | `?` = Lasry's 'unknown' glyph (cross with a loop on the right arm); only here; context wants a person, prob. the Emperor |
| L19 | `F4+o8CL/bnilAcsCRnW/dR=L#R8tbeil` | fidanceqvilaconscevetellementqvil | fidance qu'il a con[c]eue (conscevé), tellement qu'il | 'conscevé' = conceue; lozenge s after con |
| L20 | `8LvWeld/sWvRrsnH+Rr/beR+HkltrRC7gsL` | nepevltsepersvaderqvedavltrechose | ne peult se persuader que d'aultre chose | R-like glyph in d'aultre must be K (V) |
| L21 | `bnR/#Al/T~48ckW84R8t/lnY/veiSR8d/H+` | qvemal&inconvenientlvipvissentad | que mal & inconvenient lui puissent ad- |  |
| L22 | `kR8ir/+WCLCXsdWlA/f/BJW8/bnR/4l#q8drR` | venirdececostelabienqveilmontre | venir de ce coste la, bien que il montre | B-letter drawn like a plain S (bien) |
| L23 | `beLlRtqedsXJt/HncdroirW/fTvqerl` | qveletovtsoitavcontraire&povrl | que le tout soit au contraire; & pour l- | ◉ (filled eye) = V in 'tout' |
| L24 | `LFA4rW/FJLr/8i/H8nY+AkCn8WC7gsWCRbnL` | efairefiernianvidavcvnechoseceqve | e faire fier ni a nui (?) d'aucune chose ce que | 'ni a nui' uncertain (H 8 n Y); 'aucune' has one n (piece overlap) |
| L25 | `lL&#Wc#A8+/H/leY+JrW+n/cs4=WGL8Rr` | le<P>meconmandalvidiredvconsillegener | le <P> me commanda lui dire du consille gener- | `#`=A in commanda; last R-like glyph read R (gener-); consille = concile |
| L26 | `Hl/~lWbnRl4lCrH4G8gid/snr/tged/Rs` | alleqvelilcraignoitsvrtovtes | al, lequel il craignoit sur tout es | L° variant with extra loop in 'lequel' |
| L27 | `lLsC7XsW~s+LCL#q8+W/cB4R8be4l#g8sd` | leschosesdecemondeconbienqvilmonst | les choses de ce monde, combien qu'il monst- | 'combien': B-letter drawn like '9' / ß; `-●-` null inside choses |
| L28 | `osd/T#q8strWHn8GC7osCk8/be4lW8HYd` | ast&monstreavngchascvnqvilenait | ast (monstrast) & monstre a ung chascun qu'il en ait | ʌn-shaped glyph = V ('ung'); monst|ast (r omitted?) |
| L29 | `Gro8+RW8n4R/TbnJl~flLvXerC7HSWf~` | grandeenvie&qvillepovrchasse | grande envie & qu'il le pourchasse; |  |
| L30 | `TAkc#o8CR#L8d/THno8t/be4l#WvrRsdost` | &avconmancement&avantqvilmeprestast | & au commancement & avant qu'il me prestast |  |
| L31 | `W8d4RrL/FqYil#R8/kgels4d/BJW8FHJrW` | entierefoiilmenvovlsitbienfaire | entiere foi, il m'en (?) voulsi[s]t bien faire | `#` read M (m'en), uncertain |
| L32 | `HCrq4rR/Aklto8d/flR/dgnt/+WBHdeT#Ws` | acroireavltantletovtdebatv&mes | acroire aultant. Le tout debatu & mes | first glyph is + with a separator stroke through it (not #): debatu |
| L33 | `rH4sg8s/XnYWs4lFndctrAi8Cd/sR+WClorRr` | raisonsoviesilfvtcontrainctsedeclarer | raisons ouies, il fut contrainct se declarer | last two glyphs crowded ('-rer') |

## Continuous reading (lightly modernised punctuation, original spelling kept)

Monseigneur, je voy que tant par mes lettres du treziesme et du septiesme de septembre [que par la] depesche de la
bulle des quatre decimes et aultres choses que vous aporte le maistre d'hostel du roi de Navarre, aurez prins
seureté que, si j'ai par ci devant escript au [Roy] et à vous la bonne volunté de nostre sainct pere, je l'ai plus
faict avecques claire congnoissance d'icelle par effectz que par legiere creance ni aultre volunté extraordinaire
qui me meust à ce. Et vous puis dire que, quant plus je vois avant, tant plus je conferme mon oppinion, d'aultant
que je cognois ordinairement et à clair que la plus grande envie que nostre [d]ict sainct pere ait est de demourer en
vraie amitié et union avecques le [Roy], et que quelque bonne parolle ni demonstration qu'il puisse avoir de
[l'Empereur (?)], cela lui croist une diffidance qu'il a conceue, tellement qu'il ne peult se persuader que d'aultre
chose que mal et inconvenient lui puissent advenir de ce costé-là, bien qu'il montre que le tout soit au contraire.
Et pour le faire fier, n'i a nui (?) d'aucune chose [comme] ce que le [Roy] me commanda lui dire du concile general,
lequel il craignoit sur toutes les choses de ce monde, combien qu'il monstrast et monstre à ung chascun qu'il en
ait grande envie et qu'il le pourchasse. Et au commancement, et avant qu'il me prestast entiere foi, il m'en
voulsist bien faire acroire aultant. Le tout debatu et mes raisons ouïes, il fut contrainct se declarer [... f. 45v]

(The words "[que par la]" before *depesche* are not in the cipher; the clear "tant par mes lettres" wants a
"que par" and the cipher opens directly with "depesche", so either it was elided or "tant ... que" is left
hanging. The two heart signs are rendered [Roy]; the heart is only a "person" sign in the key, but "escript au
[heart] et a vous" and "le [heart] me commanda" make the King the natural reading.)

## English summary

Gramont tells Montmorency that his letters of 13 and 7 September, and the dispatch of the bull for the four
tenths (décimes on the French clergy) and other business carried by the King of Navarre's maître d'hôtel, should
have assured him of the Pope's good will, which Gramont says he reported from observed deeds, not credulity. The
further he goes, the more certain he is that Clement VII's chief wish is to stay in true friendship and union with
the King. Whatever fine words or gestures come from the other side (a code sign, almost certainly the Emperor),
they only deepen the Pope's distrust: he cannot believe anything but harm can come to him from that quarter,
though he pretends otherwise. Nothing won the Pope's trust more than what the King ordered Gramont to tell him about
a general council, which Clement feared above everything, even though he professed publicly that he wanted one
and was pressing for it. At first, before he trusted Gramont fully, the Pope tried to make him believe that too;
but after discussion and hearing Gramont's reasons he was forced to declare himself (continued on f. 45v).

## Glyph and key notes from this page

* **Null `f`** (triangle or ring on a stem with a foot bar): clearly distinct from ♀ = O (small ring over a cross). It
  is a null wherever it occurs (L01 twice, L04, L15, L22, L23, L29, L32; e.g. `+ f W` = "de", `f l R` = "le").
  Read as ♀/O it gives nonsense ("doe pesche"). It must be Lasry's "4 with a flag" null.
* **`#` (M) and `ǂǂ` (A)** cannot be told apart reliably in this hand. About 20 instances were settled by context;
  A is at least as common as M (navarre, vrai, grande, creance, faire, au, a). Treat every `#` as M/A.
* **R (E) and K (V)** look alike in three places: demourer (L15), d'aultre (L20), and the reverse in gener- (L25).
* **B (ß)** takes several shapes: an 8 open at top left, a plain "S" (bien, L22), a "9" with a tail (combien, L27).
* **An "ʌn" variant of n = V** in "ung" (L28).
* **`◉` / filled eye = V**, as in the key (tout L23, vous L05). The **lozenge = S** can look filled when blotted (L01
  "pesche", L02).
* **Unknown sign `?`** (a cross with a loop on its right arm, Lasry's second "unknown") appears once (L18) in
  "qu'il puisse avoir de [?]". The context wants a person, most likely the Emperor.
* **L14:** "nostre [4 i C t] sainct pere". The first glyph looks like a plain 4, but "dict" is expected. This is
  probably a slip by the cipher clerk.
* Double-letter signs confirmed: `=` LL (bulle, parolle, icelle, tellement, conseille), `N` NN (bonne), `S` SS
  (congnoissance, puissent, puisse, pourchasse), `P` PP (oppinion), `U` RR (Navarre). `c` = con/com
  (congnoissance, inconvenient, commanda, combien, commancement). `z` = X (extraordinaire), `y` = Z (aurez).
* Many small "T" marks sitting between lines are the T-bar tops of `J` glyphs in the line below, not separate signs.
