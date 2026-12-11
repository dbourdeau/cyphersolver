# P214: Zabłocki No 214, Berlin 20 Sep 1791 (training pair)
Written 3 Dec 2026 by one AI reader. No person has checked any reading here. Nothing was filed, sent or posted.

## Sources and headers
- Cipher: AGAD, Zbiór Popielów 14, scan 263 right page (pencil folio 241), scan 264 left and right pages (folio 242), scan 265 left page. Header at full size on s263: "No. 214." and "Berlin ce 20. Septembre 1791."
- Clear copy: Zbiór Popielów 373, scan 395 (folio 325) and scan 396 (folio 326, two pages). Header at full size: "No. 214." / "Berlin ce 20. Septembre 1791." / "reçu le 26."
- Number and date agree on both sides.
- 14 s265 was fetched because the despatch runs on to its left page (the brief named s263 onward). Its right page is the start of No 215 (24 Sep 1791): seen in the overview only, NOT transcribed. The left page of s263 is blank.
- No barred scan was fetched or viewed. Images are my own downloads in img/.

## Method
- 2x crops, half lines, three or four lines per image (crops/p1..p4_b*_a/b.jpg); 5x zoom of one corrected group (crops/z_p2_L14.jpg). All 3s and 5s were looked at on the 2x crops; this hand writes an ordinary 5 with a flat or curled top stroke, distinct from 3 on these pages.
- Alignment anchored on key_v6_1.tsv (work/lookup.py; key read, not edited). Clear copy read on crops/k1_*.jpg and k2_*.jpg; the foot of s395 (last 6 lines) was read on the 1300 px overview only.

## Shape of the despatch
- 61 cipher lines, 701 groups: s263 right 148 (13 lines), s264 left 158 (15 lines counting the single group 2164), s264 right 215 (18 lines), s265 left 180 (15 lines). Check: 148+158+215+180 = 701.
- No preamble. One paragraph mark 3371 (s264 R11) where the clear copy starts a new paragraph. Catchwords 2411, 1051, 3077 at the feet of three pages repeat the next page's first group and are counted once.
- Two passages are written in clear inside the despatch (the brochure sentence on s264 left; the last paragraph and signature on s265 left). They are transcribed at the foot of clear_No214.txt and have no groups.
- Closing: after the last cipher stop 3381: 3078 2000 550 and a dot (3 groups, no counterpart). The signature is in clear, not in cipher.
- Straight underline (~): 17 tokens in two runs: "ad Ka-len-da-s Gra-e-ca-s ." (s264 L08-L09, 10 tokens) and "sur le fe-l-d état ," (s265 L14-L15, 7 tokens). The clear copy underlines the same words, so the straight underline carries text here too. No wavy underline seen.
- Small letters under groups: 25 tokens, 21 distinct codes: 36c, 63c, 136a, 252a (3 times), 368a, 846a, 1045a, 1163b, 1244a, 1615a, 2222c, 2245a, 2252f, 2300c, 2335c (3 times), 2411b, 2420a, 2423a, 2761a, 2770a, and 39 with a small o. Several mark a cut-short value (2761a décla-, 2411b com-, 368a -man, 1615a vérit-, 2420a commen-, 1244a sai-).

## Counts (by script, work/stats.py; output in work/stats_No214.txt)
- 701 groups on 61 lines; 329 distinct codes. S 525, P 148, T 12, X 11, N 5. Check: 525+148+12+11+5 = 701.
- 70 codes not in key_v6_1 (67 with a value; 39o and 47 N; 1163b X).
- 43 codes where the value here differs from key_v6_1 (list below); one of them contradicts a key S value (1066).

## Disagreements between cipher and clear copy (X, 11 tokens)
1. s263 R08 pos 11: 741 (pas), middle digit written over; clear "ne seroit executée" has no pas.
2. s263 R11 pos 3: 318 (ma elsewhere) after 810 in "possessionés".
3. s264 L11 pos 4: 2125 (assuré on s263 R07) where déclar-ation needs 2126.
4. s264 L14 pos 3: group written over, read 1806 with a stroke after it (clear "qui l'a donnée"; cipher 1041 = qu'il before it).
5. s264 R09 pos 2: 482 (n') where the clear copy has m'.
6-9. s264 R15 pos 4-7: 1163b 2001 2202 141 where the clear copy has "rassemble"; no fit found (key: 2001 A-/T, 141 -it/P, 2202 N).
10. s265 L11 pos 10: 714 (par) where the clear copy has "pour Nous".
11. s265 L12 pos 8: 2735 (di-) where the clear copy has "de".
No counterpart (N): 47 (s264 L06, between aussi and le), 39o (s265 L13, after Hohenlohe), 3078 2000 550 (closing).
Noted, not X: cipher commas where the clear copy has none or has ";" (marked P); clear "de" with no group before "ses idées" and before "Schulembourg" (s264 R11); the cipher spells Schulenbourg two ways (S-chu-len-bou-r-g, S-chu-le-n-[2245a]-r-g, and S-chu-len-bourg with 1231 for S); Kalmuks Baschkirs is Cal-mu-que-s , Ba-k-s-chi-res.

## Values that differ from key_v6_1
- Contradicts a key S value: 1066 raison (key -rai/S), three times here (cette raison, compa-raison-s, la raison).
- Against key P values: 1550 -tz (key -t-; Pi-l-ni-tz twice), 1818 Al- (key -ale; Al-sa-ce), 1538 troupe (key troupes; followed by 1231 -s twice), 1623 -vien- (key vient).
- Against key T or N values: 178 Ka- (-lo-), 245 -lo- (-wi-), 316 -m- (-ble-; also -m in No 188), 481 -n- (-en-), 880 Prussien- (pû), 1051 qu'on (-é; three times), 1615a vérit- (véri-), 2015 -able (-table; four times), 2003 ap- (a), 2007 -at (-sa-), 2082 -ance (-ence), 2125 assuré (N), 2207 -bou- (-bus), 2273 -chi- (-ch-), 2436 conclue (concili-), 2485 corps (cor-; twice), 2733 -da- (ve-), 3133 état (de), 3304 -g (-berg), 3373 [?] (N), 3411 10 (dix), 177 -k- (N), 2162 authenti- (auteur; auteur also here), 1368 -ss- (-se-), 1755 -wski (-ski), 451 moins/moin- (moindre), 804 porté/-pport (porter), 543 nouvelle (-velle).
- Ending only: 56, 70, 740, 758, 834, 1116, 2132, 3338, 3355, 3356.

## Bearing on No 188 (P188, frozen earlier; see P188/ADDENDUM.md)
- 2485 = corps here (twice). In No 188 the group stands before di-plo-ma-ti-[1022] where the clear copy has "correspondance diplomatique"; the cipher there most likely reads "Corps diplomatique".
- 247 = là-dessus here. In No 188 it follows conjecture(s) with no counterpart in the clear copy (marked X there).

## Doubts
- Single guesses (T): 2731 d- and 2262 c- for "du Courant"; 2162 authenti-; 1168 résult- / 2007 -at; 3370 as a colon; 3373 as a question mark; 1023 que; 177 -k-, 1231 -s-, 2273 -chi- in Baschkirs; 2245a -bou-.
- Subscripts read with less confidence: 2222c (c or e), 2300c (a small mark), 39o.
- Small dots after 5 and 3 on s265 L13 were not taken as marks of meaning.
- One reader only; no second reading was made.
