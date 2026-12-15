# Gerlach, *Occulta scripta chymica* (Wellcome MS.309), batch M (pp.120-123): German reading, second pass v1.0 (4 Dec 2026)

Second pass, not the figure of record. Malcolm McBratney's project (Code Breaking), working with Claude (Anthropic). Every step was done by an AI reader; no person has checked the signs, the German or the English.

- **Transcription**: the frozen `blind/p20-178/M/BLIND.tsv` (unchanged, md5 bb81f7e7...), with one image check applied: all 41 doubt-marked signs and every sign inside a judged slip (the M judge marks each slip letter in upper case: 62 E letters, and 5 `#` units judged N; 48 of these 67 signs not doubt-marked; M has no `=?` marks), on the full-size Wellcome images (scans 0113-0116, 3230-3400 x 5250 px, plain GET, `FETCH_LOG.txt`). The reader knew the labels, so the check was not blind. Result: `IMAGE_CHECK_M.tsv` (89 rows), `BLIND_M_pass2.tsv` (81 token edits), frozen before decoding (`FREEZE_pass2_M.txt`, stamp `freeze_pass2/stamps/`).
- **Key**: key_v3.1, unchanged. No rule fires on batch M (R3-R5 are for other readers; the one QQ, 123.11 'quecksilber', stands before a u, so R1 does not fire). The pass-2 decode equals the key_v2 decode letter for letter.
- **Shape calls in this hand** (each seen at native resolution beside reference signs of the same pages):
  - u = a closed printed 4 with a straight stem and flat foot (4U); r = the kite 4 whose stem ends in a lower V with a point (4R; 'drauf' 120.03, 'druber' 120.04). The first-pass reader wrote all 32 judged r-for-u signs as 4R; all 32 are 4U on the image.
  - p = a 7 with a short second bar crossing the stem at mid height (SEVENX); e = the plain 7. The reader wrote all 8 judged e-for-p signs as SEVEN; all 8 have the mid bar.
  - k = an o with a stroke rising to a peak (OAR), written ARW ('ledigck' x2, 'kalt'); l = an o with a crossing stroke (OL), written ARW ('lochlein', 'alles').
  - the 5 `#` units ("HB-like with an extra crossbar") are the S3 shape (s): a stroke rising through the top bar and crossed. They give 'geflosenen', 'muset', 'laset' x2, 'giset', the hand's single s for ss (as the plain 'laset' 121.08 and 'giset' 120.02-03).
  - i in 'mit' / 'domit' (3) = a round circle with a stub from the left edge to the centre, read DOT; the reader wrote THE (b), which in this hand is a pointed oval with a full bar.
- **Count rule** (strict, by cipher words, first-pass word breaks): a word is read only if the key_v3.1 decode of the second-pass transcription gives it. A word the hand writes in another form, a word on a sign undecided on the image, and a word with a letter the hand left out are holes. Single s for ss is read as the hand's spelling (5 words; see NOTES, Sensitivity).

Marks: plain word = read; `<word>` = a hole (the hand writes another form, or leaves a letter out; the target is shown, the pass-2 decode is in the hole list); `word?` = a hole on a sign undecided on the image. Period spelling kept (u for v, i for j, -gck, uon, single consonants).

**Result: 403 of 416 words read = 96.88%; need ceil(0.95 x 416) = 396; passes, 7 over. All four pages pass.**


## p.120

`120.01` nemet dis oel oder wachs  
`120.02` tut es in eine uiola und giset  
`120.03` drauf uir finger breit  
`120.04` hoch druber uom spiritu uini  
`120.05` der drei mol mit dem gecalcinirten  
`120.06` und geflosenen  
`120.07` weinstein gescherfet sei  
`120.08` mercket mit grosem <fleis>  
`120.09` das ir allewege euer  
`120.10` uiolen nur den uirtenteil  
`120.11` uol fullet also das <allewge>  
`120.12` drei teil uon der uiola  
`120.13` ledigck bleiben und so must  
`120.14` ir alle uiolen nur mit  
`120.15` dem uirten teil anfullen  
`120.16` mit allen dingen so ir putrificiren  
`120.17` <wollet> und uber  
`120.18` den uirten teil nicht  
`120.19` schreiten <oder> die uiolen  
`120.20` springen euch alle entzwe  
`120.21` und machet es also das  
`120.22` allewege drei teil an der  
`120.23` uiola ledigck bleiben  

Holes:
- 120.08 <fleis>: pass-2 decode *uleis*; the first sign is PHI on the image (circle with a long stroke through it, u), not an f sign: 'uleis'
- 120.11 <allewge>: pass-2 decode *allewge*; strict rule: a letter the hand left out: 'allewge' for 'allewege' (the hand writes 'allewege' at 120.09 and 120.22); signs not targets, decode unchanged
- 120.17 <wollet>: pass-2 decode *woulet*; the third sign is a closed printed 4 (4U, u), not the open 4L: 'woulet' (moderate)
- 120.19 <oder>: pass-2 decode *oger*; the third sign is ARW (o, level bar, flat-topped hook; blotted, moderate): 'oger'


## p.121

`121.01` sigillum hermetis  
`121.02` das ist wie man eine uiola  
`121.03` in die putrefaction  
`121.04` zusetzen oben sol zuschmeltzen  
`121.05` nun nemet die <uiol>  
`121.06` setzet sie auf ein krentzlein  
`121.07` oben durch ein schirben  
`121.08` oder tigel laset den  
`121.09` hals uon der uiola gehen  
`121.10` leget ein klein bislein  
`121.11` glas oben auf das lochlein  
`121.12` uon der uiola domit kein  
`121.13` funcke uom feur mag  
`121.14` in die uiola fallen machet  
`121.15` fein gemachsam ein circkel  
`121.16` feur umb die spitze des  
`121.17` halses uon der uiola darnach  
`121.18` <meret> all gemachsam  
`121.19` das feur bis das der hals  
`121.20` uon der uiola hebet an  
`121.21` zuschmeltzen so habet eine  
`121.22` gluende scher domit  
`121.23` domit drucket den hals  

Holes:
- 121.05 <uiol>: pass-2 decode *uiol*; strict rule: a letter the hand left out: 'uiol' for 'uiola' (judge note: omitted letter); the line ends in a run-on mark and 121.06 starts 'setzet'
- 121.18 <meret>: pass-2 decode *mereet*; the hand writes ST (e) where the line wants h or nothing: 'mereet'


## p.122

`122.01` oben uon der uiola feste  
`122.02` zu und sturzet <oder> stulpet  
`122.03` <albalde> einen gluenden  
`122.04` tigel oben auf den  
`122.05` zugeschmeltzten hals der  
`122.06` uiola das feur tut fein gemachsam  
`122.07` daruon und las alles  
`122.08` uon im selbst erkalten  
`122.09` und das heist also ein glas  
`122.10` zusigilliren mit dem sigillo  
`122.11` hermetis wen man es  
`122.12` also oben zuschmelzet wen  
`122.13` es nun kalt worden ist so  
`122.14` lege die uiola unter sich  
`122.15` mit dem halse domit es  
`122.16` alles was in der uiola ist  
`122.17` in den hals laufe und las  
`122.18` es also eine stunde oder  
`122.19` drei ligen domit ir sehen  
`122.20` konnet ob es feste genugck  
`122.21` ist zugeschmelzet  
`122.22` wen was heraus rinnet <od>  
`122.23` fleust so muset ir es  

Holes:
- 122.02 <oder>: pass-2 decode *ooer*; the second sign is this hand's LEO (o): 'ooer'
- 122.03 <albalde>: pass-2 decode *albalde*; strict rule: a letter the hand left out: 'albalde' for 'alsbalde' (judge note)
- 122.22 <od>: pass-2 decode *od*; strict rule: letters the hand left out: 'od' for 'oder' (the first pass printed the shortened form); the sign is DQ on the image (moderate), so the decode gives 'od'


## p.123

`123.01` ein mol zuschmelzen bis so  
`123.02` lange <nich> mer heraus? fleust  
`123.03` las als den in einer stuben  
`123.04` also tzwen tage stehen  
`123.05` darnach so setzet es in die  
`123.06` putrefaction in den rosmist  
`123.07` wie oben gemeldet und laset  
`123.08` es drein uirtzigck wochen  
`123.09` stehen so <wirt> das silber  
`123.10` oder golt oel oder wachs zu  
`123.11` lebendigem quecksilber  
`123.12` werden das nennet man denn  
`123.13` mercurium solis <oder> lune  
`123.14` und mercurium philosophorum  
`123.15` nach dem ir im anfang  
`123.16` golt oder silber genomen  
`123.17` habet nemet die uiola aus  
`123.18` der putrefaction laset es  
`123.19` erkalten schneidet oben den  
`123.20` hals uon der uiola abe mit  
`123.21` einem gluenden eisen und giset  
`123.22` den spiritum uini herunder  
`123.23` und den mercurium  
`123.24` treuget auf einer linden  

Holes:
- 123.02 <nich>: pass-2 decode *nich*; strict rule: a letter the hand left out: 'nich' for 'nicht' (judge note)
- 123.02 heraus?: pass-2 decode *herdus*; sign undecided on the image, illegible at IIIF ceiling: the fourth sign (123 L02 t18) is SIG (d) or SIX (a), not settled on the full-size image; SIX would give 'heraus'
- 123.09 <wirt>: pass-2 decode *airr*; SQ (upright square, a) and EUR (r) on the image: 'airr'
- 123.13 <oder>: pass-2 decode *odpr*; the third sign is a 7 with a mid bar (SEVENX, p; or ZH): 'odpr' (moderate)

