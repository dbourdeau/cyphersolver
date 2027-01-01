# William Vans Murray, The Hague: letter to President John Adams, 21 August 1799, and six despatches to Timothy Pickering, 1798-1799 (not in the catalogue)

Status: read in part, open avenues. Seven documents, 1,520 of 1,656 cipher words whole (91.8%). Three despatches (Nos. 26, 28, 35) are over 95%. Letter to Adams: 420 of 447 cipher words come whole from the attested key (94.0%; 376 until 26 Dec 2026). The plan and the conversation are clear. The holes are five numbers without a value (597, 802, 1066, 1156, 1419), 1164, which the clerk has as "bl" and which does not fit here, printed numbers that are one figure away from the value the sentence wants, and values that come only from the context.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by warrofua (issue #3781, and #4030, #4031 and #4032 for the despatches to Pickering; CC BY 4.0 by the statement in issues #3719 and #3726, 25 Dec 2026).

## What it is

A secret letter six days before the British landing in Holland. The American minister tells the President about a talk with a Dutch politician: the patriots should bring back the Prince of Orange themselves, with a constitution.

## The key

Murray's legation code, about 1,600 numbers for words and syllables, the same as in targets/murray1801. No code sheet is known. Values come from the words that a clerk wrote above the numbers in other despatches. More values come from a rule: the code is the later list WE025 renumbered in blocks, so a clerk value fixes the offset of its block.

| document | words whole / all | share | state |
|---|---|---|---|
| murray21aug1799: William Vans Murray, The Hague, to President John Adams, 21 August 1799, private | 420/447 | 94.0% | read in part |
| no26: Murray to Timothy Pickering, No. 26, 13 January 1798 (duplicate), M42 roll and frame 4/0189 (#4030) | 29/30 | 96.7% | read |
| no28: Murray to Timothy Pickering, No. 28, 23 January 1798, M42 roll and frame 4/0204-0212 (#4030) | 216/220 | 98.2% | read |
| no35: Murray to Timothy Pickering, No. 35, 12 March 1798, with a postscript of 13 March (duplicate), M42 roll and frame 4/0295-0300 (#4030) | 132/137 | 96.4% | read |
| private: Murray to Timothy Pickering, Private, 14 April 1798 (duplicate), M42 roll and frame 4/0327R-0329L (#4031) | 294/358 | 82.1% | read in part |
| no44: Murray to Timothy Pickering, No. 44, 28 May 1798, M42 roll and frame 4/0364R-0373R (#4032) | 343/365 | 94.0% | read in part |
| no97: Murray to Timothy Pickering, No. 97, 1 October 1799, M42 roll and frame 5/0238-0240 (#4032) | 86/99 | 86.9% | read in part |

## The six despatches to Pickering (folder pickering/)

Files: `pickering/transcription.txt`, `key.tsv`, `decode.py` (prints the counts), `decryption.txt`, one `reading_*.md` for each document. The key table there is separate from the table of the letter to Adams, because it was made later and carries a grade for each value: `clerk` (written over the number on rolls 4 and 5), `rule` (from the block rule), `placed` (sense, a printed parallel, or one figure changed; never used for the count).

- No. 26, 13 Jan 1798: Delacroix, the new French minister, wants a constitution adopted; if not, he will make one.
- No. 28, 23 Jan 1798: the coup of 22 January; the leaders and the French hand in it.
- No. 35, 12-13 Mar 1798: Cabarrus refused at Paris; Murray's plan that the French West Indies should go to Sweden, Denmark and Prussia.
- Private, 14 Apr 1798: Murray puts letters of C. C. Pinckney (23 March, 6 and 8 April 1798) into code. They complain that Elbridge Gerry talks in secret with Talleyrand (the XYZ affair). The letter of 23 March is in print in clear from Pinckney's draft (Pinckney Statesmen digital edition, reported by the author; not seen in the review). For the letters of 6 and 8 April the author found no print.
- No. 44, 28 May 1798: the plan of Daendels, De Winter and the moderates, two weeks before the coup of 12 June.
- No. 97, 1 Oct 1799: Brune wanted a state of siege; Fouche stopped it.

The plaintext stands on none of these pages. Four film pages were compared with the numbers in the review (roll 4 frames 0210 left, 0328 and 0371 left; roll 5 frame 0239 right): the numbers agree. Small notes, settled by warrofua on the film on 26 Dec 2026 (issue #4032): on 0371 left (No. 44) a clear "s" stands after 856 in rows 0371L.02 and 0371L.03 ("themselves") and a clear "e" after 830 in row 0371L.04 ("free"); `transcription.txt` lists numbers only and leaves these letters out. On 0239 right (No. 97), line 2, the clear word before "ignorance" is "impenetrable", not "inimitable": "..netrable" is visible, the start is lost in the gutter. No number and no share changes.

## The later tables applied to the letter to Adams (26 Dec 2026)

The author posted two more lists in #3781 on 25 Dec: 230 numbers of the letter with the clerk's value and the film frame, and rows of WE025 from J. Q. Adams at Berlin (1800) and W. H. Crawford at Paris (1814). They are now in `key.tsv`; each new row names its frame or its row.

- 30 values that stood as "placed" have the clerk's word. Corrected on the way: 1436 is "ence" (not "rence") and 1064 is "pa" (not "pat").
- Nine values come from the block rule: 44 monarch, 206 rea, 506 rela (the author gives "relat"; in Crawford's "relation" and here the next number is "tion"), 580 ded, 603 did, 648 extrem, 893 after, 1107 we, 1208 pu.
- Not counted: 83 "minister" and 1239 "not" (one figure changed), 1382 "thought" and 31 "objection" (one row from the place that the rule gives), and the values from the sense.
- Count: 420 of 447 words whole. The author's own count after the first list was 410; for the second list the author gives numbers, not words.
- Seen in the review: roll 4, frames 0191 right, 0214 left, 0216 left and 0302 right (252, 333, 461, 811, 1133, 1212, 1376 and 1474 are as the author gives them); M34 roll 17, frames 0156, 0157 and 0159 (Crawford's 189 did, 306 rela, 380 ded, 508 after, 144 extrem, 784 thought). The other frames were not opened. Most of the values also stand in `pickering/key.tsv` with the grade "clerk".
- The new sentence: "a monarchical [minister] would [not] be attended to on Such a point". "Monarchical" is well supported; the other two words each need one figure changed.

## Search for the six open numbers (issue #3781, 27 Dec 2026)

warrofua (with Google Gemini) reports a search of all frames of M42 rolls 4 and 5 (Murray's despatches, 1797-1801) and of the glossed pages in WE025 of M34 rolls 17 and 18 and M44 roll 2. No clerk writes a word over 597, 802, 1066, 1156 or 1419.

- 1164 is "bl": M42 roll 5, frame 0209 left, "the republic" = 536 1137.892.1164.1534. Seen in the review. The sentence of the letter ("these included") does not take it, so the printed 1164 is probably a slip, and the word stays open.
- 1066: the WE025 numbers 1095 "ty", 1193 "rive" and 1194 "cation" (M34 roll 17, M44 roll 2) give no verb for "would [1066] to settle". The printed number may be wrong, or its block is not known.
- 1156 is one figure away from 1136 "it", which has the clerk's word; "its it" gives no sense, so nothing is entered.
- WE025 760 "vention" agrees with the note that 1360 and 1361 may be exchanged; 783 "other" stands beside 784 "thought" (1382 here).

The frames other than 0209 were not opened in the review. The count does not change.

## What was corrected

The first post had 1313 give, 847 not used, 322 ger, 213 who, 769 ffer, 1582 for. The films show have, ary, sent, probab, pen, den. So "revolutionary amnesty" is not in the letter. 1582 breaks the block rule: a value from the rule is good evidence, not proof.

## The man he met

The name is spelled 1074.1276 1133.705.1235.894. The key gives "mr", "van", "der" and "es"; "go" is from the context. In despatch No. 88 of 21 August (the date was given as 31 August here until 26 Dec 2026; corrected by warrofua from M42 roll 5, frames 0210 and 0212, not seen in the review) Murray names "M. Vandergoes" for the same remark about Prussia, and spells the name in other numbers. This makes Van der Goes, agent for foreign affairs, very probable. The clerk also has 1133 "van" (roll 4, frame 0216 left, seen in the review) and 894 "es", so only 1235 "go" is still from the context (the clerk has 1285).

The author adds (26 Dec, frames and book not opened in the review): despatch No. 93 of 7 September 1799 (roll 5, frame 0224 left) has the same plan, "a royal executive in the House of Orange". Colenbrander, Gedenkstukken III (1907), prints a very similar proposal that J. H. Mollerus took to the Hereditary Prince in September 1799, after talks with Van der Goes. No source seen by the author names Murray as its origin.

## Checks

- All 681 numbers of the Founders text (Wayback copy) stand in the same order as the values of the issue.
- Film frames of M42 roll 5 (0208, 0211, 0213, 0225) and roll 4 (0407) viewed: they show the corrected values 21, 258, 322, 526, 585, 608, 674, 847, 1056, 1174, 1313 and 1582, and 14 values that the first post had from the context.
- Despatch No. 94 (frame 0225) has the same plan: "a royal executive hereditary in the house of Orange", "a house of representatives", an independent judiciary.
- Not checked: the clerk values one by one (apart from the frames named above), and the shuffle test of the issue.

## Transcription doubts

- 1[6]7[9] (in "indivisibility") - read: 1079; checked: decode (image of the manuscript not seen; the brackets are those of the edition); 1079 is "bi", which the word needs.
- 94[3] ("in") and 154[3] (end of "senate") - read: 943, 1543; checked: decode (image of the manuscript not seen); both values come only from the context and count as holes (the clerk has 948 "in" and 1548 "e").
- 83, 1123, 1235, 1239, 1393, 1573, 838, 878, 1163, 322 - read: as printed; checked: decode (image of the manuscript not seen); the author reports that each is one figure away from a value written by the clerk (88, 1128, 1285, 1289, 1398, 1578, 238, 879, 463, 822). Only the manuscript can settle them.

## Remaining gaps

- murray21aug1799.g03 `1419` (#) - blocker: open-codes: no value for 1419
- murray21aug1799.g04 `1573` ([had]) - blocker: open-codes: printed 1573; the clerk has 1578 "had"
- murray21aug1799.g09 `1133.705.1235.894` (vander[go]es) - blocker: open-codes: 1235 "go" from the context; the clerk has 1285
- murray21aug1799.g40 `802` (#) - blocker: open-codes: no value for 802
- murray21aug1799.g50 `1360.779` ([driven]) - blocker: open-codes: 1360 "dri" from the context; the block rule points to "vention"
- murray21aug1799.g61 `1156` (#) - blocker: open-codes: no value for 1156
- murray21aug1799.g67 `1066` (#) - blocker: open-codes: no value for 1066
- murray21aug1799.g115 `83` ([minister]) - blocker: open-codes: printed 83; the clerk has 88 "minister"
- murray21aug1799.g117 `1239` ([not]) - blocker: open-codes: printed 1239, which is "those" for the clerk; the sentence wants 1289 "not"
- murray21aug1799.g119 `1271.1004` ([advis]ed) - blocker: open-codes: value of 1271 from the context only ("advis" or "beg")
- murray21aug1799.g127 `1382` ([thought]) - blocker: open-codes: "thought" stands one row from the place that the block rule gives
- murray21aug1799.g158 `838` ([with]) - blocker: open-codes: printed 838; the clerk has 238
- murray21aug1799.g160 `943.1482.1027.705.517` ([in] surrendering) - blocker: open-codes: printed 943; the clerk has 948; 1027 is "renewal" for the clerk, "ren" fits here
- murray21aug1799.g175 `954.1123.631.1255.590` (he[re]ditary) - blocker: open-codes: 1123 is "va" for the clerk; "re" is 1128
- murray21aug1799.g180 `1530.303.704` (h[ou]se) - blocker: open-codes: value of 303 from the context only
- murray21aug1799.g223 `1393` ([their]) - blocker: open-codes: printed 1393; the clerk has 1398
- murray21aug1799.g229 `878` ([and]) - blocker: open-codes: printed 878; the clerk has 879
- murray21aug1799.g234 `704.1161.1543` (senat[e]) - blocker: open-codes: printed 1543; the clerk has 1548
- murray21aug1799.g239 `1164` (#) - blocker: open-codes: the clerk has 1164 "bl", which gives no sense here
- murray21aug1799.g322 `31` ([objection]) - blocker: open-codes: "objection" stands one row from the place that the block rule gives
- murray21aug1799.g331 `990.597` (for#) - blocker: open-codes: no value for 597
- murray21aug1799.g365 `1163` ([be]) - blocker: open-codes: printed 1163; the clerk has 463
- murray21aug1799.g378 `997.834` ([beaten]) - blocker: open-codes: value of 997 from the context only
- murray21aug1799.g417 `477.300.710` ([glo]russian) - blocker: open-codes: value of 477 from the context only
- murray21aug1799.g421 `1483` ([else]) - blocker: open-codes: value of 1483 from the context only
- murray21aug1799.g430 `1482.1142.710.580` ([surrounded]) - blocker: open-codes: value of 1142 from the context only
- murray21aug1799.g436 `1145.322.462` (dan[ger]ous) - blocker: open-codes: 322 is "sent" for the clerk; probably 822 "ger" was meant
- no26 0189L.15 `679.1047` (commit.te) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no28 0209R.16 `756.842.850.227` (them.sel.ve.s) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no28 0210L.10 `127` (france) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no28 0211R.05 `638.1229` (poli.cy) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no28 0211R.08 `1155.892.1517.295` (ha.u.gh.ty) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no35 0295R.12 `1217.435.1365` (am.bit.tion) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no35 0295R.18 `976.892.1517.601` (da.u.gh.ter) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no35 0295R.18 `702.951` (mad.ame) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no35 0297R.18 `307` (brought) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no35 0298L.10 `178.297.1004` (sug.gest.ed) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 327R05 `[..]` (#) - blocker: illegible: figure lost or doubtful on the film
- private 327R05 `[..]` (#) - blocker: illegible: figure lost or doubtful on the film
- private 327R05 `[..]` (#) - blocker: illegible: figure lost or doubtful on the film
- private 327R11 `1488` (would) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 327R11 `1584?` (glad) - blocker: illegible: figure lost or doubtful on the film
- private 327R11 `1488` (would) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 327R11 `1227.[1165].1296` (cy.p.her) - blocker: illegible: figure lost or doubtful on the film
- private 327R12 `920?` (my) - blocker: illegible: figure lost or doubtful on the film
- private 327R13 `708?` (March) - blocker: illegible: figure lost or doubtful on the film
- private 327R13 `732` (April) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 327R16 `280.227` (matter.s) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 327R19 `976.892.1517.601.227` (da.u.gh.ter.s) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 327R22 `1244` (past) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 327R23 `255` (under) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 328L02 `[1109].322.517` (con.sent.ing) - blocker: illegible: figure lost or doubtful on the film
- private 328L04 `946` (he) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 328L04 `1221.[1091].529.1245` (tal.ley.ran.d) - blocker: illegible: figure lost or doubtful on the film
- private 328L05 `[1589]` (of) - blocker: illegible: figure lost or doubtful on the film
- private 328L06 `330?.693?.1548` (depart.ur.e) - blocker: illegible: figure lost or doubtful on the film
- private 328L06 `1124.870.1424.764` (rem.on.str.ated) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 328L06 `[238]` (with) - blocker: illegible: figure lost or doubtful on the film
- private 328L07 `1039?.600` (#.ly) - blocker: illegible: figure lost or doubtful on the film
- private 328L07 `87[0]` (on) - blocker: illegible: figure lost or doubtful on the film
- private 328L08 `643.953.763.909` (im.prop.ri.ety) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 328L08 `332.891` (dupli.city) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 328L08 `1109.53[7]` (con.duct) - blocker: illegible: figure lost or doubtful on the film
- private 328L13 `[1589]` (of) - blocker: illegible: figure lost or doubtful on the film
- private 328L15 `948.1468.1082.1078` (in.sul.tin.g) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 328L15 `266?.1268?` (sti.le) - blocker: illegible: figure lost or doubtful on the film
- private 328L15 `[954]` (he) - blocker: illegible: figure lost or doubtful on the film
- private 328L22 `221?` (shall) - blocker: illegible: figure lost or doubtful on the film
- private 328L22 `596.656.[600]` (sho.rt.ly) - blocker: illegible: figure lost or doubtful on the film
- private 328L23 `1137?.600` (rep.ly) - blocker: illegible: figure lost or doubtful on the film
- private 328L26 `12[..]` (#) - blocker: illegible: figure lost or doubtful on the film
- private 328R01 `[1589]` (of) - blocker: illegible: figure lost or doubtful on the film
- private 328R01 `1017.1252.1255?.555.1175` (vol.un.ta.ril.y) - blocker: illegible: figure lost or doubtful on the film
- private 328R02 `[..]37?.1171` (#.t) - blocker: illegible: figure lost or doubtful on the film
- private 328R02 `1557` (duty) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 328R04 `679.971` (commit.ted) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 328R06 `325.1086.600?` (sever.al.ly) - blocker: illegible: figure lost or doubtful on the film
- private 328R06 `[..]` (#) - blocker: illegible: figure lost or doubtful on the film
- private 328R07 `15[46]` (to) - blocker: illegible: figure lost or doubtful on the film
- private 328R07 `[..]` (#) - blocker: illegible: figure lost or doubtful on the film
- private 328R11 `1252.98` (un.animous) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 328R14 `1496?.1248.1591.1540` (du.po.nt.de) - blocker: illegible: figure lost or doubtful on the film
- private 328R15 `1037.781.227` (ne.mour.s) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 328R18 `1581?` (no) - blocker: illegible: figure lost or doubtful on the film
- private 328R19 `731.1165?` (ke.p) - blocker: illegible: figure lost or doubtful on the film
- private 328R19 `1218?` (if) - blocker: illegible: figure lost or doubtful on the film
- private 328R19 `603?` (did) - blocker: illegible: figure lost or doubtful on the film
- private 328R21 `410?.1509?` (a.way) - blocker: illegible: figure lost or doubtful on the film
- private 328R22 `54?` (#) - blocker: illegible: figure lost or doubtful on the film
- private 328R23 `1418` (wrote) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 328R26 `403?.10[..]` (#.#) - blocker: illegible: figure lost or doubtful on the film
- private 328R26 `609?.1035?` (person.#) - blocker: illegible: figure lost or doubtful on the film
- private 329L01 `13[8]2` (thought) - blocker: illegible: figure lost or doubtful on the film
- private 329L01 `1221.[1091].529.1245` (tal.ley.ran.d) - blocker: illegible: figure lost or doubtful on the film
- private 329L02 `1177.1175` (sta.y) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 329L02 `1[198].918` (exp.ect) - blocker: illegible: figure lost or doubtful on the film
- private 329L03 `481.600` (dai.ly) - blocker: open-codes: value from the sense, a parallel or a changed figure
- private 329L09 `492.10[37]?.672` (chan.ne.l) - blocker: illegible: figure lost or doubtful on the film
- private 329L20 `238?` (with) - blocker: illegible: figure lost or doubtful on the film
- private 329L20 `536?` (the) - blocker: illegible: figure lost or doubtful on the film
- private 329L26 `1206?.892.582?` (w.u.#) - blocker: illegible: figure lost or doubtful on the film
- no44 0365R.01 `468` (twenty) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no44 0365R.05 `142.229` (ship.s) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no44 0366L.01 `948.1067.1213.618` (in.dep.end.ent) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no44 0369R.01 `699.601.517` (flat.ter.ing) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no44 0369R.07 `148` (?) - blocker: open-codes: no value
- no44 0370L.07 `683.710.705` (plu.n.der) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no44 0370R.04 `566.719.859` (la.bou.red) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no44 0370R.05 `1145.219.227` (dan.del.s) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no44 0370R.06 `596.1001` (sho.wed) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no44 0371L.05 `307` (brought) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no44 0371R.01 `57` (January) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no44 0371R.06 `1103.456.1555` (into.ler.able) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no44 0372R.01 `631.[.]54.1546.590` (di.rec.to.ry) - blocker: illegible: figure lost or doubtful on the film
- no44 0372R.03 `[.]49.1188.1004` (over.turn.ed) - blocker: illegible: figure lost or doubtful on the film
- no44 0372R.04 `[.]6` (the) - blocker: illegible: figure lost or doubtful on the film
- no44 0372R.04 `429.227` (event.s) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no44 0372R.06 `429.227` (event.s) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no44 0372R.07 `[.]4` (that) - blocker: illegible: figure lost or doubtful on the film
- no44 0372R.10 `1129.1003.[.]3.1528.1075` (sa.c.ri.fi.ce) - blocker: illegible: figure lost or doubtful on the film
- no44 0373L.09 `1431` (yoke) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no44 0373L.10 `525` (?) - blocker: open-codes: no value
- no44 0373L.11 `460` (happen) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no97 0239L.01 `154` (?) - blocker: open-codes: no value
- no97 0239L.01 `89[.]` (produce) - blocker: illegible: figure lost or doubtful on the film
- no97 0239R.01 `69[.]` (?) - blocker: illegible: figure lost or doubtful on the film
- no97 0239R.02 `154` (?) - blocker: open-codes: no value
- no97 0239R.02 `930.257.1004` (neg.lect.ed) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no97 0239R.04 `521` (except) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no97 0239R.07 `[.]33.349.1175` (disc.over.y) - blocker: illegible: figure lost or doubtful on the film
- no97 0239R.10 `1028.892.1038.1548` (fo.u.ch.e) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no97 0239R.11 `792.918.275` (di.rect.ory) - blocker: open-codes: value from the sense, a parallel or a changed figure
- no97 0240L.01 `5[..]` (the) - blocker: illegible: figure lost or doubtful on the film
- no97 0240L.03 `102` (?) - blocker: open-codes: no value
- no97 0240L.04 `400` (?) - blocker: open-codes: no value
- no97 0240L.04 `13[..].1399` (media.tion) - blocker: illegible: figure lost or doubtful on the film

## Escalation

- [x] siblings: other coded despatches of Murray gave the key.
- [x] clear-pages: the clear parts of the letter.
- [x] known-keys: the clerk values and WE025.
- [x] print: Ford 1912 used by the author; Hill 1971 and Van der Jagt 2008 not seen.
- [x] key-rebuild: the later clerk values and WE025 rows of the author (issue #3781, 25 Dec) applied to all seven documents.
- [x] retry: letter to Adams 376 to 420 of 447 words (26 Dec 2026).
- [x] siblings, again: rolls 4 and 5 of M42 searched for the six open numbers by the contributor (27 Dec 2026): only 1164 has a clerk's word, "bl", and it does not fit.
- [ ] print: the list WE025 in Weber 1979, pp. 443-454 (reference given by the contributor), nos. 397, 599, 625, 626, 1256, 1264.
- [ ] physical: the manuscript is not online as far as known.

## Who

warrofua, with Anthropic Claude: numbers matched with the clerk values, block rule for more values, and the reading (issue #3781); the six despatches to Pickering found, transcribed and decoded (issues #4030, #4031, #4032). Reviewed for the maintainers by an AI agent.
