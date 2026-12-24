"""Builds ready.json, messages.json, attach.json and held.json of lane wbh_rest."""
import json
from pathlib import Path
H=Path(__file__).resolve().parent
TS=dict(l.split() for l in """628_1 20200703154206
654_1 20200704053245
664_3 20200703162619
653_3 20200703175031
667_2 20200703191912
668_2 20200703153517
664_1 20200703173143
670_2 20200704021115
671_2 20200705114733
672_2 20200706005614
666_1 20200703142658
666_2 20200704051310
628_3 20200704100154
665_1 20200704022234
665_2 20200704052004
664_2 20200703175823
658_2 20200703143237
648_3 20200704063849
632_3 20200703133342
631_3 20200703141720
649_3 20200703155604
657_1 20200703150458
669_1 20200703150840
671_1 20200705123018
663_2 20200706011032
667_1 20200704002911
654_2 20200703132810
651_2 20200704100525
648_1 20200703133559""".splitlines())
def U(v,p): return f"https://web.archive.org/web/{TS[v]}id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_{v}.pdf#page={p}"
def lab(v,p): a,b=v.split('_'); return f"CAW-WBH I.301.8.{a} part {b}, PDF p. {p}"
LIT="Not checked: this lane had no network. The Polish monographs on the radio intelligence of 1918-1920 (Nowik) were not consulted."
PA=dict(decode="Repository copy of the DECODE harvest searched for the fonds and the correspondents: no record of this message.",
  tomokiyo="Repository notes only; the site was not consulted (no network in this lane).",lasry="No match in the repository notes. No separate search made.",
  edition="No printed edition known in the repository notes. Not searched further.",literature=LIT)
def rec(pages,extent,cipher,key,dup,searches,pa={},**k):
    links=[dict(label=lab(v,p),href=U(v,p)) for v,p in pages]
    r=dict(counted=True,language=k.pop("language"),region="Central Europe",period="1901-1950",access="image",seen="image",needs_archive_scan="no",scored="vetted",
      source="Central Military Archive, Military Historical Bureau, Warsaw (CAW-WBH), fonds I.301.8, Second Department of the Polish High Command, radio and cipher files.",links=links,**k)
    r["vetting"]=dict(date="2026-12-23",by="Claude Opus 5.6 swarm, lane wbh_rest",verdict="open",seen=dict(kind="scan",where=links[0]["href"],extent=extent,cipher=cipher),
      prior_art={**PA,**pa},key_check=key,duplicates=dup,searches=searches)
    return r
IDX=dict(query="group lookup over the catalogue, the leads and the target transcriptions (local index)",result="no source with this sequence of groups")
def KN(q,r="no record of this message"): return dict(query="known.py "+q,result=r)
low=[l for l in open(H/"low_number_transcription.txt",encoding="utf8").read().split("# ") if l.strip()]
low={"a":low[0].split("\n",1)[1].strip(),"b":low[1].split("\n",1)[1].strip()}
c669="1745 1745 1208 1108 .16. 8716 1388 1388 2926 2826 4753 4753 0912 4358 4358 8759 8758 4753 0982 4358 4358 3190 3990 4753 4753 4753 0953 0943 4328 2238 3916 3917 4853 4753 1984 1984 4358 4359 1927 2927 4073 4753 2974 1974 2863 3763 8742 8007 1381(2) 1389 3944 3934 4753 4753 0960 0960 6098 1398 2903 29.. 4851 4843 3624 1..4 3763 3863 1289 3990 1388 1389 2916 1926 4753 3853 ..92 0992 3863 3853"
c654="57641 13832 25343 06313 36216 83128 37313 43632 25322 92836 63515 52932 27323 63932 28423 23672 28323 62621 24742 83221 28213 43237 34363 13136 21683 12837 31343 63225 32292 73649 34363 13936 21683 12837 31423 12431 46322 72182 38258 23574 44293 22424 31422 53236 37423 12474 28218 23521 37383 92478 64312 63726 34323 74221 38442 93344 23383 93237 39323 872.. (interference 2 1/2 min) 23400 66656 = 1085 .. 4 .. 108/chf"
c59="---- ---- aunpr eattl aiser innnr ithal hoach noegs iweso xsfni utcod inuii eiecc imhch epeeo seebnl msobi lniet beahe eldss ssfne noinu mlunu sngte oiuse fgiro rpriä ---- ---- estlo armrm eiiiu ilfiv flsbt ohnse evvte ekdon natnr eusid fsuse krlas kknap ttwor iniee tsnom 20240 = fünfter teil"
c55="80000 62962 49925 14627 65565 71159 17642 71817 66206 -- 55629 62147 25662 92721 64557 78225 72437 56751 78156 57570 72372 64995 17652 56755 15978 13695 ---- 16166 69629 62056 09956 57694 63460 36675 56270 62562 36245 67210 60661 62271 05512 21719 15562 15512 65562 15775 46072 52592 45156 75917 29620 46057 29751 26201 62559 54524 76654 26472 25407 76-87 65744 74766 47577 78591 74744 41591 27758 = prodolvenie ="
c64="12397 77297 62755 97662 57897 90610 71772 79257 15316 60797 47636 36711 16712 71661 75781 81556 71090 77594 544-- 17637 15716 62577 17157 25601 20256 72772 76281 56120 57208 27158 27603 97285 46217 62815 71475 07797 74612 97660 79067 22716 62065 96257 96210 96259 77625 72765 57289 75609 81559 48556 21756 21752 81581 72606 67279 45702 67379 45716 66172 48177"
SOL="SOLNZE C1-C4 four-digit tables (targets/solnze1921c1-c4), all shifts: no reading"
PAIR="The 51 digit-pair tables held in targets/ (NATISK, TRUD, OREOL, ANCHAR, SWET, SOLNZE and others), each with 100 additive shifts and both pair phases, against 4-gram scores and permuted controls: "
ready=[
rec([("664_1",127),("664_1",136),("664_2",2),("664_2",17),("664_2",42)],"The whole message in 664/1, PDF pp. 127-136, and the copies and further parts in 664/2 (pp. 2-7, 16-20, 38-45), seen on contact sheets and at full size for the openings.",
 "349030 250030 289644 380024 419838 308723 219052 508833 269551 320943 219152 169049 349060 458440 259035 268050 ... 229453 = 578049 349044 520024 279153 ... 440820 239733 tok ... 952 358239 160634 488324 160742 488523 319782 308733 357144 27821 40013 408092 =",
 "Kawalerja (targets/kawalerja1920, key.json): the pair table with both held additives, and every other six-figure additive from 000000 to 999999 subtracted as six-place integers, single and alternating by group, on 25 transcribed groups: best 12 of 25 groups inside the table with one additive, and 6 of 8 in small even/odd subsets; no control was run and no Russian came out. No reading found.",
 "Not cited by any catalogue entry (the volume's cited pages are 5, 36, 55, 57, 74, 88-90 and 108). The Kawalerja messages of 22-24 December (relay 288, nr 311/3549) on the pages before it share no opening groups with it. Catalogue 9603 (664/2 p. 54, rak a 1rv, Lwow 1651 of the same day) has groups of the same shape (395218 540767 561866) and may be the same system; not shown, so this is a record, not an attachment. 664/2 pp. 2-45 are not cited by any entry.",
 [IDX,KN('"I.301.8.664" "686" "5ch" "7co" "23 December 1920"')],
 title="Soviet six-figure traffic of 5CH and 5ZU to 7CO, 23 December 1920",year=1920,date="received 23 December 1920 at 19:00 (pencil relay note '2089 23/XII 19.00')",
 correspondents="Soviet stations 5CH (with 32UG) to 7CO, heading '5 ch 32 ug 7 co = 4 oast sledite'; intercepted by station no. III of the 1st Radiotelegraph Company, 2nd section, 1st platoon",
 place="Soviet front stations (not identified; Caucasus not shown); Polish intercept station",language="Russian expected",
 shelfmark="CAW-WBH, NDWP Division II, I.301.8.664, part 1, ff. 126-135 (half-sheets numbered 686/I to 686/X)",
 folio_note="Pencil reception on ten half-sheets (p. 102 also belongs to it; the typed copies in 664/2, pp. 38-45, were not collated), about 30 six-figure groups each, some five-figure where a digit was lost; 'tok' (toczka) and '=' marks stand in the text as in Kawalerja traffic. Opens 349030 250030 289644; the address appears to end at '229453 =' on p. 128. Ends 408092 = 24 = a 7co ... stop 1445, operator Dudek. No gloss.",
 cls="B",importance=3,solvability=3,difficulty=3,
 status="Open as far as checked. No reading on the sheets; the bureau glossed the Kawalerja messages around it but not this one.",
 why="About 300 groups in the same network and week as the Kawalerja key that the bureau broke; the toczka markers and the address break give restart points for an additive attack.",
 score_note="Judged a separate key: the digit spread by position (first digit 1-5, third mostly 8-0-1, second and fourth almost every value) fits a pair table with a different second-digit range, and no tested additive gave a reading with the Kawalerja table. A misreading of the pencil digits could also explain part of the misfit.",
 verify="Transcribe all ten half-sheets, split at tok and '=', and solve the per-position additive and the pair table jointly."),
rec([("669_1",87)],"The whole message on PDF p. 87 and the leaves before and after it (the volume was paged whole).",c669,
 SOL+". No four-digit table of August 1920 is held.",
 "Compared with the other unread four-digit messages of July-August 1920 (catalogue 6976, 12177, 6983, 6987, 6988, 6992): no shared group. The message above and below it on the sheets are five-digit NATISK with a gloss.",
 [IDX,KN('"I.301.8.669" "3GA" "14 August 1920"')],
 title="Soviet four-digit radiogram no. 36, 10AL to 3GA, relayed 14 August 1920",year=1920,date="mid-August 1920 (forwarded 14 August, registered 16 August)",
 correspondents="Soviet field radio stations; heading '10 AL ä 3 GA' (Polish spelling of the calls). Intercepted by a Polish station and forwarded by the South Front, no. 1641",
 place="Polish-Soviet front; intercept forwarded to Warsaw",language="Russian expected",
 shelfmark="CAW-WBH, NDWP Division II, I.301.8.669, part 1, f. 85, upper message",
 folio_note="PDF p. 87, upper message, headed 'nr 36', with counts of 81 37 and 38 38 groups. Most groups are sent twice, often with one digit changed, so the 78 written groups stand for about 40 places. 4753 stands eleven times; 78 groups are written, 54 of them distinct. Opens 1745 1745 1208 1108; ends 3863 3853. A blue note '8 Kod' (reading doubtful) stands on the sheet. The five-digit text after 'nr 7281' is a separate message with a gloss.",
 cls="B",importance=3,solvability=2,difficulty=4,
 status="Open as far as checked. No reading on the sheet or on its neighbours.",
 why="The bureau read the five-digit message below it on the same sheet and left this one blank. The doubled groups let a reader correct the reception errors.",
 score_note="Judged a separate system because it shares no group with the other four-digit messages of the same weeks and its groups cluster (4753, 4358, 1388, 3990). A superenciphered form of the known radio-service code is not excluded.",
 verify="Average the doubled groups into one clean text, then compare with the radio-service code glossed in I.301.8.654 part 2 (PDF pp. 1-16)."),
rec([("663_2",10),("663_2",56),("663_2",57)],"Both messages whole, and every other page of the volume part.","(a) "+low["a"]+" | (b) "+low["b"],
 "None fits: PALLADA and the SWET family use the full range of five-digit groups. No table for groups of this form is held. The pair tables were not applied, because the groups are two numbers with zeros as padding.",
 "All transcriptions of 1920 and 1921 in targets/ and all groups in the catalogue were screened for this form: none. Catalogue 12112 (June 1921) looks alike: 139 of its 159 groups end 01-12 and 153 begin 000-375, so it may be the same form; not compared group by group; 11276 is ordinary PALLADA.",
 [IDX,KN('"I.301.8.663" "Kopp" "March 1921"')],
 title="Kopp's low-number code: two radiograms from Berlin to Moscow, March 1921",year=1921,date="11 and about 16 March 1921",
 correspondents="Viktor Kopp, Soviet representative in Berlin → Georgy Chicherin, Moscow",place="Berlin; intercepted by Polish stations",language="Russian or German expected",
 shelfmark="CAW-WBH, NDWP Division II, I.301.8.663, part 2, PDF pp. 10, 56-57",
 folio_note="(a) PDF p. 10, lower message: Berlin no. 201, 181 words, 'Funkspruch 72' (the figure may be 73) of 11 March 1921 to Chicherin; 31 groups, then reception breaks off. (b) PDF pp. 56-57 top: received 16 March 1921, registry 1620, beginning missing; 153 groups, signed Kopp. Each group is two numbers padded with zeros, the first not above 13 and the second not above 31: 27 of 31 groups in (a) and 149 of 153 in (b). The exceptions are the opening pair 12067 89039, the closing pair 54089 78091 and a few damaged groups.",
 cls="B",importance=4,solvability=2,difficulty=4,
 status="Open as far as checked. No reading on the sheets, and no indicator word.",
 why="Kopp's other telegrams of these weeks are in PALLADA or SWET. These two use a different system that points to a position by two small numbers, as a grid or a page-and-line book cipher does.",
 score_note="Two messages in one system, 184 groups, with repeats (11029 four times, 09001 three times). The limits 13 and 31 restrict the kind of source strongly.",
 verify="Look for a 13 by 31 grid or a calendar-like table (12 months and 31 days would leave 13 unexplained). Check whether the beginning of (b) survives in another station's copy."),
rec([("628_1",59)],"The whole message and every other page of the volume part.",c59,
 "The 26-column key of the telegram of 6 July 1919 (targets/kun1919, catalogue 7070) was not tested: the text here starts late and has two gaps, so its column length is unknown.",
 "Catalogue 7069 (early July 1919; reference 20222, 449 letters, with 20221 on p. 33) has the same direction and form but another reference number. No copy of this message is catalogued.",
 [IDX,KN('"I.301.8.628" "Budapest" "July 1919"')],pa=dict(edition="Bak's edition of the Moscow-Budapest telegrams covers 25 June to 8 July 1919 according to targets/kun1919; this message is later. The edition was not opened here."),
 title="Budapest to Moscow, five-letter cipher radiogram, reference 20240, fifth part, July 1919",year=1919,date="22 July 1919 (station log L.op. 109 of that day)",
 correspondents="Hungarian Soviet government, Budapest → Moscow",place="Budapest; intercepted by Polish Field Radio Station No. 6",language="German or Hungarian expected",
 shelfmark="CAW-WBH, NDWP Division II, I.301.8.628, part 1, f. 57, station log L.op. 109, sheet 3",
 folio_note="PDF p. 59, second item, headed 'Moskwa de Budapeszt'. The start was not received and two groups are lost in the middle; 42 groups of letters are typed. First five aunpr eattl aiser innnr ithal; last five krlas kknap ttwor iniee tsnom. The reference 20240 closes the part, followed by 'fünfter teil' (fifth part). The other parts are not in this volume part.",
 cls="B",importance=4,solvability=3,difficulty=4,
 status="Open as far as checked. The sheet has no reading.",
 why="One of the last cipher telegrams of the Hungarian Soviet Republic, sent about ten days before it fell.",
 score_note="The letters are common ones (n, i, e and s lead), so this is a transposition. The telegram of 6 July from the other direction was read as a single columnar transposition. Counted as its own key because the reference number and presumably the column order differ.",
 verify="Look for the other parts in the logs of the other Polish stations for 20-22 July 1919 (I.301.8.628 parts 2-4)."),
rec([("628_1",55),("628_1",64)],"Both messages whole, and every other page of the volume part.","(a) "+c55+" | (b) "+c64,
 PAIR+"no reading.",
 "No five-digit Moscow radiogram of July 1919 is catalogued. Catalogue 7065 (British mission, 18 July 1919) stands on the page before (a) and is a different sender; 6213 (Moscow to Ioffe, December 1919) was compared only by its opening groups.",
 [IDX,KN('"I.301.8.628" "Budapest" "July 1919"')],
 title="Moscow five-digit cipher radiograms, two fragments, 20 and 22 July 1919",year=1919,date="20 and 22 July 1919 (station logs L.op. 104 and 109)",
 correspondents="Moscow radio (a); station not identified (b); addressees not received",place="Moscow; intercepted by Polish Field Radio Station No. 6",language="Russian expected",
 shelfmark="CAW-WBH, NDWP Division II, I.301.8.628, part 1, ff. 53 and 62, station logs L.op. 104 (20 July) and 109 (22 July)",
 folio_note="(a) PDF p. 55, last item, headed 'Moskwa': 65 groups, start missing, ends 'prodolvenie' (to be continued). (b) PDF p. 64, last item, headed only with question marks: 59 groups, start and end missing. First groups: (a) 80000 62962 49925 14627 65565; (b) 12397 77297 62755 97662 57897.",
 cls="B",importance=3,solvability=2,difficulty=4,
 status="Open as far as checked. The sheets have no reading.",
 why="Soviet cipher traffic of the summer of 1919 is scarce in these files, which begin in earnest in 1920.",
 score_note="Put together because both have the same uneven digit use: 5, 6, 7, 2 and 1 lead, 3 and 8 are rare. That suggests one system but does not prove one key. 6,300 digit-pair table settings gave nothing above the controls.",
 verify="Look for the start and continuation of (a) in the logs of the other stations for 18-20 July 1919."),
rec([("664_2",84),("664_2",85),("664_2",86)],"Both messages whole (PDF pp. 84-86), the strip on p. 83 and the leaves around them.",
 "(a) 15 Nov: kirkod = 02389 92867 / 71636 93843 98506 56803 17165 09831 ... 46585 02322 41579 33345 69043 | (b) no. 51, 196 groups, 5 Feb: kirkod = 26466 74288 37429 34609 72514 90169 43119 50819 ... 84327 41714 59592 69246 80515 16876 22308 25803",
 PAIR+"no reading (best -3.42 against a permuted maximum of -3.37 to -3.43, on 48 groups of message b). pt.py was run on message b only. Not compared: the 1923 REBUS system (catalogue 10636, 2 February 1923) and the other Soviet keys of 1922-23.",
 "No group sequence of three or more found in the catalogue, the leads or the target transcriptions; single groups (93143, 02322, 37429) occur in unrelated REBUS, ZLATA and SWET texts. Not cited by any entry.",
 [IDX,KN('"kirkod" "I.301.8.664" "polpred"')],
 title="'Kirkod': Soviet five-figure radiograms to RSFSR plenipotentiaries, November 1922 and February 1923",year=1923,date="15 November (1922 probable; no year written) and 5 February 1923 (the p. 83 strip is headed '5/2 23 r.')",
 correspondents="(a) SV to RAB, 'ochen' vazhna ... polpred rsfsr tov. chinwcovu(?)', no. 2982, 137 groups, 15/XI 23.25; (b) IGR to RAB, no. 51, 196 groups, headed 'tegeran polpredu chumackomu/shumackomu = kirkod' (Tehran; perhaps the envoy Shumyatsky, an inference). Both headed 'kirkod ='",
 place="Soviet diplomatic radio traffic; Polish intercepts",language="Russian expected",
 shelfmark="CAW-WBH, NDWP Division II, I.301.8.664, part 2, ff. 220-223",
 folio_note="PDF pp. 84-85: message a, header on p. 84, body of about 137 five-figure groups on p. 85, ending 'nr 149/ch zachifrowal algarowa stop godz 2107'. PDF p. 86: message b, 13 lines of 4 groups visible plus a lost-groups note (11 rae grm). p. 83 holds a five-group strip of 5 February (67570 72284 67185 21817 46475). The word 'kirkod' (key name, perhaps 'Kirghiz code') is written in the clear before the groups.",
 cls="B",importance=3,solvability=2,difficulty=4,
 status="Open as far as checked. No gloss on the sheets.",
 why="A named key word in the clear and two messages of 137 and 196 groups to Soviet plenipotentiaries.",
 score_note="Judged its own system: the indicator word kirkod stands on both messages, and no held table reads them.",
 verify="Compare with the Soviet diplomatic five-figure systems of 1920-21 (ZLATA, SWET, REBUS) by depth and group frequency."),
rec([("664_2",140),("664_3",2)],"The whole message on two sheets: 664/2 p. 140 (scanned again as 664/3 p. 1) and its continuation 664/3 p. 2, sheet 798/II.",
 "komanda kawyoki 0382 1884 2225 0398 2521 1334 4591 4433 1234 2540 1804 1428 4413 4435 0110 5714 2516 1845 9014 2133 0818 3937 3432 1249 3521 ... 4592 4210 3460 4018 3321 0390 3307 2003 3449 2443 8334 3751 2334 2334 / 2513 2501 2501 2533 7914 2018 2018 2718 ... 4518 3443 3463 3312 2012 1071 2107 1135 1421 0834 6043 0825 1045 nr 69/chf",
 "Kod St I (targets/kodst1920): 15 of 39 groups have a value but give no Polish sense (it is the Polish own code, so a chance overlap). The four-figure SOLNZE tables were not compared and no pair-table run (pt.py) was made, though the groups look like pairs 01-45.",
 "No sequence match in the catalogue or the target transcriptions. The bureau circled repeats (0382, 2225, 2142, 2345/3445) on the sheet but wrote no values.",
 [IDX,KN('"komanda" "I.301.8.664" "26/3"')],
 title="'Komanda': Soviet four-figure radiogram no. 4, 1CH to 4UEH, 26 March 1921",year=1921,date="sent 26 March at 16:00, relayed from Lwow 27 March at 14:00 (year 1921 inferred from the relay series, not written)",
 correspondents="Soviet stations 1CH to 4UEH, no. 4, 223 groups, 'kawyoki' (caution); headed 'komanda'. Relayed by Lwow, no. 798, to the General Staff in Warsaw",
 place="Polish-Soviet front after the armistice; Lwow relay",language="Russian expected",
 shelfmark="CAW-WBH, NDWP Division II, I.301.8.664, part 2, f. 278, and part 3, ff. 278-279 (the first leaf scanned in both parts)",
 folio_note="Typed strips on two sheets, estimated at about 100 and 125 groups, near the stated 223; the bureau's pencil counts (157, 87, 103) and boxed and circled repeats (2018 2018, 1834, 3451, 3443) stand between the strips. 'qfm' is a station call mid-text. Ends 'nr 69/chf stop nr 1028 stop st st rdt Lwow dn 26 godz 16.50', operator Jurkiewicz.",
 cls="B",importance=2,solvability=2,difficulty=4,
 status="Open as far as checked. No values written by the bureau.",
 why="A named four-figure system of spring 1921 with marked repeats.",
 score_note="Judged its own system from the indicator 'komanda' and the lack of any match with the held four-figure tables. Doubled groups (2501 2501, 2018 2018, 2820 2820) look like repeats sent for safety.",
 verify="Look for the rest of no. 4 and other 'komanda' messages in the March 1921 volumes (664/3, 666)."),
rec([("665_1",19),("665_1",20),("665_1",22),("665_1",24)],"Both forwarded messages and their cover notes, PDF pp. 19-24, contact sheets and full size for p. 20 and the p. 22 header.",
 "(p. 20, after the bureau's additive rows) 466942 462455 236551 331570 277214 332245 375242 592762 265140 342743 = 265116 510761 527734 352369 465440 351344 457735 602469 357640 490864 516017 440771 517116 441946 375740 390745 306038 341769 455123 560954 435814 410542 tezk kuzniec",
 PAIR+"no reading on the 31 groups of p. 20 after removing the bureau's additives 245013 and 310542 (best -3.35 against a permuted maximum of -3.21 to -3.41). The Kawalerja pair table and the Kinval alphabet applied directly to the stripped pairs give no words (tested).",
 "Not cited by any catalogue entry (665/1 pp. 19-24 uncited); the word kuzniec is not in the catalogue or the leads. The additives differ from Kawalerja (034251, 015243).",
 [IDX,KN('"kuzniec" "I.301.8.665" "December 1920"')],
 title="'Kuzniec': Soviet six-figure messages of the 16th Army, forwarded by the Polish 4th Army, 9-14 December 1920",year=1920,date="9 December 1920 (Slonim, 05.00) and before 14 December 1920",
 correspondents="Soviet 16th Army revolutionary council at Slonim and correspondents (the covering notes speak of messages taken during the evacuation), with the closing word 'kuzniec'; forwarded by the Polish 4th Army (nos. 3004 of 9 December and 3338 of 14 December) asking the cipher section for decipherment",
 place="Slonim area (Belarus), after the armistice",language="Russian expected",
 shelfmark="CAW-WBH, NDWP Division II, I.301.8.665, part 1, ff. 18-23",
 folio_note="Typed copies with the bureau's working: under each group the additives 245013 and 310542 alternate, and the differences (221929 151913 041588 ...) are written below, so the bureau had stripped the additive but wrote no letters. p. 23 is a Polish covering report. p. 21 is a further reception crossed in red; not compared.",
 cls="A",importance=3,solvability=4,difficulty=3,
 status="Open as far as checked. The bureau recovered the additive; no plaintext is written.",
 why="The additive is already on the sheets, so what is left is a simple substitution of pairs on several hundred groups.",
 score_note="Judged its own key: a Kawalerja-type additive system with a different additive pair and a pair table that none of the held tables matches. Columns of pairs mostly 01-29.",
 verify="Transcribe the stripped pairs of all four sheets and solve the pair table as a monoalphabetic substitution against Russian."),
]
attach=json.load(open(H/"attach_src.json",encoding="utf8"))
for a in attach: a["shelfmark"]=f"CAW-WBH I.301.8.{a['v'].replace('_',', part ')}, PDF p. {a['p']}"; a["link"]=U(a.pop("v"),int(str(a.pop("p")).split("-")[0].split(",")[0]))
held=json.load(open(H/"held_src.json",encoding="utf8"))
for a in held: a["shelfmark"]=f"CAW-WBH I.301.8.{a['v'].replace('_',', part ')}, PDF p. {a['p']}"; a["link"]=U(a.pop("v"),int(str(a.pop("p")).split("-")[0].split(",")[0]))
messages=[dict(record=ready[0]["title"],messages=[
 dict(date="23 December 1920, received 19:00",pages="664/1 pp. 127-136",note="5CH (32UG) to 7CO, station III pencil copy; opens 349030 250030 289644, ends 408092 ="),
 dict(date="23 December 1920",pages="664/2 pp. 2-5",note="Hughes copy of the same text in four parts (5ch, 5zu a 7co); opens 349060 250030 289644 380024 419838, so the same message"),
 dict(date="23 December 1920, 17:55",pages="664/2 pp. 6-7",note="5ch 5zu a 7co, a further part ending nr 1133/oau = 24"),
 dict(date="23 December 1920, 17:48",pages="664/2 p. 16",note="5zu 5ch a 7co, six parts announced"),
 dict(date="23 December 1920",pages="664/2 pp. 17-20",note="5zu 5ch a 7co, parts I-III, opens 319960 453149"),
 dict(date="23 December 1920, 16:05 to 19:20",pages="664/2 pp. 38-45",note="Typed Lwow reception 1651 copies of 5CH/5ZU to 7CO parts (pp. 38-40, 41, 42-43, 44, 45); probably repeat the pencil copies, not collated")]),
 dict(record=ready[2]["title"],messages=[dict(date="11 March 1921",pages="663/2 p. 10 lower",groups=31,cipher=low["a"]),dict(date="received 16 March 1921",pages="663/2 pp. 56-57",groups=153,cipher=low["b"])]),
 dict(record=ready[4]["title"],messages=[dict(date="20 July 1919",pages="628/1 p. 55",cipher=c55),dict(date="22 July 1919",pages="628/1 p. 64",cipher=c64)])]
messages.append(dict(record=ready[5]["title"],messages=[dict(date="15 November (1922 probable)",pages="664/2 pp. 84-85",groups=137,note="SV to RAB, no. 2982"),dict(date="5 February 1923",pages="664/2 p. 86 (and the strip on p. 83)",groups=196,note="IGR to RAB, no. 51")]))
for n,x in (("ready",ready),("messages",messages),("attach",attach),("held",held)):
    json.dump(x,open(H/f"{n}.json","w",encoding="utf8"),ensure_ascii=False,indent=1); print(n,len(x))
